#!/usr/bin/env bash
# Varredura do atraso de espalhamento do modo channel (--spread-delay, em níveis de altura):
# 0 = igual a reserve, "never" = channel original. Compara com o controle, nos perfis baixo e terreno.
# Saída em results/experiment-delay/perfil-<perfil>/<rótulo>/seed-<n>/; no final roda scripts/analysis.sh.
# Uso: bash scripts/experiment-delay.sh [sementes...]   (padrão: 239 240 241 242 243)
# Variáveis: PROFILES="baixo terreno", DELAYS="0 0.5 1 2 never", SKIP_CONTROL=1 (não refaz o controle,
# útil para acrescentar atrasos sem regravar execuções já existentes).
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if [ $# -gt 0 ]; then SEEDS=("$@"); else SEEDS=(239 240 241 242 243); fi
PROFILES=(${PROFILES:-baixo terreno})
DELAYS=(${DELAYS:-0 0.5 1 2 never})

run() { # rótulo, perfil, semente, argumentos extras...
    local label=$1 profile=$2 seed=$3; shift 3
    local dir="$REPO_DIR/results/experiment-delay/perfil-$profile/$label/seed-$seed"
    mkdir -p "$dir"
    # Caminhos relativos à pasta de trabalho do run.sh (contours/AppIso/AppIso)
    if ! bash "$REPO_DIR/scripts/run.sh" --river "../../../experiments/river-fig11-perfil-$profile.csv" --seed "$seed" \
            --out "../../../results/experiment-delay/perfil-$profile/$label/seed-$seed/" "$@" > "$dir/run.log" 2>&1; then
        echo "ERRO na execução. Log: $dir/run.log" >&2
        exit 1
    fi
}

for profile in "${PROFILES[@]}"; do
    for seed in "${SEEDS[@]}"; do
        echo "=== perfil $profile, semente $seed"
        [ "${SKIP_CONTROL:-0}" = 1 ] || run control "$profile" "$seed" --experiment control
        for d in "${DELAYS[@]}"; do
            if [ "$d" = never ]; then
                run channel-dnever "$profile" "$seed" --experiment channel
            else
                run "channel-d$d" "$profile" "$seed" --experiment channel --spread-delay "$d"
            fi
        done
    done
done

# Métricas, drenagem, páginas, tabela consolidada e arquivos do artigo (todos os perfis existentes)
bash "$REPO_DIR/scripts/analysis.sh"
