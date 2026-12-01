#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
backend="${APPISO_BACKEND:-auto}"
if [[ "$backend" == auto ]]; then
    case "$(uname -s)" in
        Darwin) backend=docker ;;
        Linux) backend=native ;;
        *) echo 'Use Linux/WSL ou defina APPISO_BACKEND=docker.' >&2; exit 2 ;;
    esac
fi
case "$backend" in
    docker) exec bash "$repo_dir/scripts/project.sh" docker "$@" ;;
    native) exec bash "$repo_dir/scripts/project.sh" "$@" ;;
    *) echo 'APPISO_BACKEND deve ser auto, docker ou native.' >&2; exit 2 ;;
esac
