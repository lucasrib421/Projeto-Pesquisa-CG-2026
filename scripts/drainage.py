#!/usr/bin/env python3
"""Drenagem do terreno gerado: para onde a água escorre e se ela segue o rio desenhado.

Uso: python3 scripts/drainage.py results/experiment-delay/perfil-baixo [modo ...]

Lê <pasta>/<modo>/seed-<n>/{nodes.csv,edges.csv}. Sem modos na linha de comando, usa todos.
Escreve, para cada execução, <execução>/drainage.svg (rede de drenagem sobre o terreno) e, na pasta,
drainage_summary.csv (uma linha por execução) e drainage.md (média ± desvio por modo e diferença
para o controle com as mesmas sementes).

Regra de escoamento: cada nó fora da costa manda a água para o vizinho de menor senha (rank).
Como a altura cresce com a senha, esse vizinho é também o mais baixo; entre vizinhos da mesma
altura (o terreno só tem 12), vence o que o crescimento alcançou antes, isto é, o lado de onde o
terreno vem subindo. Pela garantia do artigo (todo nó fora da costa tem um vizinho de senha menor),
o caminho sempre desce e termina na costa: não há poças nem ciclos.
"""
import csv
import math
import statistics
import sys
from pathlib import Path

NEAR_TRACE_M = 20   # "sobre o rio": a até 20 m de um nó do rio (~ distância entre nós vizinhos)
MOUTH_ZONE_M = 30   # "chegou à foz": terminou num nó da costa a até 30 m da foz desenhada
STREAM_MIN = 30     # rede de canais: nós que recebem a água de pelo menos 30 nós (~1% do terreno)


def flow(run_dir):
    """Escoamento de uma execução: (nós, posições, costa, destino da água, área drenada, nós a montante, rio)."""
    nodes = {int(r['id']): r for r in csv.DictReader(open(run_dir / 'nodes.csv'))}
    neigh = {i: [] for i in nodes}
    for r in csv.DictReader(open(run_dir / 'edges.csv')):
        a, b = int(r['a']), int(r['b'])
        neigh[a].append(b)
        neigh[b].append(a)
    rank = {i: float(r['rank']) for i, r in nodes.items()}
    pos = {i: (float(r['x']), float(r['y'])) for i, r in nodes.items()}
    coast = {i for i, r in nodes.items() if r['coast'] == '1'}
    down = {}
    pits = []
    for i in nodes:
        if i in coast:
            continue
        j = min(neigh[i], key=lambda k: rank[k])
        if rank[j] >= rank[i]:
            # Poça: nenhum vizinho mais baixo. Nos modos do artigo isso não acontece (garantia do grafo);
            # quando acontece (ex.: faixa semeada do experimento 2), a água para ali e não chega à costa.
            pits.append(i)
            continue
        down[i] = j
    if pits:
        print(f'AVISO {run_dir}: {len(pits)} poças (nós sem vizinho mais baixo); a água para nelas', file=sys.stderr)
    acc = {i: 1 for i in nodes}
    upstream = {i: [] for i in nodes}
    for i in sorted(down, key=lambda k: -rank[k]):
        acc[down[i]] += acc[i]
        upstream[down[i]].append(i)
    river = sorted((i for i, r in nodes.items() if r['river_index'] != '-1'), key=lambda i: int(nodes[i]['river_index']))
    return nodes, pos, coast, down, acc, upstream, river


def run_drainage(run_dir):
    # Área drenada (em nós; o grafo é uniforme, então cada nó representa ~a mesma área)
    # e ordem de Strahler, processando do mais alto para o mais baixo.
    nodes, pos, coast, down, acc, upstream, river = flow(run_dir)
    rank = {i: float(r['rank']) for i, r in nodes.items()}
    land = len(nodes) - len(coast)
    strahler = {}
    for i in sorted(nodes, key=lambda k: -rank[k]):
        ups = [strahler[u] for u in upstream[i] if acc[u] >= STREAM_MIN]
        if acc[i] < STREAM_MIN:
            continue
        if not ups:
            strahler[i] = 1
        else:
            top = max(ups)
            strahler[i] = top + 1 if ups.count(top) >= 2 else top

    # Poças e a parte do terreno cuja água termina nelas (0 nos modos do artigo)
    pits = [i for i in nodes if i not in coast and i not in down]
    to_pit = 0
    for i in nodes:
        if i in coast:
            continue
        k = i
        while k in down:
            k = down[k]
        to_pit += k not in coast
    m = {'mode': run_dir.parent.name, 'seed': int(run_dir.name.split('-')[1]), 'land_nodes': land,
         'stream_nodes_pct': 100.0 * sum(1 for i in nodes if i not in coast and acc[i] >= STREAM_MIN) / land,
         'pit_nodes': len(pits), 'pit_drained_pct': 100.0 * to_pit / land}

    if river:
        river_set = set(river)
        mouth = river[0]
        mouth_zone = {c for c in coast if math.dist(pos[c], pos[mouth]) <= MOUTH_ZONE_M} | ({mouth} & coast)
        near = {i for i in nodes if min(math.dist(pos[i], pos[r]) for r in river) <= NEAR_TRACE_M}

        reach_mouth = 0
        on_trace = []
        for r in river:
            if r in coast:
                continue
            path = [r]
            while path[-1] in down:
                path.append(down[path[-1]])
            reach_mouth += path[-1] in mouth_zone
            on_trace.append(sum(1 for k in path if k in near) / len(path))
        n = len(on_trace)

        # Bacia do rio: nós cuja água passa por algum nó do rio antes de chegar à costa
        basin = 0
        for i in down:
            k = i
            while k in down and k not in river_set:
                k = down[k]
            basin += k in river_set

        m.update({
            'river_nodes': len(river),
            'reach_mouth_pct': 100.0 * reach_mouth / n,
            'path_on_trace_pct': 100.0 * statistics.mean(on_trace),
            'river_basin_pct': 100.0 * basin / land,
            'mouth_area_pct': 100.0 * sum(acc[c] - 1 for c in mouth_zone) / land,
            'mouth_strahler': max((strahler.get(u, 0) for c in mouth_zone for u in upstream[c]), default=0),
            'river_on_stream_pct': 100.0 * sum(1 for r in river if acc[r] >= STREAM_MIN) / len(river),
        })
        write_svg(run_dir, nodes, pos, down, acc, river)
    return m


def write_svg(run_dir, nodes, pos, down, acc, river):
    """Rede de drenagem sobre terrain.png: traço mais grosso = mais água; rio desenhado tracejado."""
    xy = lambda i: (pos[i][0] + 500, 500 - pos[i][1])  # mesma orientação do terreno (ver compare_page.py)
    lines = []
    for i, j in down.items():
        if acc[i] < 5:
            continue
        (x1, y1), (x2, y2) = xy(i), xy(j)
        w = 0.6 + 1.4 * math.log10(acc[i])
        lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke-width="{w:.2f}"/>')
    trace = ' '.join(f'{xy(i)[0]:.1f},{xy(i)[1]:.1f}' for i in river)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" width="800" height="800">'
           '<image href="terrain.png" x="0" y="0" width="1000" height="1000"/>'
           '<g stroke="#1565c0" stroke-linecap="round">' + ''.join(lines) + '</g>'
           f'<polyline points="{trace}" fill="none" stroke="#d32f2f" stroke-width="2" stroke-dasharray="6 4"/>'
           '</svg>')
    (run_dir / 'drainage.svg').write_text(svg, encoding='utf-8')


COLS = [('reach_mouth_pct', 'Água do leito chega à foz (%)', 1),
        ('path_on_trace_pct', 'Caminho da água sobre o rio (%)', 1),
        ('river_on_stream_pct', 'Leito na rede de canais (%)', 1),
        ('river_basin_pct', 'Bacia do rio (% do terreno)', 1),
        ('mouth_area_pct', 'Área drenada na foz (% do terreno)', 1),
        ('mouth_strahler', 'Ordem de Strahler na foz', 1),
        ('stream_nodes_pct', 'Rede de canais (% do terreno)', 1),
        ('pit_drained_pct', 'Terreno que drena para poças (%)', 1)]


def main():
    root = Path(sys.argv[1])
    only = set(sys.argv[2:])
    runs = sorted(p.parent for p in root.glob('*/seed-*/nodes.csv') if not only or p.parent.parent.name in only)
    if not runs:
        sys.exit(f'Nenhuma execução encontrada em {root}')
    rows = [run_drainage(r) for r in runs]

    fields = list(dict.fromkeys(k for r in rows for k in r))
    with open(root / 'drainage_summary.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    modes = sorted({r['mode'] for r in rows}, key=lambda m: (m != 'control', m != 'baseline', m))
    fmt = lambda v, d: f'{statistics.mean(v):.{d}f} ± {statistics.stdev(v) if len(v) > 1 else 0.0:.{d}f}'
    out = ['# Drenagem\n', f'Média ± desvio padrão entre sementes. Rede de canais: nós com área drenada ≥ {STREAM_MIN} nós. '
           f'"Sobre o rio": a até {NEAR_TRACE_M} m do traçado. "Foz": costa a até {MOUTH_ZONE_M} m da foz desenhada.\n',
           '| Modo | Execuções | ' + ' | '.join(c[1] for c in COLS) + ' |', '|---|---|' + '---|' * len(COLS)]
    for mode in modes:
        sel = [r for r in rows if r['mode'] == mode]
        out.append(f'| {mode} | {len(sel)} | ' + ' | '.join(fmt([r[k] for r in sel], d) for k, _, d in COLS) + ' |')

    control = {r['seed']: r for r in rows if r['mode'] == 'control'}
    if control and len(modes) > 1:
        out += ['\n## Diferença para o controle (mesmas sementes, em pontos percentuais)\n',
                '| Modo | ' + ' | '.join(c[1] for c in COLS[:5]) + ' |', '|---|' + '---|' * 5]
        for mode in modes:
            if mode == 'control':
                continue
            sel = [r for r in rows if r['mode'] == mode and r['seed'] in control]
            cells = [f'{statistics.mean(r[k] - control[r["seed"]][k] for r in sel):+.1f}' for k, _, _ in COLS[:5]]
            out.append(f'| {mode} | ' + ' | '.join(cells) + ' |')
    text = '\n'.join(out) + '\n'
    (root / 'drainage.md').write_text(text, encoding='utf-8')
    print(text)


if __name__ == '__main__':
    main()
