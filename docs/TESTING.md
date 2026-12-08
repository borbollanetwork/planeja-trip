# Testes

## Pacote

- Confira se [Mobile/TripMobile.md](../Mobile/TripMobile.md) é idêntico ao ALL-IN-ONE em `skills/planejar-viagem/references/`.
- Valide o frontmatter de `SKILL.md`, os links relativos e a correspondência dos arquivos em `assets/` com os Anexos A e C do ALL-IN-ONE.
- Revise o diff para confirmar a ausência de dados pessoais, URLs privadas, credenciais, fotos de terceiros e guias preenchidos.

## Guia sintético

- Renderize quatro opções distintas em cada template. Confira IDs, links internos, marcadores resolvidos, seleção inicial recomendada ou primeira aba, navegação por teclado e botão de cada card.
- Teste offline e sem JavaScript. As quatro viagens devem ficar legíveis sem scripts. Teste tema, galeria, impressão e larguras de 280, 390, 768, 1280 e 1920 px.
- Com dados sintéticos, abra «Adicionar ao calendário» em largura móvel, confira o ICS com eventos em UTC e o link codificado do Google Agenda. Repita sem JavaScript e verifique se o controle fica fora da impressão.
- Confira se capa, área principal, barra de controles e rodapé ocupam a largura do desktop a partir de 900 px. Verifique o vidro nos menus e a alternativa sólida na impressão e com transparência reduzida.
- Com o sistema em tema escuro, abra os dois guias sem preferências salvas e confirme o tema Claro, inclusive sem JavaScript. Teste Escuro e Automático e confirme que limpar escolhas no Premium volta ao Claro.
- Confira os totais abaixo dos nomes nas abas e os ícones com rótulos no menu flutuante do Premium. Teste seleção por teclado, clique no valor levando ao resumo da própria aba e encaixe em tela estreita.
- Confira o painel de clima centralizado no celular e contido na largura interna do card no desktop, com até quatro cartões por linha. Teste uma viagem de 12 dias para verificar a distribuição e a ausência de rolagem lateral. Valide também previsão, histórico e falta de dados. Na previsão, mostre chance publicada e fonte. No histórico, mostre frequência e amostra dos anos consultados, sem apresentar porcentagens como previsão diária.
- Em ambos os templates, confira se o banner cobre todo o rodapé e se os créditos sobrepostos ficam legíveis offline, sem JavaScript e na impressão. Em tela estreita, o texto deve quebrar sem rolagem lateral. Confira a abertura do guia sem o link «Ir ao comparativo».
- Marque passeios em duas abas. Confira o PDF da aba ativa e o PDF com todas: inclua apenas os passeios marcados em cada roteiro, mantenha as demais informações e sinalize abas sem seleção. Favoritar é o único controle de seleção para o PDF. Confira se os demais filtros de tela preservam a seleção.
- No Premium, confira persistência e limpeza local, filtro de favoritos, checklist, simulador e impressão da aba ativa. Quando disponível em ambos os provedores, teste o seletor de mapas. Offline, a legenda e as rotas documentadas devem continuar legíveis.

## Comportamento da skill

- Teste briefing para três viajantes, com orçamento primeiro, destino em aberto e apenas trem e caminhada. Nenhum plano B deve incluir modos excluídos.
- Teste a auditoria com um marcador malformado (`{{NOME_1}`), um atributo com marcador (`href="{{LINK_ROTA_MAPS_1}"`) e um painel só com cabeçalhos. Os três devem bloquear a entrega.
- Teste com e sem teto. Se só houver duas opções viáveis, o guia deve ter duas abas de roteiro e duas de diagnóstico. Nenhuma opção elegível deve produzir selo de recomendação.
- Teste um roteiro com dois municípios. Confira se o diretório lista hospitais, UPAs e prontos-socorros dos dois, apresenta endereços offline, reúne os serviços do mesmo estabelecimento e sinaliza categorias ou fontes inacessíveis.
- Teste múltiplas categorias de comércio, com mais de uma opção quando disponível, e horários de domingo e feriado. Confira se a fonte distingue o horário habitual do horário aplicável à data.
- Teste duas abas com hospedagens diferentes e o mesmo estabelecimento de saúde ou comércio. Em Premium e Compacto, confira que cada item mostra distância por rota, tempo estimado e modo compatível com a aba, legíveis offline e no PDF. Inclua um roteiro sem hospedagem definida e um local sem rota consultável. Confira a identificação da base e a indicação de dados indisponíveis junto ao endereço e no comentário HTML.
- Teste um destino com pico em feriado e baixa temporada com atrações fechadas. Nos dois motores, confira o bloco visível com meses de alta temporada e os meses recomendados, com justificativa e fontes. Confira se o guia preserva as datas já definidas. Repita com fonte insuficiente e verifique a lacuna visível e no comentário HTML.
- Simule briefing já aprovado e revisão que exija nova cotação. Confira que a mensagem sobre a demora aparece no chat antes da primeira consulta. Depois da pesquisa, a entrega deve incluir o HTML final. Em um agente sem anexos nem artefatos, confira o código HTML completo.
- Teste contatos de um guia e de uma agência local. Confira se os canais comerciais públicos, passeios e fontes aparecem em **Como contratar**, e se a falta de um canal verificado fica registrada como pendência.
- Teste uma trilha com restrição de acesso e duas opções para comer com preços distintos. Confira a condição de acesso e as fontes da recomendação e do custo, com apenas as refeições escolhidas no total.
- Teste sites de reserva bloqueados, conexão condicional, bilhete com taxas e datas fora da janela de previsão. Assegure rótulos de evidência, links de busca quando aplicáveis e totais sem dupla contagem.
- Simule uma fonte inacessível e uma imagem omitida. Confira um único comentário HTML antes de `</body>`, com seção, lacuna e motivo de cada item. As pendências que afetam o roteiro também devem aparecer no conteúdo visível.
- Teste entrega no celular e em agente sem ferramenta de arquivo. O agente deve priorizar o Premium quando o HTML completo couber no chat ou em artefato exportável. Simule um limite que inviabilize o Premium mesmo com a redução de mídia opcional. Confira se o Compacto preserva os quatro painéis legíveis sem JavaScript, o banner offline e os créditos, e se o comentário HTML registra o motivo da contingência. Quando faltar pesquisa, confira se o guia indica pendências na seção correspondente.

## Pesquisa local complementar

- Com fontes sintéticas em HTML com JSON-LD, CSV e JSON aberto, confira se os locais são consolidados sem unir filiais distintas e com divergências preservadas por fonte.
- Confira que blocos JSON-LD inválidos indicam cobertura parcial, coordenadas inválidas ficam vazias, links privados ou executáveis não saem no resultado e fórmulas em campos CSV são neutralizadas.
- Confirme que a coleta de dados estruturados fica local, que uma saída existente não é substituída e que os Anexos A, B e C permanecem idênticos ao estado anterior.
- Simule um agente sem execução local e outro com Search, Flights e Hotels disponíveis. Confira o procedimento equivalente no TripMobile, a confirmação em fonte primária e a comparação de alternativas sem somar opções incompatíveis.

- Teste o briefing aéreo com resposta afirmativa, negativa e em aberto sobre milhas. A consulta ao Seats.aero só deve ocorrer no caso afirmativo. Com avião excluído, pule a pergunta e a consulta.
- Simule uma opção em milhas do Seats.aero exibida em cache. Confira se pontos e taxas aparecem separados e se a disponibilidade fica pendente até confirmação pelo programa emissor.
- Simule cotação HotMilhas via formulário. Confira se o guia oferece o link manual e distingue valor de venda, tarifa em dinheiro e custo de emissão. Com o fluxo de milhas desativado, pule também HotMilhas.
