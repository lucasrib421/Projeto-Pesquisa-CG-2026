# E4 — protótipo opcional e resultado negativo

O operador foi implementado como header C++ independente, com teste usando o mesmo código de produção. Só atua com --bank-width>0, entre cotagem e isolinhas. Leito/costa/exterior fixos; mistura de suporte compacto; sobreposição de trechos é rejeitada, sem aplicação parcial. A geração original V1/V2/V3 não foi modificada. 36 testes leves passaram; a QA real com adaptador desligado preservou ranks/cotas/topologia publicados e verificou falhas de exportação.

Piloto predefinido D2/baixo/239:

- W30: campo p95 de0,008683 para0,006320; máximo0,014187→0,010348; entalhe61,90%→52,38%; amplitude máxima de subida0,007531→0,005854. Leito e exterior preservados. Distância entre CDFs nodais0,022438.
- Porém o teste de conexão não ascendente em grade8 detectou1.622 células NOVAMENTE inalcançáveis (37.038 antes,38.568 depois; algumas antigas também se recuperaram). O teste foi conferido em pico, patamar e depressão fechada sintéticos. É um teste discreto da máscara/grade, não uma simulação hidráulica ou prova contínua global.
- W60: rejeitado por sete nós em região de sobreposição ambígua de trechos, antes de extrair/exportar como resultado completo.

Conclusão: nenhum candidato foi aprovado pelo conjunto de critérios congelado em E3. Não se alteraram critérios após observar o ganho visual. Não ampliar o ensaio para outras sementes perseguindo aprovação. O protótipo permanece experimental, DESLIGADO por padrão e não recomendado como correção validada. E5 confirma os modos existentes D1/D2, não o protótipo.

A checagem nodal de alcance à costa no C++ passou em W30, mas a checagem do campo revelou perda. Isso demonstra por que não se deve usar o rank/CSV como certificado da superfície reconstruída. `complete` significa integridade de execução/arquivos; a aceitação científica fica em acceptance.json.

Comandos: `mise run field-study --out artifacts/execucao-2026-11-21/e4 --modes channel-d2-w30 channel-d2-w60 --profiles baixo --seeds 239 --generate --allow-rejected`; depois `mise run qa-banks BASE CANDIDATO --out artifacts/execucao-2026-11-21/e4/acceptance.json`. Campos e logs ficam locais e regeneráveis.
