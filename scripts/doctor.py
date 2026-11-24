"""Read-only environment inventory; never starts Docker or installs packages."""
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent.parent
    backend = os.environ.get("APPISO_BACKEND", "auto")
    if backend == "auto":
        backend = "docker" if platform.system() == "Darwin" else "native"
    print(f"Projeto: {root}")
    print(f"Sistema: {platform.system()} {platform.machine()}")
    print(f"Python: {platform.python_version()} ({sys.executable})")
    print(f"Backend: {backend}; paralelismo: {os.environ.get('CMAKE_BUILD_PARALLEL_LEVEL', 'padrão do script')}")
    print(f"QT_HASH_SEED: {os.environ.get('QT_HASH_SEED', 'não definido; run.sh usa 0')}")
    for tool in ("bash", "c++", "cmake", "docker", "mise"):
        print(f"{tool}: {shutil.which(tool) or 'ausente'}")
    if backend not in ("docker", "native"):
        print("Backend inválido: use auto, docker ou native.")
        return 2
    if backend == "docker" and shutil.which("docker"):
        try:
            result = subprocess.run(
                ["docker", "info", "--format", "{{.ServerVersion}}"],
                capture_output=True, text=True, timeout=8,
            )
            print(f"Docker daemon: {result.stdout.strip() if result.returncode == 0 else 'indisponível (não iniciado por este comando)'}")
        except subprocess.TimeoutExpired:
            print("Docker daemon: não respondeu em 8 s")
    subdir = "build-container" if backend == "docker" else "build"
    print(f"AppIso: {'compilado' if (root / subdir / 'AppIso').is_file() else 'precisa de mise run setup'}")
    print("Análise de CSVs funciona sem Qt/OpenGL/Docker; esta branch não inclui a suíte da investigação.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
