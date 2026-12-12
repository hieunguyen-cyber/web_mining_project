"""Standalone evaluation of the stance component (model + shared rules).

Pairs come from fixture v2 (claims x sentences with known stance, plus near-miss and
cross-proposition negatives). Dev topics fit the temperature; test topics are reported.

Usage:
    python scripts/nli_eval.py [--nli-model DIR] [--out results/v2/nli_eval.json]
"""

import argparse
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.common import read, write  # noqa: E402
from ampwm.data import Page  # noqa: E402
from ampwm.language import LexicalNLI, TransformerNLI, adjust_stance, premise_for  # noqa: E402

V2 = ROOT / "data" / "fixture_v2"
LABELS = ["supports", "refutes", "qualifies", "ambiguous"]


def fixture_pairs(seed=7):
    """(split, claim, sentence, title, label) tuples from the v2 generating process."""
    rng = random.Random(seed)
    tasks = {t["id"]: t for t in read(V2 / "tasks.json")}
    gold = read(V2 / "gold.json")
    pages = {}
    for raw in read(V2 / "snapshot.json")["pages"]:
        page = Page(
            **{k: (tuple(v) if isinstance(v, list) else v) for k, v in raw.items()}
        )
        pages[page.canonical] = page
    pairs = []
    for task_id, g in gold.items():
        task = tasks[task_id]
        split = task["split"]
        evidence = {(e["url"], e["start"]) for e in g["evidence"]}
        for e in g["edges"]:
            page = pages[e["url"]]
            pairs.append(
                (
                    split,
                    e["claim"],
                    page.text[e["start"] : e["end"]],
                    page.title,
                    e["stance"],
                )
            )
        if task["type"] != "research":
            continue
        claims = sorted({e["claim"] for e in g["edges"]})
        by_claim = {c: [e for e in g["edges"] if e["claim"] == c] for c in claims}
        for claim in claims:
            outcome = claim.split(" ", 3)[-1].split(" ", 1)[-1]
            near = []
            for url in {u for u in g["origins"] if u in pages}:
                page = pages[url]
                for start, end, sentence in page.spans():
                    if (url, start) in evidence:
                        continue
                    if outcome.split()[-1] in sentence:
                        near.append((sentence, page.title))
            for sentence, title in rng.sample(near, min(2, len(near))):
                pairs.append((split, claim, sentence, title, "ambiguous"))
            others = [e for c in claims if c != claim for e in by_claim[c]]
            for e in rng.sample(others, min(1, len(others))):
                page = pages[e["url"]]
                pairs.append(
                    (
                        split,
                        claim,
                        page.text[e["start"] : e["end"]],
                        page.title,
                        "ambiguous",
                    )
                )
    return list(dict.fromkeys(pairs))


def pipeline(nli, pairs, temperature=None):
    """Labels and confidences after the shared rules (as the graph applies them)."""
    if temperature is not None:
        nli.temperature = temperature
    inputs = []
    for _, claim, sentence, title, _ in pairs:
        premise = premise_for(claim, sentence)
        if getattr(nli, "wants_context", False):
            premise = f"{title}: {premise}"
        inputs.append((claim, premise))
    if hasattr(nli, "infer_many"):
        raw = nli.infer_many(inputs)
    else:
        raw = [nli.infer(c, p) for c, p in inputs]
    out = []
    for (_, claim, sentence, _, _), (label, confidence, _) in zip(pairs, raw):
        out.append((adjust_stance(label, claim, sentence), confidence))
    return out


def metrics(pairs, predictions):
    gold = [p[-1] for p in pairs]
    pred = [p[0] for p in predictions]
    labels = sorted(set(gold) | set(pred))
    f1 = []
    for label in labels:
        tp = sum(p == g == label for p, g in zip(pred, gold))
        fp = sum(p == label != g for p, g in zip(pred, gold))
        fn = sum(g == label != p for p, g in zip(pred, gold))
        f1.append(2 * tp / (2 * tp + fp + fn) if tp + fp + fn else 0.0)
    bins = [[] for _ in range(10)]
    for (label, conf), g in zip(predictions, gold):
        bins[min(9, int(conf * 10))].append((conf, label == g))
    ece = sum(
        len(b)
        / len(gold)
        * abs(sum(c for c, _ in b) / len(b) - sum(ok for _, ok in b) / len(b))
        for b in bins
        if b
    )
    confusion = Counter(zip(gold, pred))
    confident_wrong = sum(
        1 for (label, conf), g in zip(predictions, gold) if label != g and conf >= 0.9
    )
    return {
        "n": len(gold),
        "accuracy": sum(p == g for p, g in zip(pred, gold)) / len(gold),
        "macro_f1": sum(f1) / len(f1),
        "per_label_f1": dict(zip(labels, f1)),
        "ece": ece,
        "confident_errors": confident_wrong,
        "confusion": {f"{g}->{p}": n for (g, p), n in sorted(confusion.items())},
    }


def nll(pairs, nli, temperature):
    """Negative log-likelihood of the raw 3-way model on dev (temperature fit)."""
    order = {"supports": 0, "qualifies": 0, "ambiguous": 1, "refutes": 2}
    nli.temperature = temperature
    probs = nli.probabilities([(c, premise_for(c, s)) for _, c, s, _, _ in pairs])
    return -sum(
        math.log(max(1e-9, p[order[g[-1]]])) for p, g in zip(probs, pairs)
    ) / len(pairs)


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--nli-model")
    p.add_argument("--out", default=str(ROOT / "results" / "v2" / "nli_eval.json"))
    a = p.parse_args(argv)
    pairs = fixture_pairs()
    dev = [x for x in pairs if x[0] == "dev"]
    test = [x for x in pairs if x[0] == "test"]
    report = {
        "pairs": {"dev": len(dev), "test": len(test)},
        "labels": dict(Counter(x[-1] for x in test)),
    }
    lexical = LexicalNLI()
    report["lexical"] = {"test": metrics(test, pipeline(lexical, test))}
    if a.nli_model:
        nli = TransformerNLI(a.nli_model)
        grid = [0.5, 0.75, 1.0, 1.5, 2.0, 3.0]
        fits = {t: nll(dev, nli, t) for t in grid}
        best = min(fits, key=fits.get)
        report["transformer"] = {
            "version": nli.version,
            "temperature_fit_dev": {"nll": fits, "selected": best},
            "test_t1": metrics(test, pipeline(nli, test, 1.0)),
            "test_calibrated": metrics(test, pipeline(nli, test, best)),
        }
    write(Path(a.out), report)
    print(
        json.dumps({k: v for k, v in report.items() if k != "labels"}, indent=1)[:3000]
    )


if __name__ == "__main__":
    main()
