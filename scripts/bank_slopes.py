"""Local edge variations, using normalized nodal heights, not physical angles.

Edges join a river node to an immediate nonriver neighbour. They can be oblique
to the course. This diagnostic is not a perpendicular cross section, does not
evaluate the interpolated surface, and defines no naturalness threshold.
"""
import argparse
import json
import math
import statistics
from pathlib import Path

from validate_runs import InvalidRun, discover_runs, read_run


def percentile(values, probability):
    ordered = sorted(values)
    index = (len(ordered) - 1) * probability
    lo, hi = math.floor(index), math.ceil(index)
    return ordered[lo] + (ordered[hi] - ordered[lo]) * (index - lo)


def measure_run(path):
    info, nodes, edges, _, course = read_run(path)
    river = set(course)
    samples = []
    for a, b in sorted(edges):
        if (a in river) == (b in river):
            continue
        bed, bank = (a, b) if a in river else (b, a)
        length = math.hypot(nodes[bed]["x"] - nodes[bank]["x"], nodes[bed]["y"] - nodes[bank]["y"])
        delta = nodes[bank]["height"] - nodes[bed]["height"]
        samples.append({"bed": bed, "bank": bank, "xy_length": length,
                        "signed_height_difference": delta, "absolute_variation": abs(delta) / length})
    if not samples:
        raise InvalidRun(f"{path}: sem arestas leito–margem")
    values = [sample["absolute_variation"] for sample in samples]
    return {
        "path": str(path), "mode": info["mode"], "seed": int(info["seed"]),
        "edge_count": len(samples), "mean": statistics.mean(values),
        "median": statistics.median(values), "p95": percentile(values, .95),
        "maximum": max(values), "maximum_edge": max(samples, key=lambda sample: sample["absolute_variation"]),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()
    try:
        rows = [measure_run(path) for path in discover_runs(args.paths)]
    except (OSError, KeyError, ValueError) as error:
        parser.exit(1, f"Medição interrompida: {error}\n")
    print(json.dumps({
        "unit": "cota normalizada / unidade XY (metros no cenário Figura 11)",
        "scope": "arestas leito–margem na malha; não prova ausência de precipícios na superfície reconstruída",
        "runs": rows,
    }, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
