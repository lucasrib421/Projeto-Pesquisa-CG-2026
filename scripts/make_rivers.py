#!/usr/bin/env python3
"""Gera e congela rios sintéticos para testar as variantes em outros traçados (experimento 6).

Regra (fixada antes de gerar qualquer terreno; ver docs/experimentos-drenagem.md):
  1. Terra e costa vêm do grafo de uma execução já publicada (controle, perfil baixo, semente 239): o grafo só
     tem nós sobre a terra, e os nós de borda são a costa. "Distância à costa" conta também a borda da caixa
     do domínio, porque a terra chega até ela.
  2. Fozes: nós de costa junto ao mar (a mais de 20 m da borda da caixa), ordenados ao longo da linha da costa
     pelo ângulo em torno do canto do mar (-500, 500); escolhidos nos quantis 0,1; 0,3; 0,5; 0,7; 0,9.
  3. Nascente comum: o nó mais distante da costa e da borda (o "interior" da ilha). Cada execução tem um rio
     só, então rios diferentes podem terminar no mesmo lugar sem se encontrarem.
  4. Traçado: caminho de menor custo no próprio grafo (sempre sobre a terra), da foz até a nascente. O custo
     de cada aresta é comprimento x (1 + 0,8 ruído) x (1 + 30 / distância à costa). O ruído é um campo suave
     em [0, 1], soma de 3 senoides com direção, comprimento de onda (150 a 300 m) e fase sorteados por um
     gerador com semente fixa, um por rio (2026 + índice da foz); ele faz o rio serpentear. O segundo fator
     afasta o rio da costa.
  5. Válido se, depois dos primeiros 100 m, o traçado fica a pelo menos 30 m da costa (fora da faixa da foz),
     e se é admissível no grafo de **cada uma das 5 sementes** (239-243; grafos dos controles publicados),
     com a mesma projeção do AppIso: passo de r/4 ao longo do traçado, nó mais próximo, sem lacunas entre nós
     consecutivos e a no máximo 3r do traçado. Se inválido, novo sorteio do ruído, até 50 tentativas por foz
     (contadas no manifesto).
  6. Perfil: o do perfil baixo original (0 na foz, 0,15 na nascente), em função do comprimento relativo,
     reamostrado em 26 pontos ao longo do caminho. O comprimento varia de rio para rio: o traçado original
     tem 613 m, mas o ponto mais interior fica a ~324 m da costa ou da borda.
  7. Mapa P de cada rio: mesma receita do segundo traçado do colega (gaussiana em torno do traçado, largura
     efetiva de 50 m depois da potência 4), 512 x 512.

Uso: python3 scripts/make_rivers.py      (recusa sobrescrever experiments/rivers/ se já existir)
     python3 scripts/make_rivers.py /tmp/rios-conferir    (gera em outra pasta, para comparar os hashes com
                                                          experiments/rivers/manifest.json)
"""
import csv
import hashlib
import heapq
import json
import math
import random
import struct
import sys
import zlib
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / 'experiments' / 'rivers'
RUN = REPO / 'results' / 'experiment-delay' / 'perfil-baixo' / 'control' / 'seed-239'
ORIGINAL = REPO / 'experiments' / 'river-fig11-perfil-baixo.csv'
RNG_SEED = 2026
QUANTILES = [0.1, 0.3, 0.5, 0.7, 0.9]
EDGE_MIN, COAST_MIN, MOUTH_ZONE, ATTEMPTS, NPOINTS = 20.0, 30.0, 100.0, 50, 26


def read_trace(path):
    lines = [l for l in path.read_text().splitlines() if l.strip() and not l.startswith('#')]
    rows = list(csv.reader(lines))
    if rows and rows[0][0] == 'x':
        rows = rows[1:]
    return [tuple(map(float, r)) for r in rows]


def arc(points):
    s = [0.0]
    for a, b in zip(points, points[1:]):
        s.append(s[-1] + math.dist(a[:2], b[:2]))
    return s


def png_gray(path, rows):
    chunk = lambda k, d: struct.pack('>I', len(d)) + k + d + struct.pack('>I', zlib.crc32(k + d) & 0xffffffff)
    path.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', len(rows[0]), len(rows), 8, 0, 0, 0, 0)) +
                     chunk(b'IDAT', zlib.compress(b''.join(b'\0' + r for r in rows), 9)) + chunk(b'IEND', b''))


def proba_map(curve):
    """Mesma receita de scripts/prepare_confirmation.py (segundo traçado do colega)."""
    sigma = 2 * 50 / (2 * math.sqrt(2 * math.log(2)))
    segs = [(a[0], a[1], b[0] - a[0], b[1] - a[1], (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) for a, b in zip(curve, curve[1:])]
    rows, size = [], 512
    for j in range(size):
        row, y = bytearray(), 500 - j * 1000 / (size - 1)
        for i in range(size):
            x, best = -500 + i * 1000 / (size - 1), float('inf')
            for ax, ay, vx, vy, l2 in segs:
                t = max(0, min(1, ((x - ax) * vx + (y - ay) * vy) / l2))
                best = min(best, (x - ax - t * vx) ** 2 + (y - ay - t * vy) ** 2)
            row.append(round(255 * math.exp(-best / (2 * sigma * sigma))))
        rows.append(bytes(row))
    return rows


def resample(path_pts, n):
    s = arc(path_pts)
    out = []
    for k in range(n):
        t = k / (n - 1) * s[-1]
        j = min(max(i for i in range(len(s)) if s[i] <= t + 1e-9), len(path_pts) - 2)
        f = (t - s[j]) / (s[j + 1] - s[j])
        out.append((path_pts[j][0] + f * (path_pts[j + 1][0] - path_pts[j][0]), path_pts[j][1] + f * (path_pts[j + 1][1] - path_pts[j][1])))
    return out, s[-1]


def load_graph(run_dir):
    nodes = {int(r['id']): (float(r['x']), float(r['y'])) for r in csv.DictReader(open(run_dir / 'nodes.csv'))}
    neigh = {i: set() for i in nodes}
    for r in csv.DictReader(open(run_dir / 'edges.csv')):
        a, b = int(r['a']), int(r['b'])
        neigh[a].add(b)
        neigh[b].add(a)
    info = dict(l.split('=', 1) for l in (run_dir / 'run_info.txt').read_text().splitlines() if '=' in l)
    return nodes, neigh, float(info['poisson_radius'])


def admissible(curve, graph):
    """Mesma projeção de river-experiment.cpp (MapRiverToGraph, CountGaps e o limite de 3r)."""
    nodes, neigh, radius = graph
    ids = list(nodes)
    step, mapped, used, max_snap = radius / 4, [], set(), 0.0
    for a, b in zip(curve, curve[1:]):
        n = max(1, math.ceil(math.dist(a[:2], b[:2]) / step))
        for s in range(n + 1):
            t = s / n
            q = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
            best = min(ids, key=lambda i: (nodes[i][0] - q[0]) ** 2 + (nodes[i][1] - q[1]) ** 2)
            max_snap = max(max_snap, math.dist(nodes[best], q))
            if best not in used:
                used.add(best)
                mapped.append(best)
    gaps = sum(1 for u, v in zip(mapped, mapped[1:]) if v not in neigh[u])
    return len(mapped) >= 2 and gaps == 0 and max_snap <= 3 * radius


def main():
    global OUT
    if len(sys.argv) > 1:
        OUT = Path(sys.argv[1]).resolve()
    if OUT.exists():
        sys.exit(f'{OUT} já existe: os rios estão congelados; não regenerar depois de ver resultados')
    nodes = {int(r['id']): r for r in csv.DictReader(open(RUN / 'nodes.csv'))}
    pos = {i: (float(r['x']), float(r['y'])) for i, r in nodes.items()}
    neigh = {i: [] for i in nodes}
    for r in csv.DictReader(open(RUN / 'edges.csv')):
        a, b = int(r['a']), int(r['b'])
        neigh[a].append(b)
        neigh[b].append(a)
    coast = [i for i, r in nodes.items() if r['coast'] == '1']
    dcoast = {i: min(min(math.dist(pos[i], pos[c]) for c in coast), 500 - abs(pos[i][0]), 500 - abs(pos[i][1])) for i in nodes}
    sea_coast = sorted((c for c in coast if max(abs(pos[c][0]), abs(pos[c][1])) < 500 - EDGE_MIN),
                       key=lambda c: math.atan2(pos[c][1] - 500, pos[c][0] + 500))
    source = max(nodes, key=lambda i: dcoast[i])
    graphs = [load_graph(RUN.parent / f'seed-{s}') for s in (239, 240, 241, 242, 243)]

    original = read_trace(ORIGINAL)
    s_orig = arc(original)
    length = s_orig[-1]

    def profile(u):
        t = u * length
        for k in range(len(original) - 1):
            if s_orig[k] <= t <= s_orig[k + 1] + 1e-9:
                return original[k][2] + (original[k + 1][2] - original[k][2]) * (t - s_orig[k]) / (s_orig[k + 1] - s_orig[k])
        return original[-1][2]

    rivers = []
    for qi, q in enumerate(QUANTILES):
        rng = random.Random(RNG_SEED + qi)   # um gerador por rio: tentativas a mais em um rio não mudam os outros
        mouth = sea_coast[min(len(sea_coast) - 1, int(q * len(sea_coast)))]
        for attempt in range(1, ATTEMPTS + 1):
            waves = [(rng.uniform(0, 2 * math.pi), rng.uniform(150, 300), rng.uniform(0, 2 * math.pi)) for _ in range(3)]
            noise = lambda p: sum(0.5 + 0.5 * math.sin(2 * math.pi * (p[0] * math.cos(a) + p[1] * math.sin(a)) / lam + ph)
                                  for a, lam, ph in waves) / 3
            cost = lambda i, j: (math.dist(pos[i], pos[j]) * (1 + 0.8 * noise(((pos[i][0] + pos[j][0]) / 2, (pos[i][1] + pos[j][1]) / 2)))
                                 * (1 + 30 / max(min(dcoast[i], dcoast[j]), 1)))
            best, prev, heap = {mouth: 0.0}, {}, [(0.0, mouth)]
            while heap:
                c, u = heapq.heappop(heap)
                if u == source:
                    break
                if c > best[u]:
                    continue
                for v in neigh[u]:
                    nc = c + cost(u, v)
                    if nc < best.get(v, math.inf):
                        best[v], prev[v] = nc, u
                        heapq.heappush(heap, (nc, v))
            path = [source]
            while path[-1] != mouth:
                path.append(prev[path[-1]])
            path.reverse()
            s = arc([pos[i] for i in path])
            if not all(dcoast[i] >= COAST_MIN for i, si in zip(path, s) if si > MOUTH_ZONE):
                continue
            pts, total = resample([pos[i] for i in path], NPOINTS)
            # coordenadas como serão gravadas no CSV (7 casas)
            curve = [(round(x, 7), round(y, 7), profile(k / (NPOINTS - 1))) for k, (x, y) in enumerate(pts)]
            if all(admissible(curve, g) for g in graphs):
                break
        else:
            sys.exit(f'Foz {qi + 1} (quantil {q}): nenhum traçado válido em {ATTEMPTS} tentativas; revisar a regra antes de congelar')
        rivers.append({'name': f'rio-{qi + 1}', 'quantile': q, 'attempts': attempt, 'mouth_node': mouth,
                       'mouth': pos[mouth], 'length_m': round(total, 1), 'straight_m': round(math.dist(pos[mouth], pos[source]), 1),
                       'waves': [[round(a, 4), round(l, 1), round(p, 4)] for a, l, p in waves], 'curve': curve})

    OUT.mkdir(parents=True)
    manifest = {'status': 'frozen before generation of any terrain', 'rule': __doc__.split('Uso:')[0].strip(),
                'graph_source': str(RUN.relative_to(REPO)), 'original_trace': str(ORIGINAL.relative_to(REPO)),
                'rng_seed': RNG_SEED, 'original_length_m': round(length, 1), 'source_node': source, 'source': pos[source],
                'rivers': [], 'sha256': {}}
    for r in rivers:
        csv_path, png_path = OUT / f"{r['name']}.csv", OUT / f"{r['name']}-proba.png"
        with open(csv_path, 'w', newline='') as f:
            w = csv.writer(f, lineterminator='\n')
            w.writerow(['x', 'y', 'elevation'])
            w.writerows((f'{x:.7f}', f'{y:.7f}', f'{h:.7f}') for x, y, h in r['curve'])
        png_gray(png_path, proba_map(r['curve']))
        manifest['rivers'].append({k: v for k, v in r.items() if k != 'curve'})
        for p in (csv_path, png_path):
            manifest['sha256'][p.name] = hashlib.sha256(p.read_bytes()).hexdigest()
    (OUT / 'manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    for r in manifest['rivers']:
        print({k: r[k] for k in ('name', 'mouth', 'length_m', 'straight_m', 'attempts')})


if __name__ == '__main__':
    main()
