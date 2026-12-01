#!/usr/bin/env bash
# Análise completa a partir dos resultados já existentes em results/ (não roda o programa).
# Refaz, nesta ordem: métricas de forma e drenagem de cada perfil, páginas interativas dos
# experimentos, tabela consolidada por perfil, arquivos do artigo e a página de resultados.
# Os scripts dos experimentos chamam este no final; ele também pode ser rodado sozinho.
# Uso: bash scripts/analysis.sh
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
S="$REPO_DIR/scripts"
RIVER_CSV="$REPO_DIR/experiments/river-fig11-perfil-alto.csv"  # traçado desenhado nas páginas

profiles=()
for exp in experiment-river experiment-delay experiment-band experiment-confirm; do
    root="$REPO_DIR/results/$exp"
    [ -d "$root" ] || continue
    for dir in "$root"/perfil-*/; do
        dir="${dir%/}"
        ls "$dir"/*/seed-*/nodes.csv > /dev/null 2>&1 || continue
        echo "=== $exp/$(basename "$dir"): métricas e drenagem"
        python3 "$S/metrics.py" "$dir" > /dev/null
        python3 "$S/drainage.py" "$dir" > /dev/null
        profiles+=("$(basename "$dir" | sed 's/^perfil-//')")
    done
    trace="$RIVER_CSV"
    [ "$exp" = experiment-confirm ] && trace="$REPO_DIR/experiments/confirm/perfil-baixo.csv"  # segundo traçado
    python3 "$S/compare_page.py" "$root" "$trace" > /dev/null
done

for p in $(printf '%s\n' "${profiles[@]}" | sort -u); do
    echo "=== tabela consolidada: perfil $p"
    python3 "$S/summary.py" "$p" > /dev/null
done
# Experimento 4: segundo traçado, com a própria referência (não se mistura às tabelas acima)
if ls "$REPO_DIR"/results/experiment-confirm/perfil-baixo/*/seed-*/nodes.csv > /dev/null 2>&1; then
    echo "=== tabela consolidada: segundo traçado"
    python3 "$S/summary.py" baixo experiment-confirm > /dev/null
fi

# Experimento 6: rios gerados por regra; cada rio tem a própria referência e o próprio traçado
rivers=()
for dir in "$REPO_DIR"/results/experiment-rivers/perfil-rio-*/; do
    [ -d "$dir" ] || continue
    dir="${dir%/}"
    ls "$dir"/*/seed-*/nodes.csv > /dev/null 2>&1 || continue
    echo "=== experiment-rivers/$(basename "$dir"): métricas e drenagem"
    python3 "$S/metrics.py" "$dir" > /dev/null
    python3 "$S/drainage.py" "$dir" > /dev/null
    python3 "$S/summary.py" "$(basename "$dir" | sed 's/^perfil-//')" experiment-rivers > /dev/null
    rivers+=("$dir")
done
if [ ${#rivers[@]} -gt 0 ]; then
    echo "=== visão geral dos rios"
    python3 "$S/rivers_summary.py" > /dev/null
fi
if [ -f "$REPO_DIR/results/summary/perfil-baixo.csv" ]; then
    echo "=== figuras de síntese dos experimentos de drenagem"
    python3 "$S/experiments_figure.py" > /dev/null
fi

echo "=== arquivos do artigo e página de resultados"
python3 "$S/article_assets.py" > /dev/null
python3 "$S/site_page.py" > /dev/null

echo
echo "Pronto. Resumo do perfil baixo: results/summary/perfil-baixo.md"
sed -n '/## Critério/,/## Variação/p' "$REPO_DIR/results/summary/perfil-baixo.md" | grep '^|' || true
