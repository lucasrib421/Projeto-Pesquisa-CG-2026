#!/usr/bin/env bash
# Experimento 6: as variantes em 5 rios gerados por regra (experiments/rivers, congelados por make_rivers.py).
# Condições por rio: controle, referência (mapa P do rio), canal D = 2, pente B e pente +2.
# Saída em results/experiment-rivers/perfil-rio-<k>/<condição>/seed-<n>/; no final roda scripts/analysis.sh.
# Precisa do AppIso com --seed-band (código atual; ver APPISO_BUILD_SUBDIR em run.sh).
# Uso: bash scripts/experiment-rivers.sh [sementes...]   (padrão: 239 240 241 242 243)
#      RIVERS="rio-1 rio-3" bash scripts/experiment-rivers.sh   (só alguns rios)
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if [ $# -gt 0 ]; then SEEDS=("$@"); else SEEDS=(239 240 241 242 243); fi
RIVERS=(${RIVERS:-rio-1 rio-2 rio-3 rio-4 rio-5})

# Os insumos precisam ser os congelados (hashes do manifesto)
( cd "$REPO_DIR/experiments/rivers" && python3 - <<'PY'
import hashlib, json, sys
m = json.load(open('manifest.json'))['sha256']
for f, h in m.items():
    if hashlib.sha256(open(f, 'rb').read()).hexdigest() != h:
        sys.exit(f'ERRO: {f} difere do manifesto congelado')
PY
)

run() { # rio, rótulo, semente, argumentos...
    local river=$1 label=$2 seed=$3; shift 3
    local dir="$REPO_DIR/results/experiment-rivers/perfil-$river/$label/seed-$seed"
    mkdir -p "$dir"
    # Caminhos relativos à pasta de trabalho do run.sh (contours/AppIso/AppIso)
    if ! bash "$REPO_DIR/scripts/run.sh" --river "../../../experiments/rivers/$river.csv" --seed "$seed" \
            --out "../../../results/experiment-rivers/perfil-$river/$label/seed-$seed/" "$@" > "$dir/run.log" 2>&1; then
        echo "ERRO na execução. Log: $dir/run.log" >&2
        exit 1
    fi
}

for river in "${RIVERS[@]}"; do
    for seed in "${SEEDS[@]}"; do
        echo "=== $river, semente $seed"
        run "$river" control "$seed" --experiment control
        run "$river" baseline "$seed" --experiment baseline --probability-map "../../../experiments/rivers/$river-proba.png"
        run "$river" channel-d2 "$seed" --experiment channel --spread-delay 2
        run "$river" pente-60-100-n0 "$seed" --experiment channel --spread-delay 2 --seed-band 60,100,0,50
        run "$river" pente-20-40-n2 "$seed" --experiment channel --spread-delay 2 --seed-band 20,40,2,50
    done
done

bash "$REPO_DIR/scripts/analysis.sh"
