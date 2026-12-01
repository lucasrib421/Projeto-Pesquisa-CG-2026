# Resumo do experimento do rio

Média ± desvio padrão entre sementes. Alturas normalizadas em [0, 1] (uma caixa do histograma ≈ 0,09).

| Modo | Execuções | Nós sem vizinho mais baixo | Erro médio no leito | Erro máximo no leito | Piso de quantização | Abaixo das margens imediatas, por senha (%) | Abaixo das margens imediatas, por altura (%) | Crescimento (ms) |
|---|---|---|---|---|---|---|---|---|
| baseline | 5 | 0 ± 0 | 0.072 ± 0.001 | 0.146 ± 0.002 | 0.023 ± 0.001 | 8.8 ± 4.6 | 0.0 ± 0.0 | 12 ± 1 |
| control | 5 | 0 ± 0 | 0.143 ± 0.015 | 0.332 ± 0.036 | 0.023 ± 0.001 | 10.8 ± 5.4 | 0.6 ± 1.3 | 10 ± 0 |
| channel-d2 | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.001 | 0.023 ± 0.001 | 95.2 ± 1.7 | 69.6 ± 6.9 | 11 ± 1 |
| pente-20-40-n2 | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.001 | 0.023 ± 0.001 | 95.2 ± 1.7 | 72.7 ± 9.4 | 11 ± 1 |
| pente-60-100-n0 | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.001 | 0.023 ± 0.001 | 87.9 ± 4.1 | 6.8 ± 7.0 | 12 ± 0 |
| pente-duplo | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.001 | 0.023 ± 0.001 | 89.2 ± 2.2 | 4.6 ± 5.9 | 11 ± 0 |
| pente-duplo-fechado | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.001 | 0.023 ± 0.001 | 87.9 ± 4.1 | 1.3 ± 1.8 | 11 ± 0 |
| pente-duplo-largo | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.001 | 0.023 ± 0.001 | 88.2 ± 3.0 | 6.6 ± 6.6 | 12 ± 1 |
| pente-largo-B | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.001 | 0.023 ± 0.001 | 88.1 ± 4.0 | 4.3 ± 3.1 | 12 ± 0 |

## Forma do vale

| Modo | Execuções | Isolinhas que cruzam o rio | Leito entalhado nos dois lados (%) | Margem esquerda − leito | Margem direita − leito | Assimetria (esquerda − direita) |
|---|---|---|---|---|---|---|
| baseline | 5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.003 ± 0.001 | 0.003 ± 0.001 | 0.000 ± 0.001 |
| control | 5 | 6.8 ± 1.5 | 0.0 ± 0.0 | 0.003 ± 0.015 | -0.018 ± 0.023 | 0.022 ± 0.032 |
| channel-d2 | 5 | 2.0 ± 0.0 | 52.6 ± 6.4 | 0.121 ± 0.008 | 0.099 ± 0.018 | 0.022 ± 0.016 |
| pente-20-40-n2 | 5 | 2.0 ± 0.0 | 90.0 ± 3.7 | 0.150 ± 0.006 | 0.149 ± 0.012 | 0.001 ± 0.009 |
| pente-60-100-n0 | 5 | 2.0 ± 0.0 | 2.9 ± 6.4 | 0.030 ± 0.023 | 0.018 ± 0.014 | 0.011 ± 0.016 |
| pente-duplo | 5 | 2.0 ± 0.0 | 60.2 ± 17.6 | 0.122 ± 0.014 | 0.100 ± 0.009 | 0.022 ± 0.012 |
| pente-duplo-fechado | 5 | 2.0 ± 0.0 | 34.8 ± 11.6 | 0.100 ± 0.015 | 0.092 ± 0.017 | 0.008 ± 0.018 |
| pente-duplo-largo | 5 | 2.0 ± 0.0 | 17.2 ± 7.0 | 0.070 ± 0.012 | 0.081 ± 0.012 | -0.011 ± 0.022 |
| pente-largo-B | 5 | 2.0 ± 0.0 | 0.0 ± 0.0 | 0.006 ± 0.004 | 0.008 ± 0.004 | -0.002 ± 0.007 |

## Perfil transversal: altura média por distância até o rio

| Modo | Execuções | 0–30 m | 30–60 m | 60–100 m | 100–150 m | 150–250 m |
|---|---|---|---|---|---|---|
| baseline | 5 | 0.001 ± 0.000 | 0.016 ± 0.005 | 0.088 ± 0.003 | 0.173 ± 0.006 | 0.307 ± 0.004 |
| control | 5 | 0.221 ± 0.020 | 0.258 ± 0.021 | 0.294 ± 0.015 | 0.351 ± 0.008 | 0.418 ± 0.009 |
| channel-d2 | 5 | 0.147 ± 0.008 | 0.216 ± 0.013 | 0.264 ± 0.013 | 0.324 ± 0.009 | 0.415 ± 0.009 |
| pente-20-40-n2 | 5 | 0.171 ± 0.010 | 0.225 ± 0.006 | 0.251 ± 0.010 | 0.311 ± 0.017 | 0.401 ± 0.009 |
| pente-60-100-n0 | 5 | 0.094 ± 0.013 | 0.110 ± 0.016 | 0.123 ± 0.014 | 0.178 ± 0.006 | 0.318 ± 0.006 |
| pente-duplo | 5 | 0.133 ± 0.015 | 0.165 ± 0.008 | 0.171 ± 0.007 | 0.176 ± 0.009 | 0.323 ± 0.005 |
| pente-duplo-fechado | 5 | 0.113 ± 0.008 | 0.165 ± 0.010 | 0.178 ± 0.015 | 0.180 ± 0.010 | 0.322 ± 0.008 |
| pente-duplo-largo | 5 | 0.116 ± 0.010 | 0.137 ± 0.009 | 0.163 ± 0.016 | 0.174 ± 0.009 | 0.321 ± 0.007 |
| pente-largo-B | 5 | 0.079 ± 0.005 | 0.096 ± 0.004 | 0.112 ± 0.002 | 0.177 ± 0.006 | 0.321 ± 0.010 |

## Efeito do rio em relação ao controle (mesmas sementes)

Rebaixamento: positivo = corredor mais baixo que no controle. Assimetria extra: diferença média assinada entre margens no modo menos a do controle; perto de 0 indica pouca mudança dessa média, sem garantir ausência de paredes locais.

| Modo | Rebaixamento do corredor 0–60 m | Assimetria extra |
|---|---|---|
| baseline | +0.231 ± 0.018 | -0.021 ± 0.032 |
| channel-d2 | +0.058 ± 0.018 | +0.000 ± 0.027 |
| pente-20-40-n2 | +0.041 ± 0.023 | -0.020 ± 0.031 |
| pente-60-100-n0 | +0.138 ± 0.030 | -0.010 ± 0.042 |
| pente-duplo | +0.090 ± 0.024 | -0.000 ± 0.042 |
| pente-duplo-fechado | +0.101 ± 0.023 | -0.014 ± 0.024 |
| pente-duplo-largo | +0.113 ± 0.018 | -0.033 ± 0.048 |
| pente-largo-B | +0.152 ± 0.018 | -0.024 ± 0.037 |
