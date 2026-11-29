#!/usr/bin/env bash
# Experimento 4: confirmação no segundo traçado (experiments/confirm, congelado pelo estudo do colega).
# Condições: controle, referência (mapa P do segundo traçado), canal D = 2 e pente-60-100-n0.
# Saída em results/experiment-confirm/perfil-baixo/<condição>/seed-<n>/; no final roda scripts/analysis.sh.
# Precisa do AppIso com --seed-band (código atual; ver APPISO_BUILD_SUBDIR em run.sh).
# Uso: bash scripts/experiment-confirm.sh [sementes...]   (padrão: 239 240 241 242 243)
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if [ $# -gt 0 ]; then SEEDS=("$@"); else SEEDS=(239 240 241 242 243); fi

# Os insumos precisam ser os congelados (hashes do manifesto)
( cd "$REPO_DIR/experiments/confirm" && python3 - <<'PY'
import hashlib, json, sys
m = json.load(open('manifest.json'))['sha256']
for f, h in m.items():
    if hashlib.sha256(open(f, 'rb').read()).hexdigest() != h:
        sys.exit(f'ERRO: {f} difere do manifesto congelado')
PY
)

RIVER="../../../experiments/confirm/perfil-baixo.csv"   # relativo à pasta de trabalho do run.sh
PMAP="../../../experiments/confirm/proba.png"
run() { # rótulo, semente, argumentos...
    local label=$1 seed=$2; shift 2
    local dir="$REPO_DIR/results/experiment-confirm/perfil-baixo/$label/seed-$seed"
    mkdir -p "$dir"
    if ! bash "$REPO_DIR/scripts/run.sh" --river "$RIVER" --seed "$seed" \
            --out "../../../results/experiment-confirm/perfil-baixo/$label/seed-$seed/" "$@" > "$dir/run.log" 2>&1; then
        echo "ERRO na execução. Log: $dir/run.log" >&2
        exit 1
    fi
}

for seed in "${SEEDS[@]}"; do
    echo "=== segundo traçado, semente $seed"
    run control "$seed" --experiment control
    run baseline "$seed" --experiment baseline --probability-map "$PMAP"
    run channel-d2 "$seed" --experiment channel --spread-delay 2
    run pente-60-100-n0 "$seed" --experiment channel --spread-delay 2 --seed-band 60,100,0,50
done

bash "$REPO_DIR/scripts/analysis.sh"
