# Resumo consolidado: perfil terreno

Média entre as sementes 239, 240, 241, 242, 243. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). Definições no README (seção "Dicionário de métricas").

## Valores médios

| Variante | Nós sem vizinho mais baixo | Erro no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|---|---|---|---|---|
| Controle (sem rio) | 0 | 0,080 | 0,9 | 0,000 | 0,000 | 38,0 | 19,7 | 32,7 |
| Baseline (rio pintado no mapa P) | 0 | 0,099 | 0,0 | 0,161 | -0,085 | 85,0 | 50,4 | 52,8 |
| Reserve (D = 0) | 0 | 0,024 | 0,0 | 0,064 | -0,067 | 95,6 | 73,8 | 44,1 |
| Passive | 0 | 0,029 | 0,0 | 0,067 | -0,056 | 95,7 | 76,2 | 43,6 |
| Canal D = 0,5 | 0 | 0,024 | 2,9 | 0,045 | -0,047 | 95,4 | 76,2 | 35,4 |
| Canal D = 1 | 0 | 0,024 | 15,2 | 0,026 | -0,041 | 98,0 | 81,1 | 34,9 |
| Canal D = 2 | 0 | 0,024 | 36,7 | 0,003 | -0,005 | 93,9 | 75,1 | 23,3 |
| Canal (nunca espalha) | 0 | 0,024 | 37,7 | -0,040 | 0,068 | 96,9 | 78,8 | 12,3 |

## Diferença para o controle (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|---|
| Baseline (rio pintado no mapa P) | -0,9 p.p. | +47,1 p.p. | +30,7 p.p. | +20,1 p.p. |
| Reserve (D = 0) | -0,9 p.p. | +57,6 p.p. | +54,1 p.p. | +11,4 p.p. |
| Passive | -0,9 p.p. | +57,8 p.p. | +56,5 p.p. | +10,8 p.p. |
| Canal D = 0,5 | +2,1 p.p. | +57,4 p.p. | +56,5 p.p. | +2,7 p.p. |
| Canal D = 1 | +14,4 p.p. | +60,0 p.p. | +61,4 p.p. | +2,1 p.p. |
| Canal D = 2 | +35,9 p.p. | +56,0 p.p. | +55,5 p.p. | -9,5 p.p. |
| Canal (nunca espalha) | +36,8 p.p. | +59,0 p.p. | +59,1 p.p. | -20,5 p.p. |

## Diferença para a baseline (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|---|---|---|
| Controle (sem rio) | +0,9 p.p. | -0,161 | +0,085 | -47,1 p.p. | -30,7 p.p. | -20,1 p.p. |
| Reserve (D = 0) | +0,0 p.p. | -0,097 | +0,018 | +10,5 p.p. | +23,4 p.p. | -8,7 p.p. |
| Passive | +0,0 p.p. | -0,094 | +0,029 | +10,7 p.p. | +25,8 p.p. | -9,3 p.p. |
| Canal D = 0,5 | +2,9 p.p. | -0,116 | +0,039 | +10,3 p.p. | +25,8 p.p. | -17,4 p.p. |
| Canal D = 1 | +15,2 p.p. | -0,135 | +0,045 | +12,9 p.p. | +30,7 p.p. | -18,0 p.p. |
| Canal D = 2 | +36,7 p.p. | -0,158 | +0,080 | +8,9 p.p. | +24,8 p.p. | -29,5 p.p. |
| Canal (nunca espalha) | +37,7 p.p. | -0,201 | +0,154 | +11,9 p.p. | +28,4 p.p. | -40,6 p.p. |

## Critério de validação (fixado antes de rodar a drenagem)

Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline.

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Sementes abaixo da baseline (bacia) | Travas | Veredito |
|---|---|---|---|---|---|---|
| Reserve (D = 0) | +10,5 p.p. | +23,4 p.p. | -8,7 p.p. | 4 de 5 | ok | não passa |
| Passive | +10,7 p.p. | +25,8 p.p. | -9,3 p.p. | 4 de 5 | ok | não passa |
| Canal D = 0,5 | +10,3 p.p. | +25,8 p.p. | -17,4 p.p. | 5 de 5 | ok | não passa |
| Canal D = 1 | +12,9 p.p. | +30,7 p.p. | -18,0 p.p. | 5 de 5 | ok | não passa |
| Canal D = 2 | +8,9 p.p. | +24,8 p.p. | -29,5 p.p. | 5 de 5 | ok | não passa |
| Canal (nunca espalha) | +11,9 p.p. | +28,4 p.p. | -40,6 p.p. | 5 de 5 | ok | não passa |

## Variação relativa à baseline (para o texto)

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|
| Controle (sem rio) | -55% | -61% | -38% |
| Reserve (D = 0) | +12% | +47% | -16% |
| Passive | +13% | +51% | -18% |
| Canal D = 0,5 | +12% | +51% | -33% |
| Canal D = 1 | +15% | +61% | -34% |
| Canal D = 2 | +10% | +49% | -56% |
| Canal (nunca espalha) | +14% | +56% | -77% |
