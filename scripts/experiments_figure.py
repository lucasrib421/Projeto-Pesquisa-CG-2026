#!/usr/bin/env python3
"""Figuras de síntese dos experimentos de drenagem (docs/experimentos-drenagem.md).

Escreve em results/summary/:
  troca-experimentos.svg  entalhe nos nós (x) contra bacia do rio (y), perfil baixo, traçado original: referência,
                          controle, a curva do atraso (D = 0 a 4 e "nunca"), as faixas soltas (com poças) e os pentes.
                          Pontos: média das sementes 239-243; barras: desvio padrão.
  tracados.svg            os traçados testados sobre o terreno do controle (semente 239): o original, o segundo
                          traçado do colega e os 5 rios gerados por regra.

Uso: python3 scripts/experiments_figure.py      (depois de scripts/analysis.sh)
"""
import base64
import csv
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / 'scripts'))
from article_assets import png16_to_png8  # noqa: E402
from make_rivers import read_trace  # noqa: E402

OUT = REPO / 'results' / 'summary'
CURVE = ['reserve', 'channel-d0.25', 'channel-d0.5', 'channel-d0.75', 'channel-d1', 'channel-d1.5', 'channel-d2',
         'channel-d3', 'channel-d4', 'channel']
CURVE_LABEL = {'reserve': 'D0', 'channel-d1': 'D1', 'channel-d2': 'D2', 'channel-d4': 'D4', 'channel': 'nunca'}
POINTS = [('baseline', 'Referência', '#c62828', 'o'), ('control', 'Controle', '#757575', 'o'),
          ('faixa-20-40-n1', 'Faixa A (poças)', '#ef6c00', 'x'), ('faixa-60-100-n0', 'Faixa B (poças)', '#ef6c00', 'x'),
          ('pente-20-40-n1', 'Pente A', '#2e7d32', 's'), ('pente-60-100-n0', 'Pente B', '#2e7d32', 's'),
          ('pente-20-40-n2', 'Pente +2', '#2e7d32', 's'), ('pente-duplo', 'Pente duplo', '#6a1b9a', 's'),
          ('pente-duplo-fechado', 'Duplo fechado', '#ad1457', 's')]


def tradeoff():
    rows = {r['variant']: r for r in csv.DictReader(open(OUT / 'perfil-baixo.csv', encoding='utf-8'))}
    W, H, L, T, PW, PH = 720, 500, 70, 30, 600, 400
    X = lambda v: L + PW * v / 100
    Y = lambda v: T + PH * (1 - v / 80)
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="12">',
         '<rect width="100%" height="100%" fill="white"/>']
    for v in range(0, 101, 20):
        s.append(f'<line x1="{X(v)}" y1="{T}" x2="{X(v)}" y2="{T + PH}" stroke="#eee"/>'
                 f'<text x="{X(v)}" y="{T + PH + 16}" text-anchor="middle">{v}</text>')
    for v in range(0, 81, 10):
        s.append(f'<line x1="{L}" y1="{Y(v)}" x2="{L + PW}" y2="{Y(v)}" stroke="#eee"/>'
                 f'<text x="{L - 8}" y="{Y(v) + 4}" text-anchor="end">{v}</text>')
    s.append(f'<rect x="{L}" y="{T}" width="{PW}" height="{PH}" fill="none" stroke="#333"/>')
    s.append(f'<text x="{L + PW / 2}" y="{H - 8}" text-anchor="middle">Leito entalhado nos dois lados (%)</text>')
    s.append(f'<text transform="translate(18,{T + PH / 2}) rotate(-90)" text-anchor="middle">Bacia do rio (% do terreno)</text>')
    # área "boa": entalhe >= metade de D = 2 e bacia >= referência
    ref = float(rows['baseline']['river_basin_pct'])
    half = float(rows['channel-d2']['riverbed_incised_both_pct']) / 2
    s.append(f'<rect x="{X(half)}" y="{Y(80)}" width="{X(100) - X(half)}" height="{Y(ref) - Y(80)}" fill="#e8f5e9" opacity="0.7"/>'
             f'<text x="{X(100) - 6}" y="{Y(80) + 16}" text-anchor="end" fill="#2e7d32">critério revisado</text>')
    pts = [(float(rows[m]['riverbed_incised_both_pct']), float(rows[m]['river_basin_pct'])) for m in CURVE if m in rows]
    s.append('<polyline fill="none" stroke="#1565c0" stroke-width="2" points="' + ' '.join(f'{X(x):.1f},{Y(y):.1f}' for x, y in pts) + '"/>')
    for m in CURVE:
        if m in rows:
            x, y = float(rows[m]['riverbed_incised_both_pct']), float(rows[m]['river_basin_pct'])
            s.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3.5" fill="#1565c0"/>')
            if m in CURVE_LABEL:
                dy = 16 if m == 'reserve' else -5   # D0 fica logo abaixo da referência: rótulo embaixo
                s.append(f'<text x="{X(x) + 6:.1f}" y="{Y(y) + dy:.1f}" fill="#1565c0">{CURVE_LABEL[m]}</text>')
    for m, label, color, shape in POINTS:
        if m not in rows:
            continue
        r = rows[m]
        x, y = float(r['riverbed_incised_both_pct']), float(r['river_basin_pct'])
        sx, sy = float(r.get('riverbed_incised_both_pct_sd') or 0), float(r.get('river_basin_pct_sd') or 0)
        s.append(f'<line x1="{X(x - sx):.1f}" y1="{Y(y):.1f}" x2="{X(x + sx):.1f}" y2="{Y(y):.1f}" stroke="{color}"/>'
                 f'<line x1="{X(x):.1f}" y1="{Y(y - sy):.1f}" x2="{X(x):.1f}" y2="{Y(y + sy):.1f}" stroke="{color}"/>')
        if shape == 'x':
            s.append(f'<path d="M{X(x) - 5:.1f},{Y(y) - 5:.1f}l10,10m0,-10l-10,10" stroke="{color}" stroke-width="2.5"/>')
        elif shape == 's':
            s.append(f'<rect x="{X(x) - 5:.1f}" y="{Y(y) - 5:.1f}" width="10" height="10" fill="{color}"/>')
        else:
            s.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5.5" fill="{color}"/>')
        right = x > 85   # perto da borda direita: rótulo à esquerda do ponto
        dy = -10 if m == 'baseline' else 14
        s.append(f'<text x="{X(x) + (-8 if right else 8):.1f}" y="{Y(y) + dy:.1f}" fill="{color}" '
                 f'text-anchor="{"end" if right else "start"}">{label}</text>')
    s.append(f'<text x="{L + 8}" y="{T + PH - 10}" fill="#1565c0">linha azul: curva do atraso (experimento 1)</text>')
    s.append('</svg>')
    (OUT / 'troca-experimentos.svg').write_text('\n'.join(s) + '\n', encoding='utf-8')


def traces():
    run = REPO / 'results' / 'experiment-delay' / 'perfil-baixo' / 'control' / 'seed-239'
    tmp = OUT / '.terreno-controle.png'
    png16_to_png8(run / 'terrain.png', tmp)
    img = base64.b64encode(tmp.read_bytes()).decode()
    tmp.unlink()
    xy = lambda p: ((p[0] + 500) * 0.6, (500 - p[1]) * 0.6)
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" font-family="sans-serif" font-size="15">',
         f'<image href="data:image/png;base64,{img}" width="600" height="600"/>']
    items = [(REPO / 'experiments' / 'river-fig11-perfil-baixo.csv', '', 'white', '6,4'),
             (REPO / 'experiments' / 'confirm' / 'perfil-baixo.csv', '', '#ce93d8', '2,3')]
    colors = ['#e53935', '#fb8c00', '#fdd835', '#43a047', '#1e88e5']
    items += [(REPO / 'experiments' / 'rivers' / f'rio-{k}.csv', str(k), colors[k - 1], '') for k in range(1, 6)]
    s.append('<rect x="8" y="532" width="330" height="60" fill="black" opacity="0.6"/>'
             '<line x1="16" y1="550" x2="46" y2="550" stroke="white" stroke-width="3" stroke-dasharray="6,4"/>'
             '<text x="54" y="555" fill="white">traçado original (Figura 11)</text>'
             '<line x1="16" y1="575" x2="46" y2="575" stroke="#ce93d8" stroke-width="3" stroke-dasharray="2,3"/>'
             '<text x="54" y="580" fill="white">2.º traçado (colega); 1 a 5: rios gerados</text>')
    for path, label, color, dash in items:
        if not path.exists():
            continue
        t = read_trace(path)
        s.append(f'<polyline fill="none" stroke="{color}" stroke-width="3" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""} points="'
                 + ' '.join(f'{xy(p)[0]:.1f},{xy(p)[1]:.1f}' for p in t) + '"/>')
        x, y = xy(t[0])
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{color}"/>'
                 f'<text x="{x + 7:.1f}" y="{y - 5:.1f}" fill="{color}" stroke="black" stroke-width="0.4">{label}</text>')
    s.append('</svg>')
    (OUT / 'tracados.svg').write_text('\n'.join(s) + '\n', encoding='utf-8')


if __name__ == '__main__':
    tradeoff()
    traces()
    print('results/summary/troca-experimentos.svg, results/summary/tracados.svg')
