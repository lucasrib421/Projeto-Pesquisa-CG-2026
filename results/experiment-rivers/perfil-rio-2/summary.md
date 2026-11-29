# Resumo do experimento do rio

Média ± desvio padrão entre sementes. Alturas normalizadas em [0, 1] (uma caixa do histograma ≈ 0,09).

| Modo | Execuções | Nós sem vizinho mais baixo | Erro médio no leito | Erro máximo no leito | Piso de quantização | Abaixo das margens imediatas, por senha (%) | Abaixo das margens imediatas, por altura (%) | Crescimento (ms) |
|---|---|---|---|---|---|---|---|---|
| baseline | 5 | 0 ± 0 | 0.072 ± 0.002 | 0.146 ± 0.002 | 0.023 ± 0.000 | 14.0 ± 9.6 | 0.0 ± 0.0 | 12 ± 0 |
| control | 5 | 0 ± 0 | 0.159 ± 0.026 | 0.338 ± 0.036 | 0.023 ± 0.000 | 7.7 ± 5.2 | 0.6 ± 1.4 | 10 ± 0 |
| channel-d2 | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.001 | 0.023 ± 0.000 | 92.7 ± 2.7 | 80.4 ± 2.8 | 11 ± 0 |
| pente-20-40-n2 | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.001 | 0.023 ± 0.000 | 92.7 ± 2.7 | 76.3 ± 16.6 | 11 ± 2 |
| pente-60-100-n0 | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.001 | 0.023 ± 0.000 | 88.3 ± 4.8 | 13.3 ± 4.0 | 12 ± 0 |
| pente-duplo | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.001 | 0.023 ± 0.000 | 84.2 ± 6.7 | 8.5 ± 8.2 | 11 ± 1 |
| pente-duplo-fechado | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.001 | 0.023 ± 0.000 | 89.0 ± 1.3 | 0.0 ± 0.0 | 11 ± 0 |
| pente-duplo-largo | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.001 | 0.023 ± 0.000 | 86.1 ± 6.1 | 9.7 ± 7.1 | 11 ± 0 |
| pente-largo-B | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.044 ± 0.001 | 0.023 ± 0.000 | 82.5 ± 3.4 | 4.1 ± 3.5 | 12 ± 0 |

## Forma do vale

| Modo | Execuções | Isolinhas que cruzam o rio | Leito entalhado nos dois lados (%) | Margem esquerda − leito | Margem direita − leito | Assimetria (esquerda − direita) |
|---|---|---|---|---|---|---|
| baseline | 5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.002 ± 0.001 | 0.004 ± 0.002 | -0.002 ± 0.002 |
| control | 5 | 8.8 ± 1.5 | 0.0 ± 0.0 | -0.011 ± 0.018 | 0.028 ± 0.022 | -0.039 ± 0.038 |
| channel-d2 | 5 | 2.0 ± 0.0 | 64.4 ± 5.3 | 0.119 ± 0.012 | 0.151 ± 0.013 | -0.032 ± 0.011 |
| pente-20-40-n2 | 5 | 2.0 ± 0.0 | 97.4 ± 4.2 | 0.159 ± 0.010 | 0.174 ± 0.009 | -0.015 ± 0.013 |
| pente-60-100-n0 | 5 | 2.0 ± 0.0 | 0.0 ± 0.0 | 0.028 ± 0.015 | 0.022 ± 0.014 | 0.006 ± 0.018 |
| pente-duplo | 5 | 2.0 ± 0.0 | 69.8 ± 20.2 | 0.127 ± 0.012 | 0.126 ± 0.022 | 0.000 ± 0.013 |
| pente-duplo-fechado | 5 | 2.0 ± 0.0 | 34.3 ± 15.2 | 0.101 ± 0.018 | 0.099 ± 0.014 | 0.002 ± 0.023 |
| pente-duplo-largo | 5 | 2.0 ± 0.0 | 20.6 ± 6.9 | 0.097 ± 0.013 | 0.075 ± 0.014 | 0.022 ± 0.015 |
| pente-largo-B | 5 | 2.0 ± 0.0 | 0.0 ± 0.0 | 0.025 ± 0.007 | 0.004 ± 0.005 | 0.021 ± 0.010 |

## Perfil transversal: altura média por distância até o rio

| Modo | Execuções | 0–30 m | 30–60 m | 60–100 m | 100–150 m | 150–250 m |
|---|---|---|---|---|---|---|
| baseline | 5 | 0.001 ± 0.001 | 0.016 ± 0.003 | 0.088 ± 0.004 | 0.183 ± 0.005 | 0.324 ± 0.004 |
| control | 5 | 0.249 ± 0.027 | 0.271 ± 0.017 | 0.303 ± 0.012 | 0.326 ± 0.007 | 0.364 ± 0.005 |
| channel-d2 | 5 | 0.161 ± 0.007 | 0.229 ± 0.011 | 0.267 ± 0.021 | 0.300 ± 0.013 | 0.357 ± 0.007 |
| pente-20-40-n2 | 5 | 0.182 ± 0.007 | 0.237 ± 0.010 | 0.259 ± 0.009 | 0.301 ± 0.017 | 0.354 ± 0.014 |
| pente-60-100-n0 | 5 | 0.104 ± 0.006 | 0.103 ± 0.011 | 0.102 ± 0.012 | 0.173 ± 0.011 | 0.319 ± 0.004 |
| pente-duplo | 5 | 0.148 ± 0.012 | 0.188 ± 0.029 | 0.207 ± 0.034 | 0.218 ± 0.023 | 0.325 ± 0.012 |
| pente-duplo-fechado | 5 | 0.120 ± 0.014 | 0.165 ± 0.016 | 0.182 ± 0.012 | 0.192 ± 0.012 | 0.317 ± 0.010 |
| pente-duplo-largo | 5 | 0.136 ± 0.010 | 0.138 ± 0.014 | 0.151 ± 0.022 | 0.182 ± 0.011 | 0.319 ± 0.005 |
| pente-largo-B | 5 | 0.092 ± 0.002 | 0.096 ± 0.003 | 0.098 ± 0.003 | 0.173 ± 0.004 | 0.320 ± 0.003 |

## Efeito do rio em relação ao controle (mesmas sementes)

Rebaixamento: positivo = corredor mais baixo que no controle. Assimetria extra: diferença média assinada entre margens no modo menos a do controle; perto de 0 indica pouca mudança dessa média, sem garantir ausência de paredes locais.

| Modo | Rebaixamento do corredor 0–60 m | Assimetria extra |
|---|---|---|
| baseline | +0.251 ± 0.022 | +0.037 ± 0.040 |
| channel-d2 | +0.065 ± 0.026 | +0.008 ± 0.048 |
| pente-20-40-n2 | +0.051 ± 0.022 | +0.025 ± 0.032 |
| pente-60-100-n0 | +0.156 ± 0.021 | +0.045 ± 0.027 |
| pente-duplo | +0.092 ± 0.035 | +0.040 ± 0.039 |
| pente-duplo-fechado | +0.118 ± 0.035 | +0.041 ± 0.026 |
| pente-duplo-largo | +0.123 ± 0.025 | +0.061 ± 0.050 |
| pente-largo-B | +0.166 ± 0.024 | +0.061 ± 0.045 |
