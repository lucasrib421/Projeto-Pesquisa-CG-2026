# Resumo consolidado: perfil rio-5-experiment-rivers

Média entre as sementes 239, 240, 241, 242, 243. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). Definições no README (seção "Dicionário de métricas").

## Valores médios

| Variante | Nós sem vizinho mais baixo | Erro no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|---|---|
| Controle (sem rio) | 0 | 0,133 | 0,0 | 0,000 | 0,000 | 34,2 | 18,6 | 36,1 | 0,0 |
| Baseline (rio pintado no mapa P) | 0 | 0,047 | 0,0 | 0,191 | -0,096 | 88,3 | 52,5 | 71,7 | 0,0 |
| Canal D = 2 | 0 | 0,023 | 41,1 | 0,041 | -0,000 | 94,8 | 91,8 | 47,7 | 0,0 |
| D = 2 + pente 60–100 m, +0 caixa | 0 | 0,023 | 0,9 | 0,110 | -0,098 | 100,0 | 88,6 | 70,4 | 0,0 |
| D = 2 + pente 20–40 m, +2 caixas | 0 | 0,023 | 90,3 | 0,026 | -0,055 | 100,0 | 94,3 | 51,6 | 0,0 |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | 0 | 0,023 | 67,6 | 0,063 | -0,104 | 100,0 | 89,1 | 68,2 | 0,0 |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | 0 | 0,023 | 36,8 | 0,086 | -0,112 | 100,0 | 95,2 | 69,0 | 0,0 |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | 0 | 0,023 | 0,5 | 0,112 | -0,089 | 99,0 | 89,6 | 70,8 | 0,0 |
| D = 2 + pente duplo com corredores largos e barragem na foz | 0 | 0,023 | 22,7 | 0,088 | -0,085 | 100,0 | 90,5 | 69,9 | 0,0 |

## Diferença para o controle (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|
| Baseline (rio pintado no mapa P) | +0,0 p.p. | +54,1 p.p. | +34,0 p.p. | +35,6 p.p. | +0,0 p.p. |
| Canal D = 2 | +41,1 p.p. | +60,6 p.p. | +73,3 p.p. | +11,6 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +0,9 p.p. | +65,8 p.p. | +70,0 p.p. | +34,3 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +90,3 p.p. | +65,8 p.p. | +75,8 p.p. | +15,4 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +67,6 p.p. | +65,8 p.p. | +70,6 p.p. | +32,0 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +36,8 p.p. | +65,8 p.p. | +76,6 p.p. | +32,9 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,5 p.p. | +64,8 p.p. | +71,1 p.p. | +34,7 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +22,7 p.p. | +65,8 p.p. | +71,9 p.p. | +33,7 p.p. | +0,0 p.p. |

## Diferença para a baseline (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|
| Controle (sem rio) | +0,0 p.p. | -0,191 | +0,096 | -54,1 p.p. | -34,0 p.p. | -35,6 p.p. | +0,0 p.p. |
| Canal D = 2 | +41,1 p.p. | -0,150 | +0,095 | +6,5 p.p. | +39,3 p.p. | -24,0 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +0,9 p.p. | -0,081 | -0,002 | +11,7 p.p. | +36,1 p.p. | -1,3 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +90,3 p.p. | -0,166 | +0,041 | +11,7 p.p. | +41,8 p.p. | -20,1 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +67,6 p.p. | -0,128 | -0,008 | +11,7 p.p. | +36,6 p.p. | -3,5 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +36,8 p.p. | -0,105 | -0,017 | +11,7 p.p. | +42,7 p.p. | -2,7 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,5 p.p. | -0,079 | +0,006 | +10,8 p.p. | +37,1 p.p. | -0,9 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +22,7 p.p. | -0,103 | +0,011 | +11,7 p.p. | +38,0 p.p. | -1,8 p.p. | +0,0 p.p. |

## Critério de validação (fixado antes de rodar a drenagem)

Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline.

Critério revisado (vale a partir do experimento 5, docs/experimentos-drenagem.md): o mesmo, mais leito entalhado maior ou igual à metade do entalhe do canal D = 2 no mesmo perfil.

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Sementes abaixo da baseline (bacia) | Travas | Veredito | Critério revisado |
|---|---|---|---|---|---|---|---|
| Canal D = 2 | +6,5 p.p. | +39,3 p.p. | -24,0 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente 60–100 m, +0 caixa | +11,7 p.p. | +36,1 p.p. | -1,3 p.p. | 4 de 5 | ok | não passa | não passa |
| D = 2 + pente 20–40 m, +2 caixas | +11,7 p.p. | +41,8 p.p. | -20,1 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +11,7 p.p. | +36,6 p.p. | -3,5 p.p. | 4 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +11,7 p.p. | +42,7 p.p. | -2,7 p.p. | 4 de 5 | ok | não passa | não passa |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +10,8 p.p. | +37,1 p.p. | -0,9 p.p. | 4 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo com corredores largos e barragem na foz | +11,7 p.p. | +38,0 p.p. | -1,8 p.p. | 4 de 5 | ok | não passa | não passa |

## Variação relativa à baseline (para o texto)

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|
| Controle (sem rio) | -61% | -65% | -50% |
| Canal D = 2 | +7% | +75% | -33% |
| D = 2 + pente 60–100 m, +0 caixa | +13% | +69% | -2% |
| D = 2 + pente 20–40 m, +2 caixas | +13% | +80% | -28% |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +13% | +70% | -5% |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +13% | +81% | -4% |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +12% | +71% | -1% |
| D = 2 + pente duplo com corredores largos e barragem na foz | +13% | +72% | -3% |
