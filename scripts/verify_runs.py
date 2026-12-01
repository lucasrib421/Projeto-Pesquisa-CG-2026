#!/usr/bin/env python3
"""Confere a reprodução de execuções já salvas: gera cada uma de novo numa pasta temporária, com os argumentos
reconstruídos do próprio run_info.txt, e compara nodes.csv nó a nó (todas as colunas em comum).

Uso:
  python3 scripts/verify_runs.py [-j 4] [pasta-de-execuções ...]
Sem pastas, confere todas as execuções dos experimentos de drenagem (docs/experimentos-drenagem.md):
  results/experiment-delay/perfil-*/channel-d{0.25,0.75,1.5,3,4}, results/experiment-band, results/experiment-confirm
  e results/experiment-rivers (325 execuções até o experimento 9). Não altera results/.

Precisa do AppIso compilado a partir do código atual (APPISO_BUILD_SUBDIR, padrão build-experimentos).
"""
import argparse
import csv
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent


def default_runs():
    r = REPO / 'results'
    runs = []
    for d in ('0.25', '0.75', '1.5', '3', '4'):
        runs += sorted(r.glob(f'experiment-delay/perfil-*/channel-d{d}/seed-*'))
    for exp in ('experiment-band', 'experiment-confirm', 'experiment-rivers'):
        runs += sorted(r.glob(f'{exp}/perfil-*/*/seed-*'))
    return [p for p in runs if (p / 'nodes.csv').exists()]


def arguments(run_dir):
    """Argumentos do run.sh a partir do run_info.txt (caminhos relativos a contours/AppIso/AppIso, como gravados)."""
    info = dict(l.split('=', 1) for l in (run_dir / 'run_info.txt').read_text().splitlines() if '=' in l)
    args = ['--experiment', info['mode'], '--seed', info['seed']]
    if info.get('river_file'):
        args += ['--river', info['river_file']]
    if info.get('probability_file'):
        args += ['--probability-map', info['probability_file']]
    if info['mode'] == 'channel':
        args += ['--spread-delay', info.get('spread_delay_levels', '-1')]
    if info.get('seed_bands'):
        for spec in info['seed_bands'].split(';'):
            args += ['--seed-band', spec]
    elif float(info.get('band_outer_m', 0) or 0) > float(info.get('band_inner_m', 0) or 0):
        spec = f"{info['band_inner_m']},{info['band_outer_m']},{info['band_offset_bins']}"
        if float(info.get('band_spacing_m', 0) or 0) > 0:
            spec += f",{info['band_spacing_m']}"
        args += ['--seed-band', spec]
    return args


def compare(new_csv, old_csv):
    new = {r['id']: r for r in csv.DictReader(open(new_csv))}
    old = {r['id']: r for r in csv.DictReader(open(old_csv))}
    if len(new) != len(old):
        return f'número de nós diferente ({len(new)} contra {len(old)})'
    cols = [c for c in next(iter(old.values())) if c in next(iter(new.values()))]
    diff = {c: sum(new[i][c] != old[i][c] for i in old) for c in cols}
    bad = {c: v for c, v in diff.items() if v}
    return None if not bad else f'colunas diferentes: {bad}'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('runs', nargs='*', type=Path)
    ap.add_argument('-j', type=int, default=4, help='execuções em paralelo (padrão 4)')
    a = ap.parse_args()
    runs = [p.resolve() for p in a.runs] if a.runs else default_runs()
    env = dict(os.environ, APPISO_BUILD_SUBDIR=os.environ.get('APPISO_BUILD_SUBDIR', 'build-experimentos'))
    tmp = Path(tempfile.mkdtemp(prefix='verify-runs-'))

    def one(k_run):
        k, run = k_run
        out = tmp / f'{k:04d}'
        cmd = ['bash', str(REPO / 'scripts' / 'run.sh'), *arguments(run), '--out', str(out) + '/']
        res = subprocess.run(cmd, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if res.returncode != 0 or not (out / 'nodes.csv').exists():
            return run, f'falhou ao gerar (código {res.returncode})'
        msg = compare(out / 'nodes.csv', run / 'nodes.csv')
        subprocess.run(['rm', '-rf', str(out)])
        return run, msg

    bad = []
    with ThreadPoolExecutor(max_workers=a.j) as ex:
        for i, (run, msg) in enumerate(ex.map(one, enumerate(runs)), 1):
            if msg:
                bad.append((run, msg))
                print(f'DIFERENTE {run.relative_to(REPO)}: {msg}', flush=True)
            if i % 25 == 0 or i == len(runs):
                print(f'{i} de {len(runs)} conferidas', flush=True)
    subprocess.run(['rm', '-rf', str(tmp)])
    print(f'\nResultado: {len(runs) - len(bad)} de {len(runs)} execuções idênticas às de results/.')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
