#!/usr/bin/env python3
"""Por que o entalhe satura? Mede, para cada atraso D do modo channel:

1. Margens já definidas: % dos nós de margem (20-60 m de um nó do leito, a pelo menos 20 m do traçado)
   que receberam senha antes de o nó do leito vizinho ser liberado (senha do leito + atraso em senhas),
   e % que terminam com a mesma altura que na execução "nunca espalha".
2. Profundidade: média, sobre os nós do leito, de (média da margem mais baixa − leito), em níveis do
   histograma. O entalhe do metrics.py é a fração dos nós em que essa profundidade é >= 1 nível.
3. Onde ficam os nós que não entalham: por terço do rio (foz / meio / nascente) e quantos têm o leito
   nos dois níveis mais baixos do histograma.

Uso: python3 scripts/incision_depth.py results/experiment-delay/perfil-baixo
"""
import csv
import math
import statistics
import sys
from pathlib import Path

MODES = ['channel-d0.5', 'channel-d1', 'channel-d1.5', 'channel-d2', 'channel-d3', 'channel-d4', 'channel-dnever']


def load(d):
    nodes = {int(r['id']): r for r in csv.DictReader(open(d / 'nodes.csv'))}
    info = dict(l.split('=', 1) for l in (d / 'run_info.txt').read_text().splitlines() if '=' in l)
    return nodes, info


def analyse(run_dir, never_dir):
    n, info = load(run_dir)
    nv, _ = load(never_dir)
    delta = int(info.get('spread_delay_ranks', '-1'))
    keys = [float(k) for k in info['histogram_keys'].split(';')]
    level = statistics.median(b - a for a, b in zip(keys, keys[1:]))
    pos = {i: (float(r['x']), float(r['y'])) for i, r in n.items()}
    h = {i: float(r['height']) for i, r in n.items()}
    rank = {i: float(r['rank']) for i, r in n.items()}
    river = sorted((i for i, r in n.items() if r['river_index'] != '-1'), key=lambda i: int(n[i]['river_index']))
    dr = {i: min(math.dist(pos[i], pos[j]) for j in river) for i in n}

    banks_of = {}            # nó de margem -> nós do leito de que ele é margem
    res = {'depth': [], 'ok': 0, 'tot': 0, 'thirds': [0, 0, 0], 'low': 0, 'fail': 0}
    for k, i in enumerate(river):
        a, b = pos[river[max(0, k - 1)]], pos[river[min(len(river) - 1, k + 1)]]
        t = (b[0] - a[0], b[1] - a[1])
        L, R = [], []
        for j in n:
            if n[j]['coast'] == '1' or dr[j] < 20 or not 20 <= math.dist(pos[i], pos[j]) <= 60:
                continue
            banks_of.setdefault(j, []).append(i)
            v = (pos[j][0] - pos[i][0], pos[j][1] - pos[i][1])
            (L if t[0] * v[1] - t[1] * v[0] > 0 else R).append(h[j])
        if not L or not R:
            continue
        res['tot'] += 1
        dmin = min(statistics.mean(L), statistics.mean(R)) - h[i]
        res['depth'].append(dmin / level)
        if dmin >= level - 1e-9:
            res['ok'] += 1
        else:
            res['fail'] += 1
            x = k / (len(river) - 1)
            res['thirds'][0 if x < 1 / 3 else 1 if x < 2 / 3 else 2] += 1
            res['low'] += h[i] <= keys[1] + 1e-9
    before = sum(1 for j, beds in banks_of.items()
                 if rank[j] < min(rank[i] + (delta if delta >= 0 else math.inf) for i in beds))
    same = sum(1 for j in banks_of if n[j]['height'] == nv[j]['height'])
    res['before'] = 100 * before / len(banks_of)
    res['same'] = 100 * same / len(banks_of)
    return res


def main():
    root = Path(sys.argv[1])
    print(f'# {root}\n')
    print('| D | Entalhe (%) | Profundidade (níveis) | Margens com senha antes da liberação (%) | '
          'Margens iguais a "nunca" (%) | Falhas: foz / meio / nascente | Falhas com leito nos 2 níveis mais baixos |')
    print('|---|---|---|---|---|---|---|')
    for m in MODES:
        seeds = sorted(p.name for p in (root / m).glob('seed-*'))
        rs = [analyse(root / m / s, root / 'channel-dnever' / s) for s in seeds]
        th = [sum(r['thirds'][k] for r in rs) for k in range(3)]
        print(f"| {m.replace('channel-d', '')} | {statistics.mean(100 * r['ok'] / r['tot'] for r in rs):.1f} | "
              f"{statistics.mean(d for r in rs for d in r['depth']):.2f} | "
              f"{statistics.mean(r['before'] for r in rs):.1f} | {statistics.mean(r['same'] for r in rs):.1f} | "
              f"{th[0]} / {th[1]} / {th[2]} | {sum(r['low'] for r in rs)} de {sum(r['fail'] for r in rs)} |")


if __name__ == '__main__':
    main()
