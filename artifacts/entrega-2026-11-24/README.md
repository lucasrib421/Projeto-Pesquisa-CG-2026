# Fechamento de 24/11/2026

Decisão: congelar novas alterações geométricas e priorizar a entrega de 29/11. O protótipo de margens continua recusado e desligado; instrumentação e correções continuam disponíveis para sustentar os resultados. [Rumo e cronograma](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/blob/docs/viabilidade-curso-dagua/docs/fechamento-2026-11-29.md).

## Entregas concretas

1. **Manuscrito acadêmico de nove páginas**, em duas colunas, compilado de LaTeX com figuras, tabela, referências e apêndice de reprodução. Editável em `paper/artigo.md`; fonte gerada em `paper/artigo.tex`; PDF em `output/pdf/artigo.pdf`, relativos à raiz do projeto. Comando `mise run artigo`. É candidato à revisão da equipe, sem envio/publicação.
2. **Camada mise isolada** na branch `entrega/mise-colega`, commit `cf8cd6b`, baseada em `8de54ec`, worktree `../entrega-mise-local`. Nenhum gerador C++ alterado; apenas build/interface Qt, scripts e documentação operacionais. [Patch e integração futura](https://github.com/lucasrib421/Projeto-Pesquisa-CG-2026/blob/docs/viabilidade-curso-dagua/delivery/README.md).
3. **QA curta da camada operacional**: compilação completa e dois casos seriais, referência e D2, perfil baixo/semente239. Ranks, cotas e topologia coincidiram com os resultados publicados. Coordenadas tiveram diferença máxima de 0,0001 unidade XY contra os arquivos históricos e foram idênticas entre o novo par. [Registro](qa-mise.json).

## Esclarecimento de formato

Em 24/11, o usuário informou que não há modelo específico e que o objetivo é manter perfil acadêmico. Essa instrução substitui a espera anterior. Foi usado formato acadêmico local, sem apresentá-lo como modelo de conferência. O relatório técnico de 21/11 permanece histórico e não é mais o documento principal de redação.

## Verificação do artigo

- Tabela principal conferida automaticamente contra os JSONs E3/E5; nenhuma nova geração de terrenos para esta redação.
- Tectonic 0.17.0 e Pandoc 3.9.0.2 já disponíveis no host; execução pelo mise, sem iniciar Docker.
- Nove páginas A4; cinco figuras vetoriais e referências resolvidas. Todas as páginas renderizadas com Poppler, contato integral e páginas 1/5/6/9 inspecionados em detalhe. Sem texto cortado, sobreposição ou avisos de overflow/citação não resolvida no log final.
- Fontes, dados-base e PDF inventariados em [article-build.json](article-build.json). Renderizações intermediárias e logs são locais, ignorados pelo Git.
- O artigo distingue autoria dos terceiros e da equipe, controle nodal e superfície; preserva os resultados desfavoráveis. A revisão final do conteúdo e das referências continua sendo responsabilidade da equipe.

## O que não foi feito

Não houve integração no checkout original, push, publicação, envio ou novos ensaios de melhoria. A branch enxuta não reproduz sozinha os 60 casos adicionais: as medições de superfície usam a branch de investigação. Não somar os dois casos de QA como novos grupos científicos. O Docker Desktop iniciado para verificar a nova camada foi desligado após a compilação e os casos.
