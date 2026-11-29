# Resumo do experimento do rio

Média ± desvio padrão entre sementes. Alturas normalizadas em [0, 1] (uma caixa do histograma ≈ 0,09).

| Modo | Execuções | Nós sem vizinho mais baixo | Erro médio no leito | Erro máximo no leito | Piso de quantização | Abaixo das margens imediatas, por senha (%) | Abaixo das margens imediatas, por altura (%) | Crescimento (ms) |
|---|---|---|---|---|---|---|---|---|
| baseline | 5 | 0 ± 0 | 0.047 ± 0.004 | 0.104 ± 0.007 | 0.023 ± 0.000 | 13.8 ± 8.7 | 0.0 ± 0.0 | 12 ± 1 |
| control | 5 | 0 ± 0 | 0.133 ± 0.019 | 0.349 ± 0.047 | 0.023 ± 0.000 | 3.7 ± 1.4 | 0.0 ± 0.0 | 12 ± 4 |
| channel-d2 | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.000 | 0.023 ± 0.000 | 94.2 ± 5.7 | 64.2 ± 6.7 | 11 ± 0 |
| pente-20-40-n2 | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.000 | 0.023 ± 0.000 | 96.8 ± 1.2 | 83.1 ± 5.7 | 11 ± 1 |
| pente-60-100-n0 | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.000 | 0.023 ± 0.000 | 95.9 ± 1.7 | 14.0 ± 2.9 | 16 ± 0 |
| pente-duplo | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.000 | 0.023 ± 0.000 | 95.5 ± 2.2 | 8.1 ± 4.9 | 13 ± 1 |
| pente-duplo-fechado | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.000 | 0.023 ± 0.000 | 93.2 ± 3.5 | 1.0 ± 1.3 | 14 ± 1 |
| pente-duplo-largo | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.000 | 0.023 ± 0.000 | 95.4 ± 1.5 | 10.9 ± 3.3 | 14 ± 2 |
| pente-largo-B | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.000 | 0.023 ± 0.000 | 95.0 ± 1.8 | 20.5 ± 1.8 | 18 ± 5 |

## Forma do vale

| Modo | Execuções | Isolinhas que cruzam o rio | Leito entalhado nos dois lados (%) | Margem esquerda − leito | Margem direita − leito | Assimetria (esquerda − direita) |
|---|---|---|---|---|---|---|
| baseline | 5 | 1.4 ± 0.9 | 0.0 ± 0.0 | 0.005 ± 0.005 | 0.005 ± 0.004 | 0.001 ± 0.004 |
| control | 5 | 12.0 ± 3.7 | 0.0 ± 0.0 | 0.054 ± 0.004 | -0.043 ± 0.009 | 0.096 ± 0.008 |
| channel-d2 | 5 | 2.0 ± 0.0 | 41.1 ± 7.6 | 0.163 ± 0.008 | 0.067 ± 0.017 | 0.096 ± 0.014 |
| pente-20-40-n2 | 5 | 2.0 ± 0.0 | 90.3 ± 4.4 | 0.177 ± 0.003 | 0.136 ± 0.005 | 0.041 ± 0.007 |
| pente-60-100-n0 | 5 | 2.0 ± 0.0 | 0.9 ± 1.9 | 0.047 ± 0.006 | 0.048 ± 0.005 | -0.001 ± 0.004 |
| pente-duplo | 5 | 2.0 ± 0.0 | 67.6 ± 14.3 | 0.121 ± 0.006 | 0.128 ± 0.017 | -0.007 ± 0.018 |
| pente-duplo-fechado | 5 | 2.0 ± 0.0 | 36.8 ± 12.1 | 0.093 ± 0.006 | 0.109 ± 0.008 | -0.016 ± 0.013 |
| pente-duplo-largo | 5 | 2.0 ± 0.0 | 22.7 ± 6.8 | 0.093 ± 0.009 | 0.082 ± 0.005 | 0.011 ± 0.013 |
| pente-largo-B | 5 | 2.0 ± 0.0 | 0.5 ± 1.2 | 0.046 ± 0.008 | 0.039 ± 0.011 | 0.007 ± 0.017 |

## Perfil transversal: altura média por distância até o rio

| Modo | Execuções | 0–30 m | 30–60 m | 60–100 m | 100–150 m | 150–250 m |
|---|---|---|---|---|---|---|
| baseline | 5 | 0.030 ± 0.002 | 0.044 ± 0.001 | 0.120 ± 0.003 | 0.237 ± 0.010 | 0.394 ± 0.009 |
| control | 5 | 0.212 ± 0.020 | 0.244 ± 0.022 | 0.293 ± 0.013 | 0.344 ± 0.009 | 0.432 ± 0.005 |
| channel-d2 | 5 | 0.154 ± 0.004 | 0.220 ± 0.011 | 0.275 ± 0.007 | 0.335 ± 0.006 | 0.434 ± 0.006 |
| pente-20-40-n2 | 5 | 0.176 ± 0.005 | 0.229 ± 0.004 | 0.266 ± 0.007 | 0.326 ± 0.005 | 0.429 ± 0.006 |
| pente-60-100-n0 | 5 | 0.119 ± 0.005 | 0.117 ± 0.002 | 0.100 ± 0.002 | 0.215 ± 0.006 | 0.396 ± 0.013 |
| pente-duplo | 5 | 0.146 ± 0.008 | 0.183 ± 0.015 | 0.192 ± 0.023 | 0.218 ± 0.014 | 0.390 ± 0.013 |
| pente-duplo-fechado | 5 | 0.120 ± 0.006 | 0.164 ± 0.003 | 0.177 ± 0.006 | 0.211 ± 0.005 | 0.396 ± 0.006 |
| pente-duplo-largo | 5 | 0.132 ± 0.007 | 0.148 ± 0.007 | 0.153 ± 0.020 | 0.213 ± 0.015 | 0.391 ± 0.005 |
| pente-largo-B | 5 | 0.113 ± 0.006 | 0.119 ± 0.002 | 0.103 ± 0.002 | 0.219 ± 0.008 | 0.397 ± 0.006 |

## Efeito do rio em relação ao controle (mesmas sementes)

Rebaixamento: positivo = corredor mais baixo que no controle. Assimetria extra: diferença média assinada entre margens no modo menos a do controle; perto de 0 indica pouca mudança dessa média, sem garantir ausência de paredes locais.

| Modo | Rebaixamento do corredor 0–60 m | Assimetria extra |
|---|---|---|
| baseline | +0.191 ± 0.021 | -0.096 ± 0.009 |
| channel-d2 | +0.041 ± 0.017 | -0.000 ± 0.020 |
| pente-20-40-n2 | +0.026 ± 0.018 | -0.055 ± 0.013 |
| pente-60-100-n0 | +0.110 ± 0.022 | -0.098 ± 0.009 |
| pente-duplo | +0.063 ± 0.026 | -0.104 ± 0.025 |
| pente-duplo-fechado | +0.086 ± 0.018 | -0.112 ± 0.018 |
| pente-duplo-largo | +0.088 ± 0.021 | -0.085 ± 0.010 |
| pente-largo-B | +0.112 ± 0.020 | -0.089 ± 0.016 |
