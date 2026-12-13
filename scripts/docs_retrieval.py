"""Small passage retrieval diagnostic on the four bundled documentation pages."""

import argparse
import sys
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.backends import load_embedder  # noqa: E402
from ampwm.common import write  # noqa: E402
from ampwm.data import Snapshot  # noqa: E402
from ampwm.retrieval import Index  # noqa: E402

# Manually authored questions and answer anchors, never used as search boosts.
PROBES = [
    ("How can a cluster accommodate pods that won't fit?", "new nodes can be"),
    ("What can stop provisioning even if more nodes are needed?", "provisioning limits"),
    ("What happens to machines that are no longer used efficiently?", "consolidate the nodes"),
    ("How often does the HPA control loop run by default?", "15 seconds"),
    ("How does Kubernetes scale vertically?", "assigning more resources"),
    ("How can we smooth out rapid changes in replica counts?", "stabilization window"),
    ("What restricts simultaneous voluntary pod outages?", "a pdb limits"),
    ("Which API should a cluster maintenance tool call to respect budgets?", "eviction api"),
    ("What type of disruption results from unavoidable system failures?", "involuntary disruptions to an application"),
    ("Does Python preserve the ordering of items tied on the sort key?", "original order"),
    ("How many times does Python evaluate the sorting key per element?", "exactly once"),
    ("How do I sort an iterable without modifying it in place?", "new sorted list"),
]


def evaluate(index):
    passages = [" ".join(p[-1].lower().split()) for p in index.passages]
    rows = []
    for query, anchor in PROBES:
        order = (-index.passage_scores(query)).argsort(kind="stable")
        rank = next((i for i, n in enumerate(order, 1) if anchor in passages[n]), None)
        if rank is None:
            raise ValueError(f"Missing anchor: {anchor}")
        rows.append(dict(query=query, anchor=anchor, rank=rank))
    return {
        "model": index.embedder.version,
        "passages": len(passages),
        "hit_at_1": mean(r["rank"] == 1 for r in rows),
        "hit_at_5": mean(r["rank"] <= 5 for r in rows),
        "mrr": mean(1 / r["rank"] for r in rows),
        "rows": rows,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mini")
    parser.add_argument("--blend-only", action="store_true")
    parser.add_argument("--mpnet", required=True)
    args = parser.parse_args()
    corpus = Snapshot([
        page
        for name in ("kubernetes", "python-docs")
        for page in Snapshot.load(ROOT / "data/public" / f"{name}.snapshot.json").pages.values()
    ])
    if args.blend_only:
        index = Index(corpus, load_embedder(args.mpnet, blend_lsa=True))
        result = evaluate(index)
        write(ROOT / "results/v2/docs-blend.json", result)
        print(result["hit_at_1"], result["hit_at_5"], result["mrr"])
        return
    if not args.mini:
        parser.error("--mini is required unless --blend-only is specified")
    scores = {}
    for name, path in [("lsa", None), ("mini", args.mini), ("mpnet", args.mpnet)]:
        scores[name] = evaluate(Index(corpus, load_embedder(path)))
        print(name, scores[name]["hit_at_5"], scores[name]["mrr"], flush=True)
    write(ROOT / "results/v2/docs-retrieval.json", scores)


if __name__ == "__main__":
    main()
