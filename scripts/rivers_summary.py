#!/usr/bin/env python3
"""Visão geral do experimento 6 (5 rios gerados por regra): uma linha por rio, a partir das tabelas de cada rio.

Lê results/summary/perfil-rio-<k>-experiment-rivers.csv (scripts/summary.py rio-<k> experiment-rivers) e escreve
results/summary/rios.md com, por rio: entalhe e bacia de cada condição, se o pente +2 domina o canal D = 2
(entalhe >= D = 2 - 2 p.p. e bacia > D = 2), se o pente B capta pelo menos como a referência, poças e o
critério revisado (três medidas de drenagem >= referência, zero poças, erro no leito <= referência, entalhe >=
referência e >= metade do entalhe de D = 2).

Uso: python3 scripts/rivers_summary.py
"""
import csv
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SUMMARY = REPO / 'results' / 'summary'
CRIT = ['path_on_trace_pct', 'river_on_stream_pct', 'river_basin_pct']
br = lambda v: f'{v:.1f}'.replace('.', ',')


def duplo_table(river_files):
    """Experimentos 7 a 9: pente duplo e pente duplo fechado em todos os traçados (original, segundo e 5 rios), perfil baixo."""
    sources = [('original', SUMMARY / 'perfil-baixo.csv'), ('segundo traçado', SUMMARY / 'perfil-baixo-experiment-confirm.csv')]
    sources += [(f.name.split('-experiment')[0].replace('perfil-', ''), f) for f in river_files]
    out = []
    for variant, title in (('pente-duplo', 'Pente duplo nos traçados (experimentos 7 e 8, perfil baixo)'),
                           ('pente-duplo-fechado', 'Pente duplo fechado nos traçados (experimento 9, perfil baixo)')):
        part = [f'\n## {title}\n',
                'Trava revisada = metade do entalhe de D = 2 no mesmo traçado. Passa: três medidas de drenagem ≥ referência, '
                'zero poças, erro no leito ≤ referência e entalhe ≥ trava.\n',
                '| Traçado | Ref.: bacia | Trava de entalhe | Entalhe / bacia | Bacia − ref. (p.p.) | Poças | Passa no critério revisado? |',
                '|---|---|---|---|---|---|---|']
        n = passed = 0
        basins = []
        for name, f in sources:
            if not f.exists():
                continue
            rows = {r['variant']: r for r in csv.DictReader(open(f, encoding='utf-8'))}
            if variant not in rows:
                continue
            v = lambda m, k: float(rows[m][k])
            lock = v('channel-d2', 'riverbed_incised_both_pct') / 2
            ok = (all(v(variant, k) >= v('baseline', k) for k in CRIT) and v(variant, 'nodes_without_lower_neighbour') == 0
                  and v(variant, 'riverbed_error_mean') <= v('baseline', 'riverbed_error_mean')
                  and v(variant, 'riverbed_incised_both_pct') >= max(lock, v('baseline', 'riverbed_incised_both_pct')))
            n += 1
            passed += ok
            basins.append(v(variant, 'river_basin_pct'))
            diff = v(variant, 'river_basin_pct') - v('baseline', 'river_basin_pct')
            part.append(f"| {name} | {br(v('baseline', 'river_basin_pct'))} | {br(lock)} | "
                        f"{br(v(variant, 'riverbed_incised_both_pct'))} / {br(v(variant, 'river_basin_pct'))} | "
                        f"{diff:+.1f}".replace('.', ',') + f" | {v(variant, 'nodes_without_lower_neighbour'):.0f} | {'sim' if ok else 'não'} |")
        if n:
            part.append(f'\nPassa no critério revisado em {passed} de {n} traçados; bacia média nos traçados: {br(sum(basins) / n)}%.')
            out += part
    return out


def main():
    files = sorted(SUMMARY.glob('perfil-rio-*-experiment-rivers.csv'), key=lambda p: int(p.name.split('-')[2]))
    if not files:
        raise SystemExit('Nenhuma tabela de rio em results/summary (rode scripts/analysis.sh)')
    lines = ['# Experimento 6: as variantes em 5 rios gerados por regra\n',
             'Médias das sementes 239–243. Entalhe nos nós e bacia do rio em %. "Domina D = 2": entalhe do pente +2 ≥ '
             'entalhe de D = 2 − 2 p.p. **e** bacia maior. Critério revisado: três medidas de drenagem ≥ referência, '
             'zero poças, erro no leito ≤ referência e entalhe ≥ metade do de D = 2.\n',
             '| Rio | Ref.: bacia | D = 2: entalhe / bacia | Pente +2: entalhe / bacia | Pente +2 domina D = 2? | '
             'Pente B: entalhe / bacia | Pente B ≥ ref. na bacia? | Poças (pentes) | Passa no critério revisado |',
             '|---|---|---|---|---|---|---|---|---|']
    count = {'dom': 0, 'pb': 0, 'pits': 0}
    for f in files:
        rows = {r['variant']: r for r in csv.DictReader(open(f, encoding='utf-8'))}
        v = lambda m, k: float(rows[m][k])
        ref, d2, p2, pb = 'baseline', 'channel-d2', 'pente-20-40-n2', 'pente-60-100-n0'
        dom = v(p2, 'riverbed_incised_both_pct') >= v(d2, 'riverbed_incised_both_pct') - 2 and v(p2, 'river_basin_pct') > v(d2, 'river_basin_pct')
        pb_ok = v(pb, 'river_basin_pct') >= v(ref, 'river_basin_pct')
        pits = v(p2, 'nodes_without_lower_neighbour') + v(pb, 'nodes_without_lower_neighbour')
        passing = [m for m in (d2, pb, p2)
                   if all(v(m, k) >= v(ref, k) for k in CRIT) and v(m, 'nodes_without_lower_neighbour') == 0
                   and v(m, 'riverbed_error_mean') <= v(ref, 'riverbed_error_mean')
                   and v(m, 'riverbed_incised_both_pct') >= max(v(ref, 'riverbed_incised_both_pct'), v(d2, 'riverbed_incised_both_pct') / 2)]
        names = {d2: 'D = 2', pb: 'pente B', p2: 'pente +2'}
        count['dom'] += dom
        count['pb'] += pb_ok
        count['pits'] += pits
        river = f.name.split('-experiment')[0].replace('perfil-', '')
        lines.append(f"| {river} | {br(v(ref, 'river_basin_pct'))} | {br(v(d2, 'riverbed_incised_both_pct'))} / {br(v(d2, 'river_basin_pct'))} | "
                     f"{br(v(p2, 'riverbed_incised_both_pct'))} / {br(v(p2, 'river_basin_pct'))} | {'sim' if dom else 'não'} | "
                     f"{br(v(pb, 'riverbed_incised_both_pct'))} / {br(v(pb, 'river_basin_pct'))} | {'sim' if pb_ok else 'não'} | "
                     f"{pits:.0f} | {', '.join(names[m] for m in passing) or 'nenhuma'} |")
    lines.append(f"\nPente +2 domina D = 2 em {count['dom']} de {len(files)} rios; pente B capta pelo menos como a referência "
                 f"em {count['pb']} de {len(files)}; poças nos pentes, somando os rios: {count['pits']:.0f}.")
    lines += duplo_table(files)
    (SUMMARY / 'rios.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
