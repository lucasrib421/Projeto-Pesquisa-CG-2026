#!/usr/bin/env python3
"""Tabela consolidada de um perfil: forma do vale + drenagem, contra o controle e a baseline.

Uso: python3 scripts/summary.py [perfil]      (padrão: baixo)

Lê os summary.csv (scripts/metrics.py) e drainage_summary.csv (scripts/drainage.py) de
results/experiment-river/perfil-<perfil> e results/experiment-delay/perfil-<perfil>, e escreve em
results/summary/:
  perfil-<perfil>.csv   médias por variante
  perfil-<perfil>.md    tabelas (diferenças em pontos percentuais), critério e números para o texto
  tradeoff-<perfil>.svg figura da troca entre leito entalhado e bacia do rio

Todas as comparações são pareadas: cada execução é comparada com o controle e com a baseline da
mesma semente aleatória. A baseline e o controle não dependem do perfil (o CSV do rio só serve para
medir), então valem para todos os perfis.
"""
import csv
import statistics
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PROFILE = sys.argv[1] if len(sys.argv) > 1 else 'baixo'
EXPERIMENT = sys.argv[2] if len(sys.argv) > 2 else None
if EXPERIMENT:
    # Experimento com referência própria (ex.: experiment-confirm, segundo traçado com o próprio mapa P):
    # usa só a pasta dele, inclusive a baseline, e grava com o nome do experimento.
    ROOTS = [REPO / 'results' / EXPERIMENT / f'perfil-{PROFILE}']
    BASELINE_ROOT = ROOTS[0]
    NAME = f'{PROFILE}-{EXPERIMENT}'
else:
    ROOTS = [REPO / 'results' / 'experiment-river' / f'perfil-{PROFILE}',
             REPO / 'results' / 'experiment-delay' / f'perfil-{PROFILE}',
             REPO / 'results' / 'experiment-band' / f'perfil-{PROFILE}']  # experimentos 2 e 3 (margem semeada)
    BASELINE_ROOT = REPO / 'results' / 'experiment-river' / 'perfil-baixo'  # baseline independe do perfil
    NAME = PROFILE
OUT = REPO / 'results' / 'summary'

# Variantes na ordem da tabela. channel-d0 (= reserve) e channel-dnever (= channel) são idênticas byte a
# byte às variantes do experimento do rio e ficam de fora para não repetir linhas.
VARIANTS = [('control', 'Controle (sem rio)'), ('baseline', 'Baseline (rio pintado no mapa P)'),
            ('reserve', 'Reserve (D = 0)'), ('passive', 'Passive'), ('channel-d0.25', 'Canal D = 0,25'),
            ('channel-d0.5', 'Canal D = 0,5'), ('channel-d0.75', 'Canal D = 0,75'), ('channel-d1', 'Canal D = 1'),
            ('channel-d1.5', 'Canal D = 1,5'), ('channel-d2', 'Canal D = 2'), ('channel-d3', 'Canal D = 3'),
            ('channel-d4', 'Canal D = 4'), ('channel', 'Canal (nunca espalha)'),
            ('faixa-20-40-n1', 'D = 2 + faixa 20–40 m, +1 caixa'), ('faixa-60-100-n0', 'D = 2 + faixa 60–100 m, +0 caixa'),
            ('pente-20-40-n1', 'D = 2 + pente 20–40 m, +1 caixa'), ('pente-60-100-n0', 'D = 2 + pente 60–100 m, +0 caixa'),
            ('pente-20-40-n2', 'D = 2 + pente 20–40 m, +2 caixas'),
            ('pente-duplo', 'D = 2 + pente duplo (20–40 m +2; 60–100 m +0)'),
            ('pente-duplo-fechado', 'D = 2 + pente duplo fechado na foz, corredores a cada 25 m'),
            ('pente-largo-B', 'D = 2 + pente B com corredores largos (40 m a cada 100 m)'),
            ('pente-duplo-largo', 'D = 2 + pente duplo com corredores largos e barragem na foz')]
# As variantes do experimento 1 (D = 0,25; 0,75; 1,5; 3; 4) só aparecem quando existem em results/.

# (chave, nome, tipo). tipo 'pct' = porcentagem (diferenças em p.p.); 'h' = altura normalizada; 'n' = contagem
METRICS = [('nodes_without_lower_neighbour', 'Nós sem vizinho mais baixo', 'n'),
           ('riverbed_error_mean', 'Erro no leito', 'h'),
           ('riverbed_incised_both_pct', 'Leito entalhado nos dois lados (%)', 'pct'),
           ('corridor_drop', 'Rebaixamento do corredor', 'h'),
           ('step', 'Degrau entre as margens', 'h'),
           ('path_on_trace_pct', 'Caminho da água sobre o rio (%)', 'pct'),
           ('river_on_stream_pct', 'Leito na rede de canais (%)', 'pct'),
           ('river_basin_pct', 'Bacia do rio (% do terreno)', 'pct'),
           ('pit_drained_pct', 'Terreno que drena para poças (%)', 'pct')]
CRITERION = ['path_on_trace_pct', 'river_on_stream_pct', 'river_basin_pct']  # todas >= baseline


def read(path):
    return list(csv.DictReader(open(path, encoding='utf-8'))) if path.exists() else []


def runs():
    """{(variante, semente): {métrica: valor}} juntando métricas de forma e de drenagem."""
    data = {}
    roots = ROOTS + ([BASELINE_ROOT] if BASELINE_ROOT not in ROOTS else [])
    for root in roots:
        for name in ('summary.csv', 'drainage_summary.csv'):
            for r in read(root / name):
                if root == BASELINE_ROOT and BASELINE_ROOT not in ROOTS and r['mode'] != 'baseline':
                    continue
                d = data.setdefault((r['mode'], int(r['seed'])), {})
                for k, v in r.items():
                    if k not in ('mode', 'seed') and v != '':
                        d.setdefault(k, float(v))
    corridor = lambda d: (d['height_0_30m'] + d['height_30_60m']) / 2
    for (mode, seed), d in data.items():
        c = data.get(('control', seed))
        if c and 'height_0_30m' in d:
            d['corridor_drop'] = corridor(c) - corridor(d)
            d['step'] = d['bank_asymmetry'] - c['bank_asymmetry']
    return data


def main():
    data = runs()
    present = [(k, label) for k, label in VARIANTS if any(m == k for m, _ in data)]
    seeds = sorted({s for m, s in data if m == 'baseline'})

    def values(mode, key):
        return [data[(mode, s)][key] for s in seeds if key in data.get((mode, s), {})]

    def mean(mode, key):
        v = values(mode, key)
        return statistics.mean(v) if v else None

    def paired(mode, ref, key):
        v = [data[(mode, s)][key] - data[(ref, s)][key] for s in seeds
             if key in data.get((mode, s), {}) and key in data.get((ref, s), {})]
        return v

    def fmt(v, kind, sign=False):
        if v is None:
            return '—'
        dec = {'pct': 1, 'h': 3, 'n': 0}[kind]
        s = f'{v:+.{dec}f}' if sign else f'{v:.{dec}f}'
        return s.replace('.', ',') + (' p.p.' if sign and kind == 'pct' else '')

    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / f'perfil-{NAME}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['variant', 'runs'] + [k for k, _, _ in METRICS] + [k + '_sd' for k, _, _ in METRICS])
        for mode, _ in present:
            vals = [values(mode, k) for k, _, _ in METRICS]
            w.writerow([mode, len(values(mode, 'riverbed_incised_both_pct'))] +
                       [f'{statistics.mean(v):.6f}' if v else '' for v in vals] +
                       [f'{statistics.stdev(v):.6f}' if len(v) > 1 else '' for v in vals])

    md = [f'# Resumo consolidado: perfil {NAME}\n',
          f'Média entre as sementes {", ".join(map(str, seeds))}. Alturas normalizadas em [0, 1] (um nível de altura ≈ 0,09). '
          'Diferenças pareadas por semente; porcentagens comparadas em pontos percentuais (p.p.). '
          'Definições no README (seção "Dicionário de métricas").\n',
          '## Valores médios\n',
          '| Variante | ' + ' | '.join(n for _, n, _ in METRICS) + ' |', '|---|' + '---|' * len(METRICS)]
    for mode, label in present:
        md.append(f'| {label} | ' + ' | '.join(fmt(mean(mode, k), t) for k, _, t in METRICS) + ' |')

    for ref, ref_label in (('control', 'o controle'), ('baseline', 'a baseline')):
        keys = [(k, n, t) for k, n, t in METRICS if k not in ('nodes_without_lower_neighbour', 'riverbed_error_mean')
                and not (ref == 'control' and k in ('corridor_drop', 'step'))]
        md += [f'\n## Diferença para {ref_label} (mesmas sementes)\n',
               '| Variante | ' + ' | '.join(n for _, n, _ in keys) + ' |', '|---|' + '---|' * len(keys)]
        for mode, label in present:
            if mode == ref:
                continue
            cells = []
            for k, _, t in keys:
                v = paired(mode, ref, k)
                cells.append(fmt(statistics.mean(v), t, sign=True) if v else '—')
            md.append(f'| {label} | ' + ' | '.join(cells) + ' |')

    md += ['\n## Critério de validação (fixado antes de rodar a drenagem)\n',
           'Passa se as três métricas de drenagem forem, em média, pelo menos iguais às da baseline e as travas forem '
           'respeitadas: zero nós sem vizinho mais baixo, erro no leito menor ou igual ao da baseline e leito entalhado '
           'maior ou igual ao da baseline.\n',
           'Critério revisado (vale a partir do experimento 5, docs/experimentos-drenagem.md): o mesmo, mais '
           'leito entalhado maior ou igual à metade do entalhe do canal D = 2 no mesmo perfil.\n',
           '| Variante | ' + ' | '.join(n for k, n, _ in METRICS if k in CRITERION) +
           ' | Sementes abaixo da baseline (bacia) | Travas | Veredito | Critério revisado |',
           '|---|' + '---|' * (len(CRITERION) + 4)]
    d2_incision = mean('channel-d2', 'riverbed_incised_both_pct')
    for mode, label in present:
        if mode in ('control', 'baseline'):
            continue
        diffs = {k: paired(mode, 'baseline', k) for k in CRITERION}
        metrics_ok = all(d and statistics.mean(d) >= 0 for d in diffs.values())
        locks_ok = (mean(mode, 'nodes_without_lower_neighbour') == 0
                    and mean(mode, 'riverbed_error_mean') <= mean('baseline', 'riverbed_error_mean')
                    and mean(mode, 'riverbed_incised_both_pct') >= mean('baseline', 'riverbed_incised_both_pct'))
        below = sum(1 for v in diffs['river_basin_pct'] if v < 0)
        if d2_incision is None:
            revised = '—'
        else:
            strong = mean(mode, 'riverbed_incised_both_pct') >= d2_incision / 2
            revised = 'passa' if metrics_ok and locks_ok and strong else 'não passa'
        md.append(f'| {label} | ' + ' | '.join(fmt(statistics.mean(diffs[k]), 'pct', sign=True) for k in CRITERION) +
                  f' | {below} de {len(diffs["river_basin_pct"])} | {"ok" if locks_ok else "falha"}'
                  f' | {"passa" if metrics_ok and locks_ok else "não passa"} | {revised} |')

    md += ['\n## Variação relativa à baseline (para o texto)\n',
           '| Variante | ' + ' | '.join(n for k, n, _ in METRICS if k in CRITERION) + ' |', '|---|' + '---|' * len(CRITERION)]
    for mode, label in present:
        if mode == 'baseline':
            continue
        b = {k: mean('baseline', k) for k in CRITERION}
        md.append(f'| {label} | ' + ' | '.join(f'{100 * (mean(mode, k) / b[k] - 1):+.0f}%' for k in CRITERION) + ' |')

    (OUT / f'perfil-{NAME}.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    (OUT / f'tradeoff-{NAME}.svg').write_text(tradeoff_svg(present, values), encoding='utf-8')
    print('\n'.join(md))


def tradeoff_svg(present, values):
    """Leito entalhado (x) × bacia do rio (y), média ± desvio entre sementes."""
    W, H, L, R, T, B = 640, 460, 70, 20, 30, 60
    px = lambda v: L + (W - L - R) * v / 100
    py = lambda v: H - B - (H - T - B) * v / 70
    color = {'control': '#757575', 'baseline': '#d32f2f'}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="12">',
           f'<rect width="{W}" height="{H}" fill="white"/>']
    for v in range(0, 101, 20):
        out.append(f'<line x1="{px(v)}" y1="{T}" x2="{px(v)}" y2="{H - B}" stroke="#eee"/>'
                   f'<text x="{px(v)}" y="{H - B + 16}" text-anchor="middle">{v}</text>')
    for v in range(0, 71, 10):
        out.append(f'<line x1="{L}" y1="{py(v)}" x2="{W - R}" y2="{py(v)}" stroke="#eee"/>'
                   f'<text x="{L - 8}" y="{py(v) + 4}" text-anchor="end">{v}</text>')
    out.append(f'<text x="{(L + W - R) / 2}" y="{H - 18}" text-anchor="middle">Leito entalhado nos dois lados (%) — forma do vale</text>'
               f'<text transform="translate(18 {(T + H - B) / 2}) rotate(-90)" text-anchor="middle">Bacia do rio (% do terreno) — captação de água</text>')
    for mode, label in present:
        x, y = values(mode, 'riverbed_incised_both_pct'), values(mode, 'river_basin_pct')
        if not x or not y:
            continue
        mx, my = statistics.mean(x), statistics.mean(y)
        sx = statistics.stdev(x) if len(x) > 1 else 0
        sy = statistics.stdev(y) if len(y) > 1 else 0
        c = color.get(mode, '#1565c0')
        out.append(f'<g stroke="{c}" fill="{c}"><line x1="{px(mx - sx)}" y1="{py(my)}" x2="{px(mx + sx)}" y2="{py(my)}"/>'
                   f'<line x1="{px(mx)}" y1="{py(my - sy)}" x2="{px(mx)}" y2="{py(my + sy)}"/>'
                   f'<circle cx="{px(mx)}" cy="{py(my)}" r="5"/></g>'
                   f'<text x="{px(mx) + 8}" y="{py(my) + (18 if mode == "reserve" else -8)}" fill="{c}">{label.split(" (")[0]}</text>')
    out.append(f'<text x="{W - R - 6}" y="{T + 14}" text-anchor="end" fill="#555">ideal: canto superior direito (vale entalhado que capta água)</text>'
               '</svg>')
    return ''.join(out)


if __name__ == '__main__':
    main()
