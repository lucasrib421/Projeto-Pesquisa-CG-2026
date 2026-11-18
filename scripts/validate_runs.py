"""Audit graph exports without changing them or certifying physical drainage.

Exit 1 means malformed data or incomplete ranks. River and rank-connectivity
diagnostics are reported separately; a structurally complete run can have an
invalid course. Exit 2 means no cases found / invalid invocation.
"""
import argparse
import csv
import json
import math
from collections import deque
from pathlib import Path

class InvalidRun(ValueError):
    pass


def read_info(path):
    return dict(line.split("=", 1) for line in path.read_text().splitlines() if "=" in line)


def finite(value):
    number = float(value)
    if not math.isfinite(number):
        raise InvalidRun("valor numérico não finito")
    return number


def read_run(path):
    status = path / "run_status.txt"
    if status.exists() and status.read_text().strip() != "complete":
        raise InvalidRun("execução marcada como incompleta; arquivos anteriores não certificam esta tentativa")
    info = read_info(path / "run_info.txt")
    int(info["seed"])
    for field in ("river_points_raised_D2", "seeds_forced_early"):
        int(info.get(field, "0"))
    nodes = {}
    with (path / "nodes.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            node = int(row["id"])
            if node < 0 or node in nodes:
                raise InvalidRun("ID de nó negativo ou repetido")
            if row["coast"] not in ("0", "1"):
                raise InvalidRun("coast deve ser 0 ou 1")
            record = {key: finite(row[key]) for key in ("x", "y", "rank", "height")}
            record["coast"] = row["coast"] == "1"
            record["river_index"] = int(row["river_index"])
            if record["river_index"] < -1:
                raise InvalidRun("river_index menor que -1")
            if record["river_index"] >= 0:
                record["target_elevation"] = finite(row["target_elevation"])
            nodes[node] = record
    if not nodes or int(info["nodes"]) != len(nodes):
        raise InvalidRun("contagem de nós ausente, vazia ou divergente de run_info")
    ranks = [row["rank"] for row in nodes.values()]
    if set(ranks) != set(range(len(nodes))) or len(set(ranks)) != len(nodes):
        raise InvalidRun("ranks não formam a permutação completa 0..n-1 (sentinela, duplicata ou lacuna)")

    edges = set()
    neighbours = {node: set() for node in nodes}
    with (path / "edges.csv").open(newline="") as file:
        for row in csv.DictReader(file):
            a, b = int(row["a"]), int(row["b"])
            if a not in nodes or b not in nodes or a == b:
                raise InvalidRun("aresta com extremidade inexistente ou laço")
            edge = tuple(sorted((a, b)))
            if edge in edges:
                raise InvalidRun("aresta repetida")
            if (nodes[a]["x"], nodes[a]["y"]) == (nodes[b]["x"], nodes[b]["y"]):
                raise InvalidRun("aresta de comprimento zero")
            edges.add(edge)
            neighbours[a].add(b)
            neighbours[b].add(a)
    indexed = sorted((row["river_index"], node) for node, row in nodes.items() if row["river_index"] >= 0)
    if [index for index, _ in indexed] != list(range(len(indexed))):
        raise InvalidRun("índices do curso repetidos ou descontínuos")
    if int(info["river_nodes"]) != len(indexed):
        raise InvalidRun("contagem de nós do curso divergente de run_info")
    return info, nodes, edges, neighbours, [node for _, node in indexed]


def inspect_run(path):
    result = {"path": str(path), "generation_valid": False, "errors": []}
    try:
        info, nodes, edges, neighbours, course = read_run(path)
    except (OSError, KeyError, ValueError, OverflowError) as error:
        result["errors"].append(str(error))
        return result
    result.update(generation_valid=True, seed=int(info["seed"]), nodes=len(nodes), edges=len(edges))

    # Reverse reachability under strictly decreasing ranks, starting at all borders.
    reached = {node for node, row in nodes.items() if row["coast"]}
    queue = deque(reached)
    while queue:
        node = queue.popleft()
        for neighbour in neighbours[node]:
            if neighbour not in reached and nodes[neighbour]["rank"] > nodes[node]["rank"]:
                reached.add(neighbour)
                queue.append(neighbour)
    result["rank_outlet_unreachable_count"] = len(nodes) - len(reached)
    result["rank_connection_valid"] = len(reached) == len(nodes)
    result["river"] = None
    if course:
        legs = list(zip(course, course[1:]))  # downstream, upstream
        mouth = course[0]
        boundary_neighbours = sorted(
            node for node in neighbours[mouth]
            if nodes[node]["coast"] and nodes[node]["height"] <= nodes[mouth]["height"] + 1e-9
        )
        result["river"] = {
            "nodes": len(course),
            "gaps": sum(up not in neighbours[down] for down, up in legs),
            "rises_toward_mouth": sum(nodes[down]["height"] > nodes[up]["height"] + 1e-9 for down, up in legs),
            "flat_edges": sum(abs(nodes[down]["height"] - nodes[up]["height"]) <= 1e-9 for down, up in legs),
            "mouth_node": mouth,
            "mouth_on_border": nodes[mouth]["coast"],
            "nonascending_border_neighbours": boundary_neighbours,
            "target_corrections": int(info.get("river_points_raised_D2", "0")),
            "forced_seeds": int(info.get("seeds_forced_early", "0")),
        }
    return result


def discover_runs(paths):
    runs = set()
    for path in paths:
        if not path.is_dir():
            raise InvalidRun(f"diretório não encontrado: {path}")
        if any((path / name).is_file() for name in ("run_info.txt", "nodes.csv", "run_status.txt")):
            runs.add(path)
        else:
            runs.update(info.parent for info in path.rglob("run_info.txt"))
            # Also find interrupted exports with nodes.csv but no run_info.
            runs.update(nodes.parent for nodes in path.rglob("nodes.csv"))
            runs.update(status.parent for status in path.rglob("run_status.txt"))
    if not runs:
        raise InvalidRun("nenhuma execução encontrada")
    return sorted(runs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path, help="casos, perfis ou raízes de resultados")
    args = parser.parse_args()
    try:
        runs = discover_runs(args.paths)
    except InvalidRun as error:
        parser.error(str(error))
    rows = [inspect_run(path) for path in runs]
    report = {
        "scope": "integridade dos CSVs; conectividade e curso são diagnósticos separados, sem certificação hidráulica",
        "cases": len(rows),
        "generation_valid_count": sum(row["generation_valid"] for row in rows),
        "runs": rows,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False))
    return 0 if all(row["generation_valid"] for row in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
