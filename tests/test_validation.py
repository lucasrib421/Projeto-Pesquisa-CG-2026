import csv
import math
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from bank_slopes import measure_run, percentile
from validate_runs import discover_runs, inspect_run
from metrics import run_metrics


class GraphExports(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="appiso-validation-")
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name)
        self.nodes = [
            dict(id=0, x=0, y=0, coast=1, river_index=0, target_elevation=0, rank=0, height=0),
            dict(id=1, x=1, y=0, coast=0, river_index=1, target_elevation=.1, rank=1, height=.1),
            dict(id=2, x=2, y=0, coast=0, river_index=2, target_elevation=.2, rank=2, height=.2),
        ]
        self.edges = [(0, 1), (1, 2)]

    def write(self):
        with (self.path / "nodes.csv").open("w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=self.nodes[0].keys())
            writer.writeheader()
            writer.writerows(self.nodes)
        with (self.path / "edges.csv").open("w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["a", "b"])
            writer.writerows(self.edges)
        river_count = sum(node["river_index"] >= 0 for node in self.nodes)
        (self.path / "run_info.txt").write_text(f"nodes=3\nriver_nodes={river_count}\nmode=channel\nseed=239\n")
        return inspect_run(self.path)

    def test_complete_ramp(self):
        report = self.write()
        self.assertTrue(report["generation_valid"])
        self.assertTrue(report["rank_connection_valid"])
        self.assertEqual(report["river"]["gaps"], 0)
        self.assertEqual(report["river"]["rises_toward_mouth"], 0)
        self.assertTrue(report["river"]["mouth_on_border"])

    def test_incomplete_or_duplicate_ranks(self):
        for value in (sys.float_info.max, -1, 0, 1.5, float("nan"), float("inf")):
            with self.subTest(rank=value):
                self.nodes[2]["rank"] = value
                self.assertFalse(self.write()["generation_valid"])

    def test_nonfinite_height_and_coordinates(self):
        for field in ("height", "x", "y"):
            with self.subTest(field=field):
                old = self.nodes[1][field]
                self.nodes[1][field] = math.nan
                self.assertFalse(self.write()["generation_valid"])
                self.nodes[1][field] = old

    def test_duplicate_node(self):
        self.nodes[2]["id"] = 1
        self.assertFalse(self.write()["generation_valid"])

    def test_invalid_edges(self):
        for edges in ([(0, 7)], [(1, 1)], [(0, 1), (1, 0)]):
            with self.subTest(edges=edges):
                self.edges = edges
                self.assertFalse(self.write()["generation_valid"])

    def test_course_gap_is_distinct_from_complete_growth(self):
        self.edges = [(0, 2), (1, 2)]
        report = self.write()
        self.assertTrue(report["generation_valid"])
        self.assertFalse(report["rank_connection_valid"])
        self.assertEqual(report["river"]["gaps"], 1)

    def test_plateau_is_reported_without_claiming_physical_flow(self):
        self.nodes[2]["height"] = .1
        report = self.write()
        self.assertEqual(report["river"]["flat_edges"], 1)
        self.assertEqual(report["river"]["rises_toward_mouth"], 0)

    def test_rise_is_reported(self):
        self.nodes[1]["height"] = .3
        report = self.write()
        self.assertTrue(report["generation_valid"])
        self.assertEqual(report["river"]["rises_toward_mouth"], 1)

    def test_interior_mouth_has_separate_border_connection(self):
        for node in self.nodes:
            node["river_index"] -= 1
        report = self.write()
        self.assertFalse(report["river"]["mouth_on_border"])
        self.assertEqual(report["river"]["nonascending_border_neighbours"], [0])

    def test_interrupted_export_found_and_rejected(self):
        self.write()
        (self.path / "run_info.txt").unlink()
        self.assertEqual(discover_runs([self.path]), [self.path])
        self.assertFalse(inspect_run(self.path)["generation_valid"])

    def test_failed_rerun_does_not_reuse_old_valid_exports(self):
        self.write()
        for status in ("running", "invalid"):
            with self.subTest(status=status):
                (self.path / "run_status.txt").write_text(status)
                self.assertFalse(inspect_run(self.path)["generation_valid"])
                with self.assertRaises(ValueError):
                    run_metrics(self.path)
        (self.path / "run_status.txt").write_text("complete")
        self.assertTrue(inspect_run(self.path)["generation_valid"])

    def test_attempt_without_exports_is_discovered(self):
        (self.path / "run_status.txt").write_text("running")
        self.assertEqual(discover_runs([self.path]), [self.path])
        self.assertFalse(inspect_run(self.path)["generation_valid"])

    def test_metrics_refuses_incomplete_ranks(self):
        self.nodes[2]["rank"] = sys.float_info.max
        self.write()
        with self.assertRaisesRegex(ValueError, "ranks"):
            run_metrics(self.path)

    def test_cli_fails_for_invalid_generation(self):
        self.nodes[2]["rank"] = sys.float_info.max
        self.write()
        result = subprocess.run([sys.executable, str(ROOT / "scripts/validate_runs.py"), str(self.path)], capture_output=True)
        self.assertEqual(result.returncode, 1)

    def test_symmetric_steep_banks_have_large_local_variation(self):
        # Both banks are equally high: zero asymmetry can coexist with a steep bed.
        for node in self.nodes:
            node["river_index"] = -1
        self.nodes[1]["river_index"] = 0
        self.nodes[0]["height"] = self.nodes[2]["height"] = .9
        self.write()
        report = measure_run(self.path)
        self.assertEqual(report["edge_count"], 2)
        self.assertAlmostEqual(report["mean"], .8)
        self.assertAlmostEqual(report["p95"], .8)
        self.assertAlmostEqual(report["maximum"], .8)

    def test_percentile_uses_linear_interpolation(self):
        self.assertAlmostEqual(percentile([0, 10], .95), 9.5)


class CppRankGuard(unittest.TestCase):
    def test_production_guard_rejects_unassigned_sentinels(self):
        compiler = shutil.which("c++")
        if not compiler:
            self.skipTest("C++ compiler unavailable; use Linux/WSL or Xcode Command Line Tools")
        with tempfile.TemporaryDirectory(prefix="appiso-rank-guard-") as directory:
            executable = Path(directory) / "rank-validation"
            subprocess.run([
                compiler, "-std=c++20", "-Wall", "-Wextra", "-pedantic", "-Werror",
                "-I", str(ROOT / "contours/AppIso/AppIso/Include"),
                str(ROOT / "tests/rank_validation.cpp"), "-o", str(executable),
            ], check=True, capture_output=True, text=True)
            result = subprocess.run([str(executable)], check=True, capture_output=True, text=True)
            self.assertIn("9 rank-validation cases passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
