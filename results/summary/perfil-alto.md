# Resumo consolidado: perfil alto

Média entre as sementes 239, 240, 241, 242, 243. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). Definições no README (seção "Dicionário de métricas").

## Valores médios

| Variante | Nós sem vizinho mais baixo | Erro no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|---|---|
| Controle (sem rio) | 0 | 0,085 | 0,9 | 0,000 | 0,000 | 38,0 | 19,7 | 32,7 | 0,0 |
| Baseline (rio pintado no mapa P) | 0 | 0,102 | 0,0 | 0,161 | -0,085 | 85,0 | 50,4 | 52,8 | 0,0 |
| Reserve (D = 0) | 0 | 0,021 | 0,0 | 0,068 | -0,062 | 92,8 | 70,2 | 42,8 | 0,0 |
| Passive | 0 | 0,024 | 0,0 | 0,069 | -0,069 | 99,5 | 79,4 | 39,3 | 0,0 |
| Canal (nunca espalha) | 0 | 0,021 | 43,1 | -0,039 | 0,068 | 96,9 | 78,8 | 12,3 | 0,0 |

## Diferença para o controle (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|
| Baseline (rio pintado no mapa P) | -0,9 p.p. | +47,1 p.p. | +30,7 p.p. | +20,1 p.p. | +0,0 p.p. |
| Reserve (D = 0) | -0,9 p.p. | +54,9 p.p. | +50,5 p.p. | +10,1 p.p. | +0,0 p.p. |
| Passive | -0,9 p.p. | +61,5 p.p. | +59,7 p.p. | +6,6 p.p. | +0,0 p.p. |
| Canal (nunca espalha) | +42,3 p.p. | +59,0 p.p. | +59,1 p.p. | -20,5 p.p. | +0,0 p.p. |

## Diferença para a baseline (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|
| Controle (sem rio) | +0,9 p.p. | -0,161 | +0,085 | -47,1 p.p. | -30,7 p.p. | -20,1 p.p. | +0,0 p.p. |
| Reserve (D = 0) | +0,0 p.p. | -0,093 | +0,024 | +7,8 p.p. | +19,8 p.p. | -10,0 p.p. | +0,0 p.p. |
| Passive | +0,0 p.p. | -0,092 | +0,017 | +14,4 p.p. | +29,0 p.p. | -13,5 p.p. | +0,0 p.p. |
| Canal (nunca espalha) | +43,1 p.p. | -0,201 | +0,153 | +11,9 p.p. | +28,4 p.p. | -40,6 p.p. | +0,0 p.p. |

## Critério de validação (fixado antes de rodar a drenagem)

Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline.

Critério revisado (vale a partir do experimento 5, docs/experimentos-drenagem.md): o mesmo, mais leito entalhado maior ou igual à metade do entalhe do canal D = 2 no mesmo perfil.

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Sementes abaixo da baseline (bacia) | Travas | Veredito | Critério revisado |
|---|---|---|---|---|---|---|---|
| Reserve (D = 0) | +7,8 p.p. | +19,8 p.p. | -10,0 p.p. | 5 de 5 | ok | não passa | — |
| Passive | +14,4 p.p. | +29,0 p.p. | -13,5 p.p. | 5 de 5 | ok | não passa | — |
| Canal (nunca espalha) | +11,9 p.p. | +28,4 p.p. | -40,6 p.p. | 5 de 5 | ok | não passa | — |

## Variação relativa à baseline (para o texto)

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|
| Controle (sem rio) | -55% | -61% | -38% |
| Reserve (D = 0) | +9% | +39% | -19% |
| Passive | +17% | +58% | -26% |
| Canal (nunca espalha) | +14% | +56% | -77% |
