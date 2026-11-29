#!/usr/bin/env bash
# Executa o AppIso com o diretório de trabalho e o ambiente corretos.
# Uso: bash scripts/run.sh
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BUILD_DIR="$REPO_DIR/${APPISO_BUILD_SUBDIR:-build}"
BIN="$BUILD_DIR/AppIso"

if [ ! -x "$BIN" ]; then
    echo "ERRO: $BIN não encontrado. Rode antes: bash scripts/setup.sh" >&2
    exit 1
fi
if [ ! -e "$BUILD_DIR/Data" ] || [ ! -e "$BUILD_DIR/Images" ]; then
    echo "ERRO: links Data/ ou Images/ ausentes em $BUILD_DIR. Rode: bash scripts/setup.sh" >&2
    exit 1
fi

# GLEW (Ubuntu) usa GLX; sob Wayland o Qt cria contexto EGL e o glewInit falha.
export QT_QPA_PLATFORM="${QT_QPA_PLATFORM:-xcb}"

# No WSL, sem isto o Mesa renderiza na CPU (llvmpipe) em vez da GPU.
if grep -qi microsoft /proc/version 2>/dev/null && [ -e /dev/dxg ]; then
    export GALLIUM_DRIVER="${GALLIUM_DRIVER:-d3d12}"
fi

# Reprodutibilidade: o Qt 6 sorteia a semente do hash de QSet/QHash a cada
# processo, e o algoritmo percorre QSets ao sortear nós. Sem isto, duas
# execuções com a mesma semente geram grafos e isolinhas diferentes.
export QT_HASH_SEED="${QT_HASH_SEED:-0}"

# Shaders e caminhos "../Data/..." são relativos a esta pasta.
cd "$REPO_DIR/contours/AppIso/AppIso"
exec "$BIN" "$@"
