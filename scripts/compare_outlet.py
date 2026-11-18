#!/usr/bin/env python3
"""Compara a linha de referência sobre os grafos exportados de dois métodos."""

import argparse
import csv
import statistics
from pathlib import Path

from metrics import read_info, run_metrics


def read_graph(run):
    with (run / "nodes.csv").open(newline="") as file:
        nodes = {int(row["id"]): row for row in csv.DictReader(file)}
    with (run / "edges.csv").open(newline="") as file:
        edges = {tuple(sorted((int(row["a"]), int(row["b"]))))
                 for row in csv.DictReader(file)}
    return nodes, edges


def geometry(nodes):
    return {
        node: tuple(row[field] for field in ("x", "y", "coast", "river_index", "target_elevation"))
        for node, row in nodes.items()
    }


def course_checks(nodes, edges, course):
    legs = list(zip(course, course[1:]))
    heights = {node: float(row["height"]) for node, row in nodes.items()}
    gaps = sum(tuple(sorted((upstream, downstream))) not in edges
               for upstream, downstream in legs)
    rises = sum(heights[downstream] > heights[upstream] for upstream, downstream in legs)
    tail = course[-1]
    if nodes[tail]["coast"] == "1":
        end = f"{tail} na borda"
    else:
        neighbours = (b if a == tail else a for a, b in edges if tail in (a, b))
        outlets = sum(nodes[node]["coast"] == "1" and heights[node] <= heights[tail]
                      for node in neighbours)
        end = f"{tail} no interior, {outlets} vizinhos de borda sem subida"
    return gaps, rises, end


def compare_pair(baseline_run, proposal_run):
    baseline_nodes, baseline_edges = read_graph(baseline_run)
    proposal_nodes, proposal_edges = read_graph(proposal_run)
    if baseline_edges != proposal_edges or geometry(baseline_nodes) != geometry(proposal_nodes):
        raise ValueError(f"{baseline_run.name}: malha ou linha de referência diferentes")

    baseline_info = read_info(baseline_run / "run_info.txt")
    proposal_info = read_info(proposal_run / "run_info.txt")
    for field in ("seed", "poisson_radius", "histogram_keys", "histogram_counts"):
        if baseline_info[field] != proposal_info[field]:
            raise ValueError(f"{baseline_run.name}: parâmetro divergente ({field})")

    indexed = sorted((int(row["river_index"]), node) for node, row in baseline_nodes.items()
                     if int(row["river_index"]) >= 0)
    if len(indexed) < 2 or [index for index, _ in indexed] != list(range(len(indexed))):
        raise ValueError(f"{baseline_run.name}: linha de referência ausente ou incompleta")
    course = [node for _, node in reversed(indexed)]

    baseline_checks = course_checks(baseline_nodes, baseline_edges, course)
    proposal_checks = course_checks(proposal_nodes, proposal_edges, course)
    return baseline_checks, proposal_checks, run_metrics(baseline_run), run_metrics(proposal_run)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path, help="Diretório da baseline com pastas seed-*")
    parser.add_argument("proposal", type=Path, help="Diretório da proposta com pastas seed-*")
    args = parser.parse_args()

    seeds = {path.name for path in args.baseline.glob("seed-*") if path.is_dir()}
    proposal_seeds = {path.name for path in args.proposal.glob("seed-*") if path.is_dir()}
    if not seeds or seeds != proposal_seeds:
        parser.error("a baseline e a proposta devem ter as mesmas pastas seed-*")

    try:
        comparisons = [(name, *compare_pair(args.baseline / name, args.proposal / name))
                       for name in sorted(seeds, key=lambda name: int(name.removeprefix("seed-")))]
    except (KeyError, OSError, ValueError) as error:
        parser.exit(1, f"Comparação interrompida: {error}\n")

    print("| Semente | Final na baseline | Final na proposta | Saltos baseline / proposta | Subidas baseline / proposta |")
    print("| --- | --- | --- | --- | --- |")
    for seed, baseline, proposal, _, _ in comparisons:
        print(f"| {seed} | {baseline[2]} | {proposal[2]} | {baseline[0]} / {proposal[0]} | "
              f"{baseline[1]} / {proposal[1]} |")

    print("\nMédias das métricas na malha (baseline → proposta):")
    for field, label in (
        ("riverbed_error_mean", "Erro absoluto de cota normalizada"),
        ("riverbed_incised_both_pct", "Leito entalhado nos dois lados (%)"),
        ("nodes_without_lower_neighbour", "Nós interiores sem vizinho de rank menor"),
    ):
        baseline = statistics.mean(row[3][field] for row in comparisons)
        proposal = statistics.mean(row[4][field] for row in comparisons)
        print(f"- {label}: {baseline:.4f} → {proposal:.4f}")


if __name__ == "__main__":
    main()
