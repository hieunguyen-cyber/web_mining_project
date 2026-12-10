"""Task-paired evaluation against external, passage-addressable judgements."""

import hashlib
import random
from collections import defaultdict
from dataclasses import asdict, replace
from itertools import combinations
from statistics import mean

import numpy as np

from .common import url_key
from .engine import SYSTEMS, run

VARIANTS = {s: (s, ()) for s in SYSTEMS}
for disabled in [
    ("planner",),
    ("feedback",),
    ("dependencies",),
    ("contradiction",),
    ("stopping",),
    ("planner", "feedback"),
    ("dependencies", "contradiction"),
]:
    VARIANTS["without_" + "_".join(disabled)] = ("ampwm", disabled)


def ratio(x, y):
    return x / y if y else None


def score(result, gold, k=10):
    graph = result["graph"]
    nodes = {n["id"]: n for n in graph["nodes"]}
    docs = {
        n["id"]: n["canonical"]
        for n in graph["nodes"]
        if n["type"] == "document" and n.get("archived")
    }
    ranks = {docs[d]: i for i, d in enumerate(result["retrieved"])}
    edges = gold.get("edges", [])

    def identity(row):
        return (
            row["claim"].strip().rstrip(".").casefold(),
            url_key(row["url"]),
            row["start"],
            row["end"],
            row["stance"],
        )

    expected = {identity(e) for e in edges}
    expected_stances = defaultdict(set)
    for edge in edges:
        expected_stances[edge["claim"].strip().rstrip(".").casefold()].add(
            edge["stance"]
        )
    predicted = set()
    audited, count = 0, 0
    unsupported, assertions = 0, 0
    errors = []
    for s in result["statements"]:
        hits = set()
        for citation in s["citations"]:
            key = identity(dict(citation, claim=s["claim"], url=citation["canonical"]))
            predicted.add(key)
            if key in expected:
                hits.add(key[-1])
            count += 1
            node = nodes.get(citation["passage"], {})
            audited += int(
                node.get("text") == citation["quote"]
                and node.get("document") == citation["document"]
                and node.get("start") == citation["start"]
                and node.get("end") == citation["end"]
                and bool(
                    citation["method"]
                    and citation["timestamp"]
                    and citation["snapshot"]
                )
            )
        if s["status"] != "insufficient":
            assertions += 1
            needed = {
                "disputed": {"supports", "refutes"},
                "refuted": {"refutes"},
                "qualified": {"qualifies"},
                "supported": {"supports"},
            }[s["status"]]
            claim_stances = expected_stances[s["claim"].strip().rstrip(".").casefold()]
            omitted_disagreement = (
                s["status"] == "supported" and "refutes" in claim_stances
            ) or (s["status"] == "refuted" and "supports" in claim_stances)
            if "edges" in gold and (not needed <= hits or omitted_disagreement):
                unsupported += 1
                errors.append(
                    {"category": "unsupported assessment", "claim": s["claim"]}
                )
    references = gold.get("evidence")
    if references is None and "edges" in gold:
        references = edges
    references = references or []

    def evidence_key(e):
        return (url_key(e["url"]), e.get("start", e.get("line")), e.get("end"))

    all_evidence = {evidence_key(e) for e in references}
    available = {
        (docs[n["document"]], n["start"], n["end"])
        for n in nodes.values()
        if n["type"] == "passage"
    }
    found = {
        key
        for key in all_evidence
        if ranks.get(key[0], float("inf")) < k and (key[2] is None or key in available)
    }
    origins = {url_key(url): group for url, group in gold.get("origins", {}).items()}
    known = {origins[key[0]] for key in all_evidence if key[0] in origins}
    found_origins = {origins[key[0]] for key in found if key[0] in origins}
    perspective_recalls = {}
    for lens, rubric in gold.get("perspectives", {}).items():
        criteria = {identity(e) for e in rubric}
        perspective_recalls[lens] = ratio(len(criteria & predicted), len(criteria))
    valid_lenses = [v for v in perspective_recalls.values() if v is not None]
    labeled = "edges" in gold

    def stance(keys):
        return {i for i in keys if i[-1] in {"supports", "refutes"}}

    p, t = stance(predicted), stance(expected)
    pairs = [
        (a, b)
        for a, b in combinations(result["retrieved"], 2)
        if docs[a] in origins and docs[b] in origins
    ]
    accuracy = sum(
        (graph["clusters"][a] == graph["clusters"][b])
        == (origins[docs[a]] == origins[docs[b]])
        for a, b in pairs
    )
    for lens, recall in perspective_recalls.items():
        if recall == 0:
            errors.append({"category": "missing perspective", "perspective": lens})
    for e in sorted(expected - predicted):
        errors.append({"category": "missing evidence edge", "edge": e})
    verdicts = {
        "supports": "supported",
        "supported": "supported",
        "refutes": "refuted",
        "refuted": "refuted",
        "not enough info": "insufficient",
        "not enough evidence": "insufficient",
        "conflicting evidence/cherrypicking": "disputed",
        "conflicting evidence/cherry-picking": "disputed",
    }
    expected_verdict = verdicts.get(str(gold.get("verdict", "")).lower())
    statuses = {s["status"] for s in result["statements"]}
    verdict = next(
        (
            v
            for v in ("refuted", "disputed", "insufficient", "qualified", "supported")
            if v in statuses
        ),
        "insufficient",
    )
    verdict_accuracy = float(verdict == expected_verdict) if expected_verdict else None
    return {
        "metrics": {
            "verdict_accuracy": verdict_accuracy,
            "cited_publishers": len(
                {e["publisher"] for s in result["statements"] for e in s["citations"]}
            ),
            "cited_origin_groups": len(
                {
                    e["origin_cluster"]
                    for s in result["statements"]
                    for e in s["citations"]
                }
            ),
            "recall_at_k": ratio(len(found), len(all_evidence)),
            "independent_evidence_recall": ratio(len(found_origins), len(known)),
            "evidence_per_search": ratio(
                len(found), result["resources"]["search_calls"]
            )
            if all_evidence
            else None,
            "aspect_coverage": ratio(
                sum(r > 0 for r in valid_lenses), len(valid_lenses)
            ),
            "citation_precision": ratio(len(predicted & expected), len(predicted))
            if labeled
            else None,
            "stance_f1": ratio(2 * len(p & t), len(p) + len(t)) if labeled else None,
            "unsupported_claim_rate": ratio(unsupported, assertions)
            if labeled
            else None,
            "cluster_pair_accuracy": ratio(accuracy, len(pairs)),
            "audit_completeness": ratio(audited, count),
            **result["resources"],
        },
        "per_perspective": perspective_recalls,
        "errors": errors,
    }


def paired_ci(differences, seed=17, draws=2000):
    if not differences:
        return None
    rng = random.Random(seed)
    samples = [mean(rng.choices(differences, k=len(differences))) for _ in range(draws)]
    return {
        "n_tasks": len(differences),
        "difference": mean(differences),
        "ci95": np.percentile(samples, [2.5, 97.5]).tolist(),
    }


def aggregate(rows):
    by = defaultdict(lambda: defaultdict(list))
    for row in rows:
        for metric, value in row["metrics"].items():
            if value is not None:
                by[(row["variant"], metric)][row["task"]].append(value)
    return {
        key: {task: mean(v) for task, v in vals.items()} for key, vals in by.items()
    }


def evaluate(
    tasks,
    golds,
    index,
    budget,
    *,
    variants=None,
    repeats=3,
    k=10,
    nli=None,
    save_run=None,
):
    if repeats < 1 or k < 1 or not tasks:
        raise ValueError("Evaluation needs tasks, positive repeats and k")
    ids = [t["id"] for t in tasks]
    if len(set(ids)) != len(ids):
        raise ValueError("Task identifiers must be unique")
    variants = list(variants or VARIANTS)
    rows = []
    for task in tasks:
        for repeat in range(repeats):
            # Rotate execution order to avoid measuring one system only at cold start.
            for name in (
                variants[repeat % len(variants) :] + variants[: repeat % len(variants)]
            ):
                system, disabled = VARIANTS[name]
                result = run(task, index, budget, system, disabled, nli)
                if save_run:
                    save_run(task["id"], name, repeat, result)
                rows.append(
                    dict(
                        task=task["id"],
                        variant=name,
                        repeat=repeat,
                        **score(result, golds.get(task["id"], {}), k),
                    )
                )
    grouped = aggregate(rows)
    summary = {
        v: {m: mean(vals.values()) for (name, m), vals in grouped.items() if name == v}
        for v in variants
    }
    comparisons = {}
    for v in variants:
        if v == "ampwm":
            continue
        diffs = {}
        for (name, m), vals in grouped.items():
            if name != "ampwm":
                continue
            other = grouped.get((v, m), {})
            diffs[m] = paired_ci(
                [vals[t] - other[t] for t in sorted(vals.keys() & other.keys())]
            )
        comparisons[v] = diffs
    targets = {}
    for metric, sign in [("aspect_coverage", 1), ("unsupported_claim_rate", -1)]:
        candidates = [v for v in SYSTEMS[1:] if metric in summary.get(v, {})]
        # Compare on the identical paired task population for each baseline.
        paired = {}
        for name in candidates:
            va = grouped.get(("ampwm", metric), {})
            vb = grouped[name, metric]
            keys = sorted(va.keys() & vb.keys())
            if keys:
                paired[name] = (
                    mean(va[t] for t in keys),
                    mean(vb[t] for t in keys),
                    len(keys),
                )
        if not paired:
            continue
        name = max(paired, key=lambda v: sign * paired[v][1])
        amp, base, n = paired[name]
        gain = amp - base if sign == 1 else ratio(base - amp, base)
        targets[metric] = {
            "baseline": name,
            "paired_tasks": n,
            "gain": gain,
            "threshold": 0.10 if sign == 1 else 0.15,
            "met": None if gain is None else gain >= (0.10 if sign == 1 else 0.15),
        }
    return {
        "snapshot": index.snapshot.version,
        "model": result["model"],
        "generator": "extractive-v1",
        "retriever": "tfidf-lsa-v1",
        "budget": asdict(budget),
        "k": k,
        "repeats": repeats,
        "summary": summary,
        "paired_bootstrap": comparisons,
        "targets": targets,
        "rows": rows,
    }


def tune(tasks, gold, index, base, grid):
    if not tasks or any(t.get("split") != "dev" for t in tasks):
        raise ValueError("Policy tuning requires only development tasks")
    allowed = {
        "coverage_weight",
        "independence_weight",
        "conflict_weight",
        "cost_weight",
        "redundancy_weight",
        "min_gain",
    }
    trials = []
    for params in grid:
        if set(params) - allowed:
            raise ValueError("Grid may change policy coefficients only")
        b = replace(base, **params)
        scores = [score(run(t, index, b), gold[t["id"]])["metrics"] for t in tasks]
        utility = [
            s["aspect_coverage"] for s in scores if s["aspect_coverage"] is not None
        ]
        if not utility:
            raise ValueError("Tuning requires development perspective judgements")
        trials.append({"parameters": params, "objective": mean(utility)})
    if not trials:
        raise ValueError("Empty tuning grid")
    return {
        "trials": trials,
        "selected": max(trials, key=lambda t: t["objective"])["parameters"],
    }


def blind_packet(items, per_stratum=5, seed=17, rubrics=None):
    if per_stratum < 1:
        raise ValueError("per_stratum must be positive")
    rng = random.Random(seed)
    strata = defaultdict(list)
    for item in items:
        for s in item["statements"]:
            strata[
                ("claim_grounding", s["status"], item["profile"]["task_type"])
            ].append((item, s))
        for lens, definition in (rubrics or {}).get(item["task"], {}).items():
            statements = item["statements"]
            strata[("perspective_coverage", lens, item["profile"]["task_type"])].append(
                (
                    item,
                    {
                        "id": lens,
                        "claim": f"Does the report substantively address {lens} ({definition})?",
                        "status": "review coverage",
                        "citations": [e for s in statements for e in s["citations"]],
                    },
                )
            )
    packet, key = [], {}
    for group in sorted(strata):
        for item, s in rng.sample(strata[group], min(per_stratum, len(strata[group]))):
            token = hashlib.sha256(rng.randbytes(24)).hexdigest()[:20]
            packet.append(
                {
                    "id": token,
                    "dimension": group[0],
                    "question": item["question"],
                    "claim": s["claim"],
                    "assessment": s["status"],
                    "citations": [
                        {k: e[k] for k in ("url", "start", "end", "quote", "stance")}
                        for e in s["citations"]
                    ],
                    "label": None,
                }
            )
            key[token] = {
                "dimension": group[0],
                "system": item["system"],
                "disabled": item["disabled"],
                "task": item["task"],
                "claim": s["id"],
            }
    rng.shuffle(packet)
    return packet, key


def adjudicate(a, b, resolutions):
    def labels(rows):
        result = {r["id"]: r["label"] for r in rows}
        if (
            len(result) != len(rows)
            or not result
            or any(
                x not in {"adequate", "inadequate", "uncertain"}
                for x in result.values()
            )
        ):
            raise ValueError("Expected unique, completed adequacy labels")
        return result

    a, b = labels(a), labels(b)
    if set(a) != set(b):
        raise ValueError("Annotation packets differ")
    disagreement = [key for key in a if a[key] != b[key]]
    if set(resolutions) != set(disagreement) or any(
        v not in {"adequate", "inadequate", "uncertain"} for v in resolutions.values()
    ):
        raise ValueError("Supply an adjudicated label for each disagreement only")
    agreement = 1 - len(disagreement) / len(a)
    chance = (
        sum(
            list(a.values()).count(v) * list(b.values()).count(v)
            for v in set(a.values()) | set(b.values())
        )
        / len(a) ** 2
    )
    return {
        "n": len(a),
        "observed_agreement": agreement,
        "cohen_kappa": ratio(agreement - chance, 1 - chance),
        "disagreements": disagreement,
        "final": {**a, **resolutions},
    }
