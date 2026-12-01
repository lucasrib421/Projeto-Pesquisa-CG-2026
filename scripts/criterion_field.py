#!/usr/bin/env python3
"""Experimento 11: critério no terreno (docs/experimentos-drenagem.md), aplicado a todas as variantes do perfil baixo.

Uma condição passa num traçado se, na média das sementes 239-243:
  1. bacia do rio no campo >= a da referência no campo;
  2. caminho da água sobre o traçado no campo >= o da referência no campo;
  3. entalhe nos nós >= metade do de D = 2 no mesmo traçado e >= o da referência;
  4. zero poças no grafo;
  5. erro no leito (nós) <= o da referência.
Lê results/summary/drenagem-campo.csv (scripts/field_drainage.py) e as tabelas do grafo de cada traçado
(scripts/summary.py). Escreve results/summary/criterio-campo.md.

Uso: python3 scripts/criterion_field.py
"""
import csv
import statistics
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SUMMARY = REPO / 'results' / 'summary'
GRAPH = {'original': 'perfil-baixo.csv', 'segundo': 'perfil-baixo-experiment-confirm.csv'}
GRAPH.update({f'rio-{k}': f'perfil-rio-{k}-experiment-rivers.csv' for k in range(1, 6)})
NAMES = {'control': 'Controle', 'baseline': 'Referência', 'reserve': 'D = 0 (reserve)', 'passive': 'Passive',
         'channel-d0.25': 'D = 0,25', 'channel-d0.5': 'D = 0,5', 'channel-d0.75': 'D = 0,75', 'channel-d1': 'D = 1',
         'channel-d1.5': 'D = 1,5', 'channel-d2': 'D = 2', 'channel-d3': 'D = 3', 'channel-d4': 'D = 4',
         'channel': 'Sem liberação', 'faixa-20-40-n1': 'Faixa A (exp. 2)', 'faixa-60-100-n0': 'Faixa B (exp. 2)',
         'pente-20-40-n1': 'Pente A', 'pente-60-100-n0': 'Pente B', 'pente-20-40-n2': 'Pente +2',
         'pente-duplo': 'Pente duplo', 'pente-duplo-fechado': 'Duplo fechado',
         'pente-largo-B': 'Pente largo B (exp. 12)', 'pente-duplo-largo': 'Duplo largo (exp. 12)'}
br = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')


def main():
    field = defaultdict(lambda: defaultdict(list))
    for r in csv.DictReader(open(SUMMARY / 'drenagem-campo.csv', encoding='utf-8')):
        for k in ('field_basin_pct', 'field_path_on_trace_pct', 'graph_basin_pct'):
            field[(r['trace'], r['condition'])][k].append(float(r[k]))
    fmean = lambda t, c, k: statistics.mean(field[(t, c)][k])
    md = ['# Critério no terreno (experimento 11), perfil baixo\n',
          'Passa: bacia no campo ≥ referência, caminho sobre o traçado no campo ≥ referência, entalhe nos nós ≥ metade do '
          'de D = 2 e ≥ referência, zero poças no grafo e erro no leito ≤ referência. Médias das sementes 239–243. '
          'Bacia e caminho no campo; entalhe, poças e erro nos nós.\n']
    passes = defaultdict(list)
    for trace, gfile in GRAPH.items():
        if not (SUMMARY / gfile).exists() or (trace, 'baseline') not in field:
            continue
        graph = {r['variant']: r for r in csv.DictReader(open(SUMMARY / gfile, encoding='utf-8'))}
        g = lambda c, k: float(graph[c][k])
        lock = g('channel-d2', 'riverbed_incised_both_pct') / 2
        ref_b, ref_p = fmean(trace, 'baseline', 'field_basin_pct'), fmean(trace, 'baseline', 'field_path_on_trace_pct')
        md += [f'\n## {trace}\n', f'Referência no campo: bacia {br(ref_b)}%, caminho {br(ref_p)}%. Trava de entalhe: {br(lock)}%.\n',
               '| Condição | Bacia no campo (grafo) | Bacia − ref. | Caminho no campo | Entalhe nos nós | Poças | Erro ≤ ref.? | Passa? | Falha em |',
               '|---|---|---|---|---|---|---|---|---|']
        for c in NAMES:
            if c == 'baseline' or (trace, c) not in field or c not in graph:
                continue
            fb, fp, gb = fmean(trace, c, 'field_basin_pct'), fmean(trace, c, 'field_path_on_trace_pct'), fmean(trace, c, 'graph_basin_pct')
            inc, pits, err = g(c, 'riverbed_incised_both_pct'), g(c, 'nodes_without_lower_neighbour'), g(c, 'riverbed_error_mean')
            fails = [name for ok, name in ((fb >= ref_b, 'bacia'), (fp >= ref_p, 'caminho'),
                                           (inc >= max(lock, g('baseline', 'riverbed_incised_both_pct')), 'entalhe'),
                                           (pits == 0, 'poças'), (err <= g('baseline', 'riverbed_error_mean'), 'erro')) if not ok]
            ok = not fails
            if c != 'control':
                passes[c].append((trace, ok))
            diff = f'{fb - ref_b:+.1f}'.replace('.', ',')
            md.append(f'| {NAMES[c]} | {br(fb)} ({br(gb)}) | {diff} | {br(fp)} | {br(inc)} | {pits:.0f} | '
                      f"{'sim' if err <= g('baseline', 'riverbed_error_mean') else 'não'} | {'**sim**' if ok else 'não'} | {', '.join(fails) or '—'} |")
    md += ['\n## Resumo: em quantos traçados cada condição passa\n', '| Condição | Traçados avaliados | Passa em | Onde passa |', '|---|---|---|---|']
    for c in NAMES:
        if c in passes:
            got = [t for t, ok in passes[c] if ok]
            md.append(f'| {NAMES[c]} | {len(passes[c])} | {len(got)} | {", ".join(got) or "—"} |')
    (SUMMARY / 'criterio-campo.md').write_text('\n'.join(md) + '\n', encoding='utf-8')
    print('\n'.join(md[-(len(passes) + 3):]))


if __name__ == '__main__':
    main()
