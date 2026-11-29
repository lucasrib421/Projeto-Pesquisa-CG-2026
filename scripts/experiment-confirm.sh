#!/usr/bin/env bash
# Experimento 4: confirmação no segundo traçado (experiments/confirm, congelado pelo estudo do colega).
# Condições: controle, referência (mapa P do segundo traçado), canal D = 2 e pente-60-100-n0.
# Saída em results/experiment-confirm/perfil-baixo/<condição>/seed-<n>/; no final roda scripts/analysis.sh.
# Precisa do AppIso com --seed-band (código atual, em build-experimentos/).
# Uso: bash scripts/experiment-confirm.sh [sementes...]   (padrão: 239 240 241 242 243)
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

# Condições (experimento 4: as quatro primeiras; experimento 8: pente-duplo).
# Escolha com CONDITIONS="pente-duplo" bash scripts/experiment-confirm.sh
CONDITIONS=(${CONDITIONS:-control baseline channel-d2 pente-60-100-n0})
for seed in "${SEEDS[@]}"; do
    echo "=== segundo traçado, semente $seed"
    for c in "${CONDITIONS[@]}"; do
        case "$c" in
            control)         run control "$seed" --experiment control ;;
            baseline)        run baseline "$seed" --experiment baseline --probability-map "$PMAP" ;;
            channel-d2)      run channel-d2 "$seed" --experiment channel --spread-delay 2 ;;
            pente-60-100-n0) run pente-60-100-n0 "$seed" --experiment channel --spread-delay 2 --seed-band 60,100,0,50 ;;
            pente-duplo)     run pente-duplo "$seed" --experiment channel --spread-delay 2 --seed-band 20,40,2,50 --seed-band 60,100,0,50 ;;
            pente-duplo-fechado) run pente-duplo-fechado "$seed" --experiment channel --spread-delay 2 --seed-band 20,40,2,25 --seed-band 60,100,0,25,60,2 ;;
            pente-largo-B)   run pente-largo-B "$seed" --experiment channel --spread-delay 2 --seed-band 60,100,0,100,0,0,20 ;;
            pente-duplo-largo) run pente-duplo-largo "$seed" --experiment channel --spread-delay 2 --seed-band 20,40,2 --seed-band 60,100,0,100,60,2,20 ;;
            *) echo "Condição desconhecida: $c" >&2; exit 2 ;;
        esac
    done
done

bash "$REPO_DIR/scripts/analysis.sh"
