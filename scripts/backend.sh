#!/usr/bin/env bash
set -euo pipefail
case "${1:-status}" in
    status) exec docker info --format '{{.Name}} {{.ServerVersion}}' ;;
    start)
        if docker info >/dev/null 2>&1; then exit 0; fi
        [[ "$(uname -s)" == Darwin ]] || { echo 'Ative o daemon Linux ou use APPISO_BACKEND=native.' >&2; exit 1; }
        exec docker desktop start --timeout 45
        ;;
    stop)
        [[ -z "$(docker ps -q)" ]] || { echo 'Há contêineres ativos; não encerrarei o backend.' >&2; exit 1; }
        [[ "$(uname -s)" == Darwin ]] || { echo 'O daemon Linux não é gerenciado por este script.' >&2; exit 1; }
        exec docker desktop stop
        ;;
    *) echo 'Uso: mise run backend <status|start|stop>' >&2; exit 2 ;;
esac
