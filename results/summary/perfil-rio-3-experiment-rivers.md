# Resumo consolidado: perfil rio-3-experiment-rivers

Média entre as sementes 239, 240, 241, 242, 243. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). Definições no README (seção "Dicionário de métricas").

## Valores médios

| Variante | Nós sem vizinho mais baixo | Erro no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|---|---|
| Controle (sem rio) | 0 | 0,143 | 0,0 | 0,000 | 0,000 | 43,5 | 8,7 | 6,9 | 0,0 |
| Baseline (rio pintado no mapa P) | 0 | 0,072 | 0,0 | 0,231 | -0,021 | 99,1 | 54,7 | 53,5 | 0,0 |
| Canal D = 2 | 0 | 0,023 | 52,6 | 0,058 | 0,000 | 100,0 | 90,5 | 25,1 | 0,0 |
| D = 2 + pente 60–100 m, +0 caixa | 0 | 0,023 | 2,9 | 0,138 | -0,010 | 98,1 | 86,4 | 50,3 | 0,0 |
| D = 2 + pente 20–40 m, +2 caixas | 0 | 0,023 | 90,0 | 0,041 | -0,020 | 100,0 | 91,2 | 28,5 | 0,0 |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | 0 | 0,023 | 60,2 | 0,090 | -0,000 | 100,0 | 89,1 | 48,9 | 0,0 |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | 0 | 0,023 | 34,8 | 0,101 | -0,014 | 100,0 | 89,2 | 48,4 | 0,0 |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | 0 | 0,023 | 0,0 | 0,152 | -0,024 | 96,2 | 87,3 | 53,1 | 0,0 |
| D = 2 + pente duplo com corredores largos e barragem na foz | 0 | 0,023 | 17,2 | 0,113 | -0,033 | 100,0 | 88,8 | 49,6 | 0,0 |

## Diferença para o controle (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|
| Baseline (rio pintado no mapa P) | +0,0 p.p. | +55,6 p.p. | +46,0 p.p. | +46,5 p.p. | +0,0 p.p. |
| Canal D = 2 | +52,6 p.p. | +56,5 p.p. | +81,7 p.p. | +18,2 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +2,9 p.p. | +54,6 p.p. | +77,7 p.p. | +43,4 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +90,0 p.p. | +56,5 p.p. | +82,5 p.p. | +21,6 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +60,2 p.p. | +56,5 p.p. | +80,4 p.p. | +42,0 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +34,8 p.p. | +56,5 p.p. | +80,5 p.p. | +41,5 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,0 p.p. | +52,7 p.p. | +78,6 p.p. | +46,2 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +17,2 p.p. | +56,5 p.p. | +80,1 p.p. | +42,7 p.p. | +0,0 p.p. |

## Diferença para a baseline (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|
| Controle (sem rio) | +0,0 p.p. | -0,231 | +0,021 | -55,6 p.p. | -46,0 p.p. | -46,5 p.p. | +0,0 p.p. |
| Canal D = 2 | +52,6 p.p. | -0,173 | +0,021 | +0,9 p.p. | +35,8 p.p. | -28,4 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +2,9 p.p. | -0,093 | +0,011 | -0,9 p.p. | +31,7 p.p. | -3,2 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +90,0 p.p. | -0,189 | +0,001 | +0,9 p.p. | +36,5 p.p. | -25,0 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +60,2 p.p. | -0,140 | +0,021 | +0,9 p.p. | +34,4 p.p. | -4,5 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +34,8 p.p. | -0,130 | +0,008 | +0,9 p.p. | +34,5 p.p. | -5,1 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,0 p.p. | -0,079 | -0,003 | -2,9 p.p. | +32,6 p.p. | -0,4 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +17,2 p.p. | -0,118 | -0,011 | +0,9 p.p. | +34,1 p.p. | -3,9 p.p. | +0,0 p.p. |

## Critério de validação (fixado antes de rodar a drenagem)

Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline.

Critério revisado (vale a partir do experimento 5, docs/experimentos-drenagem.md): o mesmo, mais leito entalhado maior ou igual à metade do entalhe do canal D = 2 no mesmo perfil.

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Sementes abaixo da baseline (bacia) | Travas | Veredito | Critério revisado |
|---|---|---|---|---|---|---|---|
| Canal D = 2 | +0,9 p.p. | +35,8 p.p. | -28,4 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente 60–100 m, +0 caixa | -0,9 p.p. | +31,7 p.p. | -3,2 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente 20–40 m, +2 caixas | +0,9 p.p. | +36,5 p.p. | -25,0 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +0,9 p.p. | +34,4 p.p. | -4,5 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +0,9 p.p. | +34,5 p.p. | -5,1 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | -2,9 p.p. | +32,6 p.p. | -0,4 p.p. | 3 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo com corredores largos e barragem na foz | +0,9 p.p. | +34,1 p.p. | -3,9 p.p. | 5 de 5 | ok | não passa | não passa |

## Variação relativa à baseline (para o texto)

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|
| Controle (sem rio) | -56% | -84% | -87% |
| Canal D = 2 | +1% | +65% | -53% |
| D = 2 + pente 60–100 m, +0 caixa | -1% | +58% | -6% |
| D = 2 + pente 20–40 m, +2 caixas | +1% | +67% | -47% |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +1% | +63% | -8% |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +1% | +63% | -9% |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | -3% | +60% | -1% |
| D = 2 + pente duplo com corredores largos e barragem na foz | +1% | +62% | -7% |
