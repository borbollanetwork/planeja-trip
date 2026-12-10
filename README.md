<div align="center">
# 
<img src="docs/assets/planeja-trip-banner-animado.gif" alt="Planeja Trip. Avião sobrevoando a costa, ondas quebrando na praia e trem no viaduto." width="100%">

**Uma conversa para planejar, um guia para levar e boas memórias na volta para casa.**

[English](README.en.md) · [Instalação](#instalação) · [Documentação](#documentação)

</div>

O Planeja Trip ajuda você a organizar viagens, bate-voltas e feriados em uma conversa com uma IA. Você conta o que tem em mente e recebe um guia para comparar roteiros, ver quanto cada um custa e levar o plano no celular.

## Como funciona

1. A conversa começa pelo orçamento. Você pode responder às perguntas uma por uma ou mandar de uma vez as datas, de onde sai, pra onde quer ir e o que é importante pra você.
2. A IA pesquisa horários, preços e o que está disponível para as datas e o número de pessoas. Antes de começar, ela avisa que a pesquisa pode levar alguns minutos. No guia, ela indica de onde tirou as informações, quais valores são aproximados e o que ainda precisa ser confirmado.
3. Você recebe um guia com quatro abas em um arquivo HTML, que abre no navegador. Quando dá pra indicar um roteiro, o guia explica por quê. Se a pesquisa encontrar menos de quatro opções que atendam ao pedido, as abas restantes explicam o que faltou.
4. Se quiser atualizar o plano depois de comprar passagens ou reservar hospedagem, informe o que já foi pago. A IA recalcula quanto ainda sobra do orçamento e conta cada gasto uma vez.

O guia traz sugestões de transporte, hospedagem e passeios. Também mostra o clima de cada dia, a época de maior movimento e os melhores meses para visitar o destino, quando houver informações. Para hospitais, pronto-socorros, farmácias e outros serviços úteis, o guia informa o endereço e, quando dá pra consultar a rota, a distância e o tempo de viagem desde o lugar onde você vai ficar.

Você pode abrir o guia salvo e ver o texto e as fotos que vieram no arquivo mesmo sem internet. Mapas interativos, fotos que carregam de outros sites e páginas de reserva precisam de conexão. O guia mostra onde consultar preços e fazer reservas. Você escolhe o que reservar e faz o pagamento.

## Planeje pelo celular

Comece pelo **Gemini**. Se preferir, use o **Claude**. Dá pra fazer tudo pelo celular com o arquivo TripMobile.md, que reúne as instruções e os dois modelos do guia.

1. [Abra o TripMobile.md](https://github.com/borbollanetwork/planeja-trip/raw/refs/heads/main/mobile/TripMobile.md) e salve o arquivo. Você também pode usar o botão de download na [página do arquivo](mobile/TripMobile.md).
2. Abra uma conversa nova no app ou no site do Gemini ou do Claude. Anexe o arquivo TripMobile.md. Se o app não aceitar o anexo, copie todo o texto do arquivo e cole na conversa.
3. Peça pra IA usar o arquivo para planejar sua viagem. Você pode mandar uma mensagem como a do exemplo abaixo.
4. Quando receber o guia, abra o arquivo no navegador. Se a IA mandar o código em vez do arquivo, copie o código inteiro, salve em um editor de texto com um nome que termine em `.html` e abra no navegador.

Exemplo de mensagem

Quero planejar uma viagem de fim de semana pra dois adultos. A gente sai da cidade de São Paulo na sexta, 18/12, e volta no domingo, 20/12. Pode ser em qualquer lugar do litoral paulista. Temos até R$ 1.600,00 no total e ainda não reservamos nada. Queremos ir e voltar de ônibus rodoviário, saindo de São Paulo até as 7h na sexta. Por lá, vamos de Uber ou a pé. Pra hospedagem, queremos um quarto com cama de casal e café da manhã incluso. O mais importante é ficar perto da praia, do comércio e das atrações pra fazer a maior parte das coisas a pé.

## Instalação

Se você já usa uma IA que aceita instruções salvas (chamadas de *skills*), baixe o projeto e copie a pasta inteira `skills/planejar-viagem` para o local onde sua ferramenta guarda essas instruções. No Codex, você pode usar `~/.agents/skills/`. Deixe as pastas `assets/` e `references/` junto do arquivo `SKILL.md`.

Para usar no computador sem instalar a skill, [salve o TripMobile.md](https://github.com/borbollanetwork/planeja-trip/raw/refs/heads/main/mobile/TripMobile.md) e siga os mesmos passos da seção de celular.

## Documentação

- [Instruções para ferramentas de IA](AGENTS.md) e [como a IA monta o guia](docs/AI_GUIDE.md)
- [O que o projeto inclui](docs/PROJECT_STATE.md) e [como usar em outro computador](docs/CONTINUITY.md)
- [Privacidade](docs/PRIVACY.md), [como testar](docs/TESTING.md) e [como publicar mudanças](docs/RELEASING.md)
- [Como contribuir](CONTRIBUTING.md), [segurança](SECURITY.md) e [o que mudou](CHANGELOG.md)

Os arquivos do projeto estão no GitHub e podem ser baixados sem criar uma conta no Planeja Trip. Os exemplos publicados são fictícios.

## Créditos

[Eric Paulo](https://github.com/eep0x10) iniciou o projeto e autorizou sua evolução. [Renato Borbolla](https://github.com/borbollanetwork) desenvolveu a atualização v4.1.
