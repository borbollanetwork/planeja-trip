#!/usr/bin/env python3
"""Consolida candidatos de fontes locais para verificação no Planeja Trip."""

import argparse
import csv
from datetime import date
from html.parser import HTMLParser
import io
import ipaddress
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import urlsplit, urlunsplit


DATA_FIELDS = (
    "nome", "categoria", "endereco", "latitude", "longitude", "horarios",
    "telefone", "site", "preco", "nota", "avaliacoes", "acessibilidade",
)
PLACE_TYPES = {
    "Accommodation", "AnimalShelter", "Aquarium", "Bakery", "BedAndBreakfast",
    "Campground", "CafeOrCoffeeShop", "EmergencyService", "FoodEstablishment",
    "Hospital", "Hostel", "Hotel", "HotelRoom", "LocalBusiness", "LodgingBusiness",
    "MedicalClinic", "Museum", "Park", "Pharmacy", "Place", "Restaurant",
    "StadiumOrArena", "Store", "Supermarket", "TouristAttraction",
    "TouristInformationCenter", "TravelAgency", "Zoo",
}


class StructuredData(HTMLParser):
    """Lê blocos JSON-LD sem executar a página."""

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.fragments = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == "script" and dict(attrs).get("type") == "application/ld+json":
            self.current = []

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.current is not None:
            self.fragments.append("".join(self.current))
            self.current = None


def clean(value):
    if isinstance(value, list):
        return " | ".join(filter(None, (clean(item) for item in value)))[:1000]
    if not isinstance(value, (str, int, float)) or isinstance(value, bool):
        return ""
    value = "".join(
        char if not unicodedata.category(char).startswith("C") else " "
        for char in str(value)
    )
    return " ".join(value.split())[:1000]


def key(value):
    folded = unicodedata.normalize("NFKD", value.casefold())
    return " ".join(re.findall(r"[^\W_]+", "".join(
        char for char in folded if not unicodedata.combining(char)
    )))


def public_url(value):
    """Conserva apenas URLs HTTP(S) públicas, sem credenciais ou parâmetros."""
    if not isinstance(value, str) or re.search(r"[\s\\\x00-\x1f\x7f]", value):
        return ""
    try:
        url = urlsplit(value)
        host = (url.hostname or "").rstrip(".").lower()
        if not host or host in {"localhost", "local"} or host.endswith((".localhost", ".local", ".internal")):
            return ""
        if url.scheme not in {"http", "https"} or url.username is not None or url.password is not None:
            return ""
        if url.port not in {None, 80, 443}:
            return ""
        try:
            if not ipaddress.ip_address(host).is_global:
                return ""
        except ValueError:
            if not re.fullmatch(r"[a-z0-9-]+(?:\.[a-z0-9-]+)+", host) or host.split(".")[-1].isdigit():
                return ""
        return urlunsplit((url.scheme, url.netloc, url.path or "/", "", ""))
    except ValueError:
        return ""


def coordinate(value, bound):
    try:
        number = float(value)
        return str(number) if -bound <= number <= bound else ""
    except (TypeError, ValueError, OverflowError):
        return ""


def schema_address(value):
    if isinstance(value, dict):
        return ", ".join(filter(None, (clean(value.get(field)) for field in (
            "streetAddress", "addressLocality", "addressRegion", "postalCode", "addressCountry",
        ))))
    return clean(value)


def schema_places(document):
    pending = [document]
    while pending:
        node = pending.pop()
        if isinstance(node, list):
            pending.extend(reversed(node))
            continue
        if not isinstance(node, dict):
            continue
        kinds = node.get("@type", [])
        kinds = kinds if isinstance(kinds, list) else [kinds]
        kinds = [clean(kind).rstrip("/").rsplit("/", 1)[-1] for kind in kinds]
        for field in ("@graph", "itemListElement", "item", "mainEntity"):
            if field in node:
                pending.append(node[field])
        if not PLACE_TYPES.intersection(kinds) or not clean(node.get("name")):
            continue
        geo = node.get("geo")
        geo = geo if isinstance(geo, dict) else {}
        rating = node.get("aggregateRating")
        rating = rating if isinstance(rating, dict) else {}
        specifications = node.get("openingHoursSpecification") or []
        specifications = specifications if isinstance(specifications, list) else [specifications]
        hours = [clean(node.get("openingHours"))]
        for hours_row in specifications:
            if isinstance(hours_row, dict) and hours_row.get("opens") and hours_row.get("closes"):
                hours.append(" ".join(clean(hours_row.get(field)) for field in ("dayOfWeek", "opens", "closes")))
        yield {
            "id": clean(node.get("@id")), "nome": node.get("name"), "categoria": kinds,
            "endereco": schema_address(node.get("address")), "latitude": geo.get("latitude"),
            "longitude": geo.get("longitude"), "horarios": list(filter(None, hours)),
            "telefone": node.get("telephone"), "site": node.get("url"),
            "preco": node.get("priceRange"), "nota": rating.get("ratingValue"),
            "avaliacoes": rating.get("reviewCount") or rating.get("ratingCount"),
        }


def osm_places(elements):
    for node in elements:
        if not isinstance(node, dict) or node.get("type") not in {"node", "way", "relation"}:
            continue
        tags = node.get("tags")
        if not isinstance(tags, dict) or not clean(tags.get("name")):
            continue
        center = node.get("center") or node
        center = center if isinstance(center, dict) else {}
        street = " ".join(filter(None, (clean(tags.get("addr:street")), clean(tags.get("addr:housenumber")))))
        address = ", ".join(filter(None, [street] + [
            clean(tags.get("addr:" + field)) for field in ("city", "state", "postcode")
        ])) if street else ""
        yield {
            "id": f'osm:{node["type"]}:{node["id"]}' if isinstance(node.get("id"), int) else "",
            "nome": tags.get("name"),
            "categoria": [tags.get(field) for field in ("amenity", "tourism", "shop", "leisure", "healthcare")],
            "endereco": tags.get("addr:full") or address,
            "latitude": center.get("lat"), "longitude": center.get("lon"),
            "horarios": tags.get("opening_hours"),
            "telefone": tags.get("contact:phone") or tags.get("phone"),
            "site": tags.get("contact:website") or tags.get("website"),
            "acessibilidade": tags.get("wheelchair"),
        }


def read_source(path):
    with path.open("rb") as stream:
        data = stream.read(10_000_001)
    if len(data) > 10_000_000:
        raise ValueError("arquivo de fonte maior que 10 MB; divida a exportação")
    text = data.decode("utf-8-sig")
    if path.suffix.lower() in {".csv", ".tsv"}:
        separator = "\t" if path.suffix.lower() == ".tsv" else ","
        if separator == "," and text.splitlines() and ";" in text.splitlines()[0] and "," not in text.splitlines()[0]:
            separator = ";"
        reader = csv.DictReader(io.StringIO(text), delimiter=separator)
        if "nome" not in (reader.fieldnames or []):
            raise ValueError("a tabela precisa da coluna nome")
        return list(reader), 0
    if path.suffix.lower() in {".html", ".htm"}:
        parser = StructuredData()
        parser.feed(text)
        rows, invalid = [], 0
        for fragment in parser.fragments:
            try:
                rows.extend(schema_places(json.loads(fragment)))
            except (ValueError, RecursionError):
                invalid += 1
        return rows, invalid
    if path.suffix.lower() != ".json":
        raise ValueError("use CSV, TSV, HTML ou JSON")
    document = json.loads(text)
    if isinstance(document, dict) and isinstance(document.get("elements"), list):
        return list(osm_places(document["elements"])), 0
    if isinstance(document, list) and all(isinstance(row, dict) and "nome" in row for row in document):
        return document, 0
    return list(schema_places(document)), 0


def normalize(raw, url, consulted):
    row = {field: clean(raw.get(field)) for field in DATA_FIELDS}
    row["site"] = public_url(raw.get("site"))
    row["latitude"] = coordinate(raw.get("latitude"), 90)
    row["longitude"] = coordinate(raw.get("longitude"), 180)
    if not (row["latitude"] and row["longitude"]):
        row["latitude"] = row["longitude"] = ""
    return {**row, "id_fonte": clean(raw.get("id")), "fonte": url, "consulta": consulted}


def consolidate(rows):
    groups, by_source, by_address = [], {}, {}
    for row in rows:
        source_id = (row["fonte"], row["id_fonte"]) if row["id_fonte"] else None
        address = (key(row["nome"]), key(row["endereco"])) if row["endereco"] else None
        # Exige endereço discriminante para unir fontes independentes.
        if address and not re.search(r"\d", row["endereco"]):
            address = None
        matches = by_source.get(source_id, set()) | by_address.get(address, set())
        if len(matches) == 1:
            index = next(iter(matches))
        else:
            index = len(groups)
            groups.append([])
        if row not in groups[index]:
            groups[index].append(row)
        if source_id:
            by_source.setdefault(source_id, set()).add(index)
        if address:
            by_address.setdefault(address, set()).add(index)
    candidates = []
    for index, group in enumerate(groups, start=1):
        conflicts = [
            field for field in DATA_FIELDS
            if len({row[field] for row in group if row[field]}) > 1
        ]
        candidates.append({"id": index, "status": "candidato", "divergencias": conflicts, "observacoes": group})
    return candidates


def safe_cell(value):
    text = str(value)
    return "'" + text if text.lstrip().startswith(("=", "+", "-", "@", "＝", "＋", "－", "＠")) else text


def write_result(path, payload):
    # Arquivo novo evita substituir um guia ou um resultado existente.
    if path.suffix.lower() == ".json":
        with path.open("x", encoding="utf-8") as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        return
    fields = ("grupo", "status", *DATA_FIELDS, "id_fonte", "fonte", "consulta", "divergencias")
    with path.open("x", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for place in payload["candidatos"]:
            for row in place["observacoes"]:
                values = {"grupo": place["id"], "status": place["status"], **row,
                          "divergencias": ", ".join(place["divergencias"])}
                writer.writerow({field: safe_cell(values[field]) for field in fields})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fonte", nargs=2, action="append", required=True, metavar=("ARQUIVO", "URL_PUBLICA"))
    parser.add_argument("--consulta", required=True, type=date.fromisoformat, metavar="AAAA-MM-DD")
    parser.add_argument("--saida", required=True, type=Path, metavar="ARQUIVO.json|csv")
    args = parser.parse_args()
    if args.saida.suffix.lower() not in {".json", ".csv"}:
        parser.error("a saída deve terminar em .json ou .csv")
    report, rows = [], []
    for position, (file, url) in enumerate(args.fonte, start=1):
        url = public_url(url)
        if not url:
            parser.error(f"forneça uma URL pública HTTP(S) válida para a fonte {position}")
        try:
            raw, invalid = read_source(Path(file))
        except (OSError, ValueError, RecursionError, csv.Error):
            report.append({"fonte": url, "status": "arquivo_ilegivel_ou_formato_invalido", "registros": 0})
            continue
        batch = [normalize(item, url, args.consulta.isoformat()) for item in raw if clean(item.get("nome"))]
        rows.extend(batch)
        report.append({
            "fonte": url, "status": "parcial" if invalid else "processada" if batch else "sem_registros_estruturados",
            "registros": len(batch), "blocos_invalidos": invalid,
        })
    result = {"fontes": report, "candidatos": consolidate(rows)}
    try:
        write_result(args.saida, result)
    except OSError as error:
        parser.exit(1, f"Não foi possível gravar um arquivo novo: {error.strerror}\n")
    print(f"{len(result['candidatos'])} candidatos · {len(report)} fontes processadas ou registradas.")
    return 0 if rows else 1


if __name__ == "__main__":
    sys.exit(main())
