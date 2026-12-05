# Formato dos dados

O que entra no programa e o que cada execução grava. Serve para quem quer analisar os resultados.

Fontes: `contours/AppIso/AppIso/Source/river-experiment.cpp`, `field-export.cpp` e `scripts/field_data.py`.

## Entradas

### Traçado do rio (CSV)

```
# comentários começam com #
x,y,elevation
31.7,128.4,0.0000
31.7,108.9,0.0048
```

| Coluna | Significado | Faixa válida |
|---|---|---|
| `x`, `y` | Posição em metros no domínio `Box2(500)` | −500 a 500 |
| `elevation` | Cota-alvo normalizada do leito | 0 a 1 |

Os pontos vão da **foz para a nascente**, e a cota não pode descer nesse sentido. Um perfil que desce é recusado, a menos que se use `--repair-profile`, que eleva os pontos pelo máximo acumulado.

Os arquivos ficam em `experiments/`. O segundo traçado (`confirm/`) e os rios sintéticos (`rivers/`) têm mapa P próprio e um `manifest.json` com os hashes.

## Onde ficam os resultados

```
results/<experimento>/perfil-<nome>/<condição>/seed-<n>/
```

Exemplo: `results/experiment-delay/perfil-baixo/channel-d2/seed-239/`. A pasta `results/summary/` guarda as tabelas consolidadas.

| Arquivo | Conteúdo | Observação |
|---|---|---|
| `nodes.csv` | Um nó do grafo por linha | |
| `edges.csv` | Arestas do grafo (`a,b`), cada uma uma vez | `a` e `b` são `id` de `nodes.csv` |
| `run_info.txt` | Parâmetros e contagens, em linhas `chave=valor` | |
| `run_status.txt` | Estado da tentativa | Ausente em execuções antigas |
| `isos.svg` | Isolinhas | |
| `proba.png` | Mapa de probabilidade P usado | |
| `terrain.png` | Terreno interpolado, 16 bits | |
| `field.json` | Metadados do terreno numérico | Nem toda execução tem |
| `field.bin` | Alturas do terreno interpolado | Não versionado |
| `domain.bin` | Máscara de terra | Não versionado |
| `drainage.svg`, `drainage-field.svg` | Mapas de drenagem no grafo e no terreno | Gerados pela análise |
| `run.log` | Saída do programa | |

## `nodes.csv`

Execuções mais antigas não têm as colunas `height_original` e `band`. Leia as colunas pelo nome, não pela posição.

| Coluna | Significado |
|---|---|
| `id` | Índice do nó, a partir de 0 |
| `x`, `y` | Posição em metros |
| `p` | Valor do mapa de probabilidade no nó |
| `coast` | 1 se o nó é de borda (costa) |
| `river_index` | Posição no leito, da foz (0) para a nascente; −1 fora do rio |
| `target_elevation` | Cota-alvo do leito; vazio fora do rio |
| `rank` | Ordem de chegada no crescimento (a "senha"), de 0 a n−1 |
| `height` | Altura final, normalizada |
| `height_original` | Altura antes da suavização de margens; só difere de `height` com `--bank-width` |
| `band` | 0 comum, 1 faixa, 2 corredor. A coluna **só existe** em execuções com `--seed-band` |

## `run_info.txt`

| Chave | Significado |
|---|---|
| `mode` | `baseline`, `control`, `reserve`, `passive` ou `channel` |
| `seed` | Semente aleatória |
| `river_file`, `probability_file` | Entradas usadas |
| `profile_policy` | `strict` ou `explicit-repair` |
| `nodes` | Número de nós; **varia com a semente** |
| `poisson_radius` | Raio da amostragem de Poisson, em metros |
| `spread_delay_levels` | Atraso `D` em níveis; −1 = nunca espalha (só tem efeito no modo `channel`) |
| `spread_delay_ranks` | `Δ = arredondar(D · n / 12)`; −1 = nunca |
| `seed_bands` | Todas as faixas, separadas por `;`, na ordem de valores do `--seed-band` |
| `band_inner_m`, `band_outer_m`, `band_offset_bins`, `band_spacing_m` | Só a **primeira** faixa; use `seed_bands` |
| `band_nodes`, `corridor_nodes` | Nós semeados como faixa e como corredor |
| `band_unreached` | Nós marcados que não receberam alvo e não foram semeados |
| `band_max_target_shift` | Maior diferença, em senhas, entre o alvo atribuído e o desejado |
| `river_points`, `river_nodes` | Pontos do CSV e nós do grafo no leito |
| `river_points_raised_D2` | Pontos elevados para o perfil não descer |
| `river_gaps_D4` | Lacunas na projeção do traçado sobre o grafo |
| `max_projection_distance`, `max_projection_allowed` | Maior distância do traçado ao nó escolhido e o limite (3 raios) |
| `seeds_activated_on_target` | Sementes ativadas na senha-alvo |
| `seeds_already_assigned` | Sementes que o crescimento já tinha alcançado |
| `seeds_forced_early` | Sementes liberadas antes porque a frente esvaziou |
| `bank_*`, `ms_bank_adaptation` | Protótipo de suavização das margens (desligado por padrão) |
| `ms_graph`, `ms_growth`, `ms_isolines` | Tempos em milissegundos |
| `histogram_keys`, `histogram_counts` | Alturas dos níveis e contagens do histograma, separadas por `;` |

**Atenção:** em `river_points_raised_D2` e `river_gaps_D4`, `D2` e `D4` são os nomes das [decisões de implementação](../README.md#decisões-de-implementação-provisórias), não valores de atraso.

## `run_status.txt`

| Valor | Significado |
|---|---|
| `running` | Em andamento ou interrompida |
| `complete` | Arquivos exportados por inteiro. Não atesta qualidade nem drenagem |
| `invalid` | Falha na execução ou na exportação |
| `incompatible` | A suavização de margens foi recusada |

## Terreno numérico: `field.bin`, `field.json`, `domain.bin`

- `field.bin`: grade de 512 × 512 valores `float64` *little-endian*. O índice é `j * nx + i` (`i` rápido).
- A amostra `(i, j)` está em `x = x0 + i·dx`, `y = y0 + j·dy`, com a caixa dada em `box`. No PNG, a linha é `ny − 1 − j`.
- `domain.bin`: um byte por amostra, na mesma ordem; 1 = terra, 0 = mar.
- `field.json`: dimensões, caixa, faixas de altura e hashes SHA-256 dos dois binários.

Os valores de `field.bin` estão em unidades do editor, não em metros de altitude. Para a escala normalizada dos nós, use a conversão linear de `display_isoline_range` para `source_isoline_range`.

```python
import sys
sys.path.insert(0, "scripts")
from field_data import FieldData

campo = FieldData("results/experiment-delay/perfil-baixo/channel-d2/seed-239")
print(campo.sample(31.7, 128.4))   # altura normalizada na foz do traçado original
```

Os binários não vêm no clone. Num clone novo, `python3 scripts/export_fields.py` os recria, rodando as execuções de novo (exige o programa compilado).

## Conferir uma execução

```bash
python3 scripts/field_data.py <pasta-da-execução>   # exige field.bin; confere tamanho e hash
mise run validate results/experiment-delay          # integridade do grafo e das senhas
```
