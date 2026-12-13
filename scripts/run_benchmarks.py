"""Run the preregistered comparisons on one benchmark directory.

    python -I scripts/run_benchmarks.py --data DIR --name NAME --config FILE \
        [--embedder DIR --nli-model DIR --nli-temperature T] [--split test] \
        [--variants ...] [--curve 1,2,3,5,8]

DIR holds snapshot.json, tasks.json, gold.json and optionally rubric.json (read only by
oracle variants). Summaries go to results/v2/NAME/; full per-run rows to runs/v2/NAME/.
"""

import argparse
import json
import sys
import time
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.backends import load_embedder  # noqa: E402
from ampwm.common import read, write, write_text  # noqa: E402
from ampwm.data import Snapshot  # noqa: E402
from ampwm.engine import SYSTEMS, Budget  # noqa: E402
from ampwm.evaluation import VARIANTS, evaluate  # noqa: E402
from ampwm.language import TransformerNLI  # noqa: E402
from ampwm.retrieval import Index  # noqa: E402

HEADLINE = [
    "aspect_coverage",
    "perspective_recall_at_k",
    "grounded_accuracy",
    "status_accuracy",
    "verdict_accuracy",
    "verdict_macro_f1",
    "fever_score",
    "citation_precision_soft",
    "unsupported_claim_rate",
    "false_corroboration_rate",
    "cluster_bcubed_f1",
    "recall_at_k",
    "search_calls",
    "pages_fetched",
    "wasted_pages",
    "latency_seconds",
]


def fmt(value):
    return "—" if value is None else f"{value:.3f}"


def table(result, metrics):
    present = [m for m in metrics if any(m in s for s in result["summary"].values())]
    lines = [
        "| Variant | " + " | ".join(present) + " |",
        "|---|" + "---:|" * len(present),
    ]
    for name, summary in result["summary"].items():
        lines.append(
            "| "
            + name
            + " | "
            + " | ".join(fmt(summary.get(m)) for m in present)
            + " |"
        )
    lines += [
        "",
        "Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):",
        "",
    ]
    lines += [
        "| Variant | Metric | n | Difference | CI95 | p | p (Holm) |",
        "|---|---|---:|---:|---|---:|---:|",
    ]
    for name, diffs in result["paired_bootstrap"].items():
        for metric in present:
            d = diffs.get(metric)
            if not d:
                continue
            lo, hi = d["ci95"]
            lines.append(
                f"| {name} | {metric} | {d['n_tasks']} | {d['difference']:+.3f} | "
                f"[{lo:+.3f}, {hi:+.3f}] | {d['p_value']:.3f} | {fmt(d.get('p_holm'))} |"
            )
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--name", required=True)
    p.add_argument("--config", required=True)
    p.add_argument("--embedder")
    p.add_argument("--blend-lsa", action="store_true")
    p.add_argument("--evidence-prior")
    p.add_argument("--nli-model")
    p.add_argument("--nli-temperature", type=float, default=1.0)
    p.add_argument("--device")
    p.add_argument("--split")
    p.add_argument("--type", choices=["research", "verification"])
    p.add_argument("--variants", nargs="+", choices=list(VARIANTS))
    p.add_argument(
        "--curve", help="Comma-separated search-call budgets for a budget curve"
    )
    p.add_argument("--limit", type=int)
    a = p.parse_args(argv)
    tasks = read(a.data / "tasks.json")
    if a.split:
        tasks = [t for t in tasks if t.get("split") == a.split]
    if a.type:
        tasks = [t for t in tasks if t.get("type") == a.type]
    if a.limit:
        tasks = tasks[: a.limit]
    gold = read(a.data / "gold.json")
    rubric_path = a.data / "rubric.json"
    rubrics = read(rubric_path) if rubric_path.exists() else None
    started = time.perf_counter()
    embedder = load_embedder(a.embedder, a.device, blend_lsa=a.blend_lsa)
    index = Index(Snapshot.load(a.data / "snapshot.json"), embedder,
                  evidence_prior=a.evidence_prior)
    nli = (
        TransformerNLI(a.nli_model, temperature=a.nli_temperature, device=a.device)
        if a.nli_model
        else None
    )
    budget = Budget(**read(a.config))
    out = ROOT / "results" / "v2" / a.name
    runs = ROOT / "runs" / "v2" / a.name
    variants = a.variants or [
        v for v in VARIANTS if rubrics or not VARIANTS[v]["oracle"]
    ]
    meta = {
        "tasks": len(tasks),
        "data": str(a.data.relative_to(ROOT))
        if a.data.is_relative_to(ROOT)
        else str(a.data),
        "config": a.config,
        "embedder": index.embedder.version,
        "nli": getattr(nli, "version", "lexical-nli-en/2"),
        "index_seconds": time.perf_counter() - started,
    }
    if a.curve:
        curve = {}
        systems = [v for v in variants if v in SYSTEMS]
        for calls in [int(c) for c in a.curve.split(",")]:
            b = replace(budget, calls=calls, pages=calls * budget.batch)
            result = evaluate(
                tasks, gold, index, b, variants=systems, nli=nli, rubrics=rubrics
            )
            curve[calls] = {v: result["summary"][v] for v in systems}
            print(
                f"calls={calls} done ({time.perf_counter() - started:.0f}s)", flush=True
            )
        aubc = {}
        xs = sorted(curve)
        for v in systems:
            for metric in ("aspect_coverage", "grounded_accuracy", "verdict_accuracy"):
                ys = [curve[x][v].get(metric) for x in xs]
                if None in ys:
                    continue
                area = sum(
                    (xs[i + 1] - xs[i]) * (ys[i] + ys[i + 1]) / 2
                    for i in range(len(xs) - 1)
                )
                aubc.setdefault(v, {})[metric] = area / (xs[-1] - xs[0])
        write(out / "budget_curve.json", {"meta": meta, "curve": curve, "aubc": aubc})
        lines = [
            "| Variant | Metric | "
            + " | ".join(f"calls={x}" for x in xs)
            + " | AUBC |",
            "|---|---|" + "---:|" * (len(xs) + 1),
        ]
        for v in systems:
            for metric in aubc.get(v, {}):
                ys = [curve[x][v].get(metric) for x in xs]
                lines.append(
                    f"| {v} | {metric} | "
                    + " | ".join(fmt(y) for y in ys)
                    + f" | {fmt(aubc[v][metric])} |"
                )
        write_text(out / "budget_curve.md", "\n".join(lines) + "\n")
        print("\n".join(lines))
        return

    def save(task_id, variant, repeat, result):
        safe = task_id.replace("/", "__")
        write(runs / safe / f"{variant}.json", result)

    result = evaluate(
        tasks,
        gold,
        index,
        budget,
        variants=variants,
        nli=nli,
        save_run=save,
        rubrics=rubrics,
    )
    meta["seconds"] = time.perf_counter() - started
    rows = result.pop("rows")
    write(runs / "rows.json", rows)
    result["meta"] = meta
    write(out / "evaluation.json", result)
    text = (
        f"# {a.name}\n\n" + "\n".join(f"- {k}: {v}" for k, v in meta.items()) + "\n\n"
    )
    write_text(out / "comparison.md", text + table(result, HEADLINE))
    print(json.dumps(result["targets"], indent=1))
    print(f"done in {meta['seconds']:.0f}s")


if __name__ == "__main__":
    main()
