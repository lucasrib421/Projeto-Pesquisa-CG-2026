# Resumo consolidado: perfil rio-1-experiment-rivers

Média entre as sementes 239, 240, 241, 242, 243. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). Definições no README (seção "Dicionário de métricas").

## Valores médios

| Variante | Nós sem vizinho mais baixo | Erro no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|---|---|
| Controle (sem rio) | 0 | 0,103 | 0,0 | 0,000 | 0,000 | 41,6 | 18,3 | 39,1 | 0,0 |
| Baseline (rio pintado no mapa P) | 0 | 0,047 | 0,0 | 0,161 | 0,091 | 80,9 | 47,6 | 67,4 | 0,0 |
| Canal D = 2 | 0 | 0,023 | 28,0 | 0,022 | -0,027 | 82,1 | 77,8 | 47,3 | 0,0 |
| D = 2 + pente 60–100 m, +0 caixa | 0 | 0,023 | 0,8 | 0,081 | 0,073 | 96,6 | 80,4 | 67,3 | 0,0 |
| D = 2 + pente 20–40 m, +2 caixas | 0 | 0,023 | 89,4 | -0,006 | 0,059 | 100,0 | 87,4 | 48,3 | 0,0 |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | 0 | 0,023 | 63,2 | 0,032 | 0,087 | 100,0 | 82,5 | 62,6 | 0,0 |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | 0 | 0,023 | 35,5 | 0,054 | 0,091 | 100,0 | 87,4 | 63,4 | 0,0 |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | 0 | 0,023 | 0,4 | 0,089 | 0,084 | 91,3 | 74,4 | 67,4 | 0,0 |
| D = 2 + pente duplo com corredores largos e barragem na foz | 0 | 0,023 | 27,8 | 0,055 | 0,086 | 100,0 | 77,7 | 65,3 | 0,0 |

## Diferença para o controle (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|
| Baseline (rio pintado no mapa P) | +0,0 p.p. | +39,3 p.p. | +29,4 p.p. | +28,3 p.p. | +0,0 p.p. |
| Canal D = 2 | +28,0 p.p. | +40,5 p.p. | +59,6 p.p. | +8,3 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +0,8 p.p. | +55,0 p.p. | +62,1 p.p. | +28,2 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +89,4 p.p. | +58,4 p.p. | +69,1 p.p. | +9,3 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +63,2 p.p. | +58,4 p.p. | +64,3 p.p. | +23,5 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +35,5 p.p. | +58,4 p.p. | +69,2 p.p. | +24,4 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,4 p.p. | +49,7 p.p. | +56,2 p.p. | +28,3 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +27,8 p.p. | +58,4 p.p. | +59,5 p.p. | +26,2 p.p. | +0,0 p.p. |

## Diferença para a baseline (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|
| Controle (sem rio) | +0,0 p.p. | -0,161 | -0,091 | -39,3 p.p. | -29,4 p.p. | -28,3 p.p. | +0,0 p.p. |
| Canal D = 2 | +28,0 p.p. | -0,139 | -0,118 | +1,3 p.p. | +30,2 p.p. | -20,0 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +0,8 p.p. | -0,080 | -0,018 | +15,7 p.p. | +32,8 p.p. | -0,1 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +89,4 p.p. | -0,167 | -0,033 | +19,1 p.p. | +39,8 p.p. | -19,0 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +63,2 p.p. | -0,129 | -0,004 | +19,1 p.p. | +34,9 p.p. | -4,8 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +35,5 p.p. | -0,106 | -0,000 | +19,1 p.p. | +39,8 p.p. | -3,9 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,4 p.p. | -0,072 | -0,008 | +10,5 p.p. | +26,8 p.p. | +0,0 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +27,8 p.p. | -0,106 | -0,005 | +19,1 p.p. | +30,1 p.p. | -2,1 p.p. | +0,0 p.p. |

## Critério de validação (fixado antes de rodar a drenagem)

Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline.

Critério revisado (vale a partir do experimento 5, docs/experimentos-drenagem.md): o mesmo, mais leito entalhado maior ou igual à metade do entalhe do canal D = 2 no mesmo perfil.

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Sementes abaixo da baseline (bacia) | Travas | Veredito | Critério revisado |
|---|---|---|---|---|---|---|---|
| Canal D = 2 | +1,3 p.p. | +30,2 p.p. | -20,0 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente 60–100 m, +0 caixa | +15,7 p.p. | +32,8 p.p. | -0,1 p.p. | 3 de 5 | ok | não passa | não passa |
| D = 2 + pente 20–40 m, +2 caixas | +19,1 p.p. | +39,8 p.p. | -19,0 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +19,1 p.p. | +34,9 p.p. | -4,8 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +19,1 p.p. | +39,8 p.p. | -3,9 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +10,5 p.p. | +26,8 p.p. | +0,0 p.p. | 2 de 5 | ok | passa | não passa |
| D = 2 + pente duplo com corredores largos e barragem na foz | +19,1 p.p. | +30,1 p.p. | -2,1 p.p. | 4 de 5 | ok | não passa | não passa |

## Variação relativa à baseline (para o texto)

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|
| Controle (sem rio) | -49% | -62% | -42% |
| Canal D = 2 | +2% | +63% | -30% |
| D = 2 + pente 60–100 m, +0 caixa | +19% | +69% | -0% |
| D = 2 + pente 20–40 m, +2 caixas | +24% | +84% | -28% |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +24% | +73% | -7% |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +24% | +84% | -6% |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +13% | +56% | +0% |
| D = 2 + pente duplo com corredores largos e barragem na foz | +24% | +63% | -3% |
