"""Rescore saved runs with the current metrics, without running any policy again.

    python -I scripts/rescore.py --data DIR --runs NAME [--out NAME-m2]

DIR is the benchmark directory the runs were made on (tasks.json, gold.json,
snapshot.json). NAME is a directory of saved runs under runs/v2/ (one folder per task,
one JSON per variant). Results go to results/v2/OUT/; the original results/v2/NAME/
is left as it was, and its summary is shown next to the new one for the metrics whose
definition changed in revision m2 (docs/PREREGISTRATION.md, deviation 14).
"""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from ampwm.common import read, url_key, write, write_text  # noqa: E402
from ampwm.data import Snapshot  # noqa: E402
from ampwm.evaluation import VARIANTS, score, summarize  # noqa: E402
from run_benchmarks import fmt, table  # noqa: E402

HEADLINE = [
    "aspect_coverage",
    "aspect_coverage_stance",
    "perspective_recall_at_k",
    "grounded_accuracy",
    "grounded_balanced_accuracy",
    "status_accuracy",
    "status_balanced_accuracy",
    "status_macro_f1",
    "verdict_accuracy",
    "fever_score",
    "citation_precision",
    "citation_precision_soft",
    "stance_f1",
    "stance_f1_soft",
    "unsupported_claim_rate",
    "one_sided_rate",
    "abstention_rate",
    "false_corroboration_rate",
    "recall_at_k",
    "audit_completeness",
    "search_calls",
    "pages_fetched",
]
# Metrics whose definition changed in m2 (or that m2 adds next to an old one).
CHANGED = [
    "grounded_accuracy",
    "status_accuracy",
    "citation_precision",
    "citation_precision_soft",
    "stance_f1",
    "stance_f1_soft",
    "unsupported_claim_rate",
    "audit_completeness",
]


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--runs", required=True)
    p.add_argument("--out")
    p.add_argument("--k", type=int, default=10)
    a = p.parse_args(argv)
    out_name = a.out or f"{a.runs}-m2"
    runs = ROOT / "runs" / "v2" / a.runs
    gold = read(a.data / "gold.json")
    tasks = {t["id"].replace("/", "__"): t["id"] for t in read(a.data / "tasks.json")}
    pages = {
        url_key(pg.canonical): pg.text for pg in Snapshot.load(a.data / "snapshot.json").pages.values()
    }
    folders = sorted(d for d in runs.iterdir() if d.is_dir())
    unknown = [d.name for d in folders if d.name not in tasks]
    if unknown:
        raise SystemExit(f"Run folders without a task in {a.data}: {unknown[:5]}")
    present = {f.stem for d in folders for f in d.glob("*.json")}
    variants = [v for v in VARIANTS if v in present]
    rows = []
    for d in folders:
        task = tasks[d.name]
        for v in variants:
            f = d / f"{v}.json"
            if not f.exists():
                raise SystemExit(f"Missing run {f}")
            scored = score(read(f), gold.get(task, {}), a.k, pages=pages)
            rows.append(dict(task=task, variant=v, repeat=0, **scored))
    result = summarize(rows, variants, gold)
    old_path = ROOT / "results" / "v2" / a.runs / "evaluation.json"
    old = read(old_path) if old_path.exists() else None
    meta = {
        "tasks": len(folders),
        "data": str(a.data),
        "runs": f"runs/v2/{a.runs}",
        "metrics": "m2 (docs/PREREGISTRATION.md, deviation 14)",
        "original": f"results/v2/{a.runs}/evaluation.json" if old else None,
    }
    if old:
        for key in ("snapshot", "model", "generator", "retriever", "budget", "k"):
            if key in old:
                result[key] = old[key]
        meta.update({k: old.get("meta", {}).get(k) for k in ("config", "embedder", "nli")})
    result.update(n_tasks=len(folders), meta=meta)
    out = ROOT / "results" / "v2" / out_name
    write(out / "evaluation.json", result)
    write(runs.parent / out_name / "rows.json", rows)

    text = f"# {out_name}\n\n" + "\n".join(f"- {k}: {v}" for k, v in meta.items())
    text += "\n\n" + table(result, HEADLINE)
    ref = result.get("majority_reference")
    if ref:
        text += (
            f"\nAlways answering the most frequent gold status ({ref['majority_status']}): "
            f"status accuracy {fmt(ref['status_accuracy'])}, balanced "
            f"{fmt(ref['status_balanced_accuracy'])}, macro-F1 "
            f"{fmt(ref['status_macro_f1'])}.\n"
        )
    if old:
        text += "\nOriginal (m1) → revised (m2), for metrics whose definition changed:\n\n"
        text += "| Variant | " + " | ".join(CHANGED) + " |\n|---|" + "---:|" * len(CHANGED) + "\n"
        for v in variants:
            before, after = old["summary"].get(v, {}), result["summary"].get(v, {})
            cells = [f"{fmt(before.get(m))} → {fmt(after.get(m))}" for m in CHANGED]
            text += f"| {v} | " + " | ".join(cells) + " |\n"
    write_text(out / "comparison.md", text)
    for metric, t in result["targets"].items():
        print(metric, t)


if __name__ == "__main__":
    main()
