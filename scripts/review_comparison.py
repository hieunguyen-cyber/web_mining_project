"""Summarize the fixed MPNet comparison by task type and overall."""

from pathlib import Path
from statistics import mean
import json

ROOT = Path(__file__).resolve().parents[1]
METRICS = [
    "aspect_coverage", "grounded_accuracy", "stance_f1_soft",
    "unsupported_claim_rate", "recall_at_k", "citation_precision_soft",
]
NAMES = ("study", "review", "prior", "review-prior")


def load_rows(name):
    path = ROOT / "runs/v2" / f"mpnet-{name}-test" / "rows.json"
    rows = json.loads(path.read_text(encoding="utf-8"))
    by_task = {r["task"]: r["metrics"] for r in rows if r["variant"] == "ampwm"}
    if len(by_task) != len(rows):
        raise ValueError(f"Expected one AMP-WM result per task in {path}")
    return by_task


def main():
    tasks = json.loads((ROOT / "data/fixture_v2/tasks.test.json").read_text(encoding="utf-8"))
    runs = {name: load_rows(name) for name in NAMES}
    if any(set(rows) != {t["id"] for t in tasks} for rows in runs.values()):
        raise ValueError("Missing or mismatched test tasks")
    lines = ["# MPNet on Fixture v2", "",
             "All metrics are percentages. Each mean excludes undefined scores. "
             "Coverage applies only to research tasks.", ""]
    for kind in ("all", "research", "verification"):
        ids = [t["id"] for t in tasks if kind == "all" or t["type"] == kind]
        lines.extend([f"## {kind.capitalize()} ({len(ids)})", "",
                      "| Configuration | " + " | ".join(METRICS) + " |",
                      "|---|" + "---:|" * len(METRICS)])
        for name, rows in runs.items():
            cells = []
            for metric in METRICS:
                values = [rows[i][metric] for i in ids if rows[i][metric] is not None]
                cells.append(f"{100 * mean(values):.2f}" if values else "—")
            lines.append(f"| {name} | " + " | ".join(cells) + " |")
        lines.append("")
    output = ROOT / "results/v2/review-comparison.md"
    output.write_text("\n".join(lines), encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
