from ampwm.engine import Budget, run
from ampwm.language import LexicalNLI
from ampwm.synthesis import ExtractiveSynthesizer, audit, split_sentences


def test_sentences_keep_their_citations_and_decimals():
    text = (
        "Hunger fell 6.5 percent after the programme [E1]. However, a second audit "
        "found no change.[E2][E3]\nGap: no evidence for equity."
    )
    rows = split_sentences(text)
    assert [r["citations"] for r in rows] == [["E1"], ["E2", "E3"], []]
    assert rows[0]["text"] == "Hunger fell 6.5 percent after the programme."
    assert rows[-1]["meta"] and not rows[0]["meta"]


def test_audit_detects_unsupported_and_imprecise_citations():
    table = {
        "E1": {"quote": "Night buses reduced waiting times."},
        "E2": {"quote": "The museum opened a new wing."},
    }
    good = audit("Night buses reduced waiting times. [E1]", table, LexicalNLI())
    assert good["citation_recall"] == 1 and good["citation_precision"] == 1
    padded = audit("Night buses reduced waiting times. [E1][E2]", table, LexicalNLI())
    assert padded["citation_recall"] == 1 and padded["citation_precision"] == 0.5
    wrong = audit(
        "Night buses reduced waiting times. [E2] Fares rose sharply in May. [E9]",
        table,
        LexicalNLI(),
    )
    assert wrong["unsupported_sentence_rate"] == 1 and wrong["invalid_citations"] == 1


def test_extractive_reports_cite_only_their_own_evidence(index, task):
    result = run(task, index, Budget(), "ampwm")
    text, table = ExtractiveSynthesizer()(result)
    cited = {c for s in split_sentences(text) for c in s["citations"]}
    assert cited and cited <= set(table)
    assert audit(text, table, LexicalNLI())["citation_recall"] > 0.5


def test_cached_reports_are_found_by_prompt_hash(index, task, tmp_path):
    import json

    import pytest
    from ampwm.synthesis import CachedSynthesizer, build_prompt, prompt_id

    result = run(task, index, Budget(), "ampwm")
    text, table = build_prompt(result)
    assert "ampwm" not in text.lower()  # the writer cannot see the policy
    path = tmp_path / "cache.json"
    path.write_text(json.dumps({prompt_id(text): "A report. [E1]"}), encoding="utf-8")
    report, cached_table = CachedSynthesizer(path, "test")(result)
    assert report == "A report. [E1]" and cached_table == table
    other = run(task, index, Budget(), "hybrid")
    if build_prompt(other)[0] != text:
        with pytest.raises(KeyError):
            CachedSynthesizer(path, "test")(other)


def test_clause_audit_sets_aside_remarks_and_accepts_attribution():
    from ampwm.synthesis import audit_clauses, clauses

    facts, meta = clauses(
        "Hunger fell by 6 percent, so that claim is supported.",
        ["Public Evidence Centre"],
    )
    assert facts == ["Hunger fell by 6 percent"] and meta == ["that claim is supported"]
    facts, _ = clauses(
        "The Public Evidence Centre reports that hunger fell.",
        ["Public Evidence Centre"],
    )
    assert facts  # a publisher's name is not a remark about the evidence
    table = {
        "E1": {
            "quote": "Night buses reduced waiting times.",
            "publisher": "City Herald",
        }
    }
    text = "Night buses reduced waiting times, so that statement is supported. [E1]\n"
    text += "Two items say so and the claim is rated supported. [E1]"
    result = audit_clauses(text, table, LexicalNLI())
    assert result["scored_sentences"] == 1 and result["meta_only_sentences"] == 1
    assert result["citation_recall"] == 1
