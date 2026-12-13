"""Unit tests for the v0.2 components: passages, provenance, planner, controller, metrics."""

import pytest
from ampwm.data import Snapshot
from ampwm.engine import Budget, run
from ampwm.evaluation import holm, macro_f1, paired_ci, score
from ampwm.graph import Graph
from ampwm.language import LexicalNLI, attributions, hedged, looks_primary, profile
from ampwm.planner import Planner
from ampwm.retrieval import Hit, Index, best_ranges
from ampwm.similarity import figures, minhash, minhash_jaccard, span_match

LONG = (
    "The council published its annual transport review in March. "
    "Officials described several pilot schemes across the city. "
    "Night buses in Linden reduced rider waiting times by 12 percent. "
    "The review also covered parking enforcement and road repairs. "
    "Cycle lanes were extended along the river. "
    "Budget pressures were noted for the coming year."
)


def test_passage_index_scores_best_passage_and_reads_windows(page):
    long_page = page("long", LONG, title="Annual transport review")
    other = page("other", "Linden night buses had no effect on waiting times.")
    index = Index(Snapshot([long_page, other]), window=2, stride=1)
    hits = index.search("Linden night buses waiting times", 5)
    assert all(isinstance(h, Hit) for h in hits)
    page_, score_ = hits[0]  # backward-compatible unpacking
    assert score_ == hits[0].score and hits[0].snippet
    target = next(h for h in hits if h.page.id == long_page.id)
    ranges = index.read_ranges(target)
    text = " ".join(long_page.text[s:e] for s, e in ranges)
    assert "12 percent" in text and "Budget pressures" not in text
    assert index.search("Linden", 5, exclude={other.id})[0].page.id == long_page.id
    assert index.search("Linden", 5, min_score=10) == []
    windows = best_ranges(long_page, "night buses waiting", 20)
    assert any("12 percent" in long_page.text[s:e] for s, e in windows)


def test_minhash_detects_reworded_reprints_but_not_different_reports():
    original = (
        "The Records Laboratory measured night bus waiting times at forty stops over "
        "six months and found that average waits fell from fourteen to nine minutes."
    )
    reprint = (
        "Reprinted: The Records Laboratory measured night bus waiting times at forty "
        "stops over six months and found that average waits fell from fourteen to "
        "nine minutes, the report said."
    )
    other = (
        "A household survey of four hundred riders asked about wheelchair access and "
        "found that most respondents reported easier boarding at low-floor stops."
    )
    assert minhash_jaccard(minhash(original), minhash(reprint)) >= 0.6
    assert minhash_jaccard(minhash(original), minhash(other)) < 0.2
    assert figures("Waits fell 12% in 2024, from 14.5 to 9 minutes") == {"12%", "14.5"}
    assert span_match(0, 100, 5, 100) and span_match(10, 20, 0, 40)
    assert not span_match(0, 10, 50, 60)


def test_attribution_and_primary_cues():
    text = "According to the Records Laboratory, waits fell by 12 percent."
    assert "Records Laboratory" in attributions(text)
    assert not looks_primary(text)
    assert looks_primary("We surveyed 400 riders; respondents reported shorter waits.")
    assert hedged("Fares reduced costs", "Fares may have reduced costs.")
    assert not hedged(
        "Fares reduced costs", "Fares reduced costs, but critics may object."
    )


def test_attributed_rewrite_joins_upstream_but_publisher_alone_does_not(page):
    claim = "Linden night buses reduced rider waiting times"
    lab = page("lab", claim + " by 12 percent.", publisher="Records Laboratory")
    wire = page(
        "wire",
        "According to the Records Laboratory, Linden night buses reduced rider "
        "waiting times by 12 percent.",
        publisher="Regional Wire",
    )
    sister = page(
        "sister",
        "Linden night buses reduced rider waiting times in a separate audit.",
        publisher="Records Laboratory",
        url="https://lab.example/other-study",
    )
    g = Graph(profile({"question": claim}), [lab, wire, sister], "s", LexicalNLI())
    clusters = g.export()["clusters"]
    assert clusters[lab.id] == clusters[wire.id]
    assert clusters[sister.id] != clusters[lab.id]
    row = g.statements()[0]
    assert row["independent_origins"]["supports"] == 2
    assert row["publisher_groups"]["supports"] == 2


def test_shared_specific_figures_join_paraphrased_copies(page):
    claim = "Vale refill stations reduced plastic waste"
    a = page(
        "a", "Vale refill stations reduced plastic waste by 37.5% across 14 sites."
    )
    b = page(
        "b",
        "Plastic waste fell: Vale refill stations reduced plastic waste, 37.5% at 14 sites.",
    )
    c = page(
        "c", "Vale refill stations reduced plastic waste, an independent count found."
    )
    g = Graph(profile({"question": claim}), [a, b, c], "s", LexicalNLI())
    clusters = g.export()["clusters"]
    assert clusters[a.id] == clusters[b.id] != clusters[c.id]
    assert any("shared specific figures" in e.get("reason", "") for e in g.edges)


def test_weak_dissent_does_not_flip_a_strong_verdict(page):
    claim = "Transit fares reduced travel costs"
    strong = page("a", claim + ".")
    g = Graph(profile({"question": claim}), [strong], "s", LexicalNLI())
    key = next(iter(g.claims))
    g.evidence[key].append(
        dict(
            g.evidence[key][0],
            stance="refutes",
            confidence=0.4,
            origin_cluster="elsewhere",
        )
    )
    row = g.statements()[0]
    assert row["status"] == "supported" and row["weak_dissent"] == ["refutes"]


def test_rubric_is_hidden_unless_oracle(index, task):
    assert profile(task).lenses == {}
    assert profile(task, oracle=True).lenses == task["perspectives"]
    hidden = run(task, index)
    oracle = run(task, index, oracle=True)
    assert not set(hidden["graph"]["perspective_origins"].values()) & {"oracle"}
    assert "oracle" in oracle["graph"]["perspective_origins"].values()
    assert (
        hidden["oracle_perspectives"] is False and oracle["oracle_perspectives"] is True
    )


def test_planner_activates_seeds_and_discovers_unexplained_theme(index):
    planner = Planner(index.encode)
    planner.observe(["Household travel costs fell for riders after the fare cap."])
    assert planner.origin.get("economic") == "seed"
    themes = [
        "Ferry timetable reliability dropped during harbour dredging works.",
        "Harbour dredging works delayed ferry timetable departures repeatedly.",
    ]
    planner.discover_at = 0.0  # LSA vectors of two sentences: force one cluster
    added = planner.observe(themes)
    assert any(planner.origin[n] == "discovered" for n in added)


def test_topicality_gate_and_wasted_pages(index, task):
    result = run(task, index, Budget(calls=5, pages=10))
    topic = {p for p in result["retrieved"]}
    for page_id in topic:
        assert "transit" in index.snapshot.pages[page_id].url
    assert result["resources"]["wasted_pages"] == 0
    loose = run(task, index, Budget(calls=5, pages=10, min_topic_ratio=0))
    assert len(loose["retrieved"]) >= len(result["retrieved"])


def test_yield_tracker_and_stop_reasons(index, task):
    result = run(task, index, Budget(calls=8, pages=20))
    assert result["decisions"][-1]["reason"] in {
        "low_marginal_gain",
        "no_new_relevant_results",
        "no_candidates",
        "search_budget",
    }
    steps = result["decisions"][:-1]
    assert all("p_yield" in s and "useful" in s for s in steps)


def test_soft_metrics_and_statistics():
    result = {
        "graph": {
            "nodes": [
                {
                    "id": "d",
                    "type": "document",
                    "canonical": "https://a.example/x",
                    "archived": True,
                },
                {
                    "id": "p",
                    "type": "passage",
                    "document": "d",
                    "start": 0,
                    "end": 20,
                    "text": "x" * 20,
                },
            ],
            "clusters": {"d": "d"},
        },
        "retrieved": ["d"],
        "statements": [
            {
                "claim": "C",
                "status": "supported",
                "independent_origins": {"supports": 1},
                "citations": [
                    {
                        "url": "https://a.example/x",
                        "canonical": "https://a.example/x",
                        "start": 0,
                        "end": 20,
                        "stance": "supports",
                        "passage": "p",
                        "document": "d",
                        "quote": "x" * 20,
                        "method": "m",
                        "timestamp": "t",
                        "snapshot": "s",
                        "confidence": 0.9,
                        "origin_cluster": "d",
                        "publisher": "A",
                    }
                ],
            }
        ],
        "resources": {"search_calls": 1},
    }
    gold = {
        "edges": [
            {
                "claim": "C",
                "url": "https://a.example/x",
                "start": 0,
                "end": 22,
                "stance": "supports",
            }
        ]
    }
    m = score(result, gold)["metrics"]
    # The cited span [0, 20) lies inside the gold span [0, 22): a strict match (m2).
    assert m["citation_precision"] == 1 and m["citation_precision_soft"] == 1
    wider = dict(gold, edges=[dict(gold["edges"][0], end=18)])
    m = score(result, wider)["metrics"]
    # [0, 20) is not inside [0, 18): soft (IoU 0.9) but not strict.
    assert m["citation_precision"] == 0 and m["citation_precision_soft"] == 1
    m = score(result, gold)["metrics"]
    assert m["grounded_accuracy"] == 1 and m["unsupported_claim_rate"] == 0
    assert holm({"a": 0.01, "b": 0.04, "c": 0.03}) == pytest.approx(
        {"a": 0.03, "c": 0.06, "b": 0.06}
    )
    assert macro_f1(
        [("supported", "supported"), ("refuted", "supported")]
    ) == pytest.approx((2 / 3 + 0) / 2)
    exact = paired_ci([0.1, 0.2, 0.3, 0.1])
    assert exact["p_value"] == pytest.approx(2 / 16)
