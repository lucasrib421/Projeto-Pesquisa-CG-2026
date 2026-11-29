#!/usr/bin/env python3
"""Gera os arquivos do artigo (LaTeX) a partir dos resultados: números, tabelas e figuras.

Uso: python3 scripts/article_assets.py      (depois de scripts/summary.py baixo)

Escreve em paper/gerado/ (lido por paper/artigo.md):
  numeros.tex             macros com os números citados no texto (ex.: \\BaciaDdois)
  tab-resultados.tex      tabela de apoio (perfil baixo): forma do vale e drenagem
  tab-criterio.tex        critério de validação: diferença para a referência e veredito
  fig-troca.tex           figura da troca entalhe x bacia (TikZ)
  fig-drenagem-<v>.tex    terreno com a rede de drenagem e o rio desenhado (TikZ sobre PNG)
  terreno-<v>.png         terreno em 8 bits (o terrain.png original tem 16 bits)

No documento: \\usepackage{booktabs,graphicx,tikz} e \\input{gerado/numeros}. As figuras usam
\\figw (largura, padrão \\linewidth) e \\geradodir (pasta, padrão gerado/); redefina antes do \\input.
Números com vírgula decimal (português). Os nomes seguem o artigo: a baseline é a "referência" e
as variantes do canal são identificadas pelo atraso (D0 = reserve, "sem liberação" = channel).
O modo passive não é descrito no artigo e fica fora destas peças.
"""
import csv
import math
import statistics
import struct
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from drainage import flow  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / 'paper' / 'gerado'
SUMMARY = REPO / 'results' / 'summary' / 'perfil-baixo.csv'
SEED = 239
PANELS = [('control', 'experiment-delay', 'control'), ('baseline', 'experiment-river', 'baseline'),
          ('reserve', 'experiment-delay', 'channel-d0'), ('ddois', 'experiment-delay', 'channel-d2')]
LABEL = {'control': 'Controle', 'baseline': 'Referência', 'reserve': 'D0',
         'channel-d0.5': 'D0,5', 'channel-d1': 'D1', 'channel-d2': 'D2',
         'channel': 'Sem liberação'}
HEADER = '% Gerado por scripts/article_assets.py a partir de results/. Não editar à mão.\n'


def br(v, dec=1, sign=False):
    s = f'{v:+.{dec}f}' if sign else f'{v:.{dec}f}'
    return s.replace('.', '{,}').replace('-', '$-$').replace('+', '$+$')


def load_summary():
    rows = {r['variant']: r for r in csv.DictReader(open(SUMMARY, encoding='utf-8'))}
    return rows, (lambda v, k: float(rows[v][k]))


def paired_seeds():
    """Diferenças por semente da bacia em relação à baseline (para contar sementes abaixo)."""
    base = {}
    for root in ('experiment-river', 'experiment-delay'):
        for r in csv.DictReader(open(REPO / 'results' / root / 'perfil-baixo' / 'drainage_summary.csv', encoding='utf-8')):
            base.setdefault((r['mode'], r['seed']), float(r['river_basin_pct']))
    return base


def numbers(val):
    b, c, d2 = 'baseline', 'control', 'channel-d2'
    rel = lambda v, ref, k: 100 * (val(v, k) / val(ref, k) - 1)
    seeds = paired_seeds()
    macros = {
        'NumSementes': '5', 'Sementes': '239 a 243',
        'ErroLeitoDdois': br(val(d2, 'riverbed_error_mean'), 3), 'ErroLeitoBaseline': br(val(b, 'riverbed_error_mean'), 3),
        'EntalheDdois': br(val(d2, 'riverbed_incised_both_pct')), 'EntalheControle': br(val(c, 'riverbed_incised_both_pct')),
        'EntalheReserve': br(val('reserve', 'riverbed_incised_both_pct')),
        'CorredorDdois': br(val(d2, 'corridor_drop'), 3, True), 'CorredorBaseline': br(val(b, 'corridor_drop'), 3, True),
        'DegrauDdois': br(val(d2, 'step'), 3, True), 'DegrauCanal': br(val('channel', 'step'), 3, True),
        'CaminhoDdois': br(val(d2, 'path_on_trace_pct')), 'CaminhoBaseline': br(val(b, 'path_on_trace_pct')),
        'CaminhoControle': br(val(c, 'path_on_trace_pct')),
        'RedeDdois': br(val(d2, 'river_on_stream_pct')), 'RedeBaseline': br(val(b, 'river_on_stream_pct')),
        'RedeControle': br(val(c, 'river_on_stream_pct')),
        'BaciaDdois': br(val(d2, 'river_basin_pct')), 'BaciaBaseline': br(val(b, 'river_basin_pct')),
        'BaciaControle': br(val(c, 'river_basin_pct')), 'BaciaReserve': br(val('reserve', 'river_basin_pct')),
        'BaciaCanal': br(val('channel', 'river_basin_pct')),
        # versões com ponto decimal, para o resumo em inglês
        'BaciaBaselineEn': f"{val(b, 'river_basin_pct'):.1f}", 'BaciaDdoisEn': f"{val(d2, 'river_basin_pct'):.1f}",
        'BaciaDum': br(val('channel-d1', 'river_basin_pct')), 'EntalheDum': br(val('channel-d1', 'riverbed_incised_both_pct')),
        'EntalheCanal': br(val('channel', 'riverbed_incised_both_pct')),
        'BaciaDdoisSementesAbaixo': str(sum(1 for s in range(239, 244) if seeds[('channel-d2', str(s))] < seeds[('baseline', str(s))])),
        'BaciaDdoisMenosBaselinePP': br(val(d2, 'river_basin_pct') - val(b, 'river_basin_pct'), 1, True),
        'BaciaDdoisMenosBaselineRel': br(rel(d2, b, 'river_basin_pct'), 0, True),
        'CaminhoDdoisMenosBaselinePP': br(val(d2, 'path_on_trace_pct') - val(b, 'path_on_trace_pct'), 1, True),
        'RedeDdoisMenosBaselinePP': br(val(d2, 'river_on_stream_pct') - val(b, 'river_on_stream_pct'), 1, True),
    }
    text = HEADER + ''.join(f'\\newcommand{{\\{k}}}{{{v}}}\n' for k, v in macros.items())
    (OUT / 'numeros.tex').write_text(text, encoding='utf-8')


def tables(rows, val):
    order = [v for v in LABEL if v in rows]
    # Valores absolutos (média de 5 sementes): entalhe nos nós e as três medidas do critério.
    cols = [('riverbed_incised_both_pct', 1, False),
            ('path_on_trace_pct', 1, False), ('river_on_stream_pct', 1, False), ('river_basin_pct', 1, False)]
    lines = [HEADER + '\\begin{tabular}{lrrrr}', '\\toprule',
             ' & Forma & \\multicolumn{3}{c}{Drenagem (\\%)} \\\\',
             '\\cmidrule(lr){2-2}\\cmidrule(lr){3-5}',
             'Condição & Entalhe (\\%) & Caminho & Rede & Bacia \\\\', '\\midrule']
    for v in order:
        cells = [br(val(v, k), dec, sign) for k, dec, sign in cols]
        lines.append(f'{LABEL[v]} & ' + ' & '.join(cells) + ' \\\\')
        if v == 'baseline':
            lines.append('\\midrule')
    lines += ['\\bottomrule', '\\end{tabular}']
    (OUT / 'tab-resultados.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')

    seeds = paired_seeds()
    crit = ['path_on_trace_pct', 'river_on_stream_pct', 'river_basin_pct']
    lines = [HEADER + '\\begin{tabular}{lrrrcc}', '\\toprule',
             'Condição & Caminho & Rede & Bacia & Sementes & Passa? \\\\', '\\midrule']
    for v in order:
        if v in ('control', 'baseline'):
            continue
        diffs = [val(v, k) - val('baseline', k) for k in crit]
        locks = (val(v, 'nodes_without_lower_neighbour') == 0 and val(v, 'riverbed_error_mean') <= val('baseline', 'riverbed_error_mean')
                 and val(v, 'riverbed_incised_both_pct') >= val('baseline', 'riverbed_incised_both_pct'))
        ok = locks and all(x >= 0 for x in diffs)
        mode = 'channel-d0' if v == 'reserve' else v
        root_mode = v if (v, '239') in seeds else mode
        below = sum(1 for s in range(239, 244) if seeds.get((root_mode, str(s)), 1e9) < seeds[('baseline', str(s))])
        lines.append(f'{LABEL[v]} & ' + ' & '.join(br(x, 1, True) for x in diffs) +
                     f' & {below}/5 & {"sim" if ok else "não"} \\\\')
    lines += ['\\bottomrule', '\\end{tabular}']
    (OUT / 'tab-criterio.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def passes(val, v):
    """Critério de drenagem fixado antes de rodar: três medidas >= referência e as três travas."""
    crit = ['path_on_trace_pct', 'river_on_stream_pct', 'river_basin_pct']
    locks = (val(v, 'nodes_without_lower_neighbour') == 0 and val(v, 'riverbed_error_mean') <= val('baseline', 'riverbed_error_mean')
             and val(v, 'riverbed_incised_both_pct') >= val('baseline', 'riverbed_incised_both_pct'))
    return locks and all(val(v, k) >= val('baseline', k) for k in crit)


def profiles_table():
    """Entalhe e bacia nos perfis baixo e terreno (os dois com a varredura completa do atraso)."""
    data = {}
    for p in ('baixo', 'terreno'):
        rows = {r['variant']: r for r in csv.DictReader(open(REPO / 'results' / 'summary' / f'perfil-{p}.csv', encoding='utf-8'))}
        data[p] = (rows, (lambda rows: lambda v, k: float(rows[v][k]))(rows))
    order = [v for v in LABEL if all(v in data[p][0] for p in data)]
    lines = [HEADER + '\\begin{tabular}{lrrcrrc}', '\\toprule',
             ' & \\multicolumn{3}{c}{Perfil baixo} & \\multicolumn{3}{c}{Perfil terreno} \\\\',
             '\\cmidrule(lr){2-4}\\cmidrule(lr){5-7}',
             'Condição & Entalhe & Bacia & Passa? & Entalhe & Bacia & Passa? \\\\', '\\midrule']
    npass = 0
    for v in order:
        cells = []
        for p in ('baixo', 'terreno'):
            val = data[p][1]
            cells += [br(val(v, 'riverbed_incised_both_pct')), br(val(v, 'river_basin_pct'))]
            if v in ('control', 'baseline'):
                cells.append('---')
            else:
                ok = passes(val, v)
                npass += ok
                cells.append('sim' if ok else 'não')
        lines.append(f'{LABEL[v]} & ' + ' & '.join(cells) + ' \\\\')
        if v == 'baseline':
            lines.append('\\midrule')
    lines += ['\\bottomrule', '\\end{tabular}']
    (OUT / 'tab-perfis.tex').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    t = data['terreno'][1]
    extra = {'BaciaDdoisTerreno': br(t('channel-d2', 'river_basin_pct')), 'EntalheDdoisTerreno': br(t('channel-d2', 'riverbed_incised_both_pct')),
             'BaciaReserveTerreno': br(t('reserve', 'river_basin_pct')), 'CondicoesQuePassam': str(npass)}
    with open(OUT / 'numeros.tex', 'a', encoding='utf-8') as f:
        f.write(''.join(f'\\newcommand{{\\{k}}}{{{v}}}\n' for k, v in extra.items()))


def tradeoff(rows, val):
    """Entalhe (x, 0-100) x bacia (y, 0-70), média e desvio padrão entre sementes, em TikZ puro."""
    out = [HEADER + '\\providecommand{\\figw}{\\linewidth}',
           # \figw pode ser uma expressão (ex.: 0.92\linewidth); calcula a unidade como comprimento.
           '\\pgfmathsetlengthmacro{\\trocaunid}{0.0085*\\figw}',
           '\\begin{tikzpicture}[x=\\trocaunid, y=\\trocaunid, font=\\footnotesize]',
           '\\draw[gray!30] (0,0) grid[xstep=20, ystep=10] (100,70);',
           '\\draw (0,0) rectangle (100,70);']
    out += [f'\\node[below] at ({x},0) {{{x}}};' for x in range(0, 101, 20)]
    out += [f'\\node[left] at (0,{y}) {{{y}}};' for y in range(0, 71, 10)]
    out += ['\\node at (50,-10) {Leito entalhado nos dois lados (\\%)};',
            '\\node[rotate=90] at (-12,35) {Bacia do rio (\\% do terreno)};']
    color = {'control': 'gray', 'baseline': 'red!75!black'}
    for v in [v for v in LABEL if v in rows]:
        mx, my = val(v, 'riverbed_incised_both_pct'), val(v, 'river_basin_pct')
        sx = float(rows[v]['riverbed_incised_both_pct_sd'] or 0)
        sy = float(rows[v]['river_basin_pct_sd'] or 0)
        c = color.get(v, 'blue!70!black')
        anchor = 'north west' if v in ('reserve', 'channel-d0.5') else 'south west'
        lx = mx + 1
        if v == 'channel':  # rótulo longo perto da borda direita: escreve à esquerda do ponto
            anchor, lx = 'south east', mx - 1
        out.append(f'\\draw[{c}] ({mx - sx:.2f},{my:.2f}) -- ({mx + sx:.2f},{my:.2f}) '
                   f'({mx:.2f},{my - sy:.2f}) -- ({mx:.2f},{my + sy:.2f});')
        out.append(f'\\fill[{c}] ({mx:.2f},{my:.2f}) circle (1.2);')
        out.append(f'\\node[{c}, anchor={anchor}, inner sep=2pt] at ({lx:.2f},{my:.2f}) {{{LABEL[v]}}};')
    out.append('\\end{tikzpicture}')
    (OUT / 'fig-troca.tex').write_text('\n'.join(out) + '\n', encoding='utf-8')


def png16_to_png8(src, dst):
    """Converte o terrain.png (cinza, 16 bits) para 8 bits, sem bibliotecas externas."""
    data = src.read_bytes()
    pos, chunks = 8, []
    while pos < len(data):
        n, kind = struct.unpack('>I4s', data[pos:pos + 8])
        chunks.append((kind, data[pos + 8:pos + 8 + n]))
        pos += 12 + n
    w, h, depth, ctype, _, _, interlace = struct.unpack('>IIBBBBB', dict(chunks)[b'IHDR'])
    if (depth, ctype, interlace) != (16, 0, 0):
        raise SystemExit(f'{src}: esperado cinza de 16 bits, encontrado profundidade {depth}, tipo {ctype}')
    raw = zlib.decompress(b''.join(d for k, d in chunks if k == b'IDAT'))
    bpp, stride = 2, w * 2
    prev, rows8 = bytearray(stride), bytearray()
    for y in range(h):
        f, line = raw[y * (stride + 1)], bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        for i in range(stride):
            a = line[i - bpp] if i >= bpp else 0
            b = prev[i]
            c = prev[i - bpp] if i >= bpp else 0
            if f == 1:
                line[i] = (line[i] + a) & 255
            elif f == 2:
                line[i] = (line[i] + b) & 255
            elif f == 3:
                line[i] = (line[i] + (a + b) // 2) & 255
            elif f == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[i] = (line[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows8 += b'\x00' + bytes(line[0::2])  # byte mais significativo de cada amostra
        prev = line
    chunk = lambda k, d: struct.pack('>I', len(d)) + k + d + struct.pack('>I', zlib.crc32(k + d) & 0xffffffff)
    dst.write_bytes(b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 0, 0, 0, 0)) +
                    chunk(b'IDAT', zlib.compress(bytes(rows8), 9)) + chunk(b'IEND', b''))


def drainage_panel(name, run_dir):
    nodes, pos, coast, down, acc, upstream, river = flow(run_dir)
    png16_to_png8(run_dir / 'terrain.png', OUT / f'terreno-{name}.png')
    xy = lambda i: ((pos[i][0] + 500) / 1000, (pos[i][1] + 500) / 1000)  # domínio Box2(500) -> [0, 1]
    buckets = {}
    for i, j in down.items():
        if acc[i] < 5:
            continue
        w = round(0.15 + 0.35 * math.log10(acc[i]), 1)
        (x1, y1), (x2, y2) = xy(i), xy(j)
        buckets.setdefault(w, []).append(f'({x1:.4f},{y1:.4f})--({x2:.4f},{y2:.4f})')
    out = [HEADER + '\\providecommand{\\figw}{\\linewidth}\\providecommand{\\geradodir}{gerado/}',
           '\\begin{tikzpicture}[x=\\figw, y=\\figw]',
           f'\\node[anchor=south west, inner sep=0] at (0,0) {{\\includegraphics[width=\\figw]{{\\geradodir terreno-{name}.png}}}};',
           '\\begin{scope}[line cap=round, color={rgb,255:red,21;green,101;blue,192}]']
    for w in sorted(buckets):
        segs = buckets[w]
        for k in range(0, len(segs), 200):  # quebra em comandos menores
            out.append(f'\\draw[line width={w}pt] ' + ' '.join(segs[k:k + 200]) + ';')
    out.append('\\end{scope}')
    out.append('\\draw[red!80!black, line width=0.8pt, dash pattern=on 2pt off 1.5pt] ' +
               ' -- '.join(f'({xy(i)[0]:.4f},{xy(i)[1]:.4f})' for i in river) + ';')
    out.append('\\end{tikzpicture}')
    (OUT / f'fig-drenagem-{name}.tex').write_text('\n'.join(out) + '\n', encoding='utf-8')


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows, val = load_summary()
    numbers(val)
    tables(rows, val)
    profiles_table()
    tradeoff(rows, val)
    for name, root, mode in PANELS:
        drainage_panel(name, REPO / 'results' / root / 'perfil-baixo' / mode / f'seed-{SEED}')
    print('\n'.join(sorted(p.name for p in OUT.iterdir())))


if __name__ == '__main__':
    main()
