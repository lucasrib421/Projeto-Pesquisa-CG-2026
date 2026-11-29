#!/usr/bin/env python3
"""Arquivos do artigo v2 (paper/artigo-v2.md): números, tabelas e figuras dos experimentos de drenagem 1 a 12.

Escreve em paper/gerado-v2/:
  numeros.tex           macros com os números citados no texto (prefixo \\V..., para não colidir com o artigo v1)
  tab-atraso.tex        curva do atraso no traçado original: entalhe e bacia no grafo e no campo
  tab-variantes.tex     todas as variantes no traçado original: entalhe, bacia (grafo e campo), poças
  tab-tracados.tex      em quantos dos 7 traçados cada variante passa (critério revisado no grafo e critério no terreno)
  tab-por-tracado.tex   por traçado: entalhe e bacia (grafo / campo) de referência, D = 2, pente +2, pente duplo e duplo fechado
  tab-saturacao.tex     mecanismo da saturação do entalhe (experimento 1), da saída de scripts/incision_depth.py
  fig-troca.tex         entalhe x bacia no traçado original: no grafo (cheio) e no campo (vazado), curva do atraso
  fig-tracados.tex      os 7 traçados sobre o terreno do controle (semente 239)
  fig-grafo-<v>.tex     drenagem no grafo (semente 239) sobre o terreno: referência, D = 2, pente +2, pente duplo, pente B
  fig-campo-<v>.tex     rede de escoamento no campo (semente 239): referência, pente B, D = 2, pente +2 e pente duplo
  terreno-*.png         terrenos em 8 bits

Lê results/summary/ (perfil-*.csv, drenagem-campo.csv) e results/<experimento>/... (semente 239). Rode depois de
scripts/analysis.sh e scripts/field_drainage.py. Uso: python3 scripts/article_assets_v2.py
"""
import csv
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import article_assets as v1  # noqa: E402
from field_drainage import analyse  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / 'paper' / 'gerado-v2'
SUM = REPO / 'results' / 'summary'
HEADER = '% Gerado por scripts/article_assets_v2.py a partir de results/. Não editar à mão.\n'
br = v1.br
GRAPH = {'original': 'perfil-baixo.csv', 'segundo': 'perfil-baixo-experiment-confirm.csv'}
GRAPH.update({f'rio-{k}': f'perfil-rio-{k}-experiment-rivers.csv' for k in range(1, 6)})
NAMES = {'control': 'Controle', 'baseline': 'Referência', 'reserve': 'D0', 'passive': 'Passivo',
         'channel-d0.25': 'D0,25', 'channel-d0.5': 'D0,5', 'channel-d0.75': 'D0,75', 'channel-d1': 'D1', 'channel-d1.5': 'D1,5',
         'channel-d2': 'D2', 'channel-d3': 'D3', 'channel-d4': 'D4', 'channel': 'Sem liberação',
         'faixa-20-40-n1': 'Faixa A', 'faixa-60-100-n0': 'Faixa B', 'pente-20-40-n1': 'Pente A', 'pente-60-100-n0': 'Pente B',
         'pente-20-40-n2': 'Pente +2', 'pente-duplo': 'Pente duplo', 'pente-duplo-fechado': 'Duplo fechado',
         'pente-largo-B': 'Pente B largo', 'pente-duplo-largo': 'Duplo largo'}
DELAYS = ['reserve', 'channel-d0.25', 'channel-d0.5', 'channel-d0.75', 'channel-d1', 'channel-d1.5', 'channel-d2', 'channel-d3',
          'channel-d4', 'channel']
BANDS = ['faixa-20-40-n1', 'faixa-60-100-n0', 'pente-20-40-n1', 'pente-60-100-n0', 'pente-20-40-n2', 'pente-duplo',
         'pente-duplo-fechado', 'pente-largo-B', 'pente-duplo-largo']
CRIT = ['path_on_trace_pct', 'river_on_stream_pct', 'river_basin_pct']


def load():
    graph = {t: {r['variant']: r for r in csv.DictReader(open(SUM / f, encoding='utf-8'))} for t, f in GRAPH.items()}
    field = defaultdict(lambda: defaultdict(list))
    for r in csv.DictReader(open(SUM / 'drenagem-campo.csv', encoding='utf-8')):
        for k in ('field_basin_pct', 'field_path_on_trace_pct', 'depression_pct'):
            field[(r['trace'], r['condition'])][k].append(float(r[k]))
    return graph, field


def passes(graph, field, t, c):
    """(passa no critério revisado no grafo, passa no critério no terreno) para a condição c no traçado t."""
    g = graph[t]
    if c not in g or 'baseline' not in g:
        return None, None
    v = lambda m, k: float(g[m][k])
    lock = max(v('channel-d2', 'riverbed_incised_both_pct') / 2, v('baseline', 'riverbed_incised_both_pct'))
    common = (v(c, 'nodes_without_lower_neighbour') == 0 and v(c, 'riverbed_error_mean') <= v('baseline', 'riverbed_error_mean')
              and v(c, 'riverbed_incised_both_pct') >= lock)
    in_graph = common and all(v(c, k) >= v('baseline', k) for k in CRIT)
    fm = lambda m, k: statistics.mean(field[(t, m)][k]) if field[(t, m)][k] else None
    if fm(c, 'field_basin_pct') is None or fm('baseline', 'field_basin_pct') is None:
        return in_graph, None
    in_field = (common and fm(c, 'field_basin_pct') >= fm('baseline', 'field_basin_pct')
                and fm(c, 'field_path_on_trace_pct') >= fm('baseline', 'field_path_on_trace_pct'))
    return in_graph, in_field


def delay_ranks(c):
    """Média, nas sementes, das senhas de atraso registradas em run_info (Δ = round(D·n/12), n varia por semente)."""
    vals = []
    for info in sorted((REPO / 'results' / 'experiment-delay' / 'perfil-baixo' / c).glob('seed-*/run_info.txt')):
        kv = dict(tok.split('=', 1) for tok in info.read_text(encoding='utf-8').split() if '=' in tok)
        vals.append(float(kv['spread_delay_ranks']))
    return statistics.mean(vals)


def tables(graph, field):
    g = graph['original']
    v = lambda c, k: float(g[c][k])
    fb = lambda c: statistics.mean(field[('original', c)]['field_basin_pct'])
    lines = [HEADER + '\\begin{tabular}{lrrrr}', '\\toprule',
             ' & & & \\multicolumn{2}{c}{Bacia (\\%)} \\\\', '\\cmidrule(lr){4-5}',
             'Condição & Atraso (senhas) & Entalhe (\\%) & Grafo & Campo \\\\', '\\midrule']
    for ref in ('control', 'baseline'):
        lines.append(f'{NAMES[ref]} & --- & {br(v(ref, "riverbed_incised_both_pct"))} & {br(v(ref, "river_basin_pct"))} & {br(fb(ref))} \\\\')
    lines.append('\\midrule')
    ranks = {'reserve': '0', 'channel': '$\\infty$'}
    for c in DELAYS:
        r = ranks[c] if c in ranks else f'{delay_ranks(c):.0f}'
        lines.append(f'{NAMES[c]} & {r} & {br(v(c, "riverbed_incised_both_pct"))} & {br(v(c, "river_basin_pct"))} & {br(fb(c))} \\\\')
    lines += ['\\bottomrule', '\\end{tabular}']
    (OUT / 'tab-atraso.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    lines = [HEADER + '\\begin{tabular}{lrrrrc}', '\\toprule',
             ' & & \\multicolumn{2}{c}{Bacia (\\%)} & & \\\\', '\\cmidrule(lr){3-4}',
             'Condição & Entalhe (\\%) & Grafo & Campo & Poças & Exp. \\\\', '\\midrule']
    exp = {'faixa-20-40-n1': '2', 'faixa-60-100-n0': '2', 'pente-20-40-n1': '3', 'pente-60-100-n0': '3', 'pente-20-40-n2': '5',
           'pente-duplo': '7', 'pente-duplo-fechado': '9', 'pente-largo-B': '12', 'pente-duplo-largo': '12'}
    for c in ['baseline', 'channel-d2'] + BANDS:
        lines.append(f'{NAMES[c]} & {br(v(c, "riverbed_incised_both_pct"))} & {br(v(c, "river_basin_pct"))} & {br(fb(c))} & '
                     f'{v(c, "nodes_without_lower_neighbour"):.0f} & {exp.get(c, "---")} \\\\')
        if c == 'channel-d2':
            lines.append('\\midrule')
    lines += ['\\bottomrule', '\\end{tabular}']
    (OUT / 'tab-variantes.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    lines = [HEADER + '\\begin{tabular}{lccc}', '\\toprule',
             'Condição & Traçados & Grafo & Terreno \\\\', '\\midrule']
    counts = {}
    for c in ['channel-d2', 'pente-60-100-n0', 'pente-20-40-n2', 'pente-duplo', 'pente-duplo-fechado', 'pente-largo-B', 'pente-duplo-largo']:
        res = [passes(graph, field, t, c) for t in GRAPH]
        res = [r for r in res if r[0] is not None]
        ng, nf = sum(1 for r in res if r[0]), sum(1 for r in res if r[1])
        counts[c] = (len(res), ng, nf)
        lines.append(f'{NAMES[c]} & {len(res)} & {ng} & {nf} \\\\')
    lines += ['\\bottomrule', '\\end{tabular}']
    (OUT / 'tab-tracados.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return counts


def numbers(graph, field, counts):
    g = graph['original']
    v = lambda c, k: float(g[c][k])
    fb = lambda t, c: statistics.mean(field[(t, c)]['field_basin_pct'])
    traces = list(GRAPH)
    diff = lambda c: statistics.mean(fb(t, c) - float(graph[t][c]['river_basin_pct']) for t in traces if c in graph[t] and field[(t, c)]['field_basin_pct'])
    dep = lambda cs: [statistics.mean(field[(t, c)]['depression_pct']) for c in cs for t in traces if field[(t, c)]['depression_pct']]
    gb = lambda t, c: float(graph[t][c]['river_basin_pct'])
    inc = lambda t, c: float(graph[t][c]['riverbed_incised_both_pct'])
    have = lambda c: [t for t in traces if c in graph[t] and field[(t, c)]['field_basin_pct']]

    def corr(cs):
        pts = [(gb(t, c), fb(t, c)) for c in cs for t in have(c)]
        xs, ys = zip(*pts)
        mx, my = statistics.mean(xs), statistics.mean(ys)
        cov = sum((x - mx) * (y - my) for x, y in pts)
        return cov / math.sqrt(sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)), len(pts)
    exp10 = ['control', 'baseline', 'channel-d2', 'pente-60-100-n0', 'pente-20-40-n2', 'pente-duplo', 'pente-duplo-fechado']
    m = {
        'VEntalheDdois': br(v('channel-d2', 'riverbed_incised_both_pct')), 'VBaciaDdois': br(v('channel-d2', 'river_basin_pct')),
        'VBaciaRef': br(v('baseline', 'river_basin_pct')), 'VBaciaControle': br(v('control', 'river_basin_pct')),
        'VEntalheDzero': br(v('reserve', 'riverbed_incised_both_pct')), 'VBaciaDzero': br(v('reserve', 'river_basin_pct')),
        'VBaciaDtres': br(v('channel-d3', 'river_basin_pct')), 'VBaciaDquatro': br(v('channel-d4', 'river_basin_pct')),
        'VBaciaNunca': br(v('channel', 'river_basin_pct')),
        'VEntalheMaisDois': br(v('pente-20-40-n2', 'riverbed_incised_both_pct')), 'VBaciaMaisDois': br(v('pente-20-40-n2', 'river_basin_pct')),
        'VEntalhePenteB': br(v('pente-60-100-n0', 'riverbed_incised_both_pct')), 'VBaciaPenteB': br(v('pente-60-100-n0', 'river_basin_pct')),
        'VBaciaCampoPenteB': br(fb('original', 'pente-60-100-n0')),
        'VEntalheDuplo': br(v('pente-duplo', 'riverbed_incised_both_pct')), 'VBaciaDuplo': br(v('pente-duplo', 'river_basin_pct')),
        'VBaciaCampoDuplo': br(fb('original', 'pente-duplo')),
        'VEntalheFechado': br(v('pente-duplo-fechado', 'riverbed_incised_both_pct')),
        'VBaciaFaixaA': br(v('faixa-20-40-n1', 'river_basin_pct')), 'VBaciaFaixaB': br(v('faixa-60-100-n0', 'river_basin_pct')),
        'VPocasFaixaB': f"{v('faixa-60-100-n0', 'nodes_without_lower_neighbour'):.0f}",
        'VPocasFaixaA': f"{v('faixa-20-40-n1', 'nodes_without_lower_neighbour'):.0f}",
        'VDifCampoRef': br(diff('baseline'), 1, True), 'VDifCampoDdois': br(diff('channel-d2'), 1, True),
        'VDifCampoMaisDois': br(diff('pente-20-40-n2'), 1, True), 'VDifCampoPenteB': br(diff('pente-60-100-n0'), 1, True),
        'VDifCampoDuplo': br(diff('pente-duplo'), 1, True), 'VDifCampoFechado': br(diff('pente-duplo-fechado'), 1, True),
        'VDepMin': br(min(dep(['control', 'baseline', 'channel-d2', 'pente-20-40-n2']))),
        'VDepMax': br(max(dep(['control', 'baseline', 'channel-d2', 'pente-20-40-n2']))),
        'VDepBandaMax': br(max(dep(['pente-60-100-n0', 'pente-duplo', 'pente-duplo-fechado']))),
        'VPassaDuploGrafo': str(counts['pente-duplo'][1]), 'VPassaFechadoTerreno': str(counts['pente-duplo-fechado'][2]),
    }
    r_all, n_all = corr(exp10)
    r_plain, n_plain = corr(['control', 'baseline', 'channel-d2', 'pente-20-40-n2'])
    m.update({'VCorrTodos': br(r_all, 2), 'VCorrTodosN': str(n_all), 'VCorrSemFaixa': br(r_plain, 2), 'VCorrSemFaixaN': str(n_plain)})
    rng = lambda vals, dec=1, sign=False: (br(min(vals), dec, sign), br(max(vals), dec, sign))
    m['VDuploDifMin'], m['VDuploDifMax'] = rng([gb(t, 'pente-duplo') - gb(t, 'baseline') for t in traces], 1, True)
    m['VDuploEntMin'], m['VDuploEntMax'] = rng([inc(t, 'pente-duplo') for t in traces])
    m['VFechadoEntMin'], m['VFechadoEntMax'] = rng([inc(t, 'pente-duplo-fechado') for t in traces])
    m['VLargoEntMin'], m['VLargoEntMax'] = rng([inc(t, 'pente-duplo-largo') for t in traces])
    m['VPenteBDifMin'], m['VPenteBDifMax'] = rng([gb(t, 'pente-60-100-n0') - gb(t, 'baseline') for t in traces], 1, True)
    m['VFechadoCampoSeg'] = br(fb('segundo', 'pente-duplo-fechado'))
    m['VRefCampoSeg'] = br(fb('segundo', 'baseline'))
    m['VFechadoEntSeg'] = br(inc('segundo', 'pente-duplo-fechado'))
    m['VTravaSeg'] = br(inc('segundo', 'channel-d2') / 2)
    m['VTravaOrig'] = br(inc('original', 'channel-d2') / 2)
    gaps = [fb(t, 'baseline') - fb(t, c) for c in ('channel-d2', 'pente-20-40-n2') for t in have(c)]
    m['VGapCampoMin'], m['VGapCampoMax'] = br(min(gaps), 0), br(max(gaps), 0)
    loss = lambda c, ts: [gb(t, c) - fb(t, c) for t in ts]
    m['VPerdaDuploMin'], m['VPerdaDuploMax'] = (br(x, 0) for x in (min(loss('pente-duplo', traces)), max(loss('pente-duplo', traces))))
    fech = dict(zip(traces, loss('pente-duplo-fechado', traces)))
    worst = max(fech, key=fech.get)
    rest = [v for t, v in fech.items() if t != worst]
    m['VPerdaFechadoMin'], m['VPerdaFechadoMax'] = br(min(rest), 0), br(max(rest), 0)
    m['VPerdaFechadoPior'], m['VPerdaFechadoPiorNome'] = br(fech[worst], 0), TRACE_NAMES[worst].lower()
    # variações relativas (pedido do Checkpoint 2: além dos p.p., a porcentagem relativa nas medidas principais)
    rel = lambda new, old: br(abs(new / old - 1) * 100, 0)
    vb = lambda c: v(c, 'river_basin_pct')
    m['VBaciaDdoisMenosRefPP'] = br(vb('channel-d2') - vb('baseline'), 1, True)
    m['VBaciaDdoisRel'] = rel(vb('channel-d2'), vb('baseline'))
    m['VMaisDoisSobreDdoisRel'] = rel(vb('pente-20-40-n2'), vb('channel-d2'))
    m['VPenteBCampoRel'] = rel(fb('original', 'pente-60-100-n0'), vb('pente-60-100-n0'))
    terr = {r['variant']: r for r in csv.DictReader(open(SUM / 'perfil-terreno.csv', encoding='utf-8'))}
    m['VTravaTerreno'] = br(float(terr['channel-d2']['riverbed_incised_both_pct']) / 2)
    m['VExecucoes'] = str(sum(1 for _ in (REPO / 'results').glob('experiment-*/perfil-*/*/seed-*/run_info.txt')))
    rivers = [f'rio-{k}' for k in range(1, 6)]
    m['VEntalheDdoisRiosMin'] = br(min(float(graph[t]['channel-d2']['riverbed_incised_both_pct']) for t in rivers))
    m['VEntalheDdoisRiosMax'] = br(max(float(graph[t]['channel-d2']['riverbed_incised_both_pct']) for t in rivers))
    m['VEntalheMaisDoisRiosMin'] = br(min(float(graph[t]['pente-20-40-n2']['riverbed_incised_both_pct']) for t in rivers))
    m['VEntalheMaisDoisRiosMax'] = br(max(float(graph[t]['pente-20-40-n2']['riverbed_incised_both_pct']) for t in rivers))
    # versões com ponto decimal para o Abstract em inglês
    for k in ['VEntalheDdois', 'VBaciaRef', 'VBaciaDdois', 'VBaciaDdoisRel', 'VEntalheMaisDois', 'VBaciaMaisDois',
              'VCorrSemFaixa', 'VBaciaPenteB', 'VBaciaCampoPenteB']:
        m[k + 'En'] = m[k].replace('{,}', '.')
    text = HEADER + ''.join(f'\\newcommand{{\\{k}}}{{{x}}}\n' for k, x in m.items())
    (OUT / 'numeros.tex').write_text(text, encoding='utf-8')


def tradeoff(graph, field):
    g = graph['original']
    v = lambda c, k: float(g[c][k])
    fb = lambda c: statistics.mean(field[('original', c)]['field_basin_pct'])
    out = [HEADER + '\\providecommand{\\figw}{\\linewidth}', '\\pgfmathsetlengthmacro{\\trocaunid}{0.0085*\\figw}',
           '\\begin{tikzpicture}[x=\\trocaunid, y=\\trocaunid, font=\\scriptsize]',
           '\\draw[gray!30] (0,0) grid[xstep=20, ystep=10] (100,70);', '\\draw (0,0) rectangle (100,70);']
    out += [f'\\node[below] at ({x},0) {{{x}}};' for x in range(0, 101, 20)]
    out += [f'\\node[left] at (0,{y}) {{{y}}};' for y in range(0, 71, 10)]
    out += ['\\node at (50,-10) {Leito entalhado nos dois lados (\\%)};', '\\node[rotate=90] at (-12,35) {Bacia do rio (\\% do terreno)};']
    pts = ' -- '.join(f'({v(c, "riverbed_incised_both_pct"):.2f},{v(c, "river_basin_pct"):.2f})' for c in DELAYS)
    out.append(f'\\draw[blue!70!black, thick] {pts};')
    for c in DELAYS:
        out.append(f'\\fill[blue!70!black] ({v(c, "riverbed_incised_both_pct"):.2f},{v(c, "river_basin_pct"):.2f}) circle (0.9);')
    out.append(f'\\node[blue!70!black, anchor=north west, inner sep=1pt] at ({v("channel-d2", "riverbed_incised_both_pct") + 1:.2f},'
               f'{v("channel-d2", "river_basin_pct"):.2f}) {{D2}};')
    out.append(f'\\node[blue!70!black, anchor=north east, inner sep=1pt] at ({v("reserve", "riverbed_incised_both_pct") + 8:.2f},'
               f'{v("reserve", "river_basin_pct") - 1:.2f}) {{D0}};')
    rx, ry = v('baseline', 'riverbed_incised_both_pct'), v('baseline', 'river_basin_pct')
    out.append(f'\\fill[red!75!black] ({rx:.2f},{ry:.2f}) circle (1.3);')
    out.append(f'\\node[red!75!black, anchor=south west, inner sep=1pt] at ({rx + 1:.2f},{ry + 1:.2f}) {{Referência}};')
    labels = {'pente-60-100-n0': ('Pente B', 'west'), 'pente-20-40-n2': ('Pente +2', 'east'), 'pente-duplo': ('Duplo', 'west'),
              'pente-duplo-fechado': ('Duplo fechado', 'west'), 'pente-duplo-largo': ('Duplo largo', 'west')}
    for c, (lab, side) in labels.items():
        x, yg, yf = v(c, 'riverbed_incised_both_pct'), v(c, 'river_basin_pct'), fb(c)
        out.append(f'\\draw[green!45!black, ->, >=stealth] ({x:.2f},{yg:.2f}) -- ({x:.2f},{yf + 1.2 if yf < yg else yf - 1.2:.2f});')
        out.append(f'\\fill[green!45!black] ({x - 1.2:.2f},{yg - 1.2:.2f}) rectangle ({x + 1.2:.2f},{yg + 1.2:.2f});')
        out.append(f'\\draw[green!45!black, thick] ({x - 1.2:.2f},{yf - 1.2:.2f}) rectangle ({x + 1.2:.2f},{yf + 1.2:.2f});')
        anchor = 'west' if side == 'west' else 'east'
        dx = 2 if side == 'west' else -2
        out.append(f'\\node[green!45!black, anchor={anchor}, inner sep=1pt] at ({x + dx:.2f},{yg:.2f}) {{{lab}}};')
    out.append('\\end{tikzpicture}')
    (OUT / 'fig-troca.tex').write_text('\n'.join(out) + '\n', encoding='utf-8')


def field_panel(name, run_dir):
    res = analyse(run_dir, 'segments')
    v1.png16_to_png8(run_dir / 'terrain.png', OUT / f'terreno-{name}.png')
    xy = lambda p: ((p[0] + 500) / 1000, (p[1] + 500) / 1000)
    buckets = defaultdict(list)
    for a, b, w in res['_segments']:
        width = round(0.15 + 0.35 * math.log10(w), 1)
        (x1, y1), (x2, y2) = xy(a), xy(b)
        buckets[width].append(f'({x1:.4f},{y1:.4f})--({x2:.4f},{y2:.4f})')
    out = [HEADER + '\\providecommand{\\figw}{\\linewidth}\\providecommand{\\geradodir}{gerado-v2/}',
           '\\begin{tikzpicture}[x=\\figw, y=\\figw]',
           f'\\node[anchor=south west, inner sep=0] at (0,0) {{\\includegraphics[width=\\figw]{{\\geradodir terreno-{name}.png}}}};',
           '\\begin{scope}[line cap=round, color={rgb,255:red,0;green,150;blue,190}]']
    for w in sorted(buckets):
        segs = buckets[w]
        for k in range(0, len(segs), 200):
            out.append(f'\\draw[line width={w}pt] ' + ' '.join(segs[k:k + 200]) + ';')
    out.append('\\end{scope}')
    out.append('\\draw[red!80!black, line width=0.8pt, dash pattern=on 2pt off 1.5pt] ' +
               ' -- '.join(f'({xy(p)[0]:.4f},{xy(p)[1]:.4f})' for p in res['_poly']) + ';')
    out.append('\\end{tikzpicture}')
    (OUT / f'fig-{name}.tex').write_text('\n'.join(out) + '\n', encoding='utf-8')


def graph_panel(name, run_dir):
    """Drenagem no grafo (mesma rotina do artigo v1), escrita em gerado-v2/ com \\geradodir apontando para lá."""
    v1.OUT = OUT
    v1.drainage_panel(name, run_dir)
    p = OUT / f'fig-drenagem-{name}.tex'
    text = p.read_text(encoding='utf-8').replace('\\providecommand{\\geradodir}{gerado/}', '\\providecommand{\\geradodir}{gerado-v2/}')
    (OUT / f'fig-grafo-{name}.tex').write_text(text, encoding='utf-8')
    p.unlink()


TRACE_NAMES = {'original': 'Original', 'segundo': 'Segundo'}
TRACE_NAMES.update({f'rio-{k}': f'Rio {k}' for k in range(1, 6)})
TRACE_CSV = {'original': 'experiments/river-fig11-perfil-baixo.csv', 'segundo': 'experiments/confirm/perfil-baixo.csv'}
TRACE_CSV.update({f'rio-{k}': f'experiments/rivers/rio-{k}.csv' for k in range(1, 6)})


def trace_table(graph, field):
    """Uma linha por traçado: entalhe nos nós e bacia (grafo / campo) das condições principais."""
    fb = lambda t, c: statistics.mean(field[(t, c)]['field_basin_pct']) if field[(t, c)]['field_basin_pct'] else None
    cell = lambda x: '---' if x is None else br(x)
    conds = ['channel-d2', 'pente-20-40-n2', 'pente-duplo', 'pente-duplo-fechado']
    lines = [HEADER + '\\begin{tabular}{l' + 'rr' + 'rrr' * len(conds) + '}', '\\toprule',
             ' & \\multicolumn{2}{c}{Referência} & ' + ' & '.join(f'\\multicolumn{{3}}{{c}}{{{NAMES[c]}}}' for c in conds) + ' \\\\',
             '\\cmidrule(lr){2-3}' + ''.join(f'\\cmidrule(lr){{{4 + 3 * k}-{6 + 3 * k}}}' for k in range(len(conds))),
             'Traçado & Grafo & Campo' + ' & Ent. & Grafo & Campo' * len(conds) + ' \\\\', '\\midrule']
    for t in GRAPH:
        g = graph[t]
        row = [TRACE_NAMES[t], cell(float(g['baseline']['river_basin_pct'])), cell(fb(t, 'baseline'))]
        for c in conds:
            if c in g:
                row += [cell(float(g[c]['riverbed_incised_both_pct'])), cell(float(g[c]['river_basin_pct'])), cell(fb(t, c))]
            else:
                row += ['---'] * 3
        lines.append(' & '.join(row) + ' \\\\')
    lines += ['\\bottomrule', '\\end{tabular}']
    (OUT / 'tab-por-tracado.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def saturation_table():
    """Mecanismo da saturação do entalhe (experimento 1), lido da saída de scripts/incision_depth.py."""
    import subprocess
    md = subprocess.run([sys.executable, str(REPO / 'scripts' / 'incision_depth.py'),
                         str(REPO / 'results' / 'experiment-delay' / 'perfil-baixo')], capture_output=True, text=True, check=True).stdout
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in md.splitlines()
            if l.startswith('|') and not l.startswith('|---') and not l.startswith('| D ')]
    lines = [HEADER + '\\begin{tabular}{lrrrc}', '\\toprule',
             'D & Ent. (\\%) & Prof. & Marg. (\\%) & Sem ent. f/m/n \\\\', '\\midrule']
    for d, inc, depth, _before, same, fails, _low in rows:
        label = 'Sem lib.' if d == 'never' else 'D' + d.replace('.', ',')
        lines.append(f'{label} & {br(float(inc))} & {br(float(depth), 2)} & {br(float(same))} & {fails.replace(" ", "")} \\\\')
    lines += ['\\bottomrule', '\\end{tabular}']
    (OUT / 'tab-saturacao.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def terrain_profile_table():
    """Perfil terreno, traçado original (só no grafo): entalhe, bacia e critério revisado."""
    g = {r['variant']: r for r in csv.DictReader(open(SUM / 'perfil-terreno.csv', encoding='utf-8'))}
    v = lambda c, k: float(g[c][k])
    lock = v('channel-d2', 'riverbed_incised_both_pct') / 2
    lines = [HEADER + '\\begin{tabular}{lrrrc}', '\\toprule', 'Condição & Entalhe (\\%) & Bacia (\\%) & Poças & Revisado \\\\', '\\midrule']
    for c in ['control', 'baseline', 'reserve', 'channel-d2', 'channel', 'pente-60-100-n0', 'pente-20-40-n2', 'pente-duplo',
              'pente-duplo-fechado']:
        ok = (v(c, 'nodes_without_lower_neighbour') == 0 and v(c, 'riverbed_error_mean') <= v('baseline', 'riverbed_error_mean')
              and v(c, 'riverbed_incised_both_pct') >= max(lock, v('baseline', 'riverbed_incised_both_pct'))
              and all(v(c, k) >= v('baseline', k) for k in CRIT))
        verdict = '---' if c in ('control', 'baseline') else ('passa' if ok else 'não')
        lines.append(f'{NAMES[c]} & {br(v(c, "riverbed_incised_both_pct"))} & {br(v(c, "river_basin_pct"))} & '
                     f'{v(c, "nodes_without_lower_neighbour"):.0f} & {verdict} \\\\')
    lines += ['\\bottomrule', '\\end{tabular}']
    (OUT / 'tab-terreno.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return br(lock)


def differences_figure(graph, field):
    """Bacia do rio menos a da referência, por traçado: no grafo (cheio) e no campo (vazado), quatro variantes."""
    fb = lambda t, c: statistics.mean(field[(t, c)]['field_basin_pct']) if field[(t, c)]['field_basin_pct'] else None
    conds = [('channel-d2', 'blue!70!black', 'D2'), ('pente-20-40-n2', 'orange!85!black', 'Pente $+2$'),
             ('pente-duplo', 'green!45!black', 'Pente duplo'), ('pente-duplo-fechado', 'violet', 'Duplo fechado')]
    out = [HEADER + '\\providecommand{\\figw}{\\linewidth}', '\\pgfmathsetlengthmacro{\\difx}{\\figw/7.6}',
           '\\pgfmathsetlengthmacro{\\dify}{\\figw/95}',
           '\\begin{tikzpicture}[x=\\difx, y=\\dify, font=\\scriptsize]']
    lo, hi = -35, 10
    for y in range(lo, hi + 1, 5):
        out.append(f'\\draw[gray!{40 if y == 0 else 15}{", thick" if y == 0 else ""}] (0,{y}) -- (7,{y});')
        if y % 10 == 0:
            out.append(f'\\node[left] at (0,{y}) {{{y:+d}}};'.replace('+0', '0'))
    out.append(f'\\draw (0,{lo}) rectangle (7,{hi});')
    out.append(f'\\node[rotate=90] at (-0.75,{(lo + hi) / 2}) {{Bacia $-$ referência (p.p.)}};')
    for k, t in enumerate(GRAPH):
        out.append(f'\\node[below] at ({k + 0.5},{lo}) {{{TRACE_NAMES[t]}}};')
        ref_g, ref_f = float(graph[t]['baseline']['river_basin_pct']), fb(t, 'baseline')
        for j, (c, col, _) in enumerate(conds):
            if c not in graph[t]:
                continue
            x = k + 0.2 + 0.2 * j
            yg = max(lo, float(graph[t][c]['river_basin_pct']) - ref_g)
            yf = max(lo, fb(t, c) - ref_f)
            out.append(f'\\draw[{col}] ({x:.2f},{yg:.2f}) -- ({x:.2f},{yf:.2f});')
            out.append(f'\\fill[{col}] ({x:.2f},{yg:.2f}) circle (1.2pt);')
            out.append(f'\\draw[{col}, fill=white] ({x:.2f},{yf:.2f}) circle (1.2pt);')
    for j, (_, col, lab) in enumerate(conds):
        out.append(f'\\fill[{col}] ({0.2 + 1.75 * j:.2f},{hi + 4}) circle (1.2pt) node[right, text=black] {{{lab}}};')
    out.append('\\end{tikzpicture}')
    (OUT / 'fig-diferencas.tex').write_text('\n'.join(out) + '\n', encoding='utf-8')


def traces_figure():
    """Os 7 traçados sobre o terreno do controle (semente 239), com o rótulo junto à foz."""
    run = REPO / 'results' / 'experiment-river' / 'perfil-baixo' / 'control' / 'seed-239'
    v1.png16_to_png8(run / 'terrain.png', OUT / 'terreno-controle.png')
    colors = {'original': 'red!85!black', 'segundo': 'orange!90!black', 'rio-1': 'blue!80!black', 'rio-2': 'green!50!black',
              'rio-3': 'violet', 'rio-4': 'cyan!60!black', 'rio-5': 'magenta!80!black'}
    labels = {'original': 'O', 'segundo': 'S', **{f'rio-{k}': str(k) for k in range(1, 6)}}
    out = [HEADER + '\\providecommand{\\figw}{\\linewidth}\\providecommand{\\geradodir}{gerado-v2/}',
           '\\begin{tikzpicture}[x=\\figw, y=\\figw]',
           '\\node[anchor=south west, inner sep=0] at (0,0) {\\includegraphics[width=\\figw]{\\geradodir terreno-controle.png}};']
    for t, path in TRACE_CSV.items():
        lines = [l for l in (REPO / path).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
        pts = [((float(r['x']) + 500) / 1000, (float(r['y']) + 500) / 1000) for r in csv.DictReader(lines)]
        out.append(f'\\draw[{colors[t]}, line width=1.1pt] ' + ' -- '.join(f'({x:.4f},{y:.4f})' for x, y in pts) + ';')
        x, y = pts[0]
        out.append(f'\\node[circle, fill=white, draw={colors[t]}, inner sep=0.6pt, font=\\tiny\\bfseries, text={colors[t]}] '
                   f'at ({x:.4f},{y:.4f}) {{{labels[t]}}};')
    out.append('\\end{tikzpicture}')
    (OUT / 'fig-tracados.tex').write_text('\n'.join(out) + '\n', encoding='utf-8')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    graph, field = load()
    counts = tables(graph, field)
    numbers(graph, field, counts)
    tradeoff(graph, field)
    trace_table(graph, field)
    saturation_table()
    traces_figure()
    terrain_profile_table()
    differences_figure(graph, field)
    r = REPO / 'results'
    for name, d in [('ref', 'experiment-river/perfil-baixo/baseline'), ('ddois', 'experiment-delay/perfil-baixo/channel-d2'),
                    ('maisdois', 'experiment-band/perfil-baixo/pente-20-40-n2'), ('duplo', 'experiment-band/perfil-baixo/pente-duplo'),
                    ('penteb', 'experiment-band/perfil-baixo/pente-60-100-n0')]:
        graph_panel(name, r / d / 'seed-239')
    for name, d in [('ref', 'experiment-river/perfil-baixo/baseline'), ('penteb', 'experiment-band/perfil-baixo/pente-60-100-n0'),
                    ('ddois', 'experiment-delay/perfil-baixo/channel-d2'), ('maisdois', 'experiment-band/perfil-baixo/pente-20-40-n2'),
                    ('duplo', 'experiment-band/perfil-baixo/pente-duplo')]:
        field_panel(f'campo-{name}', r / d / 'seed-239')
    print('\n'.join(sorted(p.name for p in OUT.iterdir())))


if __name__ == '__main__':
    main()
