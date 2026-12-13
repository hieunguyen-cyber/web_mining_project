"""Paired topic bootstrap for two AMP-WM runs on fixture v2."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


def scores(name):
    rows = json.loads((Path("runs/v2") / name / "rows.json").read_text(encoding="utf8"))
    result = {r["task"]: r["metrics"] for r in rows if r["variant"] == "ampwm"}
    if not result or len(result) != len(rows):
        raise ValueError("Expected a single AMP-WM measurement per task")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("baseline")
    parser.add_argument("candidate")
    args = parser.parse_args()
    a, b = scores(args.baseline), scores(args.candidate)
    if a.keys() != b.keys():
        raise ValueError("Runs must have identical task IDs")
    for metric in ("aspect_coverage", "grounded_accuracy", "stance_f1_soft",
                   "recall_at_k", "citation_precision_soft", "unsupported_claim_rate"):
        groups = defaultdict(lambda: np.zeros(4))
        for task in sorted(a):
            x, y = a[task][metric], b[task][metric]
            groups[task.rsplit("/", 1)[0]] += [x or 0, x is not None, y or 0, y is not None]
        data = np.array(list(groups.values()))
        indices = np.random.default_rng(42).integers(len(data), size=(10000, len(data)))
        # Match the evaluator's per-run denominator for undefined metrics.
        sx, nx, sy, ny = data[indices].sum(axis=1).T
        keep = (nx > 0) & (ny > 0)
        diffs = sy[keep] / ny[keep] - sx[keep] / nx[keep]
        low, high = np.percentile(diffs, [2.5, 97.5])
        a_sum, na, b_sum, nb = data.sum(axis=0)
        delta = b_sum / nb - a_sum / na
        print(f"{metric} n={na:g}/{nb:g} {delta:+.4f} [{low:+.4f}, {high:+.4f}]")


if __name__ == "__main__":
    main()
