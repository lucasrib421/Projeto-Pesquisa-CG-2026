# Resumo consolidado: perfil terreno

Média entre as sementes 239, 240, 241, 242, 243. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). Definições no README (seção "Dicionário de métricas").

## Valores médios

| Variante | Nós sem vizinho mais baixo | Erro no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|---|---|
| Controle (sem rio) | 0 | 0,080 | 0,9 | 0,000 | 0,000 | 38,0 | 19,7 | 32,7 | 0,0 |
| Baseline (rio pintado no mapa P) | 0 | 0,099 | 0,0 | 0,161 | -0,085 | 85,0 | 50,4 | 52,8 | 0,0 |
| Reserve (D = 0) | 0 | 0,024 | 0,0 | 0,064 | -0,067 | 95,6 | 73,8 | 44,1 | 0,0 |
| Passive | 0 | 0,029 | 0,0 | 0,067 | -0,056 | 95,7 | 76,2 | 43,6 | 0,0 |
| Canal D = 0,25 | 0 | 0,024 | 0,9 | 0,054 | -0,061 | 95,7 | 73,8 | 40,5 | 0,0 |
| Canal D = 0,5 | 0 | 0,024 | 2,9 | 0,045 | -0,047 | 95,4 | 76,2 | 35,4 | 0,0 |
| Canal D = 0,75 | 0 | 0,024 | 7,1 | 0,036 | -0,041 | 97,3 | 75,8 | 34,7 | 0,0 |
| Canal D = 1 | 0 | 0,024 | 15,2 | 0,026 | -0,041 | 98,0 | 81,1 | 34,9 | 0,0 |
| Canal D = 1,5 | 0 | 0,024 | 29,8 | 0,012 | -0,023 | 95,9 | 77,7 | 29,6 | 0,0 |
| Canal D = 2 | 0 | 0,024 | 36,7 | 0,003 | -0,005 | 93,9 | 75,1 | 23,3 | 0,0 |
| Canal D = 3 | 0 | 0,024 | 36,6 | -0,014 | 0,021 | 94,4 | 69,6 | 15,8 | 0,0 |
| Canal D = 4 | 0 | 0,024 | 38,2 | -0,026 | 0,047 | 95,8 | 68,5 | 12,0 | 0,0 |
| Canal (nunca espalha) | 0 | 0,024 | 37,7 | -0,040 | 0,068 | 96,9 | 78,8 | 12,3 | 0,0 |
| D = 2 + faixa 20–40 m, +1 caixa | 10 | 0,024 | 31,9 | 0,012 | -0,052 | 99,8 | 71,3 | 23,1 | 15,3 |
| D = 2 + faixa 60–100 m, +0 caixa | 37 | 0,024 | 0,4 | 0,053 | -0,066 | 81,0 | 46,1 | 4,6 | 61,1 |
| D = 2 + pente 20–40 m, +1 caixa | 0 | 0,024 | 24,9 | 0,020 | -0,050 | 99,8 | 79,2 | 39,6 | 0,0 |
| D = 2 + pente 60–100 m, +0 caixa | 0 | 0,024 | 0,4 | 0,059 | -0,071 | 99,1 | 72,5 | 50,3 | 0,0 |
| D = 2 + pente 20–40 m, +2 caixas | 0 | 0,024 | 74,9 | -0,031 | -0,022 | 99,8 | 73,7 | 26,1 | 0,0 |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | 0 | 0,024 | 64,9 | -0,010 | -0,079 | 99,8 | 79,5 | 43,5 | 0,0 |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | 0 | 0,024 | 42,5 | 0,004 | -0,089 | 99,8 | 78,7 | 57,0 | 0,0 |

## Diferença para o controle (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|
| Baseline (rio pintado no mapa P) | -0,9 p.p. | +47,1 p.p. | +30,7 p.p. | +20,1 p.p. | +0,0 p.p. |
| Reserve (D = 0) | -0,9 p.p. | +57,6 p.p. | +54,1 p.p. | +11,4 p.p. | +0,0 p.p. |
| Passive | -0,9 p.p. | +57,8 p.p. | +56,5 p.p. | +10,8 p.p. | +0,0 p.p. |
| Canal D = 0,25 | +0,0 p.p. | +57,8 p.p. | +54,1 p.p. | +7,8 p.p. | +0,0 p.p. |
| Canal D = 0,5 | +2,1 p.p. | +57,4 p.p. | +56,5 p.p. | +2,7 p.p. | +0,0 p.p. |
| Canal D = 0,75 | +6,3 p.p. | +59,3 p.p. | +56,1 p.p. | +2,0 p.p. | +0,0 p.p. |
| Canal D = 1 | +14,4 p.p. | +60,0 p.p. | +61,4 p.p. | +2,1 p.p. | +0,0 p.p. |
| Canal D = 1,5 | +29,0 p.p. | +57,9 p.p. | +58,0 p.p. | -3,2 p.p. | +0,0 p.p. |
| Canal D = 2 | +35,9 p.p. | +56,0 p.p. | +55,5 p.p. | -9,5 p.p. | +0,0 p.p. |
| Canal D = 3 | +35,7 p.p. | +56,5 p.p. | +49,9 p.p. | -17,0 p.p. | +0,0 p.p. |
| Canal D = 4 | +37,3 p.p. | +57,9 p.p. | +48,9 p.p. | -20,7 p.p. | +0,0 p.p. |
| Canal (nunca espalha) | +36,8 p.p. | +59,0 p.p. | +59,1 p.p. | -20,5 p.p. | +0,0 p.p. |
| D = 2 + faixa 20–40 m, +1 caixa | +31,1 p.p. | +61,8 p.p. | +51,6 p.p. | -9,6 p.p. | +15,3 p.p. |
| D = 2 + faixa 60–100 m, +0 caixa | -0,4 p.p. | +43,0 p.p. | +26,4 p.p. | -28,2 p.p. | +61,1 p.p. |
| D = 2 + pente 20–40 m, +1 caixa | +24,0 p.p. | +61,8 p.p. | +59,5 p.p. | +6,8 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | -0,4 p.p. | +61,1 p.p. | +52,8 p.p. | +17,5 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +74,0 p.p. | +61,8 p.p. | +54,0 p.p. | -6,6 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +64,0 p.p. | +61,8 p.p. | +59,8 p.p. | +10,7 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +41,7 p.p. | +61,8 p.p. | +59,1 p.p. | +24,2 p.p. | +0,0 p.p. |

## Diferença para a baseline (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|
| Controle (sem rio) | +0,9 p.p. | -0,161 | +0,085 | -47,1 p.p. | -30,7 p.p. | -20,1 p.p. | +0,0 p.p. |
| Reserve (D = 0) | +0,0 p.p. | -0,097 | +0,018 | +10,5 p.p. | +23,4 p.p. | -8,7 p.p. | +0,0 p.p. |
| Passive | +0,0 p.p. | -0,094 | +0,029 | +10,7 p.p. | +25,8 p.p. | -9,3 p.p. | +0,0 p.p. |
| Canal D = 0,25 | +0,9 p.p. | -0,108 | +0,025 | +10,7 p.p. | +23,4 p.p. | -12,3 p.p. | +0,0 p.p. |
| Canal D = 0,5 | +2,9 p.p. | -0,116 | +0,039 | +10,3 p.p. | +25,8 p.p. | -17,4 p.p. | +0,0 p.p. |
| Canal D = 0,75 | +7,1 p.p. | -0,125 | +0,044 | +12,2 p.p. | +25,4 p.p. | -18,1 p.p. | +0,0 p.p. |
| Canal D = 1 | +15,2 p.p. | -0,135 | +0,045 | +12,9 p.p. | +30,7 p.p. | -18,0 p.p. | +0,0 p.p. |
| Canal D = 1,5 | +29,8 p.p. | -0,149 | +0,062 | +10,8 p.p. | +27,3 p.p. | -23,2 p.p. | +0,0 p.p. |
| Canal D = 2 | +36,7 p.p. | -0,158 | +0,080 | +8,9 p.p. | +24,8 p.p. | -29,5 p.p. | +0,0 p.p. |
| Canal D = 3 | +36,6 p.p. | -0,175 | +0,107 | +9,4 p.p. | +19,3 p.p. | -37,1 p.p. | +0,0 p.p. |
| Canal D = 4 | +38,2 p.p. | -0,187 | +0,133 | +10,8 p.p. | +18,2 p.p. | -40,8 p.p. | +0,0 p.p. |
| Canal (nunca espalha) | +37,7 p.p. | -0,201 | +0,154 | +11,9 p.p. | +28,4 p.p. | -40,6 p.p. | +0,0 p.p. |
| D = 2 + faixa 20–40 m, +1 caixa | +31,9 p.p. | -0,149 | +0,034 | +14,8 p.p. | +20,9 p.p. | -29,7 p.p. | +15,3 p.p. |
| D = 2 + faixa 60–100 m, +0 caixa | +0,4 p.p. | -0,109 | +0,019 | -4,1 p.p. | -4,3 p.p. | -48,3 p.p. | +61,1 p.p. |
| D = 2 + pente 20–40 m, +1 caixa | +24,9 p.p. | -0,142 | +0,036 | +14,8 p.p. | +28,8 p.p. | -13,2 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +0,4 p.p. | -0,102 | +0,014 | +14,0 p.p. | +22,2 p.p. | -2,6 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +74,9 p.p. | -0,192 | +0,064 | +14,8 p.p. | +23,3 p.p. | -26,7 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +64,9 p.p. | -0,171 | +0,007 | +14,8 p.p. | +29,2 p.p. | -9,4 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +42,5 p.p. | -0,157 | -0,003 | +14,8 p.p. | +28,4 p.p. | +4,2 p.p. | +0,0 p.p. |

## Critério de validação (fixado antes de rodar a drenagem)

Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline.

Critério revisado (vale a partir do experimento 5, docs/experimentos-drenagem.md): o mesmo, mais leito entalhado maior ou igual à metade do entalhe do canal D = 2 no mesmo perfil.

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Sementes abaixo da baseline (bacia) | Travas | Veredito | Critério revisado |
|---|---|---|---|---|---|---|---|
| Reserve (D = 0) | +10,5 p.p. | +23,4 p.p. | -8,7 p.p. | 4 de 5 | ok | não passa | não passa |
| Passive | +10,7 p.p. | +25,8 p.p. | -9,3 p.p. | 4 de 5 | ok | não passa | não passa |
| Canal D = 0,25 | +10,7 p.p. | +23,4 p.p. | -12,3 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 0,5 | +10,3 p.p. | +25,8 p.p. | -17,4 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 0,75 | +12,2 p.p. | +25,4 p.p. | -18,1 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 1 | +12,9 p.p. | +30,7 p.p. | -18,0 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 1,5 | +10,8 p.p. | +27,3 p.p. | -23,2 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 2 | +8,9 p.p. | +24,8 p.p. | -29,5 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 3 | +9,4 p.p. | +19,3 p.p. | -37,1 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 4 | +10,8 p.p. | +18,2 p.p. | -40,8 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal (nunca espalha) | +11,9 p.p. | +28,4 p.p. | -40,6 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + faixa 20–40 m, +1 caixa | +14,8 p.p. | +20,9 p.p. | -29,7 p.p. | 5 de 5 | falha | não passa | não passa |
| D = 2 + faixa 60–100 m, +0 caixa | -4,1 p.p. | -4,3 p.p. | -48,3 p.p. | 5 de 5 | falha | não passa | não passa |
| D = 2 + pente 20–40 m, +1 caixa | +14,8 p.p. | +28,8 p.p. | -13,2 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente 60–100 m, +0 caixa | +14,0 p.p. | +22,2 p.p. | -2,6 p.p. | 3 de 5 | ok | não passa | não passa |
| D = 2 + pente 20–40 m, +2 caixas | +14,8 p.p. | +23,3 p.p. | -26,7 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +14,8 p.p. | +29,2 p.p. | -9,4 p.p. | 4 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +14,8 p.p. | +28,4 p.p. | +4,2 p.p. | 1 de 5 | ok | passa | passa |

## Variação relativa à baseline (para o texto)

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|
| Controle (sem rio) | -55% | -61% | -38% |
| Reserve (D = 0) | +12% | +47% | -16% |
| Passive | +13% | +51% | -18% |
| Canal D = 0,25 | +13% | +46% | -23% |
| Canal D = 0,5 | +12% | +51% | -33% |
| Canal D = 0,75 | +14% | +50% | -34% |
| Canal D = 1 | +15% | +61% | -34% |
| Canal D = 1,5 | +13% | +54% | -44% |
| Canal D = 2 | +10% | +49% | -56% |
| Canal D = 3 | +11% | +38% | -70% |
| Canal D = 4 | +13% | +36% | -77% |
| Canal (nunca espalha) | +14% | +56% | -77% |
| D = 2 + faixa 20–40 m, +1 caixa | +17% | +42% | -56% |
| D = 2 + faixa 60–100 m, +0 caixa | -5% | -8% | -91% |
| D = 2 + pente 20–40 m, +1 caixa | +17% | +57% | -25% |
| D = 2 + pente 60–100 m, +0 caixa | +16% | +44% | -5% |
| D = 2 + pente 20–40 m, +2 caixas | +17% | +46% | -51% |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +17% | +58% | -18% |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +17% | +56% | +8% |
