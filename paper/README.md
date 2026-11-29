# Artigo acadêmico para revisão da equipe

Atualização de 24/11/2026: o usuário esclareceu que não há modelo específico, apenas perfil acadêmico. Essa orientação substitui a espera registrada em 21/11. Foi adotada diagramação local em duas colunas, sem atribuí-la a uma conferência. O PDF candidato tem nove páginas e não foi submetido.

## Documento principal

- `artigo.md`: manuscrito editável, com problema, método, protocolo, resultados, discussão, conclusão e apêndice de reprodução.
- `artigo.tex`: fonte compilável gerada do manuscrito.
- `academico.tex`: formato local usado pelo Pandoc.
- `tabela-principal.tex`: tabela gerada dos JSONs; a rotina recusa divergência dos valores no manuscrito.
- `tabela-artigo.lua`: substitui a tabela Markdown pela versão larga na saída LaTeX.
- `referencias.bib` e `figures/`: bibliografia e figuras científicas já verificadas.
- `../output/pdf/artigo.pdf`: candidato à revisão da equipe, compilado com referências e inspecionado visualmente.

```bash
mise run artigo
```

A compilação requer Pandoc e Tectonic no host (verificados: 3.9.0.2 e 0.17.0). Não inicia Docker nem gera terrenos. O mise oferece a tarefa e o script registra versões/hashes; esses dois binários não são instalados implicitamente. Para editar diretamente o LaTeX, lembrar que `mise run artigo` o regenera a partir do Markdown. A bibliografia e as figuras são carregadas de caminhos relativos à pasta `paper/`.

## Revisão que falta

A equipe deve revisar autoria, filiação, pergunta, descrição da implementação e limites das conclusões, além de preparar a disponibilização dos artefatos e o envio. A versão está marcada como candidata; o professor não foi incluído como autor. As branches foram publicadas no GitHub em 29/11, incluindo este candidato. Não houve envio ao professor nem cadastro externo. Ver ../docs/publicacao-2026-11-29.md.

A narrativa principal é a extensão do colega e sua avaliação no grafo e no campo. O protótipo de margens recusado é um resultado secundário. Não afirmar que a referência foi superada, que houve ganho de tempo ou que o curso final é fisicamente drenável.

## Histórico técnico preservado

`conteudo.md`, `conteudo.tex`, `resultados.tex` e `../output/pdf/relatorio-revisao.pdf` pertencem ao relatório interno de 21/11. Registram o estado daquele dia, inclusive a antiga espera por modelo; não são o manuscrito vigente. `mise run report` os regenera, juntamente com figuras, a partir dos relatórios experimentais. Não sobrescreve `artigo.md`.

A instrumentação e os 60 casos adicionais pertencem à branch `docs/viabilidade-curso-dagua`. A branch enxuta `entrega/mise-colega` contém o algoritmo do colega com mise/Docker, sem a instrumentação; ela não substitui a versão necessária para reproduzir as medidas do artigo. Ver `../docs/fechamento-2026-11-29.md`.
