---
name: planejar-viagem
description: Planeja ou revisa viagens, bate-voltas e feriados em português brasileiro. Conduz o briefing, pesquisa logística, hospedagem, custos e atividades e entrega um guia HTML com quatro opções comparáveis.
metadata:
  version: "4.1.0"
  language: pt-BR
---

# Planejar viagem

Leia o [Planeja Trip ALL-IN-ONE v4.1](references/Planeja_Trip_ALL_IN_ONE_v4.1_CLEAN.md) e siga o protocolo para a viagem solicitada. O Markdown também funciona como prompt autossuficiente em outros agentes.

- **Viagem nova.** Detecte os recursos disponíveis e inicie um briefing vazio. Pergunte pelo orçamento primeiro e ofereça o briefing rápido. Aproveite as respostas dadas para esta viagem e respeite os modos de transporte aceitos, inclusive nos planos B.
- **Revisão e pós-compra.** Use o guia e os dados fornecidos para a revisão solicitada. Preserve compras comprovadas e separe cotação, reserva, emissão e pagamento.
- **Pesquisa.** Registre fontes, verifique condições para datas e ocupação reais e rotule estimativas e lacunas. Use referências públicas para origem e retorno. Evite dados pessoais. Para cada roteiro viável, pesquise hospitais e prontos-socorros próximos da hospedagem ou da base pública do passeio. Inclua os endereços verificados no HTML em **Segurança e bem-estar → Emergências e apoio** e sinalize o que ficar pendente. Inclua opções bem avaliadas e econômicas para comer, com fontes e faixa de preço. Pesquise rotas de caminhada, corrida ou escalada quando houver opções adequadas ao roteiro ou o viajante pedir. A skill dá instruções para contratação. Compras, reservas, pagamentos e contatos ficam a cargo do viajante.
- **Entrega.** Após o briefing aprovado e a pesquisa, gere um HTML standalone no mesmo turno. Compare quatro opções com totais reconciliados, logística e fontes. Mostre a chance de chuva diária publicada e os alertas oficiais em cartões compactos. Para datas além da janela de previsão, apresente uma estimativa com o histórico de anos anteriores no mesmo período, com fonte e frequência observada de dias chuvosos rotulada. Use painéis de diagnóstico quando faltarem opções reais. Omita o link inicial «Ir ao comparativo» e mantenha o rodapé baixo com o banner de fundo e os créditos sobrepostos. Antes de entregar, procure literalmente por `{{` em todo o HTML e corrija qualquer marcador, inclusive `{{NOME_1}`. Confira o conteúdo de cada aba. Um painel só com títulos bloqueia a entrega. Preencha os dados, explicite pendências ou use um diagnóstico. Se o Premium ficar incompleto, reconstrua no Compacto e valide de novo. Entregue o arquivo, o artefato exportável ou o código integral conforme os recursos disponíveis.

Use o [template Premium](assets/roteiro.html) ou o [Compacto](assets/roteiro-compacto.html), correspondentes aos Anexos A e C. Para entrega pelo chat ou risco de truncamento, use o Compacto. Preencha os marcadores a partir do template escolhido e preserve seu rodapé embutido e a leitura dos quatro painéis sem JavaScript. Mantenha o layout de ponta a ponta no desktop e a grade adaptável no celular. Nas abas, mostre o total do grupo abaixo de cada nome. No Premium, use o menu flutuante translúcido com ícones e rótulos. Abra o HTML em tema claro por padrão. Omita o selo técnico da capa. Indique lacunas úteis ao viajante na seção afetada e em Fontes e cobertura. Consulte o Anexo B para montar os componentes com dados da pesquisa.
