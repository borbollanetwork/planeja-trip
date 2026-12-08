<div align="center">

# <img src="docs/assets/planeja-trip-banner-animado.gif" alt="Planeja Trip. Avião sobrevoando a costa, ondas quebrando na praia e trem no viaduto." width="100%">

**Uma conversa para planejar, um guia para levar e boas memórias na volta para casa.**

[English](README.en.md) · [Instalação](#instalação) · [Documentação](#documentação)

</div>

Skill em português para planejar viagens, bate-voltas e feriados. A versão 4.1 entrega um guia HTML com quatro opções comparáveis, orçamento, logística, clima diário e fontes.

## Como funciona

1. Inicia cada viagem com um briefing novo e pergunta primeiro pelo orçamento. O briefing rápido aceita todas as respostas em uma mensagem.
2. Pesquisa horários, preços e disponibilidade para as datas e a ocupação informadas. Registra estimativas, pendências e fontes.
3. Entrega um guia com quatro abas e recomenda uma opção quando há evidência suficiente. Se faltarem alternativas viáveis, as abas restantes trazem o diagnóstico.
4. Quando pedida uma revisão, considera as compras comprovadas e recalcula o saldo sem dupla contagem.

Em cada roteiro, o guia lista serviços de saúde e comércio essencial com endereço, distância por rota e tempo estimado desde a hospedagem ou base de referência, conforme os dados disponíveis. O painel de clima fica centralizado no celular e acompanha a largura interna do card no desktop.

A skill apresenta links para consulta e contratação. O viajante decide, reserva e paga. O conteúdo do guia e as imagens incorporadas abrem offline. Mapas interativos, imagens remotas de fallback e páginas externas precisam de conexão.

## Instalação

Clone este repositório e copie a pasta inteira `skills/planejar-viagem` para o diretório de skills do seu agente. No Codex, `~/.agents/skills/` é uma opção. Preserve `assets/` e `references/` ao lado de `SKILL.md`.

Para usar sem instalação, [salve o TripMobile.md](https://github.com/borbollanetwork/planeja-trip/raw/refs/heads/main/Mobile/TripMobile.md) e envie o Markdown autossuficiente v4.1 ao agente. Ele inclui os templates Premium e Compacto e adapta a entrega aos recursos disponíveis.

Exemplo de briefing

Quero planejar uma viagem de fim de semana pra dois adultos. A gente sai da cidade de São Paulo na sexta, 18/12, e volta no domingo, 20/12. Pode ser em qualquer lugar do litoral paulista. Temos até R$ 1.600,00 no total e ainda não reservamos nada. Queremos ir e voltar de ônibus rodoviário, saindo de São Paulo até as 7h na sexta. Por lá, vamos de Uber ou a pé. Pra hospedagem, queremos um quarto com cama de casal e café da manhã incluso. O mais importante é ficar perto da praia, do comércio e das atrações pra fazer a maior parte das coisas a pé.

## Planeje pelo celular

> **Agente recomendado:** para a melhor experiência com o Planeja Trip, use o **Gemini**. O **Claude** é a alternativa recomendada.

1. [Abra o TripMobile.md](https://github.com/borbollanetwork/planeja-trip/raw/refs/heads/main/Mobile/TripMobile.md) no celular e salve o arquivo. Você também pode usar o botão de download na [página do arquivo](Mobile/TripMobile.md).
2. Em uma nova conversa no app ou site do Gemini ou Claude, anexe o Markdown. Se o envio de arquivo estiver indisponível, copie e cole o conteúdo integral.
3. Peça para usar o arquivo para planejar sua viagem. Responda ao briefing ou informe de uma vez o orçamento, a origem, o destino, as datas e as preferências.
4. Abra o guia HTML entregue no navegador do celular. Se o agente devolver o código, salve-o em um editor de texto no celular com a extensão `.html` e abra o arquivo.

## Documentação

- [Instruções para agentes](AGENTS.md) e [guia da IA](docs/AI_GUIDE.md)
- [Estado do projeto](docs/PROJECT_STATE.md) e [continuidade](docs/CONTINUITY.md)
- [Privacidade](docs/PRIVACY.md), [testes](docs/TESTING.md) e [publicação](docs/RELEASING.md)
- [Contribuição](CONTRIBUTING.md), [segurança](SECURITY.md) e [histórico](CHANGELOG.md)

Não há serviço hospedado, integração obrigatória, credencial de instalação ou arquivos de viagens reais neste projeto.

## Créditos

[Eric Paulo](https://github.com/eep0x10) iniciou o projeto e autorizou sua evolução. [Renato Borbolla](https://github.com/borbollanetwork) desenvolveu a atualização v4.1.
