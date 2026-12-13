"""Diagnose AVeriTeC verdict errors on a tuning slice (never on the evaluation slice).

    python -I scripts/averitec_diagnosis.py ranks --data runs/benchmarks/averitec-tune100-gold \
        --embedder DIR --config configs/averitec.json
    python -I scripts/averitec_diagnosis.py oracles --data runs/benchmarks/averitec-tune100-gold \
        --out runs/benchmarks/averitec-tune100-oracle
    python -I scripts/averitec_diagnosis.py qa-nli --data runs/benchmarks/averitec-tune100-gold \
        --nli-model DIR
    python -I scripts/averitec_diagnosis.py concat --runs runs/v2/NAME \
        --data runs/benchmarks/averitec-tune100-gold --embedder DIR --nli-model DIR

- ranks: rank of each claim's best gold-evidence page for the claim query (fused, BM25
  only, dense only) and whether the shared entity and topic gates would drop it.
- oracles: two corpora for run_benchmarks.py: `-qa` holds one page per annotated
  question-answer pair; `-pages` holds only the gold-evidence pages of the slice.
- qa-nli: the NLI model's verdict from the annotated answers themselves (a ceiling
  for any retrieval change).
- concat: one NLI call per claim on the concatenated top passages each saved run read.

Results go to results/v2/averitec-tune-diagnosis/.
"""

import argparse
import json
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.backends import load_embedder  # noqa: E402
from ampwm.common import read, url_key, write  # noqa: E402
from ampwm.data import Page, Snapshot  # noqa: E402
from ampwm.language import TransformerNLI, entities  # noqa: E402
from ampwm.retrieval import Index  # noqa: E402

OUT = ROOT / "results" / "v2" / "averitec-tune-diagnosis"
CAPTURED = "2026-12-12T00:00:00Z"
LABELS = {
    "supported": "supported",
    "refuted": "refuted",
    "not enough evidence": "insufficient",
    "conflicting evidence/cherrypicking": "disputed",
}
ORDER = ["supported", "refuted", "disputed", "insufficient"]
CUTS = (1, 2, 5, 10, 30, 100)


def slice_rows(data):
    tasks = read(data / "tasks.json")
    split = tasks[0]["split"]
    raw = {
        f"averitec/{split}/{row['id']}": row
        for row in map(
            json.loads,
            filter(
                str.strip, (data / f"{split}.jsonl").read_text("utf-8").splitlines()
            ),
        )
    }
    return tasks, read(data / "gold.json"), raw, split


def confusion(pairs):
    counts = Counter(pairs)
    return {g: [counts[g, p] for p in ORDER] for g in ORDER}


def accuracy(pairs):
    return sum(g == p for g, p in pairs) / max(1, len(pairs))


def cumulative(ranks):
    return {f"top{cut}": sum(r is not None and r < cut for r in ranks) for cut in CUTS}


def ranks(a):
    tasks, gold, _, _ = slice_rows(a.data)
    config = read(a.config)
    snapshot = Snapshot.load(a.data / "snapshot.json")
    index = Index(snapshot, load_embedder(a.embedder, a.device))
    ids = {url_key(p.url): p.id for p in index.pages}

    def best_rank(scores, wanted):
        order = np.argsort(-scores, kind="stable")
        position = {index.pages[n].id: r for r, n in enumerate(order)}
        return min((position[w] for w in wanted), default=None)

    rows = []
    for task in tasks:
        wanted = set()
        for e in gold[task["id"]].get("evidence", []):
            try:
                key = url_key(e["url"])
            except ValueError:
                continue
            if key in ids:
                wanted.add(ids[key])
        if not wanted:
            continue
        claim = task["question"]
        fused = np.maximum.reduceat(index.passage_scores(claim), index.pointer)
        sparse = np.maximum.reduceat(index.bm25(claim) * index.prose, index.pointer)
        q = index.embedder.encode([claim], query=True)[0]
        dense = np.maximum.reduceat(
            np.maximum(0, index.dense @ q) * index.prose, index.pointer
        )
        top = float(fused.max())
        topic = {p.id: float(s) for p, s in zip(index.pages, fused)}
        names = [n.casefold() for n in entities(claim)]
        gates = []
        for pid in wanted:
            page = snapshot.pages[pid]
            text = (page.title + " " + page.text).casefold()
            entity_ok = not names or any(n in text for n in names)
            ratio = topic[pid] / top if top else 0.0
            gates.append((entity_ok, ratio >= config["min_topic_ratio"]))
        rows.append(
            dict(
                task=task["id"],
                names=entities(claim),
                rank_fused=best_rank(fused, wanted),
                rank_bm25=best_rank(sparse, wanted),
                rank_dense=best_rank(dense, wanted),
                entity_gate_keeps_a_gold_page=any(e for e, _ in gates),
                both_gates_keep_a_gold_page=any(e and t for e, t in gates),
            )
        )
    summary = {
        "claims": len(tasks),
        "claims_with_gold_page_in_corpus": len(rows),
        **{
            f"best_gold_rank_{kind}": cumulative([r[f"rank_{kind}"] for r in rows])
            for kind in ("fused", "bm25", "dense")
        },
        "entity_gate_keeps_a_gold_page": sum(
            r["entity_gate_keeps_a_gold_page"] for r in rows
        ),
        "both_gates_keep_a_gold_page": sum(
            r["both_gates_keep_a_gold_page"] for r in rows
        ),
    }
    write(OUT / "ranks.json", {"summary": summary, "rows": rows})
    print(json.dumps(summary, indent=1))


def qa_text(question, answer):
    text = (answer.get("answer") or "").strip()
    if answer.get("answer_type") == "Boolean" and answer.get("boolean_explanation"):
        text = f"{text}. {answer['boolean_explanation'].strip()}"
    return f"{question['question'].strip()} {text.rstrip('.')}." if text else ""


def qa_pairs(row):
    return [
        (q, a)
        for q in row.get("questions", [])
        for a in q.get("answers", [])
        if qa_text(q, a)
    ]


def oracles(a):
    tasks, gold, raw, split = slice_rows(a.data)
    qa = []
    for tid, row in raw.items():
        for n, (q, ans) in enumerate(qa_pairs(row), 1):
            host = urlsplit(ans.get("source_url") or "").hostname or "qa.invalid"
            qa.append(
                Page(
                    f"https://{host}/averitec-qa/{row['id']}/{n}",
                    q["question"].strip()[:220],
                    qa_text(q, ans),
                    CAPTURED,
                )
            )
    wanted = set()
    for g in gold.values():
        for e in g.get("evidence", []):
            try:
                wanted.add(url_key(e["url"]))
            except ValueError:
                pass
    full = Snapshot.load(a.data / "snapshot.json")
    pages = [p for p in full.pages.values() if url_key(p.url) in wanted]
    for kind, corpus in (("qa", qa), ("pages", pages)):
        target = Path(f"{a.out}-{kind}")
        target.mkdir(parents=True, exist_ok=True)
        Snapshot(corpus).save(target / "snapshot.json")
        for name in ("tasks.json", "gold.json", f"{split}.jsonl"):
            shutil.copy(a.data / name, target / name)
        print(f"{target}: {len(corpus)} pages")


def qa_nli(a):
    tasks, gold, raw, _ = slice_rows(a.data)
    nli = TransformerNLI(
        a.nli_model, temperature=a.nli_temperature, device=a.device, max_length=512
    )
    claims, joined, single, owner = [], [], [], []
    for n, task in enumerate(tasks):
        row = raw[task["id"]]
        texts = [qa_text(q, ans) for q, ans in qa_pairs(row)]
        claims.append(LABELS[row["label"].lower()])
        joined.append((row["claim"], " ".join(texts)))
        for t in texts:
            single.append((row["claim"], t))
            owner.append(n)
    argmax = ["supported", "insufficient", "refuted"]
    concat = [
        (g, argmax[int(np.argmax(p))])
        for g, p in zip(claims, nli.probabilities(joined))
    ]
    best = defaultdict(lambda: [0.0, 0.0])
    for n, p in zip(owner, nli.probabilities(single)):
        best[n][0] = max(best[n][0], p[0])
        best[n][1] = max(best[n][1], p[2])
    each = []
    for n, g in enumerate(claims):
        entail, contra = best[n]
        if entail >= 0.5 and contra >= 0.5:
            each.append((g, "disputed"))
        elif entail >= 0.5:
            each.append((g, "supported"))
        elif contra >= 0.5:
            each.append((g, "refuted"))
        else:
            each.append((g, "insufficient"))
    result = {
        "nli": nli.version,
        "claims": len(claims),
        "concatenated_answers": {
            "accuracy": accuracy(concat),
            "confusion": confusion(concat),
        },
        "per_answer_max": {"accuracy": accuracy(each), "confusion": confusion(each)},
    }
    write(OUT / "qa_nli.json", result)
    print(json.dumps(result, indent=1))


def concat(a):
    _, gold, _, _ = slice_rows(a.data)
    embedder = load_embedder(a.embedder, a.device)
    nli = TransformerNLI(
        a.nli_model, temperature=a.nli_temperature, device=a.device, max_length=512
    )
    records = []
    for path in sorted(a.runs.glob("*/*.json")):
        run = json.loads(path.read_text("utf-8"))
        passages = [n["text"] for n in run["graph"]["nodes"] if n["type"] == "passage"]
        if passages:
            q = embedder.encode([run["question"]], query=True)[0]
            scores = embedder.encode(passages) @ q
            passages = [passages[i] for i in np.argsort(-scores, kind="stable")]
        status = run["statements"][0]["status"] if run["statements"] else "insufficient"
        records.append(
            dict(
                policy=path.stem,
                claim=run["question"],
                truth=LABELS[str(gold[run["task"]]["verdict"]).lower()],
                system=status,
                passages=passages,
            )
        )
    pairs, where = [], []
    for n, rec in enumerate(records):
        for m in a.top:
            if rec["passages"]:
                pairs.append((rec["claim"], " ".join(rec["passages"][:m])))
                where.append((n, m))
    argmax = ["supported", "insufficient", "refuted"]
    predicted = defaultdict(dict)
    for (n, m), p in zip(where, nli.probabilities(pairs)):
        predicted[n][m] = argmax[int(np.argmax(p))]
    result = {"nli": nli.version, "runs": str(a.runs), "policies": {}}
    for policy in sorted({r["policy"] for r in records}):
        ix = [n for n, r in enumerate(records) if r["policy"] == policy]
        entry = {
            "system": accuracy(
                [(records[n]["truth"], records[n]["system"]) for n in ix]
            )
        }
        for m in a.top:
            entry[f"top{m}"] = accuracy(
                [(records[n]["truth"], predicted[n].get(m, "insufficient")) for n in ix]
            )
        result["policies"][policy] = entry
    write(OUT / "concat.json", result)
    print(json.dumps(result, indent=1))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("ranks", "oracles", "qa-nli", "concat"):
        s = sub.add_parser(name)
        s.add_argument("--data", type=Path, required=True)
        s.add_argument("--device")
        if name in {"ranks", "concat"}:
            s.add_argument("--embedder", required=True)
        if name in {"qa-nli", "concat"}:
            s.add_argument("--nli-model", required=True)
            s.add_argument("--nli-temperature", type=float, default=1.0)
        if name == "ranks":
            s.add_argument("--config", required=True)
        if name == "oracles":
            s.add_argument("--out", type=Path, required=True)
        if name == "concat":
            s.add_argument("--runs", type=Path, required=True)
            s.add_argument("--top", type=int, nargs="+", default=[1, 3, 5, 8])
    a = p.parse_args(argv)
    {"ranks": ranks, "oracles": oracles, "qa-nli": qa_nli, "concat": concat}[a.command](
        a
    )


if __name__ == "__main__":
    main()
