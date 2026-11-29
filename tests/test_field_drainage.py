"""Drenagem no terreno interpolado (scripts/field_drainage.py): preenchimento de depressões, D8 e bacia.

Campos sintéticos pequenos, sem arquivos nem Qt. O mar é a coluna i = 0; a borda da caixa não é saída.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scripts'))
from field_drainage import basin_cells, fill_and_route  # noqa: E402

NX = NY = 7


def grid(height):
    """land = 0 na coluna do mar (i = 0); height(i, j) dá a altura de cada ponto."""
    land = [0 if i == 0 else 1 for j in range(NY) for i in range(NX)]
    z = [float(height(i, j)) for j in range(NY) for i in range(NX)]
    return z, land


def path_to_sea(c, rec, land, limit):
    path = [c]
    while land[path[-1]]:
        path.append(rec[path[-1]])
        if len(path) > limit or path[-1] < 0:
            return None
    return path


class FillAndRoute(unittest.TestCase):
    def assert_all_drain(self, z0, land):
        z, rec, acc, order, filled = fill_and_route(NX, NY, 2.0, 2.0, z0, land)
        n_land = sum(land)
        for c in range(NX * NY):
            if not land[c]:
                continue
            path = path_to_sea(c, rec, land, NX * NY)
            self.assertIsNotNone(path, f'ponto {c} não chega ao mar')
            for a, b in zip(path, path[1:-1]):
                self.assertGreater(z[a], z[b], 'o caminho precisa descer estritamente no campo preenchido')
        # toda a água chega ao mar: a soma das acumulações nos pontos que entregam ao mar é a terra inteira
        self.assertEqual(sum(acc[c] for c in range(NX * NY) if land[c] and not land[rec[c]]), n_land)
        self.assertEqual(sorted(order), [c for c in range(NX * NY) if land[c]])
        return z, rec, acc, filled

    def test_pit_is_filled_and_drains(self):
        pit = 3 * NX + 4
        z0, land = grid(lambda i, j: 0.5 if (i, j) == (4, 3) else i)
        z, rec, acc, filled = self.assert_all_drain(z0, land)
        self.assertEqual(filled, 1, 'só a depressão precisa ser elevada')
        self.assertGreater(z[pit], 3.0, 'a depressão sobe até a borda por onde transborda')
        self.assertLess(z[pit], 3.0 + 1e-3)

    def test_slope_without_pits_is_not_raised(self):
        z0, land = grid(lambda i, j: i + 0.1 * j)
        z, rec, acc, filled = self.assert_all_drain(z0, land)
        self.assertEqual(filled, 0)
        self.assertEqual(z, z0)

    def test_flat_area_drains_and_counts_as_raised(self):
        # Comportamento atual, registrado de propósito: num plano, o preenchimento com epsilon eleva os pontos
        # que não tocam o mar, e eles entram em raised_pct ("terra elevada pelo preenchimento"), que por isso
        # conta depressões e áreas planas.
        z0, land = grid(lambda i, j: 0 if i == 0 else 1)
        z, rec, acc, filled = self.assert_all_drain(z0, land)
        self.assertEqual(filled, sum(land) - NY)

    def test_coast_point_with_higher_sea_drains_to_sea(self):
        # O campo interpolado sobre o mar nem sempre é baixo: ponto de terra junto ao mar sem vizinho mais baixo
        # escoa para o mar (correção do experimento 10).
        z0, land = grid(lambda i, j: 9 if i == 0 else i)
        z, rec, acc, filled = self.assert_all_drain(z0, land)
        for j in range(NY):
            self.assertFalse(land[rec[j * NX + 1]], 'a primeira coluna de terra entrega direto ao mar')

    def test_box_border_is_not_an_exit(self):
        # terra mais baixa junto à borda de cima: mesmo assim a água vai ao mar, não para fora da caixa
        z0, land = grid(lambda i, j: 0 if i == 0 else 5 - 0.5 * j + 0.01 * i)
        z, rec, acc, filled = self.assert_all_drain(z0, land)
        for c in range(NX * NY):
            if land[c]:
                self.assertTrue(0 <= rec[c] < NX * NY)


class Basin(unittest.TestCase):
    def test_valley_collects_the_slopes(self):
        # vale em V ao longo da linha j = 3, descendo até o mar: as encostas drenam para o rio, menos a primeira
        # coluna de terra, que encosta no mar e escoa direto para ele (como a costa ao lado da foz)
        z0, land = grid(lambda i, j: 0 if i == 0 else i + 3 * abs(j - 3))
        z, rec, acc, order, filled = fill_and_route(NX, NY, 2.0, 2.0, z0, land)
        river = {3 * NX + i for i in range(1, NX)}
        coast_side = {j * NX + 1 for j in range(NY) if j != 3}
        expected = {c for c in range(NX * NY) if land[c]} - coast_side
        self.assertEqual(basin_cells(order, rec, land, river), expected)

    def test_plane_toward_sea_collects_only_the_river(self):
        # plano que desce direto para o mar: cada linha vai sozinha ao mar, e a bacia é o próprio rio
        z0, land = grid(lambda i, j: i)
        z, rec, acc, order, filled = fill_and_route(NX, NY, 2.0, 2.0, z0, land)
        river = {3 * NX + i for i in range(1, NX)}
        self.assertEqual(basin_cells(order, rec, land, river), river)


if __name__ == '__main__':
    unittest.main()
