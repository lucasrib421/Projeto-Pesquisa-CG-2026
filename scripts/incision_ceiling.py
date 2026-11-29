#!/usr/bin/env python3
"""Teto geométrico do entalhe: quanto do leito ficaria entalhado se as margens não fossem afetadas pelo rio.

Para cada semente, combina a altura dos nós do leito da execução "nunca espalha" (channel-dnever: o leito
na cota pedida, quantizada) com as alturas das margens do controle (o terreno natural, sem rio) e aplica
a mesma regra de entalhe do metrics.py: o nó do leito fica pelo menos um nível abaixo da média da margem
esquerda E da direita (nós a 20-60 m dele e a pelo menos 20 m do traçado). A mesma semente gera o mesmo
grafo em todos os modos, então os nós se correspondem um a um.

Também mostra onde, ao longo do rio (da foz para a nascente), ficam os nós que não entalham.

Uso: python3 scripts/incision_ceiling.py results/experiment-delay/perfil-baixo [modo ...]
     (modos extras: mede o entalhe real deles com a mesma rotina, para comparar com o teto)
"""
import csv
import math
import statistics
import sys
from pathlib import Path


def load(run_dir):
    nodes = {int(r['id']): r for r in csv.DictReader(open(run_dir / 'nodes.csv'))}
    info = dict(l.split('=', 1) for l in (run_dir / 'run_info.txt').read_text().splitlines() if '=' in l)
    return nodes, [float(k) for k in info['histogram_keys'].split(';')]


def incision(nodes, bed_height, bank_height, keys):
    """Mesma regra do metrics.py; devolve (% entalhado, lista de (posição relativa no rio, entalhou?))."""
    pos = {i: (float(r['x']), float(r['y'])) for i, r in nodes.items()}
    river = sorted((i for i, r in nodes.items() if r['river_index'] != '-1'), key=lambda i: int(nodes[i]['river_index']))
    dist_river = {i: min(math.dist(pos[i], pos[j]) for j in river) for i in nodes}
    level = statistics.median(b - a for a, b in zip(keys, keys[1:]))
    out = []
    for k, i in enumerate(river):
        a, b = pos[river[max(0, k - 1)]], pos[river[min(len(river) - 1, k + 1)]]
        t = (b[0] - a[0], b[1] - a[1])
        left, right = [], []
        for j in nodes:
            if nodes[j]['coast'] == '1' or dist_river[j] < 20 or not 20 <= math.dist(pos[i], pos[j]) <= 60:
                continue
            v = (pos[j][0] - pos[i][0], pos[j][1] - pos[i][1])
            (left if t[0] * v[1] - t[1] * v[0] > 0 else right).append(bank_height[j])
        if not left or not right:
            continue
        ok = (statistics.mean(left) - bed_height[i] >= level - 1e-9 and
              statistics.mean(right) - bed_height[i] >= level - 1e-9)
        out.append((k / (len(river) - 1), ok))
    return 100.0 * sum(ok for _, ok in out) / len(out), out


def main():
    root = Path(sys.argv[1])
    extra = sys.argv[2:]
    seeds = sorted(p.name for p in (root / 'control').glob('seed-*'))
    rows = []
    misses = []
    for s in seeds:
        ctrl, keys = load(root / 'control' / s)
        never, _ = load(root / 'channel-dnever' / s)
        bed = {i: float(r['height']) for i, r in never.items()}
        banks = {i: float(r['height']) for i, r in ctrl.items()}
        ceil, detail = incision(never, bed, banks, keys)
        misses += [x for x, ok in detail if not ok]
        row = {'seed': s, 'teto': ceil}
        for m in extra:
            n, _ = load(root / m / s)
            h = {i: float(r['height']) for i, r in n.items()}
            row[m] = incision(n, h, h, keys)[0]
        rows.append(row)
    cols = ['teto'] + extra
    print(f'# {root}')
    print('| Semente | ' + ' | '.join(cols) + ' |')
    print('|---' * (len(cols) + 1) + '|')
    for r in rows:
        print(f"| {r['seed']} | " + ' | '.join(f'{r[c]:.1f}' for c in cols) + ' |')
    print('| **Média** | ' + ' | '.join(f"**{statistics.mean(r[c] for r in rows):.1f}**" for c in cols) + ' |')
    thirds = [sum(1 for x in misses if lo <= x < hi or (hi == 1 and x == 1)) for lo, hi in ((0, 1/3), (1/3, 2/3), (2/3, 1))]
    print(f'\nNós do leito que não entalham no teto, por terço do rio (foz → nascente): '
          f'{thirds[0]} / {thirds[1]} / {thirds[2]} (total {len(misses)}, somando as sementes)')


if __name__ == '__main__':
    main()
