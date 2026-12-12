from dataclasses import replace
import pytest
from ampwm.common import url_key, read, write
from ampwm.data import Snapshot
from ampwm.engine import Budget, actions, report, run
from ampwm.graph import Graph
from ampwm.language import LexicalNLI, gate_prediction, profile
from ampwm.retrieval import Index


def test_offsets_and_canonical_snapshot(page, tmp_path):
    p = page(
        text="  Nhiệt độ 2.5°C.\n\n Giá giảm; chi phí ổn định!",
        url="HTTPS://News.Example:443/item?utm_a=x&v=2#abc",
    )
    assert p.canonical == "https://news.example/item?v=2"
    assert [s for _, _, s in p.spans()] == [
        "Nhiệt độ 2.5°C.",
        "Giá giảm",
        "chi phí ổn định!",
    ]
    for i, j, s in p.spans():
        assert p.text[i:j] == s
    path = tmp_path / "s.json"
    Snapshot([p]).save(path)
    assert Snapshot.load(path).pages[p.id] == p
    raw = read(path)
    raw["pages"][0]["text"] += "!"
    write(path, raw)
    with pytest.raises(ValueError, match="fingerprint"):
        Snapshot.load(path)
    with pytest.raises(ValueError, match="Duplicate"):
        Snapshot([p, p])


@pytest.mark.parametrize(
    "url",
    ["file:///etc/passwd", "https://name:secret@example.org", "http:///missing-host"],
)
def test_invalid_url(url):
    with pytest.raises(ValueError):
        url_key(url)


def test_origins_are_transitive_but_ordinary_references_are_not(page):
    a = page(
        "a",
        "Transit fares reduced travel costs. The city audit compared household "
        "travel spending before and after the fare change.",
    )
    b = page("b", "A syndicate reproduced the cost analysis.", origins=(a.url,))
    c = page("c", "A local paper quotes the syndicate.", origins=(b.url,))
    d = page("d", "Independent survey measured ticket prices.", cites=(a.url,))
    e = page("e", a.text)
    f = page("f", "Transport totals from another department.", publisher=a.publisher)
    g = Graph(
        profile({"question": "Transit fares reduced travel costs."}),
        [c, b, a, d, e, f],
        "s",
        LexicalNLI(),
    )
    groups = g.export()["clusters"]
    assert groups[a.id] == groups[b.id] == groups[c.id] == groups[e.id]
    # Identical short boilerplate is not enough evidence of copying.
    short = [
        page("s1", "Transit fares reduced costs."),
        page("s2", "Transit fares reduced costs."),
    ]
    clusters = Graph(g.profile, short, "s", LexicalNLI()).export()["clusters"]
    assert clusters[short[0].id] != clusters[short[1].id]
    # A shared publisher is recorded but is not, by itself, evidence of a shared origin.
    assert groups[d.id] != groups[a.id] and groups[f.id] != groups[a.id]
    assert any(
        x["type"] == "same-publisher" and {x["from"], x["to"]} == {a.id, f.id}
        for x in g.edges
    )
    assert {
        "near-duplicate-of",
        "cites",
        "depends-on",
        "published-by",
        "observed-at",
        "supports",
    } <= {e["type"] for e in g.edges}
    assert all(e["from"] in g.nodes and e["to"] in g.nodes for e in g.edges)


def test_unseen_shared_origin_and_conflict(page):
    claim = "Transit fares reduced travel costs"
    ups = "https://upstream.example/study"
    a = page("one", claim + ".", origins=(ups,))
    b = page("two", claim + " for riders.", origins=(ups,))
    c = page("three", "Transit fares did not reduce travel costs.")
    g = Graph(profile({"question": claim}), [c, b, a], "frozen", LexicalNLI())
    s = g.statements()[0]
    assert s["status"] == "disputed"
    assert s["independent_origins"] == {"refutes": 1, "supports": 1}
    assert all(e["snapshot"] == "frozen" and e["quote"] for e in s["citations"])
    history = [{"action": "search", "target": "question", "added": [a.id]}]
    assert actions(g, "ampwm", (), history, Budget())[0]["action"] == "cross-check"
    assert all(
        a["action"] != "cross-check"
        for a in actions(g, "ampwm", ["contradiction"], history, Budget())
    )
    assert (
        Graph(g.profile, [b, a, c], "frozen", LexicalNLI(), False).statements()[0][
            "independent_origins"
        ]["supports"]
        == 2
    )


@pytest.mark.parametrize(
    "claim,passage,label",
    [
        ("Fares reduced costs", "Fares reduced costs.", "supports"),
        ("Fares reduced costs", "Fares increased costs.", "refutes"),
        ("Fares reduced costs", "Fares may have reduced costs.", "qualifies"),
        ("Fares fell by 10%", "Fares fell by 30%.", "ambiguous"),
        ("Fares reduced costs", "Lakes absorb solar energy.", "ambiguous"),
    ],
)
def test_inference(claim, passage, label):
    assert LexicalNLI().infer(claim, passage)[0] == label


def test_transformer_nli_cannot_attach_unrelated_stance_edges():
    claim = "Cordilleran Ice Sheet was located in North America"
    unrelated = "Cybernator was released on the Virtual Console in 2007"
    assert gate_prediction("refutes", 0.95, claim, unrelated) == (
        "ambiguous",
        0.95,
        0.0,
    )
    related = "The Cordilleran Ice Sheet covered parts of North America"
    label, confidence, relevance = gate_prediction("supports", 0.95, claim, related)
    assert label == "supports" and confidence == 0.95 and relevance > 0.08


def test_mismatched_year_is_not_a_citation(page):
    p = page(text="In 2020 transit fares reduced travel costs.")
    g = Graph(
        profile({"question": "In 2018 transit fares reduced travel costs."}),
        [p],
        "s",
        LexicalNLI(),
    )
    assert not g.statements()[0]["citations"]
    assert any(e.get("temporal_fit") == "mismatch" for e in g.edges)


def test_open_research_and_emergent_lenses(page):
    p = page(
        text="Transit fares increased household costs. Transit fares improved wheelchair access."
    )
    g = Graph(
        profile({"question": "How did transit fares change?"}), [p], "s", LexicalNLI()
    )
    assert len(g.statements()) == 2 and {"economic", "equity"} <= g.covered
    origins = g.export()["perspective_origins"]
    assert origins and set(origins.values()) == {"seed"}
    assert set(g.gaps) == set(g.lenses) - g.covered


@pytest.mark.parametrize(
    "kwargs,reason",
    [
        ({"calls": 0}, "search_budget"),
        ({"pages": 0}, "page_budget"),
        ({"seconds": 0}, "time_budget"),
        ({"tokens": 0}, "token_budget"),
        ({"cost_limit": 0.1, "search_price": 0.2}, "cost_budget"),
    ],
)
def test_zero_or_unaffordable_budgets(index, task, kwargs, reason):
    r = run(task, index, Budget(**kwargs))
    assert r["decisions"][0]["action"] == "STOP"
    assert r["decisions"][0]["reason"] == reason
    assert r["decisions"][0]["timestamp"].endswith("+00:00")
    assert r["resources"]["search_calls"] == 0


@pytest.mark.parametrize(
    "kwargs",
    [
        {"calls": -1},
        {"seconds": float("nan")},
        {"batch": 0},
        {"tokens": 1.5},
        {"cost_weight": True},
    ],
)
def test_invalid_budget(kwargs):
    with pytest.raises(ValueError):
        Budget(**kwargs)


def test_budget_cost_charges_even_oversized_page(page):
    i = Index(Snapshot([page()]))
    result = run(
        {"question": "Transit fares"},
        i,
        Budget(
            calls=4, pages=1, tokens=1, search_price=0.1, page_price=0.2, cost_limit=0.3
        ),
    )
    assert result["resources"]["estimated_cost"] == 0.3
    assert result["resources"]["pages_fetched"] == 1 and not result["retrieved"]


def test_feedback_stopping_and_replay(index, task):
    b = Budget(min_gain=10, calls=4)
    a = run(task, index, b)
    assert a["decisions"][-1]["reason"] == "low_marginal_gain"
    assert run(task, index, b, disabled=["stopping"])["resources"]["search_calls"] == 4
    x = run(task, index)
    assert x["graph"] == run(task, index)["graph"]
    assert x["model"] == "lexical-nli-en/2"
    assert "Missing perspectives" in report(x)
    assert any(
        e["action"] in {"aspect", "cross-check", "challenge", "primary"}
        for e in x["decisions"]
    )
    assert all(e.get("timestamp", "").endswith("+00:00") for e in x["decisions"])
    assert run(task, index, disabled=["planner"])["graph"]["perspectives"] == {}


def test_empty_snapshot_and_single_token(page):
    assert Index(Snapshot([])).search("bus", 10) == []
    assert Index(Snapshot([page(text="1", title="1")])).search("1", 2)
    p = page()
    with pytest.raises(ValueError):
        replace(p, captured="2026-01-01")


def test_shared_subject_subclaims_keep_auditable_parent(page):
    p = page(text="Transit fares reduced costs and improved access.")
    g = Graph(profile({"question": p.text}), [p], "frozen", LexicalNLI())
    assert {s["claim"] for s in g.statements()} == {
        "Transit fares reduced costs",
        "Transit fares improved access",
    }
    parents = [n for n in g.nodes.values() if n.get("subclaims")]
    assert len(parents) == 1 and len(parents[0]["subclaims"]) == 2
    assert len([e for e in g.edges if e["type"] == "subclaim-of"]) == 2
