"""Metric revision m2 (docs/PREREGISTRATION.md, deviation 14)."""

import pytest

from ampwm.evaluation import (
    POOLED,
    balanced,
    majority_reference,
    map_claim,
    pooled_ci,
    score,
)

URL = "https://a.example/x"
TEXT = "The scheme cut waiting times. Critics say it raised costs."


def citation(start, end, stance, quote=None):
    return {
        "url": URL,
        "canonical": URL,
        "start": start,
        "end": end,
        "stance": stance,
        "passage": "p",
        "document": "d",
        "quote": TEXT[start:end] if quote is None else quote,
        "method": "m",
        "timestamp": "t",
        "snapshot": "s",
        "confidence": 0.9,
        "origin_cluster": "d",
        "publisher": "A",
    }


def run_with(claim, status, citations):
    return {
        "graph": {
            "nodes": [
                {"id": "d", "type": "document", "canonical": URL, "archived": True},
                {
                    "id": "p",
                    "type": "passage",
                    "document": "d",
                    "start": citations[0]["start"],
                    "end": citations[0]["end"],
                    "text": citations[0]["quote"],
                },
            ],
            "clusters": {"d": "d"},
        },
        "retrieved": ["d"],
        "statements": [
            {
                "claim": claim,
                "status": status,
                "independent_origins": {},
                "citations": citations,
            }
        ],
        "resources": {"search_calls": 1},
    }


GOLD_CLAIM = "The scheme reduced waiting times"
GOLD = {
    "claims": {GOLD_CLAIM: "supported"},
    "edges": [
        {"claim": GOLD_CLAIM, "url": URL, "start": 0, "end": len(TEXT),
         "stance": "supports"}
    ],
    "perspectives": {"pro": [{"url": URL, "start": 0, "end": len(TEXT)}]},
}


def test_map_claim_uses_text_not_citations():
    gold = ["the scheme reduced waiting times", "the scheme raised costs"]
    assert map_claim("The scheme reduced waiting times.", gold) == gold[0]
    assert map_claim("Waiting times fell under the scheme", gold) == gold[0]
    assert map_claim("Costs were raised by the scheme", gold) == gold[1]
    assert map_claim("Unrelated weather report", gold) is None


def test_paraphrased_statement_is_scored_against_its_gold_claim():
    # A sentence citation inside a paragraph-level gold span is a strict match.
    result = run_with("The scheme cut waiting times", "supported", [citation(0, 29, "supports")])
    m = score(result, GOLD)["metrics"]
    assert m["status_accuracy"] == 1 and m["grounded_accuracy"] == 1
    assert m["citation_precision"] == 1 and m["stance_f1"] == 1
    assert m["unsupported_claim_rate"] == 0
    assert m["aspect_coverage"] == 1 and m["aspect_coverage_stance"] == 1


def test_stance_aware_coverage_needs_the_gold_stance():
    result = run_with("The scheme cut waiting times", "refuted", [citation(0, 29, "refutes")])
    m = score(result, GOLD)["metrics"]
    assert m["aspect_coverage"] == 1 and m["aspect_coverage_stance"] == 0
    assert m["unsupported_claim_rate"] == 1


def test_audit_checks_the_snapshot_text():
    good = run_with(GOLD_CLAIM, "supported", [citation(0, 29, "supports")])
    pages = {URL: TEXT}
    assert score(good, GOLD, pages=pages)["metrics"]["audit_completeness"] == 1
    # The graph node and the quote agree with each other but not with the page.
    forged = run_with(GOLD_CLAIM, "supported", [citation(0, 29, "supports", "forged")])
    assert score(forged, GOLD)["metrics"]["audit_completeness"] == 1
    assert score(forged, GOLD, pages=pages)["metrics"]["audit_completeness"] == 0


def test_balanced_accuracy_and_majority_reference():
    pairs = [("disputed", "disputed", True)] * 8 + [("disputed", "supported", False)] * 2
    assert balanced(pairs, lambda p: p[0] == p[1]) == pytest.approx(0.5)
    golds = {
        str(i): {"claims": {f"c{i}": "disputed" if i < 8 else "supported"}}
        for i in range(10)
    }
    ref = majority_reference(golds, list(golds))
    assert ref["majority_status"] == "disputed"
    assert ref["status_accuracy"] == pytest.approx(0.8)
    assert ref["status_balanced_accuracy"] == pytest.approx(0.5)


def test_pooled_bootstrap_is_paired_by_task():
    a = {str(i): [("x", "x", True)] for i in range(20)}
    b = {str(i): [("y", "x", False)] for i in range(20)}
    ci = pooled_ci(a, b, POOLED["status_balanced_accuracy"])
    assert ci["difference"] == 1 and ci["ci95"] == [1, 1] and ci["p_value"] == 0
