#!/usr/bin/env bash
# Experimento 6: as variantes em 5 rios gerados por regra (experiments/rivers, congelados por make_rivers.py).
# Condições por rio: controle, referência (mapa P do rio), canal D = 2, pente B e pente +2.
# Saída em results/experiment-rivers/perfil-rio-<k>/<condição>/seed-<n>/; no final roda scripts/analysis.sh.
# Precisa do AppIso com --seed-band (código atual, em build-experimentos/).
# Uso: bash scripts/experiment-rivers.sh [sementes...]   (padrão: 239 240 241 242 243)
#      RIVERS="rio-1 rio-3" bash scripts/experiment-rivers.sh   (só alguns rios)
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# Mesmo executável de repro-experimentos.sh, verify_runs.py e export_fields.py: build-experimentos/
# (compilado com: APPISO_BUILD_SUBDIR=build-experimentos bash scripts/setup.sh). Outra pasta: defina APPISO_BUILD_SUBDIR.
export APPISO_BUILD_SUBDIR="${APPISO_BUILD_SUBDIR:-build-experimentos}"
if [ ! -x "$REPO_DIR/$APPISO_BUILD_SUBDIR/AppIso" ]; then
    echo "ERRO: $APPISO_BUILD_SUBDIR/AppIso não encontrado. Rode: APPISO_BUILD_SUBDIR=$APPISO_BUILD_SUBDIR bash scripts/setup.sh" >&2
    exit 1
fi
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

# Condições (experimento 6: as cinco primeiras; experimento 8: pente-duplo).
# Escolha com CONDITIONS="pente-duplo" bash scripts/experiment-rivers.sh
CONDITIONS=(${CONDITIONS:-control baseline channel-d2 pente-60-100-n0 pente-20-40-n2})
for river in "${RIVERS[@]}"; do
    for seed in "${SEEDS[@]}"; do
        echo "=== $river, semente $seed"
        for c in "${CONDITIONS[@]}"; do
            case "$c" in
                control)         run "$river" control "$seed" --experiment control ;;
                baseline)        run "$river" baseline "$seed" --experiment baseline --probability-map "../../../experiments/rivers/$river-proba.png" ;;
                channel-d2)      run "$river" channel-d2 "$seed" --experiment channel --spread-delay 2 ;;
                pente-60-100-n0) run "$river" pente-60-100-n0 "$seed" --experiment channel --spread-delay 2 --seed-band 60,100,0,50 ;;
                pente-20-40-n2)  run "$river" pente-20-40-n2 "$seed" --experiment channel --spread-delay 2 --seed-band 20,40,2,50 ;;
                pente-duplo)     run "$river" pente-duplo "$seed" --experiment channel --spread-delay 2 --seed-band 20,40,2,50 --seed-band 60,100,0,50 ;;
                pente-duplo-fechado) run "$river" pente-duplo-fechado "$seed" --experiment channel --spread-delay 2 --seed-band 20,40,2,25 --seed-band 60,100,0,25,60,2 ;;
                pente-largo-B)   run "$river" pente-largo-B "$seed" --experiment channel --spread-delay 2 --seed-band 60,100,0,100,0,0,20 ;;
                pente-duplo-largo) run "$river" pente-duplo-largo "$seed" --experiment channel --spread-delay 2 --seed-band 20,40,2 --seed-band 60,100,0,100,60,2,20 ;;
                *) echo "Condição desconhecida: $c" >&2; exit 2 ;;
            esac
        done
    done
done

bash "$REPO_DIR/scripts/analysis.sh"
