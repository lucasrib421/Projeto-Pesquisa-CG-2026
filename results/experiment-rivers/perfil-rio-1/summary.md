# Resumo do experimento do rio

Média ± desvio padrão entre sementes. Alturas normalizadas em [0, 1] (uma caixa do histograma ≈ 0,09).

| Modo | Execuções | Nós sem vizinho mais baixo | Erro médio no leito | Erro máximo no leito | Piso de quantização | Abaixo das margens imediatas, por senha (%) | Abaixo das margens imediatas, por altura (%) | Crescimento (ms) |
|---|---|---|---|---|---|---|---|---|
| baseline | 5 | 0 ± 0 | 0.047 ± 0.002 | 0.104 ± 0.005 | 0.023 ± 0.001 | 13.7 ± 2.1 | 0.0 ± 0.0 | 11 ± 1 |
| control | 5 | 0 ± 0 | 0.103 ± 0.009 | 0.326 ± 0.038 | 0.023 ± 0.001 | 6.4 ± 2.0 | 0.4 ± 0.8 | 10 ± 1 |
| channel-d2 | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.000 | 0.023 ± 0.001 | 83.2 ± 4.2 | 43.2 ± 7.9 | 11 ± 1 |
| pente-20-40-n2 | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.000 | 0.023 ± 0.001 | 94.8 ± 1.8 | 78.0 ± 15.4 | 10 ± 1 |
| pente-60-100-n0 | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.000 | 0.023 ± 0.001 | 92.5 ± 4.9 | 16.5 ± 8.4 | 16 ± 0 |
| pente-duplo | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.000 | 0.023 ± 0.001 | 91.5 ± 2.5 | 11.4 ± 6.5 | 12 ± 1 |
| pente-duplo-fechado | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.000 | 0.023 ± 0.001 | 92.4 ± 2.0 | 1.6 ± 2.5 | 11 ± 0 |
| pente-duplo-largo | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.000 | 0.023 ± 0.001 | 92.1 ± 3.8 | 14.0 ± 3.5 | 14 ± 2 |
| pente-largo-B | 5 | 0 ± 0 | 0.023 ± 0.001 | 0.044 ± 0.000 | 0.023 ± 0.001 | 88.6 ± 5.4 | 17.2 ± 4.8 | 15 ± 1 |

## Forma do vale

| Modo | Execuções | Isolinhas que cruzam o rio | Leito entalhado nos dois lados (%) | Margem esquerda − leito | Margem direita − leito | Assimetria (esquerda − direita) |
|---|---|---|---|---|---|---|
| baseline | 5 | 1.4 ± 0.9 | 0.0 ± 0.0 | 0.004 ± 0.003 | 0.007 ± 0.004 | -0.003 ± 0.006 |
| control | 5 | 13.2 ± 3.6 | 0.0 ± 0.0 | -0.040 ± 0.014 | 0.054 ± 0.004 | -0.094 ± 0.014 |
| channel-d2 | 5 | 2.0 ± 0.0 | 28.0 ± 7.2 | 0.036 ± 0.006 | 0.157 ± 0.010 | -0.121 ± 0.010 |
| pente-20-40-n2 | 5 | 2.0 ± 0.0 | 89.4 ± 6.3 | 0.142 ± 0.008 | 0.178 ± 0.002 | -0.036 ± 0.008 |
| pente-60-100-n0 | 5 | 2.0 ± 0.0 | 0.8 ± 1.7 | 0.029 ± 0.014 | 0.050 ± 0.008 | -0.021 ± 0.015 |
| pente-duplo | 5 | 2.0 ± 0.0 | 63.2 ± 17.4 | 0.122 ± 0.026 | 0.129 ± 0.011 | -0.007 ± 0.034 |
| pente-duplo-fechado | 5 | 2.0 ± 0.0 | 35.5 ± 13.5 | 0.096 ± 0.017 | 0.099 ± 0.013 | -0.003 ± 0.017 |
| pente-duplo-largo | 5 | 2.0 ± 0.0 | 27.8 ± 7.9 | 0.086 ± 0.010 | 0.094 ± 0.008 | -0.008 ± 0.013 |
| pente-largo-B | 5 | 2.0 ± 0.0 | 0.4 ± 0.9 | 0.026 ± 0.010 | 0.036 ± 0.007 | -0.011 ± 0.015 |

## Perfil transversal: altura média por distância até o rio

| Modo | Execuções | 0–30 m | 30–60 m | 60–100 m | 100–150 m | 150–250 m |
|---|---|---|---|---|---|---|
| baseline | 5 | 0.029 ± 0.002 | 0.048 ± 0.002 | 0.130 ± 0.005 | 0.238 ± 0.006 | 0.390 ± 0.006 |
| control | 5 | 0.174 ± 0.012 | 0.225 ± 0.012 | 0.279 ± 0.008 | 0.345 ± 0.010 | 0.425 ± 0.007 |
| channel-d2 | 5 | 0.140 ± 0.006 | 0.214 ± 0.008 | 0.276 ± 0.012 | 0.348 ± 0.009 | 0.438 ± 0.005 |
| pente-20-40-n2 | 5 | 0.176 ± 0.003 | 0.234 ± 0.006 | 0.264 ± 0.009 | 0.336 ± 0.012 | 0.429 ± 0.014 |
| pente-60-100-n0 | 5 | 0.118 ± 0.005 | 0.120 ± 0.007 | 0.101 ± 0.004 | 0.220 ± 0.010 | 0.393 ± 0.008 |
| pente-duplo | 5 | 0.145 ± 0.004 | 0.189 ± 0.012 | 0.188 ± 0.029 | 0.237 ± 0.014 | 0.390 ± 0.005 |
| pente-duplo-fechado | 5 | 0.119 ± 0.005 | 0.170 ± 0.007 | 0.187 ± 0.015 | 0.235 ± 0.015 | 0.392 ± 0.005 |
| pente-duplo-largo | 5 | 0.134 ± 0.002 | 0.155 ± 0.009 | 0.149 ± 0.021 | 0.225 ± 0.017 | 0.388 ± 0.004 |
| pente-largo-B | 5 | 0.108 ± 0.004 | 0.113 ± 0.004 | 0.101 ± 0.004 | 0.224 ± 0.008 | 0.390 ± 0.006 |

## Efeito do rio em relação ao controle (mesmas sementes)

Rebaixamento: positivo = corredor mais baixo que no controle. Assimetria extra: diferença média assinada entre margens no modo menos a do controle; perto de 0 indica pouca mudança dessa média, sem garantir ausência de paredes locais.

| Modo | Rebaixamento do corredor 0–60 m | Assimetria extra |
|---|---|---|
| baseline | +0.161 ± 0.012 | +0.091 ± 0.019 |
| channel-d2 | +0.022 ± 0.017 | -0.027 ± 0.011 |
| pente-20-40-n2 | -0.006 ± 0.011 | +0.059 ± 0.011 |
| pente-60-100-n0 | +0.081 ± 0.010 | +0.073 ± 0.025 |
| pente-duplo | +0.032 ± 0.013 | +0.087 ± 0.029 |
| pente-duplo-fechado | +0.054 ± 0.012 | +0.091 ± 0.019 |
| pente-duplo-largo | +0.055 ± 0.013 | +0.086 ± 0.006 |
| pente-largo-B | +0.089 ± 0.013 | +0.084 ± 0.020 |
