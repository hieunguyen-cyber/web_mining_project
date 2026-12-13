"""Task-paired evaluation against external, passage-addressable judgements.

Gold files are never visible to a policy. Matching is reported in two modes: *strict*
(identical claim, URL, offsets and stance) and *soft* (same claim, URL and stance with
span IoU >= 0.5 or containment), so segmentation differences do not masquerade as
stance errors.
"""

import hashlib
import itertools
import random
from collections import defaultdict
from dataclasses import asdict, replace
from itertools import combinations
from statistics import mean

import numpy as np

from .common import overlap, url_key
from .engine import SYSTEMS, run
from .similarity import span_match

VARIANTS = {s: {"system": s, "disabled": (), "oracle": False} for s in SYSTEMS}
for _disabled in [
    ("planner",),
    ("feedback",),
    ("dependencies",),
    ("contradiction",),
    ("stopping",),
    ("planner", "feedback"),
    ("dependencies", "contradiction"),
]:
    VARIANTS["without_" + "_".join(_disabled)] = {
        "system": "ampwm",
        "disabled": _disabled,
        "oracle": False,
    }
VARIANTS["ampwm_oracle"] = {"system": "ampwm", "disabled": (), "oracle": True}
VARIANTS["storm_oracle"] = {"system": "storm", "disabled": (), "oracle": True}
BASELINES = [s for s in SYSTEMS if s != "ampwm"]
STATUS = {
    "supports": "supported",
    "supported": "supported",
    "refutes": "refuted",
    "refuted": "refuted",
    "not enough info": "insufficient",
    "not enough evidence": "insufficient",
    "insufficient": "insufficient",
    "qualified": "qualified",
    "disputed": "disputed",
    "conflicting evidence/cherrypicking": "disputed",
    "conflicting evidence/cherry-picking": "disputed",
}


def ratio(x, y):
    return x / y if y else None


def _norm(claim):
    return claim.strip().rstrip(".").casefold()


def _derived_status(stances):
    if {"supports", "refutes"} <= stances:
        return "disputed"
    for stance, status in [
        ("refutes", "refuted"),
        ("qualifies", "qualified"),
        ("supports", "supported"),
    ]:
        if stance in stances:
            return status
    return "insufficient"


def _strict(pred, gold_rows):
    """Gold rows whose span contains the predicted span (same claim, URL, stance)."""
    url = url_key(pred["url"])
    return [
        n
        for n, g in enumerate(gold_rows)
        if url_key(g["url"]) == url
        and _norm(g["claim"]) == _norm(pred["claim"])
        and g.get("stance") == pred["stance"]
        and (
            g.get("start") is None
            or (g["start"] <= pred["start"] and pred["end"] <= g["end"])
        )
    ]


def map_claim(text, gold_claims):
    """The gold claim a statement is about: the same normalised text, else the gold
    claim with the highest content-term Jaccard (ties by text), else None."""
    claim = _norm(text)
    if claim in gold_claims:
        return claim
    scored = [(overlap(g, claim), g) for g in gold_claims]
    best = min(scored, key=lambda x: (-x[0], x[1]), default=(0, None))
    return best[1] if best[0] > 0 else None


def balanced(pairs, value):
    """Mean over gold classes of the mean of ``value(pair)`` within each class."""
    by = defaultdict(list)
    for pair in pairs:
        by[pair[1]].append(value(pair))
    return mean(mean(v) for v in by.values()) if by else None


def _soft(pred, gold_rows, *, claim=True, stance=True):
    """Gold rows matched by a predicted citation under the soft rule."""
    url = url_key(pred["url"])
    hits = []
    for n, g in enumerate(gold_rows):
        if url_key(g["url"]) != url:
            continue
        if claim and _norm(g["claim"]) != _norm(pred["claim"]):
            continue
        if stance and g.get("stance") and g["stance"] != pred["stance"]:
            continue
        if g.get("start") is None:
            hits.append(n)
        elif span_match(pred["start"], pred["end"], g["start"], g["end"]):
            hits.append(n)
    return hits


def score(result, gold, k=10, pages=None):
    """Score one run. ``pages`` (canonical URL -> text), when given, is the snapshot
    the citation offsets are audited against."""
    graph = result["graph"]
    nodes = {n["id"]: n for n in graph["nodes"]}
    docs = {
        n["id"]: n["canonical"]
        for n in graph["nodes"]
        if n["type"] == "document" and n.get("archived")
    }
    ranks = {docs[d]: i for i, d in enumerate(result["retrieved"])}
    edges = gold.get("edges", [])
    labeled = "edges" in gold

    def identity(row):
        return (
            _norm(row["claim"]),
            url_key(row["url"]),
            row["start"],
            row["end"],
            row["stance"],
        )

    expected = {identity(e) for e in edges}
    expected_stances = defaultdict(set)
    for edge in edges:
        expected_stances[_norm(edge["claim"])].add(edge["stance"])
    gold_status = {
        _norm(c): STATUS.get(str(s).lower(), s)
        for c, s in gold.get("claims", {}).items()
    }
    for claim, stances in expected_stances.items():
        gold_status.setdefault(claim, _derived_status(stances))
    if "verdict" in gold and len(result["statements"]) == 1:
        only = _norm(result["statements"][0]["claim"])
        gold_status.setdefault(only, STATUS.get(str(gold["verdict"]).lower()))
    predicted = set()
    citations = []
    audited, count = 0, 0
    unsupported, one_sided, assertions = 0, 0, 0
    status_hits, grounded, labeled_claims, abstained, answerable = 0, 0, 0, 0, 0
    status_pairs = []
    errors = []
    # A statement is scored against the gold claim it is about, chosen from its text
    # alone (never from the citations being scored); see map_claim.
    gold_claims = sorted(set(gold_status) | set(expected_stances))
    for s in result["statements"]:
        hits = set()
        claim = map_claim(s["claim"], gold_claims)
        rows = [
            dict(c, claim=claim or s["claim"], url=c["canonical"])
            for c in s["citations"]
        ]
        for row, citation in zip(rows, s["citations"]):
            citations.append(row)
            predicted.add(identity(row))
            for n in _soft(row, edges):
                hits.add(edges[n]["stance"])
            count += 1
            if pages is not None:
                text = pages.get(url_key(citation["canonical"]))
                ok = (
                    text is not None
                    and text[citation["start"] : citation["end"]] == citation["quote"]
                )
            else:
                node = nodes.get(citation["passage"], {})
                ok = (
                    node.get("text") == citation["quote"]
                    and node.get("document") == citation["document"]
                    and node.get("start") == citation["start"]
                    and node.get("end") == citation["end"]
                )
            audited += int(
                ok
                and bool(
                    citation["method"]
                    and citation["timestamp"]
                    and citation["snapshot"]
                )
            )
        needed = {
            "disputed": {"supports", "refutes"},
            "refuted": {"refutes"},
            "qualified": {"qualifies"},
            "supported": {"supports"},
            "insufficient": set(),
        }[s["status"]]
        if s["status"] != "insufficient" and claim is not None:
            assertions += 1
            stances = expected_stances.get(claim, set())
            one_sided += (s["status"] == "supported" and "refutes" in stances) or (
                s["status"] == "refuted" and "supports" in stances
            )
            if labeled and not needed <= hits:
                unsupported += 1
                errors.append(
                    {"category": "unsupported assessment", "claim": s["claim"]}
                )
        truth = gold_status.get(claim) if claim else None
        if truth:
            labeled_claims += 1
            correct = s["status"] == truth
            status_hits += correct
            if truth != "insufficient":
                answerable += 1
                abstained += s["status"] == "insufficient"
            is_grounded = correct and (not labeled or needed <= hits)
            grounded += is_grounded
            status_pairs.append([s["status"], truth, bool(is_grounded)])
            if not correct:
                errors.append(
                    {
                        "category": "wrong status",
                        "claim": s["claim"],
                        "status": s["status"],
                        "gold": truth,
                    }
                )
    references = gold.get("evidence")
    if references is None and "edges" in gold:
        references = edges
    references = references or []

    def evidence_key(e):
        return (url_key(e["url"]), e.get("start", e.get("line")), e.get("end"))

    available = defaultdict(list)
    for n in nodes.values():
        if n["type"] == "passage" and n["document"] in docs:
            available[docs[n["document"]]].append((n["start"], n["end"]))
    all_evidence = {evidence_key(e) for e in references}

    def found_ref(key):
        url, start, end = key
        if ranks.get(url, float("inf")) >= k:
            return False
        if end is None:  # page-level reference (URL only, or a line without offsets)
            return True
        return any(span_match(s, e, start, end) for s, e in available[url])

    found = {key for key in all_evidence if found_ref(key)}
    origins = {url_key(url): group for url, group in gold.get("origins", {}).items()}
    known = {origins[key[0]] for key in all_evidence if key[0] in origins}
    found_origins = {origins[key[0]] for key in found if key[0] in origins}
    perspective_recalls, perspective_strict, perspective_stance = {}, {}, {}
    # A citation carries a gold stance when some gold edge at its location agrees.
    stance_ok = [bool(_soft(c, edges, claim=False)) for c in citations]
    for lens, rubric in gold.get("perspectives", {}).items():
        covered = [
            any(_soft(c, [r], claim=False, stance=False) for c in citations)
            for r in rubric
        ]
        perspective_recalls[lens] = ratio(sum(covered), len(rubric))
        if labeled and rubric:
            perspective_stance[lens] = any(
                ok and _soft(c, [r], claim=False, stance=False)
                for c, ok in zip(citations, stance_ok)
                for r in rubric
            )
        if all("claim" in r and "stance" in r for r in rubric):
            criteria = {identity(r) for r in rubric}
            perspective_strict[lens] = ratio(len(criteria & predicted), len(criteria))
    valid = [v for v in perspective_recalls.values() if v is not None]
    # Retrieval-level breadth: a perspective counts once one of its rubric pages is
    # among the first k pages read, whatever stance (if any) the graph gave it.
    perspective_read = [
        any(ranks.get(url_key(r["url"]), float("inf")) < k for r in rubric)
        for rubric in gold.get("perspectives", {}).values()
        if rubric
    ]
    valid_strict = [v for v in perspective_strict.values() if v is not None]

    sr_pred = [c for c in citations if c["stance"] in {"supports", "refutes"}]
    gold_sr = [n for n, e in enumerate(edges) if e["stance"] in {"supports", "refutes"}]

    def edge_f1(match):
        tp_pred = sum(1 for c in sr_pred if match(c, edges))
        tp_gold = len({n for c in sr_pred for n in match(c, edges)} & set(gold_sr))
        precision = ratio(tp_pred, len(sr_pred))
        recall = ratio(tp_gold, len(gold_sr))
        if precision and recall:
            return 2 * precision * recall / (precision + recall)
        return 0.0 if labeled and (sr_pred or gold_sr) else None

    soft_f1, strict_f1 = edge_f1(_soft), edge_f1(_strict)
    # Provenance: clustering quality over retrieved, labelled pages.
    labelled = [d for d in result["retrieved"] if docs.get(d) in origins]
    clusters = graph["clusters"]
    same_pred = same_gold = same_both = 0
    pair_total = 0
    for a, b in combinations(labelled, 2):
        pair_total += 1
        sp = clusters[a] == clusters[b]
        sg = origins[docs[a]] == origins[docs[b]]
        same_pred += sp
        same_gold += sg
        same_both += sp and sg
    accuracy = (
        sum(
            (clusters[a] == clusters[b]) == (origins[docs[a]] == origins[docs[b]])
            for a, b in combinations(labelled, 2)
        )
        if labelled
        else 0
    )
    pp, pr = ratio(same_both, same_pred), ratio(same_both, same_gold)
    bcubed = None
    if labelled:
        precision, recall = [], []
        for d in labelled:
            pred_c = {x for x in labelled if clusters[x] == clusters[d]}
            gold_c = {x for x in labelled if origins[docs[x]] == origins[docs[d]]}
            precision.append(len(pred_c & gold_c) / len(pred_c))
            recall.append(len(pred_c & gold_c) / len(gold_c))
        bp, br = mean(precision), mean(recall)
        bcubed = 2 * bp * br / (bp + br) if bp + br else 0.0
    # False corroboration: among statements citing two or more labelled supporting
    # pages, the share where the system counts more independent supporting groups
    # than there are true origin groups among those cited pages.
    fc, fc_n = 0, 0
    if origins:
        for s in result["statements"]:
            cited = {
                url_key(c["canonical"])
                for c in s["citations"]
                if c["stance"] == "supports" and url_key(c["canonical"]) in origins
            }
            if len(cited) >= 2:
                fc_n += 1
                truth = len({origins[u] for u in cited})
                fc += s["independent_origins"].get("supports", 0) > truth
    for lens, recall in perspective_recalls.items():
        if recall == 0:
            errors.append({"category": "missing perspective", "perspective": lens})
    for e in sorted(expected - predicted):
        errors.append({"category": "missing evidence edge", "edge": e})
    expected_verdict = STATUS.get(str(gold.get("verdict", "")).lower())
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
    fever = None
    if gold.get("evidence_sets") is not None and expected_verdict:
        top = sorted(
            [c for c in citations if c["stance"] in {"supports", "refutes"}],
            key=lambda c: -c["confidence"],
        )[:5]
        if expected_verdict == "insufficient":
            fever = float(verdict == "insufficient")
        else:
            complete = any(
                all(
                    any(
                        url_key(c["url"]) == url_key(item["url"])
                        and item.get("start") is not None
                        and span_match(c["start"], c["end"], item["start"], item["end"])
                        for c in top
                    )
                    for item in group
                )
                for group in gold["evidence_sets"]
            )
            fever = float(verdict == expected_verdict and complete)
    useful = None
    if references:
        with_claim = all("claim" in r for r in references)
        useful = len(
            {
                n
                for c in citations
                for n in _soft(c, references, claim=with_claim, stance=False)
            }
        )
    return {
        "metrics": {
            "verdict_accuracy": verdict_accuracy,
            "fever_score": fever,
            "status_accuracy": ratio(status_hits, labeled_claims),
            "grounded_accuracy": ratio(grounded, labeled_claims),
            "abstention_rate": ratio(abstained, answerable),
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
            "useful_edges_per_call": ratio(useful, result["resources"]["search_calls"])
            if useful is not None
            else None,
            "aspect_coverage": ratio(sum(r > 0 for r in valid), len(valid)),
            "perspective_recall_at_k": ratio(
                sum(perspective_read), len(perspective_read)
            ),
            "aspect_coverage_strict": ratio(
                sum(r > 0 for r in valid_strict), len(valid_strict)
            ),
            "aspect_coverage_stance": ratio(
                sum(perspective_stance.values()), len(perspective_stance)
            ),
            "citation_precision": ratio(
                sum(1 for c in citations if _strict(c, edges)), len(citations)
            )
            if labeled
            else None,
            "citation_precision_soft": ratio(
                sum(1 for c in citations if _soft(c, edges)), len(citations)
            )
            if labeled
            else None,
            "stance_f1": strict_f1 if labeled else None,
            "stance_f1_soft": soft_f1 if labeled else None,
            "unsupported_claim_rate": ratio(unsupported, assertions)
            if labeled
            else None,
            "one_sided_rate": ratio(one_sided, assertions) if labeled else None,
            "false_corroboration_rate": ratio(fc, fc_n),
            "cluster_pair_accuracy": ratio(accuracy, pair_total),
            "cluster_pair_precision": pp,
            "cluster_pair_recall": pr,
            "cluster_bcubed_f1": bcubed,
            "audit_completeness": ratio(audited, count),
            **result["resources"],
        },
        "labels": {"verdict": [verdict, expected_verdict]} if expected_verdict else {},
        "statuses": status_pairs,
        "per_perspective": perspective_recalls,
        "errors": errors,
    }


def paired_ci(differences, seed=17, draws=2000):
    if not differences:
        return None
    rng = random.Random(seed)
    samples = [mean(rng.choices(differences, k=len(differences))) for _ in range(draws)]
    observed = mean(differences)
    # Sign-flip permutation test (exact when n <= 12).
    n = len(differences)
    if n <= 12:
        flips = itertools.product((1, -1), repeat=n)
        stats = [abs(mean(d * s for d, s in zip(differences, f))) for f in flips]
    else:
        stats = [
            abs(mean(d * rng.choice((1, -1)) for d in differences)) for _ in range(5000)
        ]
    p_value = sum(s >= abs(observed) - 1e-12 for s in stats) / len(stats)
    return {
        "n_tasks": n,
        "difference": observed,
        "ci95": np.percentile(samples, [2.5, 97.5]).tolist(),
        "p_value": p_value,
    }


def holm(p_values):
    """Holm-Bonferroni adjusted p-values for a dict name -> p."""
    items = sorted((p, name) for name, p in p_values.items() if p is not None)
    adjusted, running = {}, 0.0
    m = len(items)
    for rank, (p, name) in enumerate(items):
        running = max(running, min(1.0, (m - rank) * p))
        adjusted[name] = running
    return adjusted


def macro_f1(pairs):
    labels = sorted({g for _, g in pairs if g} | {p for p, g in pairs if g})
    scores = []
    for label in labels:
        tp = sum(p == label and g == label for p, g in pairs)
        fp = sum(p == label and g != label for p, g in pairs)
        fn = sum(p != label and g == label for p, g in pairs)
        scores.append(2 * tp / (2 * tp + fp + fn) if tp + fp + fn else 0.0)
    return mean(scores) if scores else None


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
    repeats=1,
    k=10,
    nli=None,
    save_run=None,
    rubrics=None,
):
    """Run every variant on every task. ``rubrics`` (task id -> lens -> description) is
    given only to oracle-perspective variants; other variants never see it."""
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
                spec = VARIANTS[name]
                visible = task
                if spec["oracle"] and rubrics and task["id"] in rubrics:
                    visible = dict(task, perspectives=rubrics[task["id"]])
                result = run(
                    visible,
                    index,
                    budget,
                    spec["system"],
                    spec["disabled"],
                    nli,
                    oracle=spec["oracle"],
                )
                if save_run:
                    save_run(task["id"], name, repeat, result)
                scored = score(result, golds.get(task["id"], {}), k)
                rows.append(
                    dict(task=task["id"], variant=name, repeat=repeat, **scored)
                )
    first = rows[0] if rows else None
    return {
        "snapshot": index.snapshot.version,
        "model": getattr(nli, "version", "lexical-nli-en/2"),
        "generator": "extractive-v2",
        "retriever": getattr(index, "version", "unknown"),
        "budget": asdict(budget),
        "k": k,
        "repeats": repeats,
        "variants": {
            v: dict(VARIANTS[v], disabled=list(VARIANTS[v]["disabled"]))
            for v in variants
        },
        **summarize(rows, variants, golds),
        "n_tasks": len(tasks),
        "rows": rows if first else [],
    }


POOLED = {
    "status_balanced_accuracy": lambda pairs: balanced(pairs, lambda p: p[0] == p[1]),
    "grounded_balanced_accuracy": lambda pairs: balanced(pairs, lambda p: p[2]),
    "status_macro_f1": lambda pairs: macro_f1([(p[0], p[1]) for p in pairs]),
}


def pooled_ci(by_task_a, by_task_b, metric, seed=17, draws=2000):
    """Paired task bootstrap of a metric pooled over statements (A minus B)."""
    tasks = sorted(by_task_a.keys() & by_task_b.keys())
    if not tasks:
        return None

    def value(by, chosen):
        return metric([p for t in chosen for p in by[t]])

    observed_a, observed_b = value(by_task_a, tasks), value(by_task_b, tasks)
    if observed_a is None or observed_b is None:
        return None
    rng = random.Random(seed)
    samples = []
    for _ in range(draws):
        chosen = rng.choices(tasks, k=len(tasks))
        a, b = value(by_task_a, chosen), value(by_task_b, chosen)
        if a is not None and b is not None:
            samples.append(a - b)
    below = sum(s <= 0 for s in samples) / len(samples)
    above = sum(s >= 0 for s in samples) / len(samples)
    return {
        "n_tasks": len(tasks),
        "difference": observed_a - observed_b,
        "ci95": np.percentile(samples, [2.5, 97.5]).tolist(),
        "p_value": min(1.0, 2 * min(below, above)),
    }


def majority_reference(golds, task_ids):
    """Scores of always answering the most frequent gold status."""
    truths = [
        STATUS.get(str(s).lower(), s)
        for t in task_ids
        for s in golds.get(t, {}).get("claims", {}).values()
    ]
    if not truths:
        return None
    top = max(sorted(set(truths)), key=truths.count)
    pairs = [(top, g, False) for g in truths]
    return {
        "majority_status": top,
        "status_accuracy": mean(p[0] == p[1] for p in pairs),
        **{m: f(pairs) for m, f in POOLED.items() if m != "grounded_balanced_accuracy"},
    }


def summarize(rows, variants, golds=None):
    """Summaries, paired comparisons and success targets for scored rows."""
    grouped = aggregate(rows)
    summary = {
        v: {m: mean(vals.values()) for (name, m), vals in grouped.items() if name == v}
        for v in variants
    }
    for v in variants:
        pairs = [
            tuple(r["labels"]["verdict"])
            for r in rows
            if r["variant"] == v and r["labels"]
        ]
        if pairs:
            summary[v]["verdict_macro_f1"] = macro_f1(pairs)
    statuses = defaultdict(lambda: defaultdict(list))
    for r in rows:
        statuses[r["variant"]][r["task"]] += r.get("statuses", [])
    for v in variants:
        pooled = [p for ps in statuses[v].values() for p in ps]
        if pooled:
            for m, f in POOLED.items():
                summary[v][m] = f(pooled)
    comparisons = {}
    if "ampwm" in variants:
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
            for m, f in POOLED.items():
                if statuses["ampwm"] and statuses[v]:
                    diffs[m] = pooled_ci(statuses["ampwm"], statuses[v], f)
            comparisons[v] = diffs
        metrics = {m for d in comparisons.values() for m in d}
        for m in metrics:
            adjusted = holm(
                {
                    v: comparisons[v][m]["p_value"]
                    for v in BASELINES
                    if v in comparisons and comparisons[v].get(m)
                }
            )
            for v, p in adjusted.items():
                comparisons[v][m]["p_holm"] = p
    targets = {}
    for metric, sign, threshold in [
        ("aspect_coverage", 1, 0.10),
        ("unsupported_claim_rate", -1, 0.15),
        ("grounded_accuracy", 1, 0.0),
    ]:
        candidates = [
            v for v in BASELINES if v in variants and metric in summary.get(v, {})
        ]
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
            "ampwm": amp,
            "baseline_value": base,
            "gain": gain,
            "threshold": threshold,
            "met": None if gain is None else gain >= threshold,
        }
    reference = (
        majority_reference(golds, sorted({r["task"] for r in rows})) if golds else None
    )
    return {
        "summary": summary,
        "paired_bootstrap": comparisons,
        "targets": targets,
        **({"majority_reference": reference} if reference else {}),
    }


TUNABLE = {
    "coverage_weight",
    "independence_weight",
    "conflict_weight",
    "cost_weight",
    "redundancy_weight",
    "min_gain",
    "prior_success",
    "prior_failure",
    "exhaust_after",
    "gap_bonus",
    "source_bonus",
    "duplicate_penalty",
    "copy_penalty",
    "finding_bonus",
    "relevance_weight",
    "min_hit_score",
    "min_topic_ratio",
    "top_m",
    "min_relevance",
    "strong_confidence",
    "duplicate_jaccard",
    "shared_figure_overlap",
    "claim_merge",
    "lens_activate",
    "lens_assign",
    "lens_discover",
}


def objective(metrics, calls, penalty=0.1):
    parts = [
        metrics[m]
        for m in ("aspect_coverage", "grounded_accuracy")
        if metrics.get(m) is not None
    ]
    if not parts:
        return None
    return mean(parts) - penalty * metrics["search_calls"] / max(1, calls)


def tune(tasks, gold, index, base, grid, nli=None, system="ampwm"):
    if not tasks or any(t.get("split") != "dev" for t in tasks):
        raise ValueError("Policy tuning requires only development tasks")
    trials = []
    for params in grid:
        if set(params) - TUNABLE:
            raise ValueError("Grid may change policy coefficients and thresholds only")
        b = replace(base, **params)
        values = []
        for t in tasks:
            m = score(run(t, index, b, system, (), nli), gold[t["id"]])["metrics"]
            value = objective(m, b.calls)
            if value is not None:
                values.append(value)
        if not values:
            raise ValueError("Tuning requires development judgements")
        trials.append({"parameters": params, "objective": mean(values)})
    if not trials:
        raise ValueError("Empty tuning grid")
    best = max(t["objective"] for t in trials)
    ties = [t["parameters"] for t in trials if abs(t["objective"] - best) < 1e-12]
    return {"trials": trials, "selected": ties[0], "ties": len(ties)}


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
                "oracle": item.get("oracle_perspectives", False),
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
