"""Evaluate the marginal value of additional calls with all other limits fixed."""

import argparse
from dataclasses import replace

from ampwm.common import read, write
from ampwm.data import Snapshot
from ampwm.engine import Budget, SYSTEMS
from ampwm.evaluation import evaluate
from ampwm.retrieval import Index

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tasks", required=True)
    p.add_argument("--gold", required=True)
    p.add_argument("--snapshot", required=True)
    p.add_argument("--config", required=True)
    p.add_argument("--calls", type=int, nargs="+", default=[1, 3, 5])
    p.add_argument("--out", required=True)
    a = p.parse_args()
    tasks, gold = read(a.tasks), read(a.gold)
    index = Index(Snapshot.load(a.snapshot))
    budget = Budget(**read(a.config))
    curve = []
    for calls in a.calls:
        result = evaluate(
            tasks,
            gold,
            index,
            replace(budget, calls=calls),
            variants=SYSTEMS,
            repeats=3,
        )
        curve.append(
            {
                "budget": result["budget"],
                "summary": result["summary"],
                "targets": result["targets"],
            }
        )
    write(a.out, {"snapshot": index.snapshot.version, "points": curve})
