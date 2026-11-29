#!/usr/bin/env python3
"""Experimento 10: drenagem no campo interpolado (field.bin), com as depressões preenchidas como em SIG.

Por execução:
  1. saídas = pontos de mar (fora de domain.bin); a borda da caixa não é saída (como no grafo);
  2. preenchimento priority-flood com epsilon a partir do mar (todo ponto de terra ganha um caminho estritamente
     descendente até o mar); epsilon = 1e-6 da amplitude de alturas;
  3. direção D8 (vizinho de maior declive, altura/distância) e acumulação em pontos;
  4. rio no campo = pontos a até 6 m da linha que liga os nós do leito do grafo, em ordem;
  5. medidas: caminho sobre o traçado (fração do percurso, de cada ponto do rio até o mar, a até 20 m do rio),
     rio na rede de canais (pontos do rio com acumulação >= 1% dos pontos de terra) e bacia do rio (pontos de terra
     cujo caminho passa pelo rio antes do mar); descritiva: fração da terra elevada pelo preenchimento (raised_pct): depressões fechadas e também áreas
     planas, que o epsilon eleva para criar a descida.

Uso: python3 scripts/field_drainage.py            (todas as condições dos 7 traçados, perfil baixo; ~minutos)
     python3 scripts/field_drainage.py pasta-de-execução [--svg]   (uma execução; --svg desenha a rede no campo)
Escreve results/summary/drenagem-campo.csv e drenagem-campo.md (modo completo).
"""
import csv
import heapq
import math
import statistics
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from field_data import FieldData  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
RIVER_M, NEAR_M, STREAM_FRAC = 6.0, 20.0, 0.01
NB = [(-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)]


def bed_polyline(run_dir):
    nodes = list(csv.DictReader(open(run_dir / 'nodes.csv')))
    bed = sorted((r for r in nodes if r['river_index'] != '-1'), key=lambda r: int(r['river_index']))
    return [(float(r['x']), float(r['y'])) for r in bed]


def mask_near(f, poly, radius):
    """Pontos do campo a até `radius` metros da poligonal (percorre só a vizinhança de cada segmento)."""
    out = set()
    for (ax, ay), (bx, by) in zip(poly, poly[1:]):
        vx, vy = bx - ax, by - ay
        l2 = vx * vx + vy * vy
        i0 = max(0, int((min(ax, bx) - radius - f.x0) / f.dx) - 1)
        i1 = min(f.nx - 1, int((max(ax, bx) + radius - f.x0) / f.dx) + 1)
        j0 = max(0, int((min(ay, by) - radius - f.y0) / f.dy) - 1)
        j1 = min(f.ny - 1, int((max(ay, by) + radius - f.y0) / f.dy) + 1)
        for j in range(j0, j1 + 1):
            y = f.y0 + j * f.dy
            for i in range(i0, i1 + 1):
                x = f.x0 + i * f.dx
                t = 0.0 if l2 == 0 else max(0.0, min(1.0, ((x - ax) * vx + (y - ay) * vy) / l2))
                if (x - ax - t * vx) ** 2 + (y - ay - t * vy) ** 2 <= radius * radius:
                    out.add(j * f.nx + i)
    return out


def fill_and_route(nx, ny, dx, dy, z0, land):
    """Núcleo da drenagem no campo, sem arquivos (testado em tests/test_field_drainage.py).

    z0: alturas em ordem de linha (c = j*nx + i); land: 1 para terra, 0 para mar.
    Devolve (z preenchido, receptor D8 de cada ponto, acumulação, pontos de terra do mais baixo ao mais alto,
    quantos pontos o preenchimento elevou: depressões e também áreas planas)."""
    n = nx * ny
    lo, hi = min(z0), max(z0)
    eps = 1e-6 * (hi - lo)
    z = list(z0)
    # Priority-flood + epsilon a partir do mar
    done = bytearray(n)
    heap = []
    for c in range(n):
        if not land[c]:
            done[c] = 1
    for c in range(n):
        if land[c]:
            i, j = c % nx, c // nx
            if any(0 <= i + di < nx and 0 <= j + dj < ny and not land[(j + dj) * nx + i + di] for di, dj in NB):
                done[c] = 1
                heapq.heappush(heap, (z[c], c))
    filled_count = 0
    while heap:
        zc, c = heapq.heappop(heap)
        i, j = c % nx, c // nx
        for di, dj in NB:
            ii, jj = i + di, j + dj
            if 0 <= ii < nx and 0 <= jj < ny:
                m = jj * nx + ii
                if not done[m]:
                    done[m] = 1
                    if z[m] <= zc + eps:
                        z[m] = zc + eps
                        filled_count += z0[m] < z[m] - eps * 0.5
                    heapq.heappush(heap, (z[m], m))
    # D8
    rec = [-1] * n
    dist = {(di, dj): math.hypot(di * dx, dj * dy) for di, dj in NB}
    for c in range(n):
        if not land[c]:
            continue
        i, j = c % nx, c // nx
        best, bs, sea = -1, 0.0, -1
        for di, dj in NB:
            ii, jj = i + di, j + dj
            if 0 <= ii < nx and 0 <= jj < ny:
                m = jj * nx + ii
                if not land[m] and sea < 0:
                    sea = m
                s = (z[c] - z[m]) / dist[(di, dj)]
                if s > bs:
                    best, bs = m, s
        # Ponto de terra junto ao mar sem vizinho mais baixo: o campo interpolado sobre o mar não é sempre baixo,
        # mas esses pontos são saídas (de onde o preenchimento começa) e escoam para o mar.
        if best < 0 and sea >= 0:
            best = sea
        rec[c] = best   # depois do preenchimento sempre existe; -1 só se algo der errado (contado)
    order = sorted((c for c in range(n) if land[c]), key=lambda c: z[c])          # do mais baixo ao mais alto
    acc = [1 if land[c] else 0 for c in range(n)]
    for c in reversed(order):
        r = rec[c]
        if r >= 0 and land[r]:
            acc[r] += acc[c]
    return z, rec, acc, order, filled_count


def basin_cells(order, rec, land, river):
    """Pontos de terra cujo caminho passa pelo rio antes do mar (do mais baixo ao mais alto: o receptor já está
    decidido quando o ponto é visitado)."""
    reach = bytearray(len(rec))
    for c in order:
        r = rec[c]
        reach[c] = 1 if c in river else (reach[r] if r >= 0 and land[r] else 0)
    return {c for c in order if reach[c]}


def analyse(run_dir, want_svg=False):
    f = FieldData(run_dir)
    nx, ny = f.nx, f.ny
    land = f.land
    n = nx * ny
    z, rec, acc, order, filled_count = fill_and_route(nx, ny, f.dx, f.dy, f.values, land)
    land_n = sum(land)
    poly = bed_polyline(run_dir)
    river = mask_near(f, poly, RIVER_M) & {c for c in range(n) if land[c]}
    near = mask_near(f, poly, NEAR_M)
    basin = 100.0 * len(basin_cells(order, rec, land, river)) / land_n
    on_trace = []
    for c in river:
        k, steps, inside = c, 0, 0
        while k >= 0 and land[k] and steps < n:
            steps += 1
            inside += k in near
            k = rec[k]
        on_trace.append(inside / steps)
    thr = STREAM_FRAC * land_n
    res = {'run': str(run_dir.relative_to(REPO)), 'land_cells': land_n, 'river_cells': len(river),
           'raised_pct': 100.0 * filled_count / land_n, 'field_basin_pct': basin,
           'field_path_on_trace_pct': 100.0 * statistics.mean(on_trace) if on_trace else 0.0,
           'field_river_on_stream_pct': 100.0 * sum(acc[c] >= thr for c in river) / len(river) if river else 0.0,
           'no_receiver_cells': sum(1 for c in order if rec[c] < 0)}
    if want_svg is True:
        write_svg(run_dir, f, rec, acc, land, poly, thr)
    if want_svg == 'segments':
        # para figuras do artigo: segmentos da rede (pontos com acumulação >= 1/5 do limiar), em metros
        res['_segments'] = [((f.x0 + (c % nx) * f.dx, f.y0 + (c // nx) * f.dy),
                             (f.x0 + (rec[c] % nx) * f.dx, f.y0 + (rec[c] // nx) * f.dy), acc[c] / (thr / 5))
                            for c in range(n) if land[c] and acc[c] >= thr / 5 and rec[c] >= 0]
        res['_poly'] = poly
    return res


def write_svg(run_dir, f, rec, acc, land, poly, thr):
    """Rede de escoamento no campo (pontos com acumulação >= 1/5 do limiar da rede) sobre o terrain.png."""
    W = 800
    X = lambda i: (f.x0 + i * f.dx + 500) * W / 1000
    Y = lambda j: (500 - (f.y0 + j * f.dy)) * W / 1000
    lines = []
    for c in range(len(rec)):
        if land[c] and acc[c] >= thr / 5 and rec[c] >= 0:
            i, j, m = c % f.nx, c // f.nx, rec[c]
            w = 0.5 + 1.2 * math.log10(acc[c] / (thr / 5))
            lines.append(f'<line x1="{X(i):.1f}" y1="{Y(j):.1f}" x2="{X(m % f.nx):.1f}" y2="{Y(m // f.nx):.1f}" stroke-width="{w:.2f}"/>')
    trace = ' '.join(f'{(x + 500) * W / 1000:.1f},{(500 - y) * W / 1000:.1f}' for x, y in poly)
    (run_dir / 'drainage-field.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{W}"><image href="terrain.png" width="{W}" height="{W}"/>'
        '<g stroke="#00b8d4" stroke-linecap="round">' + ''.join(lines) + '</g>'
        f'<polyline points="{trace}" fill="none" stroke="#d32f2f" stroke-width="2" stroke-dasharray="6 4"/></svg>', encoding='utf-8')


_ORIG = {'control': 'experiment-river/perfil-baixo/control', 'baseline': 'experiment-river/perfil-baixo/baseline',
         'reserve': 'experiment-river/perfil-baixo/reserve', 'passive': 'experiment-river/perfil-baixo/passive',
         'channel': 'experiment-river/perfil-baixo/channel'}
_ORIG.update({f'channel-d{d}': f'experiment-delay/perfil-baixo/channel-d{d}' for d in ('0.25', '0.5', '0.75', '1', '1.5', '2', '3', '4')})
TRACES = [('original', _ORIG, 'experiment-band/perfil-baixo'),
          ('segundo', {}, 'experiment-confirm/perfil-baixo')] + \
         [(f'rio-{k}', {}, f'experiment-rivers/perfil-rio-{k}') for k in range(1, 6)]
# Experimento 10: as 7 primeiras. Experimento 11: todas as variantes do perfil baixo. Experimento 12: pentes largos.
CONDITIONS = ['control', 'baseline', 'channel-d2', 'pente-60-100-n0', 'pente-20-40-n2', 'pente-duplo', 'pente-duplo-fechado',
              'reserve', 'passive', 'channel', 'channel-d0.25', 'channel-d0.5', 'channel-d0.75', 'channel-d1', 'channel-d1.5',
              'channel-d3', 'channel-d4', 'faixa-20-40-n1', 'faixa-60-100-n0', 'pente-20-40-n1',
              'pente-largo-B', 'pente-duplo-largo']
EXP10 = CONDITIONS[:7]


def run_dirs():
    out = []
    for name, special, default in TRACES:
        for cond in CONDITIONS:
            base = REPO / 'results' / special.get(cond, f'{default}/{cond}')
            for s in range(239, 244):
                d = base / f'seed-{s}'
                if (d / 'nodes.csv').exists():
                    out.append((name, cond, s, d))
    return out


def graph_basin(run_dir):
    for r in csv.DictReader(open(run_dir.parent.parent / 'drainage_summary.csv')):
        if r['mode'] == run_dir.parent.name and r['seed'] == run_dir.name.split('-')[1]:
            return float(r['river_basin_pct'])
    return None


def main():
    if len(sys.argv) > 1 and sys.argv[1] != '-j':
        print(analyse(Path(sys.argv[1]).resolve(), '--svg' in sys.argv))
        return
    jobs = run_dirs()
    missing = [str(d) for _, _, _, d in jobs if not (d / 'field.bin').exists()]
    if missing:
        sys.exit(f'{len(missing)} execuções sem campo exportado. Rode antes: python3 scripts/export_fields.py -j 4')
    with ProcessPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(analyse, [d for *_, d in jobs]))
    rows = []
    for (name, cond, s, d), r in zip(jobs, results):
        rows.append({'trace': name, 'condition': cond, 'seed': s, 'graph_basin_pct': graph_basin(d), **r})
    out = REPO / 'results' / 'summary' / 'drenagem-campo.csv'
    with open(out, 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    write_md(rows)


def write_md(rows):
    br = lambda v: f'{v:.1f}'.replace('.', ',')
    mean = lambda tr, c, k: statistics.mean(r[k] for r in rows if r['trace'] == tr and r['condition'] == c) \
        if any(r['trace'] == tr and r['condition'] == c for r in rows) else None
    traces = list(dict.fromkeys(r['trace'] for r in rows))
    # Tabelas e previsões do experimento 10: só as 7 condições dele (as demais vão para scripts/criterion_field.py)
    rows = [r for r in rows if r['condition'] in EXP10]
    conds = [c for c in EXP10 if any(r['condition'] == c for r in rows)]
    names = {'control': 'Controle', 'baseline': 'Referência', 'channel-d2': 'D = 2', 'pente-60-100-n0': 'Pente B',
             'pente-20-40-n2': 'Pente +2', 'pente-duplo': 'Pente duplo', 'pente-duplo-fechado': 'Duplo fechado'}
    md = ['# Drenagem no campo interpolado (experimento 10)\n',
          'Perfil baixo, média das sementes 239–243. Depressões preenchidas (priority-flood + ε), D8, rio = pontos a até '
          '6 m da linha do leito. Cada célula: bacia no **campo** / bacia no **grafo** (% do terreno).\n',
          '| Traçado | ' + ' | '.join(names[c] for c in conds) + ' |', '|---|' + '---|' * len(conds)]
    for tr in traces:
        cells = []
        for c in conds:
            fb, gb = mean(tr, c, 'field_basin_pct'), mean(tr, c, 'graph_basin_pct')
            cells.append('—' if fb is None else f'{br(fb)} / {br(gb)}')
        md.append(f'| {tr} | ' + ' | '.join(cells) + ' |')
    md += ['\n## Terra elevada pelo preenchimento: depressões e áreas planas (%)\n',
           '| Traçado | ' + ' | '.join(names[c] for c in conds) + ' |', '|---|' + '---|' * len(conds)]
    for tr in traces:
        md.append(f'| {tr} | ' + ' | '.join('—' if mean(tr, c, 'raised_pct') is None else br(mean(tr, c, 'raised_pct'))
                                            for c in conds) + ' |')
    md += ['\n## Caminho sobre o traçado e rio na rede de canais, no campo (%)\n',
           '| Traçado | ' + ' | '.join(names[c] for c in conds) + ' |', '|---|' + '---|' * len(conds)]
    for tr in traces:
        md.append(f'| {tr} | ' + ' | '.join('—' if mean(tr, c, 'field_path_on_trace_pct') is None else
                                            f"{br(mean(tr, c, 'field_path_on_trace_pct'))} / {br(mean(tr, c, 'field_river_on_stream_pct'))}"
                                            for c in conds) + ' |')
    # previsões (a) a (d)
    def basin(tr, c, k='field_basin_pct'):
        return mean(tr, c, k)
    a = sum(1 for tr in traces if basin(tr, 'channel-d2') < basin(tr, 'baseline'))
    with_p2 = [tr for tr in traces if basin(tr, 'pente-20-40-n2') is not None]
    b = sum(1 for tr in with_p2 if basin(tr, 'pente-20-40-n2') > basin(tr, 'channel-d2'))
    c = sum(1 for tr in traces if abs(basin(tr, 'pente-duplo') - basin(tr, 'baseline')) < abs(basin(tr, 'channel-d2') - basin(tr, 'baseline')))
    pairs = [(basin(tr, k, 'graph_basin_pct'), basin(tr, k)) for tr in traces for k in conds if basin(tr, k) is not None]
    gx, fy = [p[0] for p in pairs], [p[1] for p in pairs]
    mg, mf = statistics.mean(gx), statistics.mean(fy)
    r = sum((g - mg) * (v - mf) for g, v in pairs) / math.sqrt(sum((g - mg) ** 2 for g in gx) * sum((v - mf) ** 2 for v in fy))
    within = sum(1 for g, v in pairs if abs(g - v) <= 15)
    md += ['\n## Previsões\n',
           f'- (a) D = 2 abaixo da referência no campo: {a} de {len(traces)} traçados (previsto ≥ 6).',
           f'- (b) pente +2 acima de D = 2 no campo: {b} de {len(with_p2)} (previsto ≥ 4).',
           f'- (c) pente duplo mais perto da referência que D = 2: {c} de {len(traces)} (previsto ≥ 6).',
           f'- (d) correlação de Pearson entre bacia no grafo e no campo, sobre {len(pairs)} pares (traçado, condição): '
           f'{r:.2f} (previsto ≥ 0,70).',
           f'- Diferença campo − grafo de até 15 p.p.: {within} de {len(pairs)} pares.']
    (REPO / 'results' / 'summary' / 'drenagem-campo.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    print('\n'.join(md))


if __name__ == '__main__':
    main()
