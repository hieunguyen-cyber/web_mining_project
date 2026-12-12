from pathlib import Path
import json

from ampwm.benchmarks import averitec_snapshot
from ampwm.cli import main
from ampwm.common import read, write
from ampwm.engine import Budget, run
from ampwm.evaluation import blind_packet

ROOT = Path(__file__).resolve().parents[1]


def test_deepresearch_article_export_and_no_unlabelled_scores(tmp_path):
    tasks = [
        dict(
            id="deepresearch/test/68",
            track="deepresearch",
            question="How did Linden night buses affect riders?",
            type="research",
        )
    ]
    write(tmp_path / "tasks.json", tasks)
    write(tmp_path / "gold.json", {})
    main(
        [
            "evaluate",
            "--snapshot",
            str(ROOT / "data/demo.snapshot.json"),
            "--tasks",
            str(tmp_path / "tasks.json"),
            "--gold",
            str(tmp_path / "gold.json"),
            "--out",
            str(tmp_path / "out"),
            "--variants",
            "ampwm",
            "--repeats",
            "1",
        ]
    )
    article = json.loads(
        (tmp_path / "out/deepresearch/ampwm.jsonl").read_text(encoding="utf-8")
    )
    assert (
        article["id"] == 68
        and article["prompt"] == tasks[0]["question"]
        and "[source](" in article["article"]
    )
    summary = read(tmp_path / "out/evaluation.json")["summary"]["ampwm"]
    assert "aspect_coverage" not in summary and "audit_completeness" in summary


def test_averitec_store_keeps_text_and_hides_queries(tmp_path):
    f = tmp_path / "store.json"
    write(
        f,
        [
            {
                "url": "https://news.example/item",
                "url2text": ["Title", "A statement."],
                "query": "REVIEWER SECRET",
                "type": "gold",
            },
            {
                "url": "https://news.example/item#copy",
                "url2text": ["Duplicate"],
                "type": "question",
            },
        ],
    )
    snap = averitec_snapshot([f], "2026-12-05T00:00:00Z")
    assert (
        len(snap.pages) == 1
        and list(snap.pages.values())[0].text == "Title\nA statement."
    )
    snap.save(tmp_path / "snap.json")
    assert "REVIEWER SECRET" not in (tmp_path / "snap.json").read_text(encoding="utf-8")


def test_blind_external_rubric_is_common_across_policies(index, task):
    runs = [run(task, index, Budget(calls=1), policy) for policy in ("ampwm", "hybrid")]
    packet, key = blind_packet(
        runs, 10, rubrics={task["id"]: {"access": "wheelchair access"}}
    )
    access = [r for r in packet if r["dimension"] == "perspective_coverage"]
    assert len(access) == 2 and access[0]["claim"] == access[1]["claim"]
    assert {key[r["id"]]["system"] for r in access} == {"ampwm", "hybrid"}


def test_manifest_schema_matches_emitted_types(index, task):
    schema = read(ROOT / "docs/graph-schema.json")["properties"]
    graph = run(task, index)["graph"]
    for field in ["nodes", "edges"]:
        allowed = schema[field]["items"]["properties"]["type"]["enum"]
        assert all(row["type"] in allowed for row in graph[field])
    ids = {n["id"] for n in graph["nodes"]}
    assert all(e["from"] in ids and e["to"] in ids for e in graph["edges"])
