from dataclasses import asdict
from pathlib import Path
from copy import deepcopy
import json
import pytest

from ampwm.benchmarks import convert, wiki_snapshot
from ampwm.cli import main
from ampwm.common import read, write
from ampwm.engine import Budget, run
from ampwm.evaluation import (
    VARIANTS,
    adjudicate,
    blind_packet,
    evaluate,
    paired_ci,
    score,
    tune,
)

DATA = Path(__file__).resolve().parents[1] / "data"


def test_gold_is_independent_and_precision_is_exact(index, task):
    result = run(task, index)
    g = read(DATA / "demo.gold.json")[task["id"]]
    good = score(result, g)["metrics"]
    assert good["audit_completeness"] == 1 and good["independent_evidence_recall"] > 0
    bad = deepcopy(result)
    for st in bad["statements"]:
        for e in st["citations"]:
            e["end"] += 1  # the cited span now runs past the gold span
    wrong = score(bad, g)["metrics"]
    assert wrong["citation_precision"] == 0 and wrong["audit_completeness"] == 0
    # A one-character segmentation shift is not a stance error under soft matching.
    assert wrong["citation_precision_soft"] == good["citation_precision_soft"]
    assert good["citation_precision"] > wrong["citation_precision"]
    moved = deepcopy(result)
    for st in moved["statements"]:
        for e in st["citations"]:
            e["canonical"] = e["url"] = "https://elsewhere.example/other"
    assert score(moved, g)["metrics"]["unsupported_claim_rate"] == 1
    empty = score(result, {})
    assert (
        empty["metrics"]["aspect_coverage"] is None
        and empty["metrics"]["citation_precision"] is None
    )
    assert not empty["errors"]


def test_no_credit_for_wrong_passage_offsets(index, task):
    result = run(task, index)
    one = result["statements"][0]["citations"][0]
    gold = {"evidence": [{"url": one["canonical"], "start": 999, "end": 1000}]}
    assert score(result, gold)["metrics"]["recall_at_k"] == 0


def test_supported_summary_is_one_sided_when_gold_contains_a_real_refutation(
    index, task
):
    result = run(task, index)
    first = next(row for row in result["statements"] if row["status"] == "supported")
    edges = [
        {
            "claim": statement["claim"],
            "url": citation["url"],
            "start": citation["start"],
            "end": citation["end"],
            "stance": citation["stance"],
        }
        for statement in result["statements"]
        for citation in statement["citations"]
    ]
    edges.append(
        {
            "claim": first["claim"],
            "url": "https://audit.example/independent-result",
            "start": 0,
            "end": 20,
            "stance": "refutes",
        }
    )
    metrics = score(result, {"edges": edges})["metrics"]
    # m2: the omission is one-sidedness, not a lack of support for what was cited.
    assert metrics["one_sided_rate"] > 0
    assert metrics["unsupported_claim_rate"] == 0


def test_true_budget_matching_and_paired_unit(index, task):
    tasks = [task, read(DATA / "demo.tasks.json")[1]]
    b = Budget(calls=2)
    seen = []
    ev = evaluate(
        tasks,
        read(DATA / "demo.gold.json"),
        index,
        b,
        variants=list(VARIANTS),
        repeats=2,
        save_run=lambda t, v, r, out: seen.append(out),
    )
    assert len(ev["rows"]) == 2 * 2 * len(VARIANTS) == 2 * 2 * 15
    assert all(
        s["budget"] == asdict(b)
        and s["snapshot"] == index.snapshot.version
        and s["resources"]["search_calls"] <= 2
        for s in seen
    )
    assert ev["paired_bootstrap"]["hybrid"]["search_calls"]["n_tasks"] == 2
    assert "p_holm" in ev["paired_bootstrap"]["hybrid"]["search_calls"]
    assert {s["oracle_perspectives"] for s in seen} == {False, True}
    assert paired_ci([0, 0])["ci95"] == [0, 0]
    with pytest.raises(ValueError, match="unique"):
        evaluate([task, task], {}, index, b)


def test_tune_dev_only(index, task):
    gold = read(DATA / "demo.gold.json")
    with pytest.raises(ValueError, match="development"):
        tune([task], gold, index, Budget(), [{"min_gain": 0.1}])
    dev = read(DATA / "dev.tasks.json")
    res = tune(dev, gold, index, Budget(), [{"min_gain": 0.1}, {"min_gain": 0.5}])
    assert res["selected"] in [t["parameters"] for t in res["trials"]]
    with pytest.raises(ValueError, match="coefficients"):
        tune(dev, gold, index, Budget(), [{"calls": 20}])


def test_blinding_and_agreement(index, task):
    packet, key = blind_packet([run(task, index), run(task, index, system="hybrid")], 2)
    assert set(key) == {p["id"] for p in packet}
    assert all("system" not in row and "disabled" not in row for row in packet)
    a = [{"id": "a", "label": "adequate"}, {"id": "b", "label": "inadequate"}]
    b = [{"id": "a", "label": "inadequate"}, {"id": "b", "label": "inadequate"}]
    out = adjudicate(a, b, {"a": "uncertain"})
    assert (
        out["observed_agreement"] == 0.5
        and out["cohen_kappa"] == 0
        and out["final"]["a"] == "uncertain"
    )
    with pytest.raises(ValueError, match="adjudicated"):
        adjudicate(a, b, {})
    with pytest.raises(ValueError, match="differ"):
        adjudicate(a, b[:1], {})


def test_fever_preserves_alternative_sets_and_unseen_evidence(tmp_path):
    wiki = tmp_path / "wiki.jsonl"
    wiki.write_text(
        json.dumps(
            {
                "id": "Test_Page",
                "lines": "0\tFirst sentence.\tlink\n2\tSecond sentence.",
            }
        )
        + "\n"
    )
    snap, lookup = wiki_snapshot([wiki], "2026-01-01T00:00:00Z")
    p = next(iter(snap.pages.values()))
    assert p.text[slice(*lookup["Test_Page", 2])] == "Second sentence."
    path = tmp_path / "dev.jsonl"
    path.write_text(
        json.dumps(
            {
                "claim": "A claim.",
                "id": 42,
                "label": "SUPPORTS",
                "evidence": [
                    [[1, 2, "Test_Page", 2]],
                    [[2, 3, "Hidden", 0], [3, 4, "Test_Page", 0]],
                ],
            }
        )
        + "\n"
    )
    tasks, g = convert("fever", path, "dev", lookup)
    gold = g[tasks[0]["id"]]
    assert (
        len(gold["edges"]) == 1
        and len(gold["evidence_sets"]) == 2
        and len(gold["evidence"]) == 3
    )
    assert not ({"evidence", "label", "verdict"} & set(tasks[0]))
    main(
        [
            "import",
            "fever",
            "--split",
            "dev",
            "--input",
            str(path),
            "--wiki",
            str(wiki),
            "--captured",
            p.captured,
            "--out",
            str(tmp_path / "out"),
        ]
    )
    assert read(tmp_path / "out/snapshot.json")["version"] == snap.version


def test_averitec_and_deepresearch_never_feed_gold_to_policy(tmp_path):
    f = tmp_path / "claims.json"
    write(
        f,
        [
            {
                "claim": "ABC.",
                "label": "Supported",
                "questions": [
                    {
                        "question": "Secret subquestion",
                        "answers": [
                            {
                                "source_url": "https://abc.example/1",
                                "cached_source_url": "https://archive.example/1",
                                "answer": "Secret",
                            }
                        ],
                    }
                ],
            }
        ],
    )
    t, g = convert("averitec", f, "dev")
    assert "Secret" not in json.dumps(t) and g[t[0]["id"]]["evidence"][0][
        "cached_url"
    ].startswith("https://archive")
    f.write_text(
        json.dumps(
            {
                "id": 7,
                "prompt": "问题？",
                "topic": "艺术",
                "language": "zh",
                "article": "hidden",
            }
        )
    )
    t, g = convert("deepresearch", f, "test")
    assert (
        t[0]["question"] == "问题？" and "article" not in t[0] and g[t[0]["id"]] == {}
    )


def test_cli_run_and_replay_files(tmp_path):
    out = tmp_path / "demo"
    main(
        [
            "run",
            "--task",
            str(DATA / "demo.tasks.json"),
            "--id",
            "transit",
            "--snapshot",
            str(DATA / "demo.snapshot.json"),
            "--out",
            str(out),
        ]
    )
    result = read(out / "run.json")
    assert result["statements"] and result["resources"]["pages_fetched"] > 0
    assert result["statements"][0]["citations"][0]["url"] in (
        out / "report.md"
    ).read_text(encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        main(
            [
                "run",
                "--task",
                str(DATA / "demo.tasks.json"),
                "--snapshot",
                str(DATA / "demo.snapshot.json"),
                "--out",
                str(out),
            ]
        )
    assert exc.value.code == 2


def test_pilot_has_distinct_topics_and_preregistered_criteria():
    rows = read(DATA / "pilot.tasks.json")
    assert 60 <= len(rows) <= 100
    assert (
        len({r["question"] for r in rows}) == len(rows) == len({r["id"] for r in rows})
    )
    assert all(
        r["perspectives"]
        and r["claim_criteria"]
        and "awaiting" in r["annotation_status"]
        for r in rows
    )
