# Próximos passos (registrado em 28/11/2026)

Situação: o artigo é para 29/11 e a apresentação final para 03/12. A validação por drenagem foi feita e o canal D = 2 **não passou** no critério escolhido antes de rodar. O artigo segue o caminho alternativo (definir o que é um bom resultado e alinhar as métricas), e as alternativas abaixo podem ser testadas depois.

## O que foi decidido hoje

| Decisão | Escolha |
|---|---|
| Experimento novo | Drenagem como validação (`scripts/drainage.py`) |
| Referência do "deu certo" | A baseline (rio pintado no mapa P, método do artigo) |
| Métricas do critério | As três estáveis, todas ≥ baseline: caminho da água sobre o rio, leito na rede de canais, bacia do rio. Travas: zero poças, erro no piso, leito entalhado |
| Formato das comparações | Pontos percentuais (p.p.) nas tabelas; variação relativa (%) só no texto, para as métricas principais |

## Resultado (perfil baixo, sementes 239–243)

| Métrica | Controle | Baseline | Canal D = 2 | D = 2 − baseline |
|---|---|---|---|---|
| Caminho da água sobre o rio (%) | 38,0 | 85,0 | 99,8 | +14,8 p.p. ✅ |
| Leito na rede de canais (%) | 19,7 | 50,4 | 82,8 | +32,4 p.p. ✅ |
| Bacia do rio (% do terreno) | 32,7 | 52,8 | 32,7 | −20,1 p.p. ❌ (5 de 5 sementes) |

Achado central: troca entre **forma** (leito entalhado) e **captação** (bacia). Quanto mais o rio atrasa o espalhamento, mais entalha e menos água capta: D = 0 → 0,4% de entalhe e 49,2% de bacia; D = 2 → 85,9% e 32,7%; nunca → 85,9% e 12,5%. Nenhuma variante, nem a baseline, faz as duas coisas.

Previsões registradas antes de rodar e confirmadas: caminho sobre o rio ~95–100% (99,8), foz ~90–100% (100), rede de canais ≥ 50% (82,8). A bacia era a incerta.

## Roteiro para fechar a base do artigo

**Atualização 29/11:** passos 1 a 5 e 7 feitos localmente, sem commit. O passo 6 mudou: a "perda de permissão dos scripts" não existe. Era só o git do Windows lendo a pasta do WSL; pelo WSL os scripts continuam executáveis. Falta decidir quais `drainage.svg` entram no git, preencher os responsáveis e atualizar a seção "Plano" da página, que mostra o plano antigo do Checkpoint 2.

| # | Passo | Entregável | Depende de | Esforço |
|---|---|---|---|---|
| 1 | Dicionário de métricas: o que cada uma mede, unidade, como ler, e se entra no critério | Seção no README e no artigo | — | Médio |
| 2 | Tabelas com diferença em p.p. para a baseline **e** para o controle (mesmas sementes) | `drainage.py` e `metrics.py` ajustados | 1 | Baixo |
| 3 | Figura da troca entalhe × bacia (um ponto por variante, baseline e controle marcados) | Figura gerada por script | 2 | Baixo |
| 4 | Seção "Validação por drenagem" no README: regra de escoamento, critério fixado antes, veredito, mecanismo | README | 1, 3 | Médio |
| 5 | Linha nova na tabela de uso de IA do README (script de drenagem e análise) | README | — | Baixo |
| 6 | Pendências locais: preencher os responsáveis `[definir]` em `docs/checkpoint2.md`; restaurar a permissão de execução dos scripts; decidir se os `drainage.svg` entram no git | Repositório limpo | — | Baixo |
| 7 | Atualizar a página de resultados (`site_page.py`) com a drenagem e a troca | `index.html` | 3, 6 | Médio |
| 8 | Commit e push (sem linha de coautoria de IA) | GitHub atualizado | 4–7 | Baixo |
| 9 | Confirmar com o colega se a branch dele foi enviada (`git branch -vv`, `git push -u origin <branch>`) | Trabalho dele no GitHub | — | Baixo |
| 10 | Artigo em LaTeX: método, experimentos, validação, resultado negativo e a troca, limitações | PDF e fontes | 1–4, 9 | Alto |

## Ideias de experimentos

| Ideia | Pergunta que responde | Como | Custo | Valor para a apresentação |
|---|---|---|---|---|
| **Canal com margem semeada** | Dá para ter entalhe **e** bacia ao mesmo tempo? | O leito atrasa (D = 2), mas uma faixa de nós a ~30–60 m dele espalha logo, inclinando as encostas para o rio | Médio (C++) | Alto: ataca a troca diretamente |
| **Mapa P + leito explícito** | Juntar a captação da baseline com o entalhe do canal resolve? | Rodar o canal D = 2 com o `proba.png` em vez do P uniforme. ❓ Não confirmado se o código já permite essa combinação | Baixo a médio | Alto: compara com o artigo |
| **Curva da troca mais fina** | Onde fica o melhor meio-termo entre entalhe e bacia? Por que satura em D = 2? | `DELAYS="0.25 0.75 1.5 3 4" bash scripts/experiment-delay.sh` mais `drainage.py` | Baixo (só roda) | Médio: gráfico da troca bem definido |
| **Largura do rio (~50 m)** | Um canal largo como o da Figura 11 capta mais? | Semear uma faixa em volta do traçado | Médio (C++) | Médio |
| **Robustez** | O resultado vale para outro rio e mais sementes? | 10 sementes e o braço direito da Figura 11 (novo CSV) | Baixo | Médio: exigido pela disciplina |
| **Drenagem no terreno interpolado (estilo GIS)** | A conclusão muda fora do grafo de 12 alturas? | Fluxo D8 sobre o `terrain.png` (16 bits, 512×512); opcional: exportar e conferir no QGIS | Médio | Alto: responde à sugestão de GIS do professor |
| **Sensibilidade dos limites** | As conclusões dependem dos 20 m, 30 m e 30 nós escolhidos? | Variar `NEAR_TRACE_M`, `MOUTH_ZONE_M` e `STREAM_MIN` no `drainage.py` | Baixo | Médio: blinda contra a pergunta da banca |
| **Mais resolução** | Mais partículas ou mais alturas reduzem o piso de quantização e o canal de 1 nó? | Partículas acima de 3000; histograma com mais que 12 caixas | Médio | Baixo a médio |
| **Animação do crescimento** | Como mostrar a "parede" e o espalhamento atrasado? | Colorir os nós pela senha, quadro a quadro, para `reserve`, D = 2 e `channel` | Baixo a médio | Alto: explica o mecanismo em segundos |
