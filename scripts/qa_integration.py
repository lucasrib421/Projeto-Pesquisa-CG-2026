"""Sequential end-to-end checks; never overwrites published reference results."""
import argparse
import hashlib
import json
import shutil
import struct
import subprocess
import time
import xml.etree.ElementTree as ET
from pathlib import Path

from compare_outlet import compare_pair, read_graph
from validate_runs import inspect_run

ROOT = Path(__file__).resolve().parent.parent


def command(args, log, success=True):
    start = time.monotonic()
    with log.open("w") as file:
        result = subprocess.run(args, cwd=ROOT, stdout=file, stderr=subprocess.STDOUT, timeout=180)
    if (result.returncode == 0) != success:
        raise RuntimeError(f"Unexpected exit {result.returncode}: {args}; log {log}")
    return {"command": args, "exit": result.returncode, "seconds": time.monotonic()-start, "log": str(log.relative_to(ROOT))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    out = args.out.resolve()
    if ROOT / "artifacts" not in out.parents:
        parser.error("use a new directory below artifacts/")
    if out.exists() and any(out.iterdir()):
        parser.error("destination must be empty")
    out.mkdir(parents=True, exist_ok=True)
    runs = []
    launch = ["bash", "scripts/launch.sh"]
    runs.append(command([*launch, "growth-test"], out/"growth.log"))
    assert "GROWTH_REGRESSION_PASS" in (out/"growth.log").read_text()
    csv = "experiments/river-fig11-perfil-baixo.csv"
    for mode, label, options in (("baseline", "baseline", []), ("channel", "channel-d2", ["--spread-delay", "2"])):
        target = out/label/"seed-239"
        target.mkdir(parents=True)
        runs.append(command([*launch, "experiment", mode, csv, str(target), "--seed", "239", *options], target/"run.log"))
        checked = inspect_run(target)
        assert checked["generation_valid"] and checked["rank_connection_valid"], checked
        assert (target/"run_status.txt").read_text().strip() == "complete"
        ET.parse(target/"isos.svg")
        for image in ("terrain.png", "proba.png"):
            header = (target/image).read_bytes()[:24]
            assert header[:8] == b"\x89PNG\r\n\x1a\n"
            assert all(size > 0 for size in struct.unpack(">II", header[16:24]))
    compare_pair(out/"baseline/seed-239", out/"channel-d2/seed-239")

    # A directory in place of an image must not be deleted or accepted as a file.
    collision = out/"image-collision"
    (collision/"terrain.png").mkdir(parents=True)
    runs.append(command([*launch, "experiment", "channel", csv, str(collision), "--seed", "239", "--spread-delay", "2"], out/"image-collision.log", False))
    assert (collision/"run_status.txt").read_text().strip() != "complete"
    assert not inspect_run(collision)["generation_valid"]
    stale = out/"stale-rerun"
    shutil.copytree(out/"channel-d2/seed-239", stale)
    runs.append(command([*launch, "experiment", "unknown-mode", csv, str(stale)], out/"stale-rerun.log", False))
    assert not inspect_run(stale)["generation_valid"]

    preservation = {}
    for label, published in (("baseline", "results/experiment-river/perfil-baixo/baseline/seed-239"),
                             ("channel-d2", "results/experiment-delay/perfil-baixo/channel-d2/seed-239")):
        old, old_edges = read_graph(ROOT/published)
        new, new_edges = read_graph(out/label/"seed-239")
        same = old.keys() == new.keys() and old_edges == new_edges
        same = same and all(float(old[i][field]) == float(new[i][field]) for i in old for field in ("rank", "height"))
        preservation[label] = same
        assert same, f"Ranks/heights/topology changed: {label}"
    report = {"status": "passed", "runs": runs, "published_ranks_heights_topology_preserved": preservation,
              "revision": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
              "source_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                for p in (ROOT/"contours/AppIso/AppIso/Source").glob("*.cpp")}}
    (out/"report.json").write_text(json.dumps(report, indent=2)+"\n")
    print(f"QA integration passed: {out}")


if __name__ == "__main__":
    main()
