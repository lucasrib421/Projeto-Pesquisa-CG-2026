#!/usr/bin/env python3
"""Página com os principais resultados do artigo v2 (output/resultados-v2.html), em um arquivo só.

Mostra: a troca entre entalhe e captação (gráfico), a drenagem no grafo e no terreno interpolado para
referência, D = 2, pente +2 e pente duplo (semente 239, traçado original, perfil baixo), o pente B no grafo
e no campo, os 7 traçados e a distância até a referência em cada traçado (gráfico).

Usa os mesmos dados do artigo v2 (results/summary/ e as execuções da semente 239). Rode depois de
scripts/analysis.sh e scripts/field_drainage.py. Uso: python3 scripts/results_page_v2.py
"""
import base64
import csv
import html
import math
import statistics
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import article_assets as v1  # noqa: E402
import article_assets_v2 as v2  # noqa: E402
from field_drainage import analyse  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / 'output' / 'resultados-v2.html'
RUNS = {
    'ref': ('Referência', 'experiment-river/perfil-baixo/baseline'),
    'ddois': ('D2', 'experiment-delay/perfil-baixo/channel-d2'),
    'maisdois': ('Pente +2', 'experiment-band/perfil-baixo/pente-20-40-n2'),
    'duplo': ('Pente duplo', 'experiment-band/perfil-baixo/pente-duplo'),
    'penteb': ('Pente B', 'experiment-band/perfil-baixo/pente-60-100-n0'),
}
br = lambda x, d=1: f'{x:.{d}f}'.replace('.', ',')
esc = html.escape


def terrain_defs():
    """Cada terreno (8 bits, base64) entra uma vez em <defs> e é reusado pelos mapas com <use>."""
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        for key, (_, d) in RUNS.items():
            png = Path(tmp) / f'{key}.png'
            v1.png16_to_png8(REPO / 'results' / d / 'seed-239' / 'terrain.png', png)
            data = base64.b64encode(png.read_bytes()).decode()
            out.append(f'<image id="terr-{key}" href="data:image/png;base64,{data}" width="1000" height="1000"/>')
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(out) + '</defs></svg>'


def graph_map(key):
    """drainage.svg da execução (rede no grafo), com o fundo trocado pelo terreno compartilhado."""
    svg = (REPO / 'results' / RUNS[key][1] / 'seed-239' / 'drainage.svg').read_text(encoding='utf-8')
    svg = svg.replace('<image href="terrain.png" x="0" y="0" width="1000" height="1000"/>', f'<use href="#terr-{key}"/>')
    # traço do rio mais grosso: no tamanho da página, o de 2 unidades quase some
    svg = svg.replace('stroke="#d32f2f" stroke-width="2" stroke-dasharray="6 4"', 'stroke="#e53935" stroke-width="5" stroke-dasharray="14 9"')
    return svg.replace('width="800" height="800"', f'class="map" role="img" aria-label="Drenagem no grafo: {esc(RUNS[key][0])}"')


def field_map(key):
    """Rede de escoamento no campo (D8 com depressões preenchidas), no mesmo sistema de coordenadas."""
    res = analyse(REPO / 'results' / RUNS[key][1] / 'seed-239', 'segments')
    X = lambda p: p[0] + 500
    Y = lambda p: 500 - p[1]
    lines = []
    for a, b, w in res['_segments']:
        lines.append(f'<line x1="{X(a):.1f}" y1="{Y(a):.1f}" x2="{X(b):.1f}" y2="{Y(b):.1f}" '
                     f'stroke-width="{0.6 + 1.6 * math.log10(w):.2f}"/>')
    poly = ' '.join(f'{X(p):.1f},{Y(p):.1f}' for p in res['_poly'])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" class="map" role="img" '
            f'aria-label="Escoamento no terreno: {esc(RUNS[key][0])}"><use href="#terr-{key}"/>'
            f'<g stroke="#00b8d4" stroke-linecap="round">{"".join(lines)}</g>'
            f'<polyline points="{poly}" fill="none" stroke="#e53935" stroke-width="5" stroke-dasharray="14 9"/></svg>')


def tradeoff_chart(graph, field):
    g = graph['original']
    v = lambda c, k: float(g[c][k])
    fb = lambda c: statistics.mean(field[('original', c)]['field_basin_pct'])
    W, H, L, R, T, B = 720, 430, 62, 20, 20, 52
    sx = lambda x: L + x / 100 * (W - L - R)
    sy = lambda y: H - B - y / 70 * (H - T - B)
    o = [f'<svg viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="Entalhe e captação no traçado original">']
    for y in range(0, 71, 10):
        o.append(f'<line class="grid" x1="{L}" x2="{W - R}" y1="{sy(y)}" y2="{sy(y)}"/>'
                 f'<text class="tick" x="{L - 8}" y="{sy(y) + 4}" text-anchor="end">{y}</text>')
    for x in range(0, 101, 20):
        o.append(f'<text class="tick" x="{sx(x)}" y="{H - B + 18}" text-anchor="middle">{x}</text>')
    o.append(f'<line class="axis" x1="{L}" x2="{W - R}" y1="{sy(0)}" y2="{sy(0)}"/>')
    o.append(f'<text class="axt" x="{(L + W - R) / 2}" y="{H - 10}" text-anchor="middle">Leito entalhado nos dois lados (% dos nós) — forma do vale</text>')
    o.append(f'<text class="axt" transform="translate(16 {(T + H - B) / 2}) rotate(-90)" text-anchor="middle">Bacia do rio (% do terreno) — captação</text>')
    pts = [(v(c, 'riverbed_incised_both_pct'), v(c, 'river_basin_pct'), c) for c in v2.DELAYS]
    o.append('<polyline class="s1line" points="' + ' '.join(f'{sx(x):.1f},{sy(y):.1f}' for x, y, _ in pts) + '"/>')
    for x, y, c in pts:
        tip = f'{v2.NAMES[c]} (atraso), grafo: entalhe {br(x)}%, bacia {br(y)}%; campo: bacia {br(fb(c))}%'
        o.append(f'<circle class="s1" cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="4"/>'
                 f'<circle class="hit" cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="10" data-tip="{esc(tip)}"/>')
    for c, dx, dy, anchor in [('reserve', 10, 14, 'start'), ('channel-d2', 10, 4, 'start'), ('channel', 10, 4, 'start')]:
        o.append(f'<text class="lab" x="{sx(v(c, "riverbed_incised_both_pct")) + dx:.1f}" y="{sy(v(c, "river_basin_pct")) + dy:.1f}" '
                 f'text-anchor="{anchor}">{v2.NAMES[c]}</text>')
    ref = ('baseline', 'Referência', 's3')
    variants = [('pente-60-100-n0', 'Pente B', 10, 0), ('pente-20-40-n2', 'Pente +2', -12, 0), ('pente-duplo', 'Pente duplo', 10, 0),
                ('pente-duplo-fechado', 'Duplo fechado', 10, 0), ('pente-duplo-largo', 'Duplo largo', 10, 0)]
    for c, lab, dx, dy in [(ref[0], ref[1], 10, -10)] + variants:
        cls = 's3' if c == 'baseline' else 's2'
        x, yg, yf = v(c, 'riverbed_incised_both_pct'), v(c, 'river_basin_pct'), fb(c)
        tip = f'{lab}: entalhe {br(x)}%; bacia no grafo {br(yg)}%, no campo {br(yf)}%'
        o.append(f'<line class="{cls}conn" x1="{sx(x):.1f}" x2="{sx(x):.1f}" y1="{sy(yg):.1f}" y2="{sy(yf):.1f}"/>')
        o.append(f'<circle class="{cls}" cx="{sx(x):.1f}" cy="{sy(yg):.1f}" r="5"/>')
        o.append(f'<circle class="{cls}o" cx="{sx(x):.1f}" cy="{sy(yf):.1f}" r="5"/>')
        o.append(f'<rect class="hit" x="{sx(x) - 10:.1f}" y="{sy(max(yg, yf)) - 10:.1f}" width="20" '
                 f'height="{abs(sy(yg) - sy(yf)) + 20:.1f}" data-tip="{esc(tip)}"/>')
        anchor = 'end' if dx < 0 else 'start'
        o.append(f'<text class="lab" x="{sx(x) + dx:.1f}" y="{sy(yg) + 4 + dy:.1f}" text-anchor="{anchor}">{lab}</text>')
    o.append('</svg>')
    rows = [(v2.NAMES[c] + ' (atraso)', v(c, 'riverbed_incised_both_pct'), v(c, 'river_basin_pct'), fb(c)) for c in v2.DELAYS]
    rows += [(lab, v(c, 'riverbed_incised_both_pct'), v(c, 'river_basin_pct'), fb(c)) for c, lab, *_ in [ref[:2]] + variants]
    table = ''.join(f'<tr><td>{esc(n)}</td><td>{br(a)}</td><td>{br(b)}</td><td>{br(f)}</td></tr>' for n, a, b, f in rows)
    return ''.join(o), table


def differences_chart(graph, field):
    fb = lambda t, c: statistics.mean(field[(t, c)]['field_basin_pct'])
    conds = [('channel-d2', 'D2', 's1'), ('pente-duplo', 'Pente duplo', 's2'), ('pente-duplo-fechado', 'Duplo fechado', 's3')]
    traces = list(v2.GRAPH)
    W, H, L, R, T, B = 720, 360, 62, 20, 20, 44
    lo, hi = -30, 10
    bw = (W - L - R) / len(traces)
    sy = lambda y: T + (hi - y) / (hi - lo) * (H - T - B)
    o = [f'<svg viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="Bacia menos referência por traçado">']
    for y in range(lo, hi + 1, 10):
        o.append(f'<line class="{"zero" if y == 0 else "grid"}" x1="{L}" x2="{W - R}" y1="{sy(y)}" y2="{sy(y)}"/>'
                 f'<text class="tick" x="{L - 8}" y="{sy(y) + 4}" text-anchor="end">{y:+d}</text>'.replace('+0<', '0<'))
    o.append(f'<text class="lab" x="{W - R - 4}" y="{sy(0) - 6}" text-anchor="end">referência</text>')
    o.append(f'<text class="axt" transform="translate(16 {(T + H - B) / 2}) rotate(-90)" text-anchor="middle">Bacia − referência (p.p.)</text>')
    rows = []
    for k, t in enumerate(traces):
        cx = L + bw * (k + 0.5)
        o.append(f'<text class="tick" x="{cx:.1f}" y="{H - B + 20}" text-anchor="middle">{v2.TRACE_NAMES[t]}</text>')
        ref_g, ref_f = float(graph[t]['baseline']['river_basin_pct']), fb(t, 'baseline')
        for j, (c, lab, cls) in enumerate(conds):
            x = cx + (j - 1) * bw * 0.22
            dg, df = float(graph[t][c]['river_basin_pct']) - ref_g, fb(t, c) - ref_f
            tip = f'{lab}, {v2.TRACE_NAMES[t]}: grafo {br(dg)} p.p., campo {br(df)} p.p.'
            o.append(f'<line class="{cls}conn" x1="{x:.1f}" x2="{x:.1f}" y1="{sy(dg):.1f}" y2="{sy(df):.1f}"/>'
                     f'<circle class="{cls}" cx="{x:.1f}" cy="{sy(dg):.1f}" r="4.5"/>'
                     f'<circle class="{cls}o" cx="{x:.1f}" cy="{sy(df):.1f}" r="4.5"/>'
                     f'<rect class="hit" x="{x - 9:.1f}" y="{sy(max(dg, df)) - 9:.1f}" width="18" '
                     f'height="{abs(sy(dg) - sy(df)) + 18:.1f}" data-tip="{esc(tip)}"/>')
            rows.append((v2.TRACE_NAMES[t], lab, dg, df))
    o.append('</svg>')
    table = ''.join(f'<tr><td>{t}</td><td>{lab}</td><td>{br(a)}</td><td>{br(b)}</td></tr>' for t, lab, a, b in rows)
    return ''.join(o), table


def traces_map():
    colors = {'original': '#e53935', 'segundo': '#f47230', 'rio-1': '#257de0', 'rio-2': '#008a17', 'rio-3': '#6a4ce2',
              'rio-4': '#00b894', 'rio-5': '#ee7fac'}
    labels = {'original': 'O', 'segundo': 'S', **{f'rio-{k}': str(k) for k in range(1, 6)}}
    run = REPO / 'results' / 'experiment-river' / 'perfil-baixo' / 'control' / 'seed-239'
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / 't.png'
        v1.png16_to_png8(run / 'terrain.png', png)
        data = base64.b64encode(png.read_bytes()).decode()
    o = ['<svg viewBox="0 0 1000 1000" class="map" role="img" aria-label="Os sete traçados">',
         f'<image href="data:image/png;base64,{data}" width="1000" height="1000"/>']
    for t, path in v2.TRACE_CSV.items():
        rows = [l for l in (REPO / path).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]
        pts = [(float(r['x']) + 500, 500 - float(r['y'])) for r in csv.DictReader(rows)]
        o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{colors[t]}" stroke-width="7"/>')
        x, y = pts[0]
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="20" fill="#fff" stroke="{colors[t]}" stroke-width="4"/>'
                 f'<text x="{x:.1f}" y="{y + 8:.1f}" text-anchor="middle" font-size="24" font-weight="700" fill="#191919">{labels[t]}</text>')
    o.append('</svg>')
    return ''.join(o)


CSS = """
.viz-root{color-scheme:light;--surface-1:#fff;--page:#f9f9f9;--text-primary:#191919;--text-secondary:#666;--grid:#e7e7e7;
 --axis:#c2c2c2;--border:rgba(11,11,11,.10);--series-1:#257de0;--series-2:#f47230;--series-3:#00b894;--card:#fff}
@media (prefers-color-scheme:dark){:root:where(:not([data-theme="light"])) .viz-root{color-scheme:dark;--surface-1:#191919;--page:#0b0b0b;
 --text-primary:#efefef;--text-secondary:#9c9c9c;--grid:#303030;--axis:#474747;--border:rgba(255,255,255,.10);--series-1:#338ced;
 --series-2:#e76624;--series-3:#00a888;--card:#191919}}
:root[data-theme="dark"] .viz-root{color-scheme:dark;--surface-1:#191919;--page:#0b0b0b;--text-primary:#efefef;--text-secondary:#9c9c9c;
 --grid:#303030;--axis:#474747;--border:rgba(255,255,255,.10);--series-1:#338ced;--series-2:#e76624;--series-3:#00a888;--card:#191919}
*{box-sizing:border-box}
body{margin:0}
.viz-root{color:var(--text-primary);font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1080px;margin:0 auto;padding:24px 8px 40px}
h1{font-size:26px;margin:0 0 6px}h2{font-size:19px;margin:40px 0 4px}
.sub{color:var(--text-secondary);margin:0 0 18px}
.lead{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:14px 18px;margin:18px 0}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin:16px 0}
.tile{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:12px 14px}
.tile .k{color:var(--text-secondary);font-size:13px}.tile .v{font-size:24px;font-weight:600}
.tile .d{color:var(--text-secondary);font-size:13px}
.card{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:14px;margin:12px 0}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
@media (max-width:560px){.grid4{grid-template-columns:repeat(2,1fr)}}
@media (max-width:400px){.grid2{grid-template-columns:1fr}}
figure{margin:0}figcaption{font-size:13px;color:var(--text-secondary);margin-top:4px}
figcaption b{color:var(--text-primary)}
.map{width:100%;height:auto;display:block;border-radius:6px}
.chart{width:100%;height:auto;display:block;background:var(--surface-1)}
.grid{stroke:var(--grid);stroke-width:1}.axis{stroke:var(--axis);stroke-width:1}.zero{stroke:var(--axis);stroke-width:2}
.tick{fill:var(--text-secondary);font-size:12px;font-variant-numeric:tabular-nums}.axt{fill:var(--text-secondary);font-size:13px}
.lab{fill:var(--text-primary);font-size:12.5px}
.s1line{fill:none;stroke:var(--series-1);stroke-width:2}
.s1,.s2,.s3{stroke:var(--surface-1);stroke-width:2}.s1{fill:var(--series-1)}.s2{fill:var(--series-2)}.s3{fill:var(--series-3)}
.s1o,.s2o,.s3o{fill:var(--surface-1);stroke-width:2.2}.s1o{stroke:var(--series-1)}.s2o{stroke:var(--series-2)}.s3o{stroke:var(--series-3)}
.s1conn,.s2conn,.s3conn{stroke-width:2}.s1conn{stroke:var(--series-1)}.s2conn{stroke:var(--series-2)}.s3conn{stroke:var(--series-3)}
.hit{fill:transparent;cursor:default}
.legend{display:flex;flex-wrap:wrap;gap:16px;font-size:13px;color:var(--text-secondary);margin:4px 0 8px}
.legend span{display:inline-flex;align-items:center;gap:6px}
.sw{width:11px;height:11px;border-radius:50%;display:inline-block}.swo{width:11px;height:11px;border-radius:50%;display:inline-block;border:2px solid var(--text-secondary)}
.swl{width:18px;height:2px;display:inline-block}
.look{font-size:14px;margin:6px 0 0;padding-left:18px}.look li{margin:2px 0}
details{margin-top:8px;font-size:13px}table{border-collapse:collapse;margin-top:6px;font-variant-numeric:tabular-nums}
td,th{border-bottom:1px solid var(--grid);padding:3px 10px;text-align:right}td:first-child,th:first-child{text-align:left}
#tip{position:fixed;pointer-events:none;background:var(--card);color:var(--text-primary);border:1px solid var(--border);
 border-radius:6px;padding:6px 9px;font-size:13px;box-shadow:0 2px 8px rgba(0,0,0,.15);display:none;max-width:320px;z-index:9}
footer{margin-top:40px;font-size:13px;color:var(--text-secondary)}
code{font-size:12.5px}
"""

JS = """
const tip=document.getElementById('tip');
document.querySelectorAll('[data-tip]').forEach(el=>{
 el.addEventListener('mousemove',e=>{tip.textContent=el.dataset.tip;tip.style.display='block';
  const x=Math.min(e.clientX+14,window.innerWidth-tip.offsetWidth-8);tip.style.left=x+'px';tip.style.top=(e.clientY+14)+'px'});
 el.addEventListener('mouseleave',()=>{tip.style.display='none'});});
"""


def main():
    graph, field = v2.load()
    g = graph['original']
    v = lambda c, k: float(g[c][k])
    fb = lambda c: statistics.mean(field[('original', c)]['field_basin_pct'])
    troca, troca_tab = tradeoff_chart(graph, field)
    difs, difs_tab = differences_chart(graph, field)
    tiles = ''.join(
        f'<div class="tile"><div class="k">{lab}</div><div class="v">{br(v(c, "riverbed_incised_both_pct"))}% · {br(v(c, "river_basin_pct"))}%</div>'
        f'<div class="d">entalhe · bacia no grafo (campo: {br(fb(c))}%)</div></div>'
        for c, lab in [('baseline', 'Referência (rio do método original)'), ('channel-d2', 'D2 (leito com atraso)'),
                       ('pente-20-40-n2', 'Pente +2'), ('pente-duplo', 'Pente duplo')])
    look = {
        'ref': 'O vale do mapa P recolhe as encostas e leva a água ao longo do traçado. Capta, mas não entalha.',
        'ddois': 'O leito entalha, mas afluentes do leste correm paralelos ao rio até a costa, sem entrar nele.',
        'maisdois': 'Canal estreito com paredes; os afluentes do leste descem para o rio. Capta um pouco mais que D2.',
        'duplo': 'Vale largo da faixa externa com o canal dentro; os afluentes entram no vale e chegam ao rio pelos corredores.',
    }
    keys = ['ref', 'ddois', 'maisdois', 'duplo']
    graph_maps = ''.join(f'<figure>{graph_map(k)}<figcaption><b>{RUNS[k][0]}</b> — {look[k]}</figcaption></figure>' for k in keys)
    look_f = {
        'ref': f'Mesmo desenho do grafo: bacia {br(fb("baseline"))}% (grafo {br(v("baseline", "river_basin_pct"))}%).',
        'ddois': f'Também igual ao grafo: {br(fb("channel-d2"))}% (grafo {br(v("channel-d2", "river_basin_pct"))}%).',
        'maisdois': f'{br(fb("pente-20-40-n2"))}% (grafo {br(v("pente-20-40-n2", "river_basin_pct"))}%).',
        'duplo': f'A faixa externa a leste vira um canal paralelo até a costa: {br(fb("pente-duplo"))}% (grafo {br(v("pente-duplo", "river_basin_pct"))}%).',
    }
    field_maps = ''.join(f'<figure>{field_map(k)}<figcaption><b>{RUNS[k][0]}</b> — {look_f[k]}</figcaption></figure>' for k in keys)
    page = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rios com elevação explícita — principais resultados (artigo v2)</title><style>{CSS}</style></head>
<body><div class="viz-root">{terrain_defs()}<main>
<h1>Rios com elevação explícita: principais resultados</h1>
<p class="sub">Artigo v2 · traçado original, perfil baixo · médias das sementes 239–243 (mapas: semente 239)</p>

<div class="lead"><b>Em uma frase:</b> o leito prescrito consegue ficar entalhado <i>ou</i> recolher a água das encostas como o rio do método original,
mas nenhuma variante testada faz as duas coisas de forma robusta no terreno que se vê.</div>

<div class="tiles">{tiles}</div>

<h2>1. A troca entre entalhe e captação</h2>
<p class="sub">Cada ponto é uma condição. Para a direita, o leito fica mais escavado; para cima, mais terreno drena para o rio. O canto superior direito (as duas coisas) fica vazio.</p>
<div class="card">
<div class="legend"><span><i class="swl" style="background:var(--series-1)"></i>Curva do atraso (D0 → sem liberação), no grafo</span>
<span><i class="sw" style="background:var(--series-2)"></i>Variantes com faixas</span><span><i class="sw" style="background:var(--series-3)"></i>Referência</span>
<span><i class="sw" style="background:var(--text-secondary)"></i>cheio = no grafo</span><span><i class="swo"></i>vazado = no terreno interpolado</span></div>
{troca}
<ol class="look"><li>Atrasar o leito (azul) compra entalhe pagando com captação: de D0 a D2 o entalhe vai de {br(v('reserve','riverbed_incised_both_pct'))}% a {br(v('channel-d2','riverbed_incised_both_pct'))}% e a bacia cai de {br(v('reserve','river_basin_pct'))}% a {br(v('channel-d2','river_basin_pct'))}%.</li>
<li>O pente +2 fica à direita e acima de D2: mais entalhe e mais captação.</li>
<li>Os traços verticais mostram o que muda do grafo para o terreno: o pente B cai de {br(v('pente-60-100-n0','river_basin_pct'))}% para {br(fb('pente-60-100-n0'))}%.</li></ol>
<details><summary>Ver os valores (tabela)</summary><table><tr><th>Condição</th><th>Entalhe (%)</th><th>Bacia no grafo (%)</th><th>Bacia no campo (%)</th></tr>{troca_tab}</table></details>
</div>

<h2>2. Para onde a água corre no grafo</h2>
<p class="sub">Linhas azuis: direção de descida entre nós, mais grossas onde passa mais água. Tracejado vermelho: o rio prescrito.</p>
<div class="card grid4">{graph_maps}</div>

<h2>3. O mesmo no terreno interpolado</h2>
<p class="sub">Escoamento D8 no campo 512 × 512, com depressões preenchidas (como em SIG). Sem faixa baixa, o grafo e o terreno concordam.</p>
<div class="card grid4">{field_maps}</div>

<h2>4. Onde o grafo engana: o pente B</h2>
<p class="sub">Mesma execução. No grafo, corredores de 1 nó levam a água da faixa ao leito; na interpolação eles somem, e a faixa baixa de 40 m vira o vale de verdade.</p>
<div class="card grid2"><figure>{graph_map('penteb')}<figcaption><b>No grafo</b> — bacia {br(v('pente-60-100-n0','river_basin_pct'))}%, acima da referência.</figcaption></figure>
<figure>{field_map('penteb')}<figcaption><b>No terreno</b> — bacia {br(fb('pente-60-100-n0'))}%: dois canais paralelos levam a água ao mar junto à foz.</figcaption></figure></div>

<h2>5. Nos sete traçados</h2>
<p class="sub">Os resultados foram repetidos em outros seis rios: o segundo traçado do colega e cinco rios gerados por regra, congelados antes de rodar.</p>
<div class="card" style="display:flex;gap:16px;align-items:center;flex-wrap:wrap"><figure style="flex:0 1 340px">{traces_map()}</figure>
<p style="flex:1 1 260px;margin:0"><b>Os traçados</b> sobre o terreno do controle (semente 239). O: original; S: segundo traçado, deslocado até 40 m;
1–5: rios gerados de cinco fozes até o mesmo ponto interior, de 365 a 699 m. O círculo marca a foz. Todos usam o mesmo perfil de cotas.</p></div>
<div class="card"><div class="legend"><span><i class="sw" style="background:var(--series-1)"></i>D2</span><span><i class="sw" style="background:var(--series-2)"></i>Pente duplo</span>
<span><i class="sw" style="background:var(--series-3)"></i>Duplo fechado</span><span><i class="sw" style="background:var(--text-secondary)"></i>cheio = grafo</span><span><i class="swo"></i>vazado = terreno</span></div>
{difs}
<p class="sub" style="margin-top:6px">Distância até a referência em cada traçado. D2 fica sempre bem abaixo. O pente duplo e o duplo fechado chegam perto no grafo; no terreno, só o duplo fechado passa da linha (original e segundo traçado), e só no segundo passa no critério completo: no original, o entalhe fica abaixo da trava.</p>
<details><summary>Ver os valores (tabela)</summary><table><tr><th>Traçado</th><th>Condição</th><th>Grafo (p.p.)</th><th>Campo (p.p.)</th></tr>{difs_tab}</table></details></div>

<footer>Gerado por <code>scripts/results_page_v2.py</code> a partir de <code>results/</code>, com os mesmos dados do artigo v2 (<code>paper/artigo-v2.md</code>).
Detalhes de cada experimento em <code>docs/experimentos-drenagem.md</code>.</footer>
</main><div id="tip" role="tooltip"></div></div><script>{JS}</script></body></html>"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding='utf-8')
    print(f'{OUT} ({OUT.stat().st_size / 1e6:.1f} MB)')


if __name__ == '__main__':
    main()
