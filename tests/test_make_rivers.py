"""Gerador dos rios sintéticos do experimento 6 (scripts/make_rivers.py).

1. A projeção reimplementada aceita o traçado original e o segundo traçado nos grafos das 5 sementes (como o
   AppIso) e recusa um traçado que entra no mar.
2. Regenerar os rios numa pasta temporária dá arquivos idênticos aos congelados (hashes do manifest.json).
   Leva cerca de 15 s.
"""
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import make_rivers as mr  # noqa: E402

CONTROLS = [ROOT / 'results' / 'experiment-delay' / 'perfil-baixo' / 'control' / f'seed-{s}' for s in range(239, 244)]


class Admissible(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not all((c / 'edges.csv').exists() for c in CONTROLS):
            raise unittest.SkipTest('grafos dos controles ausentes em results/')
        cls.graphs = [mr.load_graph(c) for c in CONTROLS]

    def test_published_traces_are_admissible_on_all_seeds(self):
        for path in (mr.ORIGINAL, ROOT / 'experiments' / 'confirm' / 'perfil-baixo.csv'):
            trace = mr.read_trace(path)
            for control, graph in zip(CONTROLS, self.graphs):
                self.assertTrue(mr.admissible(trace, graph), f'{path.name} recusado em {control.name}')

    def test_trace_into_the_sea_is_rejected(self):
        self.assertFalse(mr.admissible([(-480.0, 480.0), (-300.0, 300.0)], self.graphs[0]))


class FrozenRivers(unittest.TestCase):
    def test_regeneration_matches_manifest(self):
        manifest = json.loads((ROOT / 'experiments' / 'rivers' / 'manifest.json').read_text(encoding='utf-8'))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'rios'
            subprocess.run([sys.executable, str(ROOT / 'scripts' / 'make_rivers.py'), str(out)],
                           check=True, capture_output=True)
            for name, digest in manifest['sha256'].items():
                self.assertEqual(hashlib.sha256((out / name).read_bytes()).hexdigest(), digest, name)
        self.assertEqual(len(manifest['sha256']), 10)


if __name__ == '__main__':
    unittest.main()
