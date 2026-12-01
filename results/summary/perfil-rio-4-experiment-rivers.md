# Resumo consolidado: perfil rio-4-experiment-rivers

Média entre as sementes 239, 240, 241, 242, 243. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). Definições no README (seção "Dicionário de métricas").

## Valores médios

| Variante | Nós sem vizinho mais baixo | Erro no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|---|---|
| Controle (sem rio) | 0 | 0,168 | 0,0 | 0,000 | 0,000 | 57,6 | 16,7 | 11,6 | 0,0 |
| Baseline (rio pintado no mapa P) | 0 | 0,074 | 0,0 | 0,268 | -0,035 | 97,1 | 62,6 | 54,1 | 0,0 |
| Canal D = 2 | 0 | 0,023 | 62,3 | 0,080 | -0,018 | 100,0 | 92,1 | 28,5 | 0,0 |
| D = 2 + pente 60–100 m, +0 caixa | 0 | 0,023 | 0,0 | 0,172 | -0,043 | 98,4 | 81,3 | 60,9 | 0,0 |
| D = 2 + pente 20–40 m, +2 caixas | 0 | 0,023 | 97,0 | 0,062 | -0,030 | 100,0 | 93,4 | 30,3 | 0,0 |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | 0 | 0,023 | 70,0 | 0,104 | -0,032 | 100,0 | 79,9 | 53,2 | 0,0 |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | 0 | 0,023 | 52,8 | 0,113 | -0,011 | 100,0 | 81,9 | 52,8 | 0,0 |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | 0 | 0,023 | 0,0 | 0,181 | -0,053 | 98,5 | 73,6 | 55,0 | 0,0 |
| D = 2 + pente duplo com corredores largos e barragem na foz | 0 | 0,023 | 15,3 | 0,138 | -0,056 | 100,0 | 76,5 | 54,3 | 0,0 |

## Diferença para o controle (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|
| Baseline (rio pintado no mapa P) | +0,0 p.p. | +39,5 p.p. | +45,9 p.p. | +42,5 p.p. | +0,0 p.p. |
| Canal D = 2 | +62,3 p.p. | +42,4 p.p. | +75,4 p.p. | +16,9 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +0,0 p.p. | +40,8 p.p. | +64,6 p.p. | +49,3 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +97,0 p.p. | +42,4 p.p. | +76,7 p.p. | +18,7 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +70,0 p.p. | +42,4 p.p. | +63,2 p.p. | +41,6 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +52,8 p.p. | +42,4 p.p. | +65,2 p.p. | +41,2 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,0 p.p. | +40,9 p.p. | +56,9 p.p. | +43,4 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +15,3 p.p. | +42,4 p.p. | +59,8 p.p. | +42,7 p.p. | +0,0 p.p. |

## Diferença para a baseline (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|
| Controle (sem rio) | +0,0 p.p. | -0,268 | +0,035 | -39,5 p.p. | -45,9 p.p. | -42,5 p.p. | +0,0 p.p. |
| Canal D = 2 | +62,3 p.p. | -0,188 | +0,016 | +2,9 p.p. | +29,5 p.p. | -25,6 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +0,0 p.p. | -0,096 | -0,008 | +1,4 p.p. | +18,7 p.p. | +6,7 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +97,0 p.p. | -0,206 | +0,005 | +2,9 p.p. | +30,8 p.p. | -23,9 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +70,0 p.p. | -0,164 | +0,002 | +2,9 p.p. | +17,3 p.p. | -1,0 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +52,8 p.p. | -0,155 | +0,023 | +2,9 p.p. | +19,3 p.p. | -1,4 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,0 p.p. | -0,087 | -0,019 | +1,5 p.p. | +11,0 p.p. | +0,9 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +15,3 p.p. | -0,130 | -0,021 | +2,9 p.p. | +13,9 p.p. | +0,2 p.p. | +0,0 p.p. |

## Critério de validação (fixado antes de rodar a drenagem)

Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline.

Critério revisado (vale a partir do experimento 5, docs/experimentos-drenagem.md): o mesmo, mais leito entalhado maior ou igual à metade do entalhe do canal D = 2 no mesmo perfil.

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Sementes abaixo da baseline (bacia) | Travas | Veredito | Critério revisado |
|---|---|---|---|---|---|---|---|
| Canal D = 2 | +2,9 p.p. | +29,5 p.p. | -25,6 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente 60–100 m, +0 caixa | +1,4 p.p. | +18,7 p.p. | +6,7 p.p. | 1 de 5 | ok | passa | não passa |
| D = 2 + pente 20–40 m, +2 caixas | +2,9 p.p. | +30,8 p.p. | -23,9 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +2,9 p.p. | +17,3 p.p. | -1,0 p.p. | 4 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +2,9 p.p. | +19,3 p.p. | -1,4 p.p. | 3 de 5 | ok | não passa | não passa |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +1,5 p.p. | +11,0 p.p. | +0,9 p.p. | 3 de 5 | ok | passa | não passa |
| D = 2 + pente duplo com corredores largos e barragem na foz | +2,9 p.p. | +13,9 p.p. | +0,2 p.p. | 2 de 5 | ok | passa | não passa |

## Variação relativa à baseline (para o texto)

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|
| Controle (sem rio) | -41% | -73% | -79% |
| Canal D = 2 | +3% | +47% | -47% |
| D = 2 + pente 60–100 m, +0 caixa | +1% | +30% | +12% |
| D = 2 + pente 20–40 m, +2 caixas | +3% | +49% | -44% |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +3% | +28% | -2% |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +3% | +31% | -3% |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +1% | +18% | +2% |
| D = 2 + pente duplo com corredores largos e barragem na foz | +3% | +22% | +0% |
