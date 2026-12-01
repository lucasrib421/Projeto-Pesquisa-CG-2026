# Resumo consolidado: perfil baixo

Média entre as sementes 239, 240, 241, 242, 243. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). Definições no README (seção "Dicionário de métricas").

## Valores médios

| Variante | Nós sem vizinho mais baixo | Erro no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|---|---|
| Controle (sem rio) | 0 | 0,198 | 0,9 | 0,000 | 0,000 | 38,0 | 19,7 | 32,7 | 0,0 |
| Baseline (rio pintado no mapa P) | 0 | 0,041 | 0,0 | 0,161 | -0,085 | 85,0 | 50,4 | 52,8 | 0,0 |
| Reserve (D = 0) | 0 | 0,023 | 0,4 | 0,160 | -0,068 | 99,8 | 83,6 | 49,2 | 0,0 |
| Passive | 0 | 0,023 | 3,0 | 0,165 | -0,080 | 99,8 | 85,2 | 48,7 | 0,0 |
| Canal D = 0,25 | 0 | 0,023 | 8,0 | 0,150 | -0,064 | 99,8 | 81,6 | 45,3 | 0,0 |
| Canal D = 0,5 | 0 | 0,023 | 18,8 | 0,136 | -0,050 | 99,8 | 84,4 | 43,6 | 0,0 |
| Canal D = 0,75 | 0 | 0,023 | 47,5 | 0,122 | -0,074 | 99,8 | 84,1 | 42,2 | 0,0 |
| Canal D = 1 | 0 | 0,023 | 64,6 | 0,113 | -0,067 | 99,8 | 84,0 | 41,4 | 0,0 |
| Canal D = 1,5 | 0 | 0,023 | 78,4 | 0,093 | -0,060 | 99,8 | 85,7 | 35,6 | 0,0 |
| Canal D = 2 | 0 | 0,023 | 85,9 | 0,071 | -0,056 | 99,8 | 82,8 | 32,7 | 0,0 |
| Canal D = 3 | 0 | 0,023 | 85,9 | 0,039 | -0,036 | 99,8 | 80,4 | 28,9 | 0,0 |
| Canal D = 4 | 0 | 0,023 | 85,5 | 0,018 | -0,013 | 99,8 | 77,8 | 26,5 | 0,0 |
| Canal (nunca espalha) | 0 | 0,023 | 85,9 | -0,024 | 0,067 | 99,8 | 82,8 | 12,5 | 0,0 |
| D = 2 + faixa 20–40 m, +1 caixa | 18 | 0,023 | 26,3 | 0,128 | -0,078 | 99,8 | 77,0 | 21,8 | 24,1 |
| D = 2 + faixa 60–100 m, +0 caixa | 44 | 0,023 | 40,3 | 0,134 | -0,083 | 99,8 | 66,7 | 4,6 | 68,1 |
| D = 2 + pente 20–40 m, +1 caixa | 0 | 0,023 | 30,9 | 0,135 | -0,077 | 99,8 | 85,7 | 47,0 | 0,0 |
| D = 2 + pente 60–100 m, +0 caixa | 0 | 0,023 | 3,6 | 0,160 | -0,096 | 99,8 | 75,7 | 62,3 | 0,0 |
| D = 2 + pente 20–40 m, +2 caixas | 0 | 0,023 | 99,6 | 0,073 | -0,071 | 99,8 | 82,0 | 39,8 | 0,0 |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | 0 | 0,023 | 80,0 | 0,116 | -0,084 | 99,8 | 79,2 | 53,9 | 0,0 |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | 0 | 0,023 | 36,7 | 0,138 | -0,090 | 99,8 | 82,8 | 60,2 | 0,0 |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | 0 | 0,023 | 0,4 | 0,176 | -0,072 | 99,8 | 88,5 | 68,0 | 0,0 |
| D = 2 + pente duplo com corredores largos e barragem na foz | 0 | 0,023 | 26,3 | 0,152 | -0,074 | 99,8 | 89,0 | 66,4 | 0,0 |

## Diferença para o controle (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|
| Baseline (rio pintado no mapa P) | -0,9 p.p. | +47,1 p.p. | +30,7 p.p. | +20,1 p.p. | +0,0 p.p. |
| Reserve (D = 0) | -0,4 p.p. | +61,8 p.p. | +63,9 p.p. | +16,4 p.p. | +0,0 p.p. |
| Passive | +2,1 p.p. | +61,8 p.p. | +65,6 p.p. | +16,0 p.p. | +0,0 p.p. |
| Canal D = 0,25 | +7,1 p.p. | +61,8 p.p. | +61,9 p.p. | +12,5 p.p. | +0,0 p.p. |
| Canal D = 0,5 | +17,9 p.p. | +61,8 p.p. | +64,7 p.p. | +10,9 p.p. | +0,0 p.p. |
| Canal D = 0,75 | +46,6 p.p. | +61,8 p.p. | +64,4 p.p. | +9,4 p.p. | +0,0 p.p. |
| Canal D = 1 | +63,7 p.p. | +61,8 p.p. | +64,4 p.p. | +8,7 p.p. | +0,0 p.p. |
| Canal D = 1,5 | +77,5 p.p. | +61,8 p.p. | +66,0 p.p. | +2,9 p.p. | +0,0 p.p. |
| Canal D = 2 | +85,0 p.p. | +61,8 p.p. | +63,1 p.p. | -0,1 p.p. | +0,0 p.p. |
| Canal D = 3 | +85,0 p.p. | +61,8 p.p. | +60,7 p.p. | -3,9 p.p. | +0,0 p.p. |
| Canal D = 4 | +84,6 p.p. | +61,8 p.p. | +58,2 p.p. | -6,3 p.p. | +0,0 p.p. |
| Canal (nunca espalha) | +85,0 p.p. | +61,8 p.p. | +63,1 p.p. | -20,2 p.p. | +0,0 p.p. |
| D = 2 + faixa 20–40 m, +1 caixa | +25,4 p.p. | +61,8 p.p. | +57,4 p.p. | -10,9 p.p. | +24,1 p.p. |
| D = 2 + faixa 60–100 m, +0 caixa | +39,5 p.p. | +61,8 p.p. | +47,0 p.p. | -28,2 p.p. | +68,1 p.p. |
| D = 2 + pente 20–40 m, +1 caixa | +30,1 p.p. | +61,8 p.p. | +66,0 p.p. | +14,3 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +2,8 p.p. | +61,8 p.p. | +56,0 p.p. | +29,5 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +98,7 p.p. | +61,8 p.p. | +62,3 p.p. | +7,0 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +79,1 p.p. | +61,8 p.p. | +59,5 p.p. | +21,2 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +35,8 p.p. | +61,8 p.p. | +63,1 p.p. | +27,5 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | -0,4 p.p. | +61,8 p.p. | +68,9 p.p. | +35,2 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +25,5 p.p. | +61,8 p.p. | +69,3 p.p. | +33,7 p.p. | +0,0 p.p. |

## Diferença para a baseline (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|
| Controle (sem rio) | +0,9 p.p. | -0,161 | +0,085 | -47,1 p.p. | -30,7 p.p. | -20,1 p.p. | +0,0 p.p. |
| Reserve (D = 0) | +0,4 p.p. | -0,001 | +0,017 | +14,8 p.p. | +33,2 p.p. | -3,6 p.p. | +0,0 p.p. |
| Passive | +3,0 p.p. | +0,004 | +0,005 | +14,8 p.p. | +34,9 p.p. | -4,1 p.p. | +0,0 p.p. |
| Canal D = 0,25 | +8,0 p.p. | -0,011 | +0,021 | +14,8 p.p. | +31,2 p.p. | -7,6 p.p. | +0,0 p.p. |
| Canal D = 0,5 | +18,8 p.p. | -0,026 | +0,036 | +14,8 p.p. | +34,0 p.p. | -9,2 p.p. | +0,0 p.p. |
| Canal D = 0,75 | +47,5 p.p. | -0,039 | +0,012 | +14,8 p.p. | +33,7 p.p. | -10,7 p.p. | +0,0 p.p. |
| Canal D = 1 | +64,6 p.p. | -0,048 | +0,019 | +14,8 p.p. | +33,7 p.p. | -11,4 p.p. | +0,0 p.p. |
| Canal D = 1,5 | +78,4 p.p. | -0,068 | +0,026 | +14,8 p.p. | +35,3 p.p. | -17,2 p.p. | +0,0 p.p. |
| Canal D = 2 | +85,9 p.p. | -0,090 | +0,029 | +14,8 p.p. | +32,4 p.p. | -20,1 p.p. | +0,0 p.p. |
| Canal D = 3 | +85,9 p.p. | -0,122 | +0,049 | +14,8 p.p. | +30,0 p.p. | -23,9 p.p. | +0,0 p.p. |
| Canal D = 4 | +85,5 p.p. | -0,143 | +0,072 | +14,8 p.p. | +27,5 p.p. | -26,4 p.p. | +0,0 p.p. |
| Canal (nunca espalha) | +85,9 p.p. | -0,185 | +0,152 | +14,8 p.p. | +32,4 p.p. | -40,3 p.p. | +0,0 p.p. |
| D = 2 + faixa 20–40 m, +1 caixa | +26,3 p.p. | -0,033 | +0,008 | +14,8 p.p. | +26,7 p.p. | -31,0 p.p. | +24,1 p.p. |
| D = 2 + faixa 60–100 m, +0 caixa | +40,3 p.p. | -0,027 | +0,003 | +14,8 p.p. | +16,3 p.p. | -48,2 p.p. | +68,1 p.p. |
| D = 2 + pente 20–40 m, +1 caixa | +30,9 p.p. | -0,027 | +0,009 | +14,8 p.p. | +35,3 p.p. | -5,8 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +3,6 p.p. | -0,001 | -0,011 | +14,8 p.p. | +25,3 p.p. | +9,5 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +99,6 p.p. | -0,089 | +0,014 | +14,8 p.p. | +31,6 p.p. | -13,1 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +80,0 p.p. | -0,045 | +0,001 | +14,8 p.p. | +28,8 p.p. | +1,1 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +36,7 p.p. | -0,023 | -0,005 | +14,8 p.p. | +32,4 p.p. | +7,4 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,4 p.p. | +0,015 | +0,013 | +14,8 p.p. | +38,2 p.p. | +15,1 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +26,3 p.p. | -0,009 | +0,011 | +14,8 p.p. | +38,6 p.p. | +13,6 p.p. | +0,0 p.p. |

## Critério de validação (fixado antes de rodar a drenagem)

Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline.

Critério revisado (vale a partir do experimento 5, docs/experimentos-drenagem.md): o mesmo, mais leito entalhado maior ou igual à metade do entalhe do canal D = 2 no mesmo perfil.

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Sementes abaixo da baseline (bacia) | Travas | Veredito | Critério revisado |
|---|---|---|---|---|---|---|---|
| Reserve (D = 0) | +14,8 p.p. | +33,2 p.p. | -3,6 p.p. | 4 de 5 | ok | não passa | não passa |
| Passive | +14,8 p.p. | +34,9 p.p. | -4,1 p.p. | 4 de 5 | ok | não passa | não passa |
| Canal D = 0,25 | +14,8 p.p. | +31,2 p.p. | -7,6 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 0,5 | +14,8 p.p. | +34,0 p.p. | -9,2 p.p. | 4 de 5 | ok | não passa | não passa |
| Canal D = 0,75 | +14,8 p.p. | +33,7 p.p. | -10,7 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 1 | +14,8 p.p. | +33,7 p.p. | -11,4 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 1,5 | +14,8 p.p. | +35,3 p.p. | -17,2 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 2 | +14,8 p.p. | +32,4 p.p. | -20,1 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 3 | +14,8 p.p. | +30,0 p.p. | -23,9 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal D = 4 | +14,8 p.p. | +27,5 p.p. | -26,4 p.p. | 5 de 5 | ok | não passa | não passa |
| Canal (nunca espalha) | +14,8 p.p. | +32,4 p.p. | -40,3 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + faixa 20–40 m, +1 caixa | +14,8 p.p. | +26,7 p.p. | -31,0 p.p. | 5 de 5 | falha | não passa | não passa |
| D = 2 + faixa 60–100 m, +0 caixa | +14,8 p.p. | +16,3 p.p. | -48,2 p.p. | 5 de 5 | falha | não passa | não passa |
| D = 2 + pente 20–40 m, +1 caixa | +14,8 p.p. | +35,3 p.p. | -5,8 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente 60–100 m, +0 caixa | +14,8 p.p. | +25,3 p.p. | +9,5 p.p. | 1 de 5 | ok | passa | não passa |
| D = 2 + pente 20–40 m, +2 caixas | +14,8 p.p. | +31,6 p.p. | -13,1 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +14,8 p.p. | +28,8 p.p. | +1,1 p.p. | 1 de 5 | ok | passa | passa |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +14,8 p.p. | +32,4 p.p. | +7,4 p.p. | 0 de 5 | ok | passa | não passa |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +14,8 p.p. | +38,2 p.p. | +15,1 p.p. | 0 de 5 | ok | passa | não passa |
| D = 2 + pente duplo com corredores largos e barragem na foz | +14,8 p.p. | +38,6 p.p. | +13,6 p.p. | 0 de 5 | ok | passa | não passa |

## Variação relativa à baseline (para o texto)

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|
| Controle (sem rio) | -55% | -61% | -38% |
| Reserve (D = 0) | +17% | +66% | -7% |
| Passive | +17% | +69% | -8% |
| Canal D = 0,25 | +17% | +62% | -14% |
| Canal D = 0,5 | +17% | +68% | -17% |
| Canal D = 0,75 | +17% | +67% | -20% |
| Canal D = 1 | +17% | +67% | -22% |
| Canal D = 1,5 | +17% | +70% | -33% |
| Canal D = 2 | +17% | +64% | -38% |
| Canal D = 3 | +17% | +60% | -45% |
| Canal D = 4 | +17% | +55% | -50% |
| Canal (nunca espalha) | +17% | +64% | -76% |
| D = 2 + faixa 20–40 m, +1 caixa | +17% | +53% | -59% |
| D = 2 + faixa 60–100 m, +0 caixa | +17% | +32% | -91% |
| D = 2 + pente 20–40 m, +1 caixa | +17% | +70% | -11% |
| D = 2 + pente 60–100 m, +0 caixa | +17% | +50% | +18% |
| D = 2 + pente 20–40 m, +2 caixas | +17% | +63% | -25% |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +17% | +57% | +2% |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +17% | +64% | +14% |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +17% | +76% | +29% |
| D = 2 + pente duplo com corredores largos e barragem na foz | +17% | +77% | +26% |
