# Resumo do experimento do rio

Média ± desvio padrão entre sementes. Alturas normalizadas em [0, 1] (uma caixa do histograma ≈ 0,09).

| Modo | Execuções | Nós sem vizinho mais baixo | Erro médio no leito | Erro máximo no leito | Piso de quantização | Abaixo das margens imediatas, por senha (%) | Abaixo das margens imediatas, por altura (%) | Crescimento (ms) |
|---|---|---|---|---|---|---|---|---|
| baseline | 5 | 0 ± 0 | 0.046 ± 0.004 | 0.103 ± 0.007 | 0.024 ± 0.001 | 18.4 ± 6.7 | 0.8 ± 1.1 | 11 ± 1 |
| control | 5 | 0 ± 0 | 0.231 ± 0.012 | 0.399 ± 0.038 | 0.024 ± 0.001 | 7.7 ± 3.6 | 0.0 ± 0.0 | 11 ± 1 |
| channel-d2 | 5 | 0 ± 0 | 0.024 ± 0.001 | 0.045 ± 0.000 | 0.024 ± 0.001 | 97.6 ± 0.9 | 86.5 ± 3.2 | 11 ± 1 |
| pente-60-100-n0 | 5 | 0 ± 0 | 0.024 ± 0.001 | 0.045 ± 0.000 | 0.024 ± 0.001 | 97.6 ± 0.9 | 27.2 ± 8.1 | 16 ± 1 |
| pente-duplo | 5 | 0 ± 0 | 0.024 ± 0.001 | 0.045 ± 0.000 | 0.024 ± 0.001 | 97.2 ± 1.0 | 18.6 ± 4.3 | 14 ± 1 |
| pente-duplo-fechado | 5 | 0 ± 0 | 0.024 ± 0.001 | 0.045 ± 0.000 | 0.024 ± 0.001 | 95.0 ± 2.2 | 2.4 ± 2.5 | 14 ± 2 |
| pente-duplo-largo | 5 | 0 ± 0 | 0.024 ± 0.001 | 0.045 ± 0.000 | 0.024 ± 0.001 | 96.8 ± 1.1 | 20.9 ± 5.1 | 15 ± 0 |
| pente-largo-B | 5 | 0 ± 0 | 0.024 ± 0.001 | 0.045 ± 0.000 | 0.024 ± 0.001 | 96.8 ± 1.1 | 23.2 ± 3.5 | 16 ± 0 |

## Forma do vale

| Modo | Execuções | Isolinhas que cruzam o rio | Leito entalhado nos dois lados (%) | Margem esquerda − leito | Margem direita − leito | Assimetria (esquerda − direita) |
|---|---|---|---|---|---|---|
| baseline | 5 | 1.4 ± 0.9 | 0.0 ± 0.0 | 0.009 ± 0.005 | 0.004 ± 0.002 | 0.005 ± 0.004 |
| control | 5 | 11.8 ± 2.5 | 0.4 ± 0.9 | 0.038 ± 0.007 | -0.032 ± 0.011 | 0.070 ± 0.015 |
| channel-d2 | 5 | 2.0 ± 0.0 | 85.0 ± 3.9 | 0.177 ± 0.006 | 0.155 ± 0.014 | 0.022 ± 0.017 |
| pente-60-100-n0 | 5 | 2.0 ± 0.0 | 7.3 ± 8.6 | 0.053 ± 0.008 | 0.076 ± 0.011 | -0.023 ± 0.009 |
| pente-duplo | 5 | 2.0 ± 0.0 | 64.3 ± 12.2 | 0.113 ± 0.010 | 0.141 ± 0.016 | -0.028 ± 0.020 |
| pente-duplo-fechado | 5 | 2.0 ± 0.0 | 48.5 ± 8.0 | 0.091 ± 0.008 | 0.124 ± 0.012 | -0.033 ± 0.015 |
| pente-duplo-largo | 5 | 2.0 ± 0.0 | 25.4 ± 7.2 | 0.092 ± 0.007 | 0.088 ± 0.008 | 0.004 ± 0.015 |
| pente-largo-B | 5 | 2.0 ± 0.0 | 2.9 ± 2.8 | 0.052 ± 0.006 | 0.045 ± 0.006 | 0.006 ± 0.010 |

## Perfil transversal: altura média por distância até o rio

| Modo | Execuções | 0–30 m | 30–60 m | 60–100 m | 100–150 m | 150–250 m |
|---|---|---|---|---|---|---|
| baseline | 5 | 0.034 ± 0.003 | 0.048 ± 0.002 | 0.135 ± 0.004 | 0.252 ± 0.004 | 0.371 ± 0.005 |
| control | 5 | 0.309 ± 0.011 | 0.321 ± 0.011 | 0.328 ± 0.011 | 0.339 ± 0.010 | 0.346 ± 0.005 |
| channel-d2 | 5 | 0.177 ± 0.004 | 0.265 ± 0.008 | 0.300 ± 0.006 | 0.315 ± 0.005 | 0.340 ± 0.006 |
| pente-60-100-n0 | 5 | 0.134 ± 0.007 | 0.127 ± 0.005 | 0.094 ± 0.002 | 0.221 ± 0.008 | 0.359 ± 0.007 |
| pente-duplo | 5 | 0.155 ± 0.005 | 0.187 ± 0.013 | 0.181 ± 0.017 | 0.225 ± 0.007 | 0.343 ± 0.008 |
| pente-duplo-fechado | 5 | 0.129 ± 0.005 | 0.178 ± 0.010 | 0.187 ± 0.017 | 0.231 ± 0.012 | 0.343 ± 0.008 |
| pente-duplo-largo | 5 | 0.139 ± 0.003 | 0.150 ± 0.009 | 0.144 ± 0.017 | 0.232 ± 0.008 | 0.354 ± 0.004 |
| pente-largo-B | 5 | 0.118 ± 0.003 | 0.121 ± 0.005 | 0.100 ± 0.003 | 0.231 ± 0.003 | 0.364 ± 0.004 |

## Efeito do rio em relação ao controle (mesmas sementes)

Rebaixamento: positivo = corredor mais baixo que no controle. Assimetria extra: diferença média assinada entre margens no modo menos a do controle; perto de 0 indica pouca mudança dessa média, sem garantir ausência de paredes locais.

| Modo | Rebaixamento do corredor 0–60 m | Assimetria extra |
|---|---|---|
| baseline | +0.274 ± 0.009 | -0.065 ± 0.018 |
| channel-d2 | +0.094 ± 0.013 | -0.048 ± 0.029 |
| pente-60-100-n0 | +0.184 ± 0.013 | -0.093 ± 0.018 |
| pente-duplo | +0.144 ± 0.010 | -0.098 ± 0.021 |
| pente-duplo-fechado | +0.161 ± 0.014 | -0.103 ± 0.020 |
| pente-duplo-largo | +0.170 ± 0.012 | -0.066 ± 0.016 |
| pente-largo-B | +0.195 ± 0.013 | -0.064 ± 0.015 |
