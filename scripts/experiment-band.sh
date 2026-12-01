#!/usr/bin/env bash
# Experimento 2: canal D = 2 com faixa de margem semeada (--seed-band), perfis baixo e terreno.
#   faixa-20-40-n1:  faixa a 20-40 m do traçado, uma caixa do histograma acima do leito
#   faixa-60-100-n0: faixa a 60-100 m do traçado, na caixa do leito
# A comparação direta é com channel-d2 e o controle de results/experiment-delay (mesmas sementes).
# Saída em results/experiment-band/perfil-<perfil>/<variante>/seed-<n>/; no final roda scripts/analysis.sh.
# Precisa do AppIso compilado com a opção --seed-band (código atual, em build-experimentos/).
# Uso: bash scripts/experiment-band.sh [sementes...]   (padrão: 239 240 241 242 243)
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
PROFILES=(${PROFILES:-baixo terreno})
# Variantes como "rótulo:interno,externo,deslocamento[,espaçamento]". Experimento 3 (pente):
#   VARIANTS="pente-20-40-n1:20,40,1,50 pente-60-100-n0:60,100,0,50" bash scripts/experiment-band.sh
# Várias faixas na mesma variante, separadas por "+" (experimento 7, pente duplo):
#   VARIANTS="pente-duplo:20,40,2,50+60,100,0,50" bash scripts/experiment-band.sh
VARIANTS=(${VARIANTS:-faixa-20-40-n1:20,40,1 faixa-60-100-n0:60,100,0})

for profile in "${PROFILES[@]}"; do
    for seed in "${SEEDS[@]}"; do
        echo "=== perfil $profile, semente $seed"
        for v in "${VARIANTS[@]}"; do
            label=${v%%:*} spec=${v#*:}
            # várias faixas separadas por "+" viram várias opções --seed-band (experimento 7)
            bandargs=()
            IFS='+' read -ra parts <<< "$spec"
            for part in "${parts[@]}"; do bandargs+=(--seed-band "$part"); done
            dir="$REPO_DIR/results/experiment-band/perfil-$profile/$label/seed-$seed"
            mkdir -p "$dir"
            # Caminhos relativos à pasta de trabalho do run.sh (contours/AppIso/AppIso)
            if ! bash "$REPO_DIR/scripts/run.sh" --experiment channel --spread-delay 2 "${bandargs[@]}" \
                    --river "../../../experiments/river-fig11-perfil-$profile.csv" --seed "$seed" \
                    --out "../../../results/experiment-band/perfil-$profile/$label/seed-$seed/" > "$dir/run.log" 2>&1; then
                echo "ERRO na execução. Log: $dir/run.log" >&2
                exit 1
            fi
        done
    done
done

bash "$REPO_DIR/scripts/analysis.sh"
