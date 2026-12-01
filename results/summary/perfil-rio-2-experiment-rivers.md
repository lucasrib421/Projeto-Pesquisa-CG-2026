# Resumo consolidado: perfil rio-2-experiment-rivers

Média entre as sementes 239, 240, 241, 242, 243. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). Definições no README (seção "Dicionário de métricas").

## Valores médios

| Variante | Nós sem vizinho mais baixo | Erro no leito | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|---|---|
| Controle (sem rio) | 0 | 0,159 | 0,0 | 0,000 | 0,000 | 67,8 | 30,6 | 16,2 | 0,0 |
| Baseline (rio pintado no mapa P) | 0 | 0,072 | 0,0 | 0,251 | 0,037 | 95,3 | 59,6 | 52,1 | 0,0 |
| Canal D = 2 | 0 | 0,023 | 64,4 | 0,065 | 0,008 | 100,0 | 89,6 | 30,0 | 0,0 |
| D = 2 + pente 60–100 m, +0 caixa | 0 | 0,023 | 0,0 | 0,156 | 0,045 | 100,0 | 72,5 | 57,5 | 0,0 |
| D = 2 + pente 20–40 m, +2 caixas | 0 | 0,023 | 97,4 | 0,051 | 0,025 | 100,0 | 89,5 | 31,9 | 0,0 |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | 0 | 0,023 | 69,8 | 0,092 | 0,040 | 100,0 | 76,3 | 48,1 | 0,0 |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | 0 | 0,023 | 34,3 | 0,118 | 0,041 | 100,0 | 91,7 | 53,5 | 0,0 |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | 0 | 0,023 | 0,0 | 0,166 | 0,061 | 100,0 | 73,4 | 55,4 | 0,0 |
| D = 2 + pente duplo com corredores largos e barragem na foz | 0 | 0,023 | 20,6 | 0,123 | 0,061 | 100,0 | 72,9 | 51,6 | 0,0 |

## Diferença para o controle (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|
| Baseline (rio pintado no mapa P) | +0,0 p.p. | +27,5 p.p. | +28,9 p.p. | +35,9 p.p. | +0,0 p.p. |
| Canal D = 2 | +64,4 p.p. | +32,2 p.p. | +59,0 p.p. | +13,7 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +0,0 p.p. | +32,2 p.p. | +41,8 p.p. | +41,3 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +97,4 p.p. | +32,2 p.p. | +58,8 p.p. | +15,7 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +69,8 p.p. | +32,2 p.p. | +45,7 p.p. | +31,8 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +34,3 p.p. | +32,2 p.p. | +61,0 p.p. | +37,2 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,0 p.p. | +32,2 p.p. | +42,8 p.p. | +39,2 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +20,6 p.p. | +32,2 p.p. | +42,2 p.p. | +35,4 p.p. | +0,0 p.p. |

## Diferença para a baseline (mesmas sementes)

| Variante | Leito entalhado nos dois lados (%) | Rebaixamento do corredor | Degrau entre as margens | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Terreno que drena para poças (%) |
|---|---|---|---|---|---|---|---|
| Controle (sem rio) | +0,0 p.p. | -0,251 | -0,037 | -27,5 p.p. | -28,9 p.p. | -35,9 p.p. | +0,0 p.p. |
| Canal D = 2 | +64,4 p.p. | -0,186 | -0,030 | +4,7 p.p. | +30,1 p.p. | -22,2 p.p. | +0,0 p.p. |
| D = 2 + pente 60–100 m, +0 caixa | +0,0 p.p. | -0,095 | +0,008 | +4,7 p.p. | +12,9 p.p. | +5,4 p.p. | +0,0 p.p. |
| D = 2 + pente 20–40 m, +2 caixas | +97,4 p.p. | -0,201 | -0,013 | +4,7 p.p. | +29,9 p.p. | -20,2 p.p. | +0,0 p.p. |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +69,8 p.p. | -0,159 | +0,002 | +4,7 p.p. | +16,8 p.p. | -4,1 p.p. | +0,0 p.p. |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +34,3 p.p. | -0,134 | +0,004 | +4,7 p.p. | +32,1 p.p. | +1,3 p.p. | +0,0 p.p. |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +0,0 p.p. | -0,085 | +0,023 | +4,7 p.p. | +13,9 p.p. | +3,2 p.p. | +0,0 p.p. |
| D = 2 + pente duplo com corredores largos e barragem na foz | +20,6 p.p. | -0,129 | +0,024 | +4,7 p.p. | +13,3 p.p. | -0,5 p.p. | +0,0 p.p. |

## Critério de validação (fixado antes de rodar a drenagem)

Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado maior ou igual ao da baseline.

Critério revisado (vale a partir do experimento 5, docs/experimentos-drenagem.md): o mesmo, mais leito entalhado maior ou igual à metade do entalhe do canal D = 2 no mesmo perfil.

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) | Sementes abaixo da baseline (bacia) | Travas | Veredito | Critério revisado |
|---|---|---|---|---|---|---|---|
| Canal D = 2 | +4,7 p.p. | +30,1 p.p. | -22,2 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente 60–100 m, +0 caixa | +4,7 p.p. | +12,9 p.p. | +5,4 p.p. | 2 de 5 | ok | passa | não passa |
| D = 2 + pente 20–40 m, +2 caixas | +4,7 p.p. | +29,9 p.p. | -20,2 p.p. | 5 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +4,7 p.p. | +16,8 p.p. | -4,1 p.p. | 4 de 5 | ok | não passa | não passa |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +4,7 p.p. | +32,1 p.p. | +1,3 p.p. | 1 de 5 | ok | passa | passa |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +4,7 p.p. | +13,9 p.p. | +3,2 p.p. | 2 de 5 | ok | passa | não passa |
| D = 2 + pente duplo com corredores largos e barragem na foz | +4,7 p.p. | +13,3 p.p. | -0,5 p.p. | 2 de 5 | ok | não passa | não passa |

## Variação relativa à baseline (para o texto)

| Variante | Caminho da água sobre o rio (%) | Leito na rede de canais (%) | Bacia do rio (% do terreno) |
|---|---|---|---|
| Controle (sem rio) | -29% | -49% | -69% |
| Canal D = 2 | +5% | +50% | -43% |
| D = 2 + pente 60–100 m, +0 caixa | +5% | +22% | +10% |
| D = 2 + pente 20–40 m, +2 caixas | +5% | +50% | -39% |
| D = 2 + pente duplo (20–40 m +2; 60–100 m +0) | +5% | +28% | -8% |
| D = 2 + pente duplo fechado na foz, corredores a cada 25 m | +5% | +54% | +3% |
| D = 2 + pente B com corredores largos (40 m a cada 100 m) | +5% | +23% | +6% |
| D = 2 + pente duplo com corredores largos e barragem na foz | +5% | +22% | -1% |
