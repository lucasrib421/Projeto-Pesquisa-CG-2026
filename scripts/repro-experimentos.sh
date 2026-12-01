#!/usr/bin/env bash
# Reprodução dos experimentos de drenagem (docs/experimentos-drenagem.md).
#
#   bash scripts/repro-experimentos.sh verificar
#       Gera de novo, em uma pasta temporária, uma execução de cada variante nova (semente 239) e compara
#       nodes.csv, nó a nó, com o que está em results/. Não altera results/. (~1 min)
#   bash scripts/repro-experimentos.sh completo
#       Refaz todas as 395 execuções dos experimentos 1 a 12 em results/ (sobrescreve; ~55 min), a análise e a
#       drenagem no terreno (experimentos 10 e 11).
#
# Precisa do AppIso compilado a partir do código atual (com --seed-band). Por padrão usa build-experimentos/:
#   APPISO_BUILD_SUBDIR=build-experimentos bash scripts/setup.sh
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export APPISO_BUILD_SUBDIR="${APPISO_BUILD_SUBDIR:-build-experimentos}"
MODE="${1:-verificar}"

if [ ! -x "$REPO_DIR/$APPISO_BUILD_SUBDIR/AppIso" ]; then
    echo "ERRO: $APPISO_BUILD_SUBDIR/AppIso não encontrado. Rode: APPISO_BUILD_SUBDIR=$APPISO_BUILD_SUBDIR bash scripts/setup.sh" >&2
    exit 1
fi

case "$MODE" in
completo)
    echo "=== Experimento 1: curva fina do atraso"
    DELAYS='0.25 0.75 1.5 3 4' SKIP_CONTROL=1 bash "$REPO_DIR/scripts/experiment-delay.sh"
    echo "=== Experimento 2: faixa de margem semeada"
    VARIANTS='faixa-20-40-n1:20,40,1 faixa-60-100-n0:60,100,0' bash "$REPO_DIR/scripts/experiment-band.sh"
    echo "=== Experimento 3: pente"
    VARIANTS='pente-20-40-n1:20,40,1,50 pente-60-100-n0:60,100,0,50' bash "$REPO_DIR/scripts/experiment-band.sh"
    echo "=== Experimento 4: segundo traçado"
    bash "$REPO_DIR/scripts/experiment-confirm.sh"
    echo "=== Experimento 5: pente com faixa 2 níveis acima"
    VARIANTS='pente-20-40-n2:20,40,2,50' bash "$REPO_DIR/scripts/experiment-band.sh"
    echo "=== Experimento 6: cinco rios gerados por regra (experiments/rivers, congelados)"
    bash "$REPO_DIR/scripts/experiment-rivers.sh"
    echo "=== Experimento 7: pente duplo"
    VARIANTS='pente-duplo:20,40,2,50+60,100,0,50' bash "$REPO_DIR/scripts/experiment-band.sh"
    echo "=== Experimento 8: pente duplo nos rios e no segundo traçado"
    CONDITIONS=pente-duplo bash "$REPO_DIR/scripts/experiment-rivers.sh"
    CONDITIONS=pente-duplo bash "$REPO_DIR/scripts/experiment-confirm.sh"
    echo "=== Experimento 9: pente duplo fechado na foz, corredores a cada 25 m"
    VARIANTS='pente-duplo-fechado:20,40,2,25+60,100,0,25,60,2' bash "$REPO_DIR/scripts/experiment-band.sh"
    CONDITIONS=pente-duplo-fechado bash "$REPO_DIR/scripts/experiment-rivers.sh"
    CONDITIONS=pente-duplo-fechado bash "$REPO_DIR/scripts/experiment-confirm.sh"
    echo "=== Experimento 12: pentes com corredores largos"
    PROFILES=baixo VARIANTS='pente-largo-B:60,100,0,100,0,0,20 pente-duplo-largo:20,40,2+60,100,0,100,60,2,20' bash "$REPO_DIR/scripts/experiment-band.sh"
    CONDITIONS='pente-largo-B pente-duplo-largo' bash "$REPO_DIR/scripts/experiment-rivers.sh"
    CONDITIONS='pente-largo-B pente-duplo-largo' bash "$REPO_DIR/scripts/experiment-confirm.sh"
    echo "=== Experimentos 10 e 11: drenagem no terreno interpolado e critério no terreno"
    python3 "$REPO_DIR/scripts/export_fields.py" -j 4
    python3 "$REPO_DIR/scripts/field_drainage.py"
    python3 "$REPO_DIR/scripts/criterion_field.py"
    ;;
verificar)
    TMP="$(mktemp -d)"
    trap 'rm -rf "$TMP"' EXIT
    R1="../../../experiments/river-fig11-perfil-baixo.csv"
    R2="../../../experiments/confirm/perfil-baixo.csv"
    # rótulo | pasta publicada | argumentos
    CASES=(
      "exp1 D=1,5|experiment-delay/perfil-baixo/channel-d1.5|--experiment channel --spread-delay 1.5 --river $R1"
      "exp2 faixa A|experiment-band/perfil-baixo/faixa-20-40-n1|--experiment channel --spread-delay 2 --seed-band 20,40,1 --river $R1"
      "exp2 faixa B|experiment-band/perfil-baixo/faixa-60-100-n0|--experiment channel --spread-delay 2 --seed-band 60,100,0 --river $R1"
      "exp3 pente A|experiment-band/perfil-baixo/pente-20-40-n1|--experiment channel --spread-delay 2 --seed-band 20,40,1,50 --river $R1"
      "exp3 pente B|experiment-band/perfil-baixo/pente-60-100-n0|--experiment channel --spread-delay 2 --seed-band 60,100,0,50 --river $R1"
      "exp4 referência|experiment-confirm/perfil-baixo/baseline|--experiment baseline --probability-map ../../../experiments/confirm/proba.png --river $R2"
      "exp4 pente B|experiment-confirm/perfil-baixo/pente-60-100-n0|--experiment channel --spread-delay 2 --seed-band 60,100,0,50 --river $R2"
      "exp5 pente +2|experiment-band/perfil-baixo/pente-20-40-n2|--experiment channel --spread-delay 2 --seed-band 20,40,2,50 --river $R1"
      "exp6 rio-1 ref.|experiment-rivers/perfil-rio-1/baseline|--experiment baseline --probability-map ../../../experiments/rivers/rio-1-proba.png --river ../../../experiments/rivers/rio-1.csv"
      "exp6 rio-3 pente+2|experiment-rivers/perfil-rio-3/pente-20-40-n2|--experiment channel --spread-delay 2 --seed-band 20,40,2,50 --river ../../../experiments/rivers/rio-3.csv"
      "exp6 rio-5 pente B|experiment-rivers/perfil-rio-5/pente-60-100-n0|--experiment channel --spread-delay 2 --seed-band 60,100,0,50 --river ../../../experiments/rivers/rio-5.csv"
      "exp7 pente duplo|experiment-band/perfil-baixo/pente-duplo|--experiment channel --spread-delay 2 --seed-band 20,40,2,50 --seed-band 60,100,0,50 --river $R1"
      "exp8 rio-4 duplo|experiment-rivers/perfil-rio-4/pente-duplo|--experiment channel --spread-delay 2 --seed-band 20,40,2,50 --seed-band 60,100,0,50 --river ../../../experiments/rivers/rio-4.csv"
      "exp9 fechado|experiment-band/perfil-baixo/pente-duplo-fechado|--experiment channel --spread-delay 2 --seed-band 20,40,2,25 --seed-band 60,100,0,25,60,2 --river $R1"
      "exp12 duplo largo|experiment-band/perfil-baixo/pente-duplo-largo|--experiment channel --spread-delay 2 --seed-band 20,40,2 --seed-band 60,100,0,100,60,2,20 --river $R1"
    )
    fail=0
    for c in "${CASES[@]}"; do
        IFS='|' read -r label ref args <<< "$c"
        out="$TMP/$(echo "$label" | tr ' =,+' '____')"
        # shellcheck disable=SC2086
        bash "$REPO_DIR/scripts/run.sh" $args --seed 239 --out "$out/" > "$out.log" 2>&1 || { echo "ERRO ao gerar $label (log: $out.log)"; fail=1; continue; }
        if python3 - "$out/nodes.csv" "$REPO_DIR/results/$ref/seed-239/nodes.csv" "$label" <<'PY'
import csv, sys
new = {r['id']: r for r in csv.DictReader(open(sys.argv[1]))}
old = {r['id']: r for r in csv.DictReader(open(sys.argv[2]))}
cols = [c for c in next(iter(old.values())) if c in next(iter(new.values()))]
diff = {c: sum(new[i][c] != old[i][c] for i in old) for c in cols}
ok = len(new) == len(old) and not any(diff.values())
print(f"{sys.argv[3]:16s} {'idêntico' if ok else 'DIFERENTE ' + str({k: v for k, v in diff.items() if v})} ({len(old)} nós)")
sys.exit(0 if ok else 1)
PY
        then :; else fail=1; fi
    done
    [ $fail = 0 ] && echo "Reprodução conferida: todas as execuções idênticas às de results/." || { echo "Há diferenças." >&2; exit 1; }
    ;;
*)
    echo "Uso: bash scripts/repro-experimentos.sh [verificar|completo]" >&2; exit 2 ;;
esac

[ "$MODE" = completo ] && bash "$REPO_DIR/scripts/analysis.sh"
exit 0
