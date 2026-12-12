"""Fixture v2 is deterministic, hides its rubric and does not saturate the baseline."""

import hashlib
import importlib.util
from pathlib import Path
from statistics import mean

import pytest
from ampwm.common import read, terms
from ampwm.data import Snapshot
from ampwm.engine import Budget, run
from ampwm.evaluation import score
from ampwm.retrieval import Index

ROOT = Path(__file__).resolve().parents[1]
V2 = ROOT / "data" / "fixture_v2"


def load_builder():
    spec = importlib.util.spec_from_file_location(
        "build_fixture_v2", ROOT / "scripts" / "build_fixture_v2.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="module")
def v2_index():
    return Index(Snapshot.load(V2 / "snapshot.json"))


def test_generation_is_deterministic(tmp_path):
    digests = load_builder().build(tmp_path, 2026)
    for name in ("snapshot.json", "gold.json", "tasks.json", "rubric.json"):
        committed = hashlib.sha256((V2 / name).read_bytes()).hexdigest()
        assert digests[name] == committed, name


def test_splits_rubric_and_gold_are_hidden_from_tasks():
    tasks = read(V2 / "tasks.json")
    assert len(tasks) == 72
    assert sum(t["split"] == "test" for t in tasks) == 48
    for t in tasks:
        assert "perspectives" not in t and "gold" not in t
    dev_programmes = {
        t["id"].split("/")[1].split("-", 1)[1] for t in tasks if t["split"] == "dev"
    }
    test_programmes = {
        t["id"].split("/")[1].split("-", 1)[1] for t in tasks if t["split"] == "test"
    }
    # Place names differ, so compare programme suffixes.
    assert not {p.split("-", 1)[-1] for p in dev_programmes} & {
        p.split("-", 1)[-1] for p in test_programmes
    }


def test_rubric_vocabulary_differs_from_evidence():
    rubric = read(V2 / "rubric.json")
    gold = read(V2 / "gold.json")
    snapshot = read(V2 / "snapshot.json")
    texts = {p["url"]: p["text"] for p in snapshot["pages"]}
    for task_id, lenses in rubric.items():
        for lens, description in lenses.items():
            words = set(terms(lens + " " + description))
            for item in gold[task_id]["perspectives"][lens]:
                sentence = set(terms(texts[item["url"]][item["start"] : item["end"]]))
                assert len(words & sentence) / len(words | sentence) < 0.3


def test_pages_carry_no_authored_provenance_labels():
    snapshot = read(V2 / "snapshot.json")
    assert not any(p.get("primary") for p in snapshot["pages"])
    linked = sum(bool(p.get("origins")) for p in snapshot["pages"])
    reprints = sum("/reprint" in p["url"] for p in snapshot["pages"])
    assert 0 < linked < reprints


def test_hybrid_baseline_is_not_saturated(v2_index):
    tasks = [t for t in read(V2 / "tasks.test.json") if t["type"] == "research"][:8]
    gold = read(V2 / "gold.json")
    budget = Budget(**read(ROOT / "configs" / "fixture-v2.json"))
    coverage = mean(
        score(run(t, v2_index, budget, "hybrid"), gold[t["id"]])["metrics"][
            "aspect_coverage"
        ]
        for t in tasks
    )
    assert coverage < 0.8
