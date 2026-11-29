# Compromisso entre entalhe e variação local das margens

Análise dos resultados publicados de cinco sementes por modo e perfil. Não houve nova execução do AppIso.

Geometria, arestas, linha/cotas-alvo, semente, raio e histograma conferidos entre cada caso e sua referência.

| Perfil | Modo | Erro médio do leito | Entalhe bilateral (%) | Média dos p95 | Máximo observado |
| --- | --- | ---: | ---: | ---: | ---: |
| baixo | baseline | 0.04055 | 0.0 | 0.003364 | 0.006148 |
| baixo | control | 0.19777 | 0.9 | 0.005745 | 0.006485 |
| baixo | channel-d0 | 0.02304 | 0.4 | 0.005555 | 0.006406 |
| baixo | channel-d0.5 | 0.02304 | 18.8 | 0.005982 | 0.011965 |
| baixo | channel-d1 | 0.02304 | 64.6 | 0.007062 | 0.012768 |
| baixo | channel-d2 | 0.02304 | 85.9 | 0.012077 | 0.018735 |
| baixo | channel-dnever | 0.02304 | 85.9 | 0.033586 | 0.042919 |
| terreno | baseline | 0.09850 | 0.0 | 0.003364 | 0.006148 |
| terreno | control | 0.07983 | 0.9 | 0.005745 | 0.006485 |
| terreno | channel-d0 | 0.02449 | 0.0 | 0.005530 | 0.006406 |
| terreno | channel-d0.5 | 0.02449 | 2.9 | 0.005662 | 0.006425 |
| terreno | channel-d1 | 0.02449 | 15.2 | 0.006009 | 0.008360 |
| terreno | channel-d2 | 0.02449 | 36.7 | 0.011059 | 0.013228 |
| terreno | channel-dnever | 0.02449 | 37.7 | 0.020088 | 0.028868 |

p95 e máximo usam abs(Δcota)/distância XY em arestas leito–margem. Unidade: cota normalizada por metro XY neste cenário. A média dos p95 é calculada após o p95 de cada semente; não é um percentil agrupado.

As arestas podem ser oblíquas. Os números não medem cortes perpendiculares ou o campo interpolado, não definem um limite de precipício aceitável e não certificam drenagem. O entalhe usa médias de margens a 20–60 m, portanto é outra medida espacial.

Os atrasos intermediários permitem avaliar o compromisso antes de introduzir outra transformação. Escolher parâmetros nestes casos é exploração; confirmar depois em um traçado novo com o parâmetro fixado.

Reprodução: `mise run study-banks --out artifacts/estudo-margens-2026-11-18`. O comando lê os casos publicados e grava apenas README.md e estudo.json no destino informado. O JSON contém casos individuais e hashes dos CSVs/metadados.
