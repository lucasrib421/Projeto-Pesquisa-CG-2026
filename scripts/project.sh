#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_dir"

usage() {
    cat <<'EOF'
Uso: bash scripts/project.sh <comando> [argumentos]

  setup                          Compila o AppIso.
  growth-test                    Testa crescimento válido e bloqueado na classe real.
  gui                            Abre a interface do AppIso.
  fig11                          Reproduz a Figura 11.
  river [sementes...]             Roda a bateria do rio (PROFILES, MODES).
  delay [sementes...]             Roda a varredura de atraso (PROFILES, DELAYS).
  experiment <modo> <csv> <saída> [--seed N] [--spread-delay D] [--stay]
                                 Gera um caso em uma pasta escolhida.
  metrics <pasta-do-perfil>       Recalcula os resumos de execuções existentes.
  compare <baseline> <proposta>  Compara pastas com as mesmas sementes.
  site                           Regenera a página a partir dos resumos.
  docker <comando> [argumentos]  Executa em Ubuntu com tela virtual.

Caminhos relativos são interpretados a partir da raiz do repositório.
EOF
}

fail() {
    printf 'Erro: %s\n' "$1" >&2
    exit 2
}

absolute_path() {
    case "$1" in
        /*) printf '%s\n' "$1" ;;
        *)  printf '%s/%s\n' "$repo_dir" "$1" ;;
    esac
}

command_name="${1:-help}"
if (( $# )); then shift; fi

case "$command_name" in
    help|-h|--help) usage ;;
    setup|gui|fig11|site|growth-test)
        (( $# == 0 )) || fail "$command_name não recebe argumentos."
        case "$command_name" in
            setup) exec bash scripts/setup.sh ;;
            growth-test) exec bash scripts/run.sh --self-test-growth ;;
            gui)   exec bash scripts/run.sh ;;
            fig11) exec bash scripts/baseline-fig11.sh ;;
            site)  exec python3 -B scripts/site_page.py ;;
        esac
        ;;
    river) exec bash scripts/experiment-river.sh "$@" ;;
    field-test)
        (( $# == 1 )) || fail "informe diretório da rampa."
        exec bash scripts/run.sh --self-test-field --out "$(absolute_path "$1")"
        ;;
    delay) exec bash scripts/experiment-delay.sh "$@" ;;
    experiment)
        (( $# >= 3 )) || fail "informe modo, CSV e diretório de saída."
        mode="$1"
        river_file="$(absolute_path "$2")"
        output_dir="$(absolute_path "$3")"
        shift 3
        [[ -f "$river_file" ]] || fail "CSV não encontrado: $river_file"
        extra=()
        while (( $# )); do
            case "$1" in
                --probability-map)
                    (( $# >= 2 )) || fail "informe o mapa P."
                    extra+=("--probability-map" "$(absolute_path "$2")"); shift 2 ;;
                --probability-map=*) extra+=("--probability-map=$(absolute_path "${1#*=}")"); shift ;;
                *) extra+=("$1"); shift ;;
            esac
        done
        exec bash scripts/run.sh --experiment "$mode" --river "$river_file" --out "$output_dir" "${extra[@]}"
        ;;
    metrics)
        (( $# == 1 )) || fail "informe o diretório do perfil."
        exec python3 -B scripts/metrics.py "$1"
        ;;
    compare)
        (( $# == 2 )) || fail "informe os diretórios da baseline e da proposta."
        exec python3 -B scripts/compare_outlet.py "$@"
        ;;
    docker) exec bash scripts/run-container.sh "$@" ;;
    *) fail "comando desconhecido: $command_name. Consulte --help." ;;
esac
