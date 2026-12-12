"""Run the reproducible, synthetic AMP-WM acceptance demo and audit artifacts."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

from ampwm.common import read, write  # noqa: E402
from ampwm.data import Snapshot  # noqa: E402
from ampwm.engine import Budget, run  # noqa: E402
from ampwm.evaluation import VARIANTS, adjudicate, blind_packet, evaluate, tune  # noqa: E402
from ampwm.retrieval import Index  # noqa: E402
from scripts.build_acceptance_demo import build  # noqa: E402


OUT = ROOT / "results/acceptance"
RUNS = ROOT / "runs/acceptance"


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def citation_errors(result: dict, snapshot: Snapshot) -> list[str]:
    pages = {page.url: page for page in snapshot.pages.values()}
    errors = []
    for statement in result.get("statements", []):
        for citation in statement.get("citations", []):
            url = citation.get("url") or citation.get("canonical")
            page = pages.get(url)
            start, end = citation.get("start"), citation.get("end")
            if page is None:
                errors.append(f"unknown cited URL: {url}")
            elif not isinstance(start, int) or not isinstance(end, int):
                errors.append(f"citation has invalid offsets: {url}")
            elif page.text[start:end] != citation.get("quote"):
                errors.append(f"citation text does not match offsets: {url}")
    return errors


def write_import_audit() -> dict:
    expected = {"fever": 19998, "averitec": 500, "deepresearch": 100}
    audit_path = OUT.parent / "import-audit.json"
    audit = {"source_inputs": read("results/public-inputs.json"), "tracks": {}}
    if not all((ROOT / "runs/verified-import" / track).exists() for track in expected):
        if not audit_path.exists():
            raise FileNotFoundError(
                "Import evidence is missing; see results/import-audit.json"
            )
        audit = read(audit_path)
        for track, count in expected.items():
            recorded = (
                audit.get("tracks", {})
                .get(track, {})
                .get("expected_tasks_and_gold_rows")
            )
            if recorded != count:
                raise AssertionError(f"Saved {track} import audit is incomplete")
        return audit

    for track, expected_count in expected.items():
        directory = ROOT / "runs/verified-import" / track
        artifacts = {}
        for filename in ("tasks.json", "gold.json", "snapshot.json"):
            path = directory / filename
            if not path.exists():
                continue
            data = json.loads(path.read_text(encoding="utf-8"))
            if filename == "snapshot.json":
                count = len(data["pages"])
            else:
                count = len(data)
            artifacts[filename] = {"rows_or_pages": count, "sha256": digest(path)}
        task_count = artifacts.get("tasks.json", {}).get("rows_or_pages")
        gold_count = artifacts.get("gold.json", {}).get("rows_or_pages")
        if task_count != expected_count or gold_count != expected_count:
            raise AssertionError(
                f"{track} import expected {expected_count} tasks/gold rows, "
                f"got {task_count}/{gold_count}"
            )
        audit["tracks"][track] = {
            "expected_tasks_and_gold_rows": expected_count,
            "artifacts": artifacts,
        }
    write(audit_path, audit)
    return audit


def make_report(result: dict, citation_count: int, audit: dict, checks: dict) -> str:
    lines = [
        "# AMP-WM acceptance demo",
        "",
        "This is a controlled synthetic acceptance fixture. Its metric gains are "
        "evidence that the demo behavior works on authored cases; they are not "
        "real-benchmark performance claims.",
        "",
        f"- Snapshot: `{result['snapshot']}`",
        f"- Budget: {result['budget']['calls']} search calls, "
        f"{result['budget']['pages']} unique pages, batch {result['budget']['batch']}, "
        f"{result['budget']['tokens']} estimated tokens",
        f"- Runs: {len(result['rows'])} ({len(checks['tasks'])} tasks × "
        f"{len(result['summary'])} variants × {result['repeats']} repeats)",
        f"- Saved traces: {checks['trace_count']}; exact citation spans checked: "
        f"{citation_count}",
        "",
        "| Policy | Perspective coverage | Unsupported claim rate | Calls | Citation audit |",
        "|---|---:|---:|---:|---:|",
    ]
    for name, metrics in result["summary"].items():
        lines.append(
            f"| {name} | {metrics.get('aspect_coverage', 0):.3f} | "
            f"{metrics.get('unsupported_claim_rate', 0):.3f} | "
            f"{metrics.get('search_calls', 0):.3f} | "
            f"{metrics.get('citation_precision', 0):.3f} |"
        )

    coverage = result["targets"]["aspect_coverage"]
    unsupported = result["targets"]["unsupported_claim_rate"]
    lines += [
        "",
        "## Numeric acceptance criteria",
        "",
        f"- Perspective coverage vs `{coverage['baseline']}`: "
        f"+{coverage['gain']:.3f} vs threshold +{coverage['threshold']:.2f}; "
        f"met={coverage['met']} on {coverage['paired_tasks']} paired tasks.",
        f"- Unsupported claim reduction vs `{unsupported['baseline']}`: "
        f"{unsupported['gain']:.1%} vs threshold {unsupported['threshold']:.0%}; "
        f"met={unsupported['met']} on {unsupported['paired_tasks']} paired tasks.",
        "",
        "## What the fixture exercises",
        "",
        "Aster checks whether the controller searches missing access, cost, and "
        "environment perspectives under a fixed budget. Meridian checks whether "
        "it finds an independent refutation when several pages repeat one claim. "
        "AMP-WM, five baseline policies, and seven ablations run against the same "
        "frozen pages and budget, with three repeats each.",
        "",
        "The import audit checks these local, previously imported public split "
        "artifacts: "
        + ", ".join(
            f"{name} {item['expected_tasks_and_gold_rows']} rows"
            for name, item in audit["tracks"].items()
        )
        + ". Input and output SHA-256 digests are in `import-audit.json`.",
        "",
        "The live adapter is replayed offline from the saved Python Docs capture; "
        "the original capture log records two requests and one admitted page. "
        "The Transformer NLI check uses the saved FEVER smoke result with the "
        "0.08 topic-overlap gate. No live request or model download is needed "
        "to repeat this acceptance command.",
        "",
        "The reviewer packet and adjudication API are exercised with generated "
        "labels solely to verify the workflow. Those labels are not human "
        "annotation evidence. Real benchmark results and remaining evaluation "
        "limits are in `docs/REPORT.md`.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    RUNS.mkdir(parents=True, exist_ok=True)
    trace_root = RUNS / "traces"
    if trace_root.exists():
        shutil.rmtree(trace_root)
    build()

    acceptance_tasks = read("data/acceptance.tasks.json")
    acceptance_gold = read("data/acceptance.gold.json")
    snapshot = Snapshot.load("data/acceptance.snapshot.json")
    index = Index(snapshot)
    budget = Budget(**read("configs/acceptance.json"))

    trace_count = 0
    citation_count = 0
    errors = []

    def save_trace(task_id: str, variant: str, repeat: int, result: dict) -> None:
        nonlocal trace_count, citation_count
        target = RUNS / "traces" / task_id / f"{variant}-{repeat}.json"
        write(target, result)
        trace_count += 1
        current_errors = citation_errors(result, snapshot)
        errors.extend(current_errors)
        citation_count += sum(
            len(statement.get("citations", []))
            for statement in result.get("statements", [])
        )

    evaluation = evaluate(
        acceptance_tasks,
        acceptance_gold,
        index,
        budget,
        variants=list(VARIANTS),
        repeats=3,
        k=10,
        save_run=save_trace,
    )
    if errors:
        raise AssertionError(
            "Acceptance citation audit failed: " + "; ".join(errors[:5])
        )
    if trace_count != len(acceptance_tasks) * len(VARIANTS) * evaluation["repeats"]:
        raise AssertionError(f"Expected all traces, got {trace_count}")
    # Two hand-written tasks cannot test a hypothesis: this script checks that the
    # pipeline runs end to end and that every citation resolves. Whether the numeric
    # targets hold is decided only on the preregistered test split
    # (docs/PREREGISTRATION.md), so here the outcome is recorded, not asserted.
    evaluation["targets_note"] = (
        "Recorded on 2 acceptance tasks for information only; not a hypothesis test."
    )
    write(OUT / "evaluation.json", evaluation)
    met = {name: item.get("met") for name, item in evaluation["targets"].items()}
    print(f"Acceptance targets (informational, n=2): {met}")

    dev_tasks = read("data/dev.tasks.json")
    if any(task.get("split") != "dev" for task in dev_tasks):
        raise AssertionError("Tuning inputs must stay on the development split")
    tuning = tune(
        dev_tasks,
        read("data/demo.gold.json"),
        Index(Snapshot.load("data/demo.snapshot.json")),
        budget,
        read("configs/tuning-grid.json"),
    )
    write(OUT / "tuning.json", tuning)

    # Export a blinded sample from AMP-WM traces, then exercise disagreement
    # resolution with synthetic labels. The artifacts say this explicitly.
    review_items = [
        read(RUNS / "traces" / task["id"] / "ampwm-0.json") for task in acceptance_tasks
    ]
    rubrics = {task["id"]: task["perspectives"] for task in acceptance_tasks}
    packet, key = blind_packet(review_items, per_stratum=5, seed=17, rubrics=rubrics)
    write(OUT / "reviewer-packet.json", packet)
    write(RUNS / "private-key.json", key)
    first = []
    second = []
    resolutions = {}
    for position, row in enumerate(packet):
        left = "adequate" if position % 2 == 0 else "inadequate"
        right = (
            left
            if position % 3
            else ("inadequate" if left == "adequate" else "adequate")
        )
        first.append({"id": row["id"], "label": left})
        second.append({"id": row["id"], "label": right})
        if left != right:
            resolutions[row["id"]] = "uncertain"
    adjudication = adjudicate(first, second, resolutions)
    adjudication["label_source"] = "simulated acceptance labels; not human annotation"
    write(OUT / "simulated-adjudication.json", adjudication)

    audit = write_import_audit()

    live_snapshot_path = ROOT / "data/public/python-docs.snapshot.json"
    acquisition_path = ROOT / "runs/verified-live/acquisition.json"
    if acquisition_path.exists():
        acquisition = read(acquisition_path)
        if acquisition.get("requests") != 2 or not acquisition.get("log"):
            raise AssertionError(
                "Recorded live acquisition does not match expected request audit"
            )
        capture_log = acquisition["log"]
        source_bundle = ROOT / "runs/verified-live/snapshot.json"
        if source_bundle.exists() and digest(source_bundle) != digest(
            live_snapshot_path
        ):
            raise AssertionError(
                "Packaged Python Docs capture differs from verified live snapshot"
            )
        live_audit = {
            "provider": "catalog",
            "request_count": acquisition["requests"],
            "capture_log": capture_log,
            "manifest_sha256": digest(ROOT / "configs/python-docs.json"),
            "snapshot_sha256": digest(live_snapshot_path),
            "snapshot_file": "data/public/python-docs.snapshot.json",
        }
        write(OUT.parent / "live-acquisition-audit.json", live_audit)
    else:
        live_audit = read("results/live-acquisition-audit.json")
    if live_audit.get("request_count") != 2:
        raise AssertionError("Saved live acquisition audit is incomplete")
    live_snapshot = Snapshot.load(live_snapshot_path)
    live_task = read("configs/python-docs-task.json")
    replay = run(
        live_task,
        Index(live_snapshot),
        Budget(),
    )
    replay_errors = citation_errors(replay, live_snapshot)
    if replay_errors:
        raise AssertionError("Offline live-snapshot replay citation audit failed")
    if not any(s.get("citations") for s in replay.get("statements", [])):
        raise AssertionError("Offline replay produced no cited evidence")
    write(RUNS / "live-replay.json", replay)

    nli_smoke = read("results/v1/neural-gated-smoke.json")
    if "topic-overlap-0.08" not in nli_smoke.get("model", ""):
        raise AssertionError("Recorded NLI smoke does not include the topicality gate")
    if not any(s.get("citations") for s in nli_smoke.get("statements", [])):
        raise AssertionError("Recorded NLI smoke has no cited FEVER evidence")

    checks = {
        "tasks": [task["id"] for task in acceptance_tasks],
        "variants": list(VARIANTS),
        "repeats": evaluation["repeats"],
        "trace_count": trace_count,
        "exact_citation_spans_checked": citation_count,
        "citation_errors": [],
        "tuning_split": sorted({task["split"] for task in dev_tasks}),
        "tuning_trials": len(tuning["trials"]),
        "review_packet_rows": len(packet),
        "adjudication_label_source": adjudication["label_source"],
        "offline_live_snapshot_pages": len(live_snapshot.pages),
        "offline_live_replay_citations": sum(
            len(s.get("citations", [])) for s in replay["statements"]
        ),
        "recorded_live_requests": live_audit["request_count"],
        "nli_model": nli_smoke["model"],
        "nli_citations": sum(
            len(s.get("citations", [])) for s in nli_smoke["statements"]
        ),
        "benchmark_task_counts": {
            name: item["expected_tasks_and_gold_rows"]
            for name, item in audit["tracks"].items()
        },
        "live_snapshot_sha256": live_audit["snapshot_sha256"],
        "numeric_targets": evaluation["targets"],
    }
    write(OUT / "checks.json", checks)
    (OUT / "README.md").write_text(
        make_report(evaluation, citation_count, audit, checks), encoding="utf-8"
    )
    print(
        "Acceptance demo passed: "
        f"{trace_count} traces, {citation_count} exact citation spans, "
        f"{len(packet)} blind-review rows, "
        f"coverage +{evaluation['targets']['aspect_coverage']['gain']:.3f}, "
        f"unsupported reduction "
        f"{evaluation['targets']['unsupported_claim_rate']['gain']:.1%}."
    )


if __name__ == "__main__":
    main()
