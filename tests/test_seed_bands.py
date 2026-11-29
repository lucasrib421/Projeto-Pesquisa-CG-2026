"""Regra sem poças das faixas semeadas (--seed-band), conferida nas execuções gravadas em results/.

A regra está no C++ (river-experiment.cpp: alvo = max(desejado, alvo de quem alcançou + 1)), que depende do Qt.
Aqui ela é conferida no resultado: com corredores, todo nó de faixa ou corredor tem um vizinho com rank menor e
nenhum nó interior fica sem vizinho mais baixo. As faixas soltas do experimento 2 (sem corredores) são o controle
negativo: nelas o teste precisa achar poças, senão ele não estaria medindo nada.
Que o C++ atual gera essas mesmas execuções é conferido por scripts/verify_runs.py (regeneração nó a nó).
"""
import csv
import unittest
from pathlib import Path

RESULTS = Path(__file__).resolve().parent.parent / 'results'
FOLDERS = ['experiment-band', 'experiment-rivers', 'experiment-confirm']


def band_runs():
    for folder in FOLDERS:
        for info in sorted((RESULTS / folder).glob('perfil-*/*/seed-*/run_info.txt')):
            kv = dict(l.split('=', 1) for l in info.read_text(encoding='utf-8').splitlines() if '=' in l)
            if kv.get('seed_bands'):
                yield info.parent, kv['seed_bands']
            elif float(kv.get('band_outer_m', '0')) > 0:
                # execuções do experimento 2 (antes do campo seed_bands=): uma faixa, em campos separados
                yield info.parent, ','.join([kv['band_inner_m'], kv['band_outer_m'], kv['band_offset_bins'],
                                             kv.get('band_spacing_m', '0')])


def has_corridors(seed_bands):
    """Algum valor de espaçamento (4.º campo) > 0 em alguma faixa."""
    return any(len(b.split(',')) >= 4 and float(b.split(',')[3]) > 0 for b in seed_bands.split(';'))


def lower_neighbour_check(run):
    nodes = list(csv.DictReader(open(run / 'nodes.csv', encoding='utf-8')))
    rank = {int(r['id']): int(r['rank']) for r in nodes}
    coast = {int(r['id']) for r in nodes if r['coast'] == '1'}
    seeded = {int(r['id']) for r in nodes if r['band'] in ('1', '2')}
    lowest = {i: rank[i] for i in rank}
    for r in csv.DictReader(open(run / 'edges.csv', encoding='utf-8')):
        a, b = int(r['a']), int(r['b'])
        lowest[a] = min(lowest[a], rank[b])
        lowest[b] = min(lowest[b], rank[a])
    pits = {i for i in rank if i not in coast and lowest[i] >= rank[i]}
    return seeded, pits


class SeedBands(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.runs = list(band_runs())
        if not cls.runs:
            raise unittest.SkipTest('sem execuções com --seed-band em results/')

    def test_combs_have_no_pits(self):
        combs = [(run, sb) for run, sb in self.runs if has_corridors(sb)]
        self.assertGreater(len(combs), 100)
        for run, _ in combs:
            seeded, pits = lower_neighbour_check(run)
            self.assertTrue(seeded, f'{run}: nenhum nó semeado')
            self.assertEqual(pits, set(), f'{run}: {len(pits)} nós interiores sem vizinho mais baixo')

    def test_loose_bands_do_create_pits(self):
        loose = [(run, sb) for run, sb in self.runs if not has_corridors(sb)]
        self.assertEqual(len(loose), 20, 'as faixas soltas do experimento 2: 2 variantes x 2 perfis x 5 sementes')
        for run, _ in loose:
            seeded, pits = lower_neighbour_check(run)
            self.assertTrue(pits, f'{run}: o controle negativo deveria ter poças')
            self.assertTrue(pits <= seeded, f'{run}: poças fora da faixa')


if __name__ == '__main__':
    unittest.main()
