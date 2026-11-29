#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
image="appiso-cg:ubuntu-26.04"

case "${1:-}" in
    setup|fig11|river|delay|experiment|metrics|compare|site|growth-test|field-test) ;;
    gui)
        echo 'Use bash scripts/project.sh gui em Linux ou WSL2 com sessão gráfica.' >&2
        exit 2
        ;;
    *)
        echo 'Uso: bash scripts/project.sh docker <setup|fig11|river|delay|experiment|metrics|compare|site>' >&2
        exit 2
        ;;
esac

for argument in "$@"; do
    if [[ "$argument" == --stay || "$argument" == --stay=* ]]; then
        echo 'Use --stay em uma sessão gráfica nativa. A tela do contêiner é virtual.' >&2
        exit 2
    fi
done

if ! command -v docker >/dev/null 2>&1 || ! docker info >/dev/null 2>&1; then
    echo 'Inicie o Docker com um daemon Linux local para executar no contêiner.' >&2
    exit 1
fi

case "$1" in
    fig11|river|delay|experiment|growth-test|field-test)
        if [[ ! -x "$repo_dir/build-container/AppIso" ]]; then
            echo 'Compile primeiro com bash scripts/project.sh docker setup.' >&2
            exit 1
        fi
        ;;
esac

if [[ "$1" == setup ]] || ! docker image inspect "$image" >/dev/null 2>&1; then
    docker build --tag "$image" --file "$repo_dir/scripts/Dockerfile" "$repo_dir/scripts"
fi

launcher=(bash scripts/project.sh)
container_args=()
for argument in "$@"; do
    case "$argument" in
        "$repo_dir"|"$repo_dir"/*) container_args+=("/workspace${argument#"$repo_dir"}") ;;
        *) container_args+=("$argument") ;;
    esac
done
case "$1" in
    fig11|river|delay|experiment|growth-test|field-test)
        launcher=(xvfb-run -a -e /dev/stderr -s '-screen 0 1280x800x24' "${launcher[@]}")
        ;;
esac

exec docker run --rm --init \
    --user "$(id -u):$(id -g)" \
    --mount "type=bind,source=$repo_dir,target=/workspace" \
    --workdir /workspace \
    --env APPISO_BUILD_SUBDIR=build-container \
    --env "CMAKE_BUILD_PARALLEL_LEVEL=${CMAKE_BUILD_PARALLEL_LEVEL:-4}" \
    --env PROFILES --env MODES --env DELAYS \
    --env QT_HASH_SEED=0 --env QT_QPA_PLATFORM=xcb --env LIBGL_ALWAYS_SOFTWARE=1 \
    --env XDG_CACHE_HOME=/tmp/appiso-cache \
    "$image" "${launcher[@]}" "${container_args[@]}"
