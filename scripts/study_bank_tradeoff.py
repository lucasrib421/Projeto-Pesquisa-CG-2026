"""Compare existing delay cases without generating or modifying terrains."""
import argparse
import hashlib
import json
import platform
import statistics
from pathlib import Path

from bank_slopes import measure_run
from compare_outlet import geometry, read_graph
from metrics import read_info, run_metrics


ROOT = Path(__file__).resolve().parent.parent
MODES = ("baseline", "control", "channel-d0", "channel-d0.5", "channel-d1", "channel-d2", "channel-dnever")


def study(root):
    rows = []
    for profile in ("baixo", "terreno"):
        for seed in range(239, 244):
            reference = root / f"results/experiment-river/perfil-{profile}/baseline/seed-{seed}"
            reference_nodes, reference_edges = read_graph(reference)
            reference_info = read_info(reference / "run_info.txt")
            for mode in MODES:
                path = reference if mode == "baseline" else root / f"results/experiment-delay/perfil-{profile}/{mode}/seed-{seed}"
                nodes, edges = read_graph(path)
                if edges != reference_edges or geometry(nodes) != geometry(reference_nodes):
                    raise ValueError(f"Malha ou linha divergente: {path}")
                info = read_info(path / "run_info.txt")
                for field in ("seed", "poisson_radius", "histogram_keys", "histogram_counts"):
                    if info[field] != reference_info[field]:
                        raise ValueError(f"Parâmetro {field} divergente: {path}")
                metrics = run_metrics(path)
                slopes = measure_run(path)
                rows.append({
                    "profile": profile, "mode": mode, "seed": seed,
                    "path": str(path.relative_to(root)),
                    "riverbed_error_mean": metrics["riverbed_error_mean"],
                    "incised_both_pct": metrics["riverbed_incised_both_pct"],
                    "bank_edge_p95": slopes["p95"],
                    "bank_edge_maximum": slopes["maximum"],
                    "inputs_sha256": {name: hashlib.sha256((path / name).read_bytes()).hexdigest()
                                      for name in ("nodes.csv", "edges.csv", "run_info.txt")},
                })
    groups = []
    for profile in ("baixo", "terreno"):
        for mode in MODES:
            cases = [row for row in rows if row["profile"] == profile and row["mode"] == mode]
            groups.append({
                "profile": profile, "mode": mode, "cases": len(cases),
                "riverbed_error_mean": statistics.mean(row["riverbed_error_mean"] for row in cases),
                "incised_both_pct_mean": statistics.mean(row["incised_both_pct"] for row in cases),
                "bank_edge_p95_mean": statistics.mean(row["bank_edge_p95"] for row in cases),
                "bank_edge_maximum_observed": max(row["bank_edge_maximum"] for row in cases),
            })
    return {"scope": "análise pareada na malha publicada, sem nova geração ou correção de terreno",
            "python": platform.python_version(),
            "analysis_sha256": {name: hashlib.sha256((root / name).read_bytes()).hexdigest()
                                for name in ("scripts/study_bank_tradeoff.py", "scripts/bank_slopes.py", "scripts/metrics.py", "scripts/validate_runs.py", "scripts/compare_outlet.py")},
            "case_count": len(rows), "groups": groups, "runs": rows}


def markdown(report):
    lines = ["# Compromisso entre entalhe e variação local das margens", "",
             "Análise dos resultados publicados de cinco sementes por modo e perfil. Não houve nova execução do AppIso.", "",
             "Geometria, arestas, linha/cotas-alvo, semente, raio e histograma conferidos entre cada caso e sua referência.", "",
             "| Perfil | Modo | Erro médio do leito | Entalhe bilateral (%) | Média dos p95 | Máximo observado |",
             "| --- | --- | ---: | ---: | ---: | ---: |"]
    for group in report["groups"]:
        lines.append(f"| {group['profile']} | {group['mode']} | {group['riverbed_error_mean']:.5f} | "
                     f"{group['incised_both_pct_mean']:.1f} | {group['bank_edge_p95_mean']:.6f} | "
                     f"{group['bank_edge_maximum_observed']:.6f} |")
    lines.extend(["", "p95 e máximo usam abs(Δcota)/distância XY em arestas leito–margem. Unidade: cota normalizada por metro XY neste cenário. A média dos p95 é calculada após o p95 de cada semente; não é um percentil agrupado.", "",
                  "As arestas podem ser oblíquas. Os números não medem cortes perpendiculares ou o campo interpolado, não definem um limite de precipício aceitável e não certificam drenagem. O entalhe usa médias de margens a 20–60 m, portanto é outra medida espacial.", "",
                  "Os atrasos intermediários permitem avaliar o compromisso antes de introduzir outra transformação. Escolher parâmetros nestes casos é exploração; confirmar depois em um traçado novo com o parâmetro fixado.", "",
                  "Reprodução: `mise run study-banks --out artifacts/estudo-margens-2026-11-18`. O comando lê os casos publicados e grava apenas README.md e estudo.json no destino informado. O JSON contém casos individuais e hashes dos CSVs/metadados.", ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="diretório próprio para o relatório")
    args = parser.parse_args()
    output = args.out.resolve()
    artifact_root = (ROOT / "artifacts").resolve()
    if output != artifact_root and artifact_root not in output.parents:
        parser.error("use um destino próprio dentro de artifacts/")
    try:
        report = study(ROOT)
    except (OSError, KeyError, ValueError) as error:
        parser.exit(1, f"Estudo interrompido: {error}\n")
    output.mkdir(parents=True, exist_ok=True)
    (output / "estudo.json").write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    (output / "README.md").write_text(markdown(report))
    print(markdown(report))


if __name__ == "__main__":
    main()
