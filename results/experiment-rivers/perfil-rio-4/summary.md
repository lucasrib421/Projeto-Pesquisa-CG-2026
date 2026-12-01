# Resumo do experimento do rio

Média ± desvio padrão entre sementes. Alturas normalizadas em [0, 1] (uma caixa do histograma ≈ 0,09).

| Modo | Execuções | Nós sem vizinho mais baixo | Erro médio no leito | Erro máximo no leito | Piso de quantização | Abaixo das margens imediatas, por senha (%) | Abaixo das margens imediatas, por altura (%) | Crescimento (ms) |
|---|---|---|---|---|---|---|---|---|
| baseline | 5 | 0 ± 0 | 0.074 ± 0.003 | 0.146 ± 0.002 | 0.023 ± 0.000 | 16.4 ± 10.1 | 0.0 ± 0.0 | 12 ± 0 |
| control | 5 | 0 ± 0 | 0.168 ± 0.023 | 0.350 ± 0.050 | 0.023 ± 0.000 | 5.9 ± 4.0 | 0.7 ± 1.5 | 10 ± 1 |
| channel-d2 | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.043 ± 0.001 | 0.023 ± 0.000 | 92.2 ± 3.3 | 77.4 ± 6.0 | 11 ± 1 |
| pente-20-40-n2 | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.043 ± 0.001 | 0.023 ± 0.000 | 92.2 ± 3.3 | 72.0 ± 7.4 | 11 ± 1 |
| pente-60-100-n0 | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.043 ± 0.001 | 0.023 ± 0.000 | 84.6 ± 4.9 | 10.2 ± 8.1 | 13 ± 1 |
| pente-duplo | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.043 ± 0.001 | 0.023 ± 0.000 | 84.7 ± 5.7 | 6.4 ± 10.6 | 11 ± 1 |
| pente-duplo-fechado | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.043 ± 0.001 | 0.023 ± 0.000 | 82.5 ± 4.8 | 0.8 ± 1.9 | 11 ± 0 |
| pente-duplo-largo | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.043 ± 0.001 | 0.023 ± 0.000 | 80.5 ± 9.8 | 3.0 ± 3.0 | 12 ± 0 |
| pente-largo-B | 5 | 0 ± 0 | 0.023 ± 0.000 | 0.043 ± 0.001 | 0.023 ± 0.000 | 80.7 ± 8.9 | 0.0 ± 0.0 | 12 ± 0 |

## Forma do vale

| Modo | Execuções | Isolinhas que cruzam o rio | Leito entalhado nos dois lados (%) | Margem esquerda − leito | Margem direita − leito | Assimetria (esquerda − direita) |
|---|---|---|---|---|---|---|
| baseline | 5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.002 ± 0.001 | 0.001 ± 0.001 | 0.001 ± 0.001 |
| control | 5 | 6.8 ± 2.0 | 0.0 ± 0.0 | 0.025 ± 0.010 | -0.010 ± 0.012 | 0.035 ± 0.012 |
| channel-d2 | 5 | 2.0 ± 0.0 | 62.3 ± 11.6 | 0.132 ± 0.011 | 0.115 ± 0.015 | 0.017 ± 0.018 |
| pente-20-40-n2 | 5 | 2.0 ± 0.0 | 97.0 ± 3.0 | 0.166 ± 0.004 | 0.161 ± 0.008 | 0.005 ± 0.008 |
| pente-60-100-n0 | 5 | 2.0 ± 0.0 | 0.0 ± 0.0 | 0.017 ± 0.021 | 0.025 ± 0.015 | -0.008 ± 0.027 |
| pente-duplo | 5 | 2.0 ± 0.0 | 70.0 ± 24.7 | 0.131 ± 0.041 | 0.128 ± 0.012 | 0.003 ± 0.047 |
| pente-duplo-fechado | 5 | 2.0 ± 0.0 | 52.8 ± 25.2 | 0.126 ± 0.028 | 0.102 ± 0.012 | 0.024 ± 0.024 |
| pente-duplo-largo | 5 | 2.0 ± 0.0 | 15.3 ± 11.6 | 0.070 ± 0.016 | 0.090 ± 0.014 | -0.020 ± 0.018 |
| pente-largo-B | 5 | 2.0 ± 0.0 | 0.0 ± 0.0 | -0.000 ± 0.006 | 0.018 ± 0.007 | -0.018 ± 0.012 |

## Perfil transversal: altura média por distância até o rio

| Modo | Execuções | 0–30 m | 30–60 m | 60–100 m | 100–150 m | 150–250 m |
|---|---|---|---|---|---|---|
| baseline | 5 | 0.001 ± 0.000 | 0.008 ± 0.003 | 0.085 ± 0.005 | 0.178 ± 0.004 | 0.311 ± 0.006 |
| control | 5 | 0.254 ± 0.016 | 0.291 ± 0.016 | 0.308 ± 0.017 | 0.327 ± 0.019 | 0.368 ± 0.006 |
| channel-d2 | 5 | 0.157 ± 0.009 | 0.228 ± 0.010 | 0.273 ± 0.011 | 0.314 ± 0.013 | 0.366 ± 0.009 |
| pente-20-40-n2 | 5 | 0.177 ± 0.004 | 0.245 ± 0.004 | 0.265 ± 0.017 | 0.307 ± 0.015 | 0.363 ± 0.006 |
| pente-60-100-n0 | 5 | 0.096 ± 0.011 | 0.105 ± 0.012 | 0.113 ± 0.009 | 0.183 ± 0.012 | 0.316 ± 0.004 |
| pente-duplo | 5 | 0.143 ± 0.011 | 0.194 ± 0.033 | 0.203 ± 0.069 | 0.213 ± 0.041 | 0.327 ± 0.012 |
| pente-duplo-fechado | 5 | 0.126 ± 0.010 | 0.192 ± 0.025 | 0.208 ± 0.024 | 0.209 ± 0.021 | 0.318 ± 0.017 |
| pente-duplo-largo | 5 | 0.127 ± 0.006 | 0.141 ± 0.013 | 0.156 ± 0.021 | 0.192 ± 0.011 | 0.314 ± 0.004 |
| pente-largo-B | 5 | 0.087 ± 0.006 | 0.096 ± 0.003 | 0.104 ± 0.004 | 0.166 ± 0.010 | 0.312 ± 0.007 |

## Efeito do rio em relação ao controle (mesmas sementes)

Rebaixamento: positivo = corredor mais baixo que no controle. Assimetria extra: diferença média assinada entre margens no modo menos a do controle; perto de 0 indica pouca mudança dessa média, sem garantir ausência de paredes locais.

| Modo | Rebaixamento do corredor 0–60 m | Assimetria extra |
|---|---|---|
| baseline | +0.268 ± 0.015 | -0.035 ± 0.012 |
| channel-d2 | +0.080 ± 0.019 | -0.018 ± 0.012 |
| pente-20-40-n2 | +0.062 ± 0.014 | -0.030 ± 0.012 |
| pente-60-100-n0 | +0.172 ± 0.016 | -0.043 ± 0.034 |
| pente-duplo | +0.104 ± 0.028 | -0.032 ± 0.053 |
| pente-duplo-fechado | +0.113 ± 0.022 | -0.011 ± 0.033 |
| pente-duplo-largo | +0.138 ± 0.013 | -0.056 ± 0.015 |
| pente-largo-B | +0.181 ± 0.013 | -0.053 ± 0.020 |
