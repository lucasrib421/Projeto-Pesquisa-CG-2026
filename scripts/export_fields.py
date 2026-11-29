#!/usr/bin/env python3
"""Acrescenta o campo interpolado (field.bin, field.json, domain.bin) a execuções geradas com o executável antigo.

Cada execução é gerada de novo numa pasta temporária, com os argumentos do próprio run_info.txt e o executável
atual. Só se o nodes.csv sair idêntico ao salvo os três arquivos do campo são copiados para a pasta da execução;
nada mais nela muda. field.bin e domain.bin não vão para o git (.gitignore); field.json é pequeno e vai.

Uso: python3 scripts/export_fields.py [-j 4] [pasta-de-execução ...]
Sem pastas, exporta o campo de todas as execuções medidas no experimento 10 (scripts/field_drainage.py) que ainda não
o têm. Num clone novo, field.bin e domain.bin não existem (não vão para o git), então todas são geradas de novo.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_runs import REPO, arguments, compare  # noqa: E402

FILES = ('field.bin', 'field.json', 'domain.bin')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('runs', nargs='*', type=Path)
    ap.add_argument('-j', type=int, default=4)
    a = ap.parse_args()
    if not a.runs:
        from field_drainage import run_dirs
        a.runs = [d for *_, d in run_dirs()]
    env = dict(os.environ, APPISO_BUILD_SUBDIR=os.environ.get('APPISO_BUILD_SUBDIR', 'build-experimentos'))
    tmp = Path(tempfile.mkdtemp(prefix='export-fields-'))

    def one(k_run):
        k, run = k_run
        run = run.resolve()
        if all((run / f).exists() for f in FILES):
            return run, 'já tinha o campo'
        out = tmp / f'{k:04d}'
        res = subprocess.run(['bash', str(REPO / 'scripts' / 'run.sh'), *arguments(run), '--out', str(out) + '/'],
                             env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if res.returncode != 0 or not (out / 'nodes.csv').exists():
            return run, f'ERRO: falhou ao gerar (código {res.returncode})'
        msg = compare(out / 'nodes.csv', run / 'nodes.csv')
        if msg:
            return run, f'ERRO: nós diferentes, campo não copiado ({msg})'
        for f in FILES:
            shutil.copy2(out / f, run / f)
        shutil.rmtree(out)
        return run, 'campo copiado (nós idênticos)'

    errors = 0
    with ThreadPoolExecutor(max_workers=a.j) as ex:
        for run, msg in ex.map(one, enumerate(a.runs)):
            print(f'{run.relative_to(REPO)}: {msg}', flush=True)
            errors += msg.startswith('ERRO')
    shutil.rmtree(tmp, ignore_errors=True)
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
