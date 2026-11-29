# Operação da branch enxuta de entrega

Esta é uma worktree da cópia independente `investigacao-canal-local`, branch `entrega/mise-colega`, criada em 24/11/2026 a partir de `8de54ec`. Não é o checkout original do colega. Em 29/11/2026 o usuário autorizou publicar esta branch e a de investigação no repositório da equipe; origin foi configurado e ambas foram publicadas. Não escrever em `../Projeto-Pesquisa-CG-2026`, integrar main ou publicar outras frentes por consequência desta autorização.

Escopo: manter os algoritmos do colega e adicionar mise, Docker e documentação de execução. Os únicos ajustes sob `contours/` são de compilação: gerar o header Qt na pasta do build e usar esse include. Não copiar o operador experimental de margens ou o pipeline de medição como se já pertencessem a esta versão.

Leia `docs/execucao-mise.md`. Use `mise run doctor`, depois `mise run backend start` explicitamente se for gerar no Mac, e `mise run setup`. Um caso por vez; compilação com paralelismo 2. Analisar CSVs não exige iniciar Docker. Não encerrar serviços alheios. GUI interativa exige Linux/WSL com Qt/OpenGL; Docker no Mac usa tela virtual.

As medições adicionais e as fontes da redação ficam na outra worktree, `../investigacao-canal-local`, branch `docs/viabilidade-curso-dagua`. Não afirmar que esta branch enxuta gera `field.bin`, executa os 40 testes da investigação ou reproduz sozinha os 60 casos adicionais. Não copiar resultados entre versões sem registrar sua procedência.
