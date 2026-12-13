"""Command line entry points for snapshots, research, experiments and audit."""

import argparse
from pathlib import Path

from .benchmarks import averitec_snapshot, convert, wiki_snapshot
from .common import read, uid, write, write_text
from .data import Snapshot
from .engine import ABLATIONS, SYSTEMS, Budget, report, run
from .evaluation import VARIANTS, adjudicate, blind_packet, evaluate, tune
from .backends import load_embedder
from .language import TransformerNLI
from .retrieval import Index


def parser():
    p = argparse.ArgumentParser(prog="ampwm")
    sub = p.add_subparsers(dest="command", required=True)

    def command(name, help):
        s = sub.add_parser(name, help=help)
        s.add_argument("--out", type=Path, required=True)
        return s

    cap = command("capture", "Build or reuse a permitted web snapshot")
    cap.add_argument("--manifest", required=True)
    cap.add_argument("--refresh", action="store_true")
    imp = command("import", "Normalize an official benchmark split")
    imp.add_argument("track", choices=["averitec", "fever", "deepresearch"])
    imp.add_argument("--input", required=True)
    imp.add_argument("--split", required=True, choices=["train", "dev", "test"])
    sources = imp.add_mutually_exclusive_group()
    sources.add_argument("--wiki", nargs="+")
    sources.add_argument(
        "--store", nargs="+", help="AVeriTeC knowledge-store JSONL files"
    )
    imp.add_argument("--captured")
    for name in ("run", "evaluate", "tune"):
        s = command(
            name,
            {
                "run": "Research one question",
                "evaluate": "Run matched comparisons",
                "tune": "Tune using development judgements",
            }[name],
        )
        if name == "run":
            provider = s.add_mutually_exclusive_group(required=True)
            provider.add_argument("--snapshot")
            provider.add_argument("--live", help="Permitted live search manifest")
        else:
            s.add_argument("--snapshot", required=True)
        s.add_argument("--config")
        s.add_argument("--nli-model", help="Local 3-way NLI checkpoint directory")
        s.add_argument("--nli-temperature", type=float, default=1.0)
        s.add_argument("--nli-threshold", type=float, default=0.5)
        s.add_argument(
            "--embedder", help="Local embedding checkpoint (default: LSA)"
        )
        s.add_argument("--blend-lsa", action="store_true", help="Mix local vectors with LSA")
        s.add_argument("--evidence-prior", help="Optional AMP-WM snippet model JSON")
        s.add_argument("--device", help="cpu or cuda (default: cuda when available)")
        if name == "run":
            source = s.add_mutually_exclusive_group(required=True)
            source.add_argument("--question")
            source.add_argument("--task", help="One task object or a task array")
            s.add_argument("--id", help="ID in a multi-task file")
            s.add_argument("--system", choices=SYSTEMS, default="ampwm")
            s.add_argument(
                "--without", choices=sorted(ABLATIONS), nargs="+", default=[]
            )
            s.add_argument(
                "--oracle-perspectives",
                action="store_true",
                help="Give the planner the task's rubric lenses (oracle condition)",
            )
        else:
            s.add_argument("--tasks", required=True)
            s.add_argument("--gold", required=True)
        if name == "evaluate":
            s.add_argument("--variants", choices=list(VARIANTS), nargs="+")
            s.add_argument(
                "--rubric",
                help="Rubric file (task id -> lenses); read only by oracle variants",
            )
            s.add_argument("--repeats", type=int, default=1)
            s.add_argument("--k", type=int, default=10)
        if name == "tune":
            s.add_argument("--grid", required=True)
    blind = command(
        "blind", "Create a stratified blind review packet and private answer key"
    )
    blind.add_argument("runs", nargs="+")
    blind.add_argument(
        "--rubric-tasks", help="Preregistered task file with shared perspective rubrics"
    )
    blind.add_argument("--per-stratum", type=int, default=5)
    adj = command("adjudicate", "Measure agreement and merge adjudicated disagreements")
    for field in ("first", "second", "resolutions"):
        adj.add_argument("--" + field, required=True)
    return p


def execute(a):
    out = a.out
    if a.command == "capture":
        from .acquisition import capture

        target = out / "snapshot.json"
        cache = Snapshot.load(target) if target.exists() else None
        snap, log = capture(read(a.manifest), cache, a.refresh)
        write(out / "capture-log.json", log)
        if any(r["state"] == "error" for r in log):
            snap.save(out / "partial-snapshot.json")
            raise ValueError(
                "Capture incomplete. Inspect capture-log.json and partial-snapshot.json"
            )
        if cache:
            cache.archive(out)
        snap.archive(out)
        snap.save(target)
    elif a.command == "import":
        lookup = None
        if a.wiki:
            if a.track != "fever" or not a.captured:
                raise ValueError("--wiki requires FEVER and --captured with a timezone")
            snap, lookup = wiki_snapshot(a.wiki, a.captured)
            snap.save(out / "snapshot.json")
        if a.store:
            if a.track != "averitec" or not a.captured:
                raise ValueError(
                    "--store requires AVeriTeC and --captured with a timezone"
                )
            averitec_snapshot(a.store, a.captured).save(out / "snapshot.json")
        tasks, gold = convert(a.track, a.input, a.split, lookup)
        write(out / "tasks.json", tasks)
        write(out / "gold.json", gold)
    elif a.command in {"run", "evaluate", "tune"}:
        if getattr(a, "live", None):
            if a.blend_lsa or a.evidence_prior:
                raise ValueError("--blend-lsa and --evidence-prior require a snapshot")
            from .live import live_provider

            index = live_provider(read(a.live))
        else:
            embedder = load_embedder(a.embedder, a.device, blend_lsa=a.blend_lsa)
            index = Index(Snapshot.load(a.snapshot), embedder, evidence_prior=a.evidence_prior)
        budget = Budget(**read(a.config)) if a.config else Budget()
        nli = (
            TransformerNLI(
                a.nli_model,
                threshold=a.nli_threshold,
                temperature=a.nli_temperature,
                device=a.device,
            )
            if a.nli_model
            else None
        )
        if a.command == "run":
            task = read(a.task) if a.task else {"question": a.question}
            if isinstance(task, list):
                matches = [t for t in task if not a.id or t["id"] == a.id]
                if len(matches) != 1:
                    raise ValueError("Select one task with --id")
                task = matches[0]
            try:
                result = run(
                    task,
                    index,
                    budget,
                    a.system,
                    a.without,
                    nli,
                    oracle=a.oracle_perspectives,
                )
            except (ValueError, OSError) as exc:
                if getattr(a, "live", None):
                    index.snapshot.archive(out)
                    write(
                        out / "acquisition.json",
                        {
                            "requests": index.collector.requests,
                            "log": index.log,
                            "error": str(exc),
                        },
                    )
                raise
            if getattr(a, "live", None):
                index.snapshot.archive(out)
                index.snapshot.save(out / "snapshot.json")
                write(
                    out / "acquisition.json",
                    {"requests": index.collector.requests, "log": index.log},
                )
            write(out / "run.json", result)
            write_text(out / "report.md", report(result))
            if (
                getattr(a, "live", None)
                and not index.snapshot.pages
                and any("error" in r for r in index.log)
            ):
                raise ValueError(
                    "Live acquisition failed. See acquisition.json for source-level errors."
                )
        elif a.command == "evaluate":
            tasks = read(a.tasks)
            dr_ids = {
                t["id"]: t["id"].rsplit("/", 1)[-1]
                for t in tasks
                if t.get("track") == "deepresearch"
            }
            dr_reports = {}

            def save(t, v, r, result):
                path = out / "runs" / uid("task", t).split(":")[1] / v / str(r)
                write(path / "run.json", result)
                article = report(result)
                write_text(path / "report.md", article)
                if t in dr_ids and r == 0:
                    import json

                    identifier = dr_ids[t]
                    dr_reports.setdefault(v, []).append(
                        json.dumps(
                            {
                                "id": int(identifier)
                                if identifier.isdigit()
                                else identifier,
                                "prompt": result["question"],
                                "article": article,
                            },
                            ensure_ascii=False,
                        )
                    )

            result = evaluate(
                tasks,
                read(a.gold),
                index,
                budget,
                variants=a.variants,
                repeats=a.repeats,
                k=a.k,
                nli=nli,
                save_run=save,
                rubrics=read(a.rubric) if a.rubric else None,
            )
            for v, rows in dr_reports.items():
                write_text(
                    out / "deepresearch" / (v + ".jsonl"), "\n".join(rows) + "\n"
                )
            write(out / "evaluation.json", result)
            headers = [
                "aspect_coverage",
                "grounded_accuracy",
                "citation_precision_soft",
                "stance_f1_soft",
                "unsupported_claim_rate",
                "cluster_bcubed_f1",
                "recall_at_k",
                "search_calls",
                "pages_fetched",
                "wasted_pages",
                "latency_seconds",
            ]
            lines = [
                "| Policy | " + " | ".join(headers) + " |",
                "|---|" + "---:|" * len(headers),
            ]
            for name, metrics in result["summary"].items():
                values = [f"{metrics[m]:.4f}" if m in metrics else "—" for m in headers]
                lines.append("| " + name + " | " + " | ".join(values) + " |")
            write_text(out / "comparison.md", "\n".join(lines) + "\n")
        else:
            write(
                out / "tuning.json",
                tune(read(a.tasks), read(a.gold), index, budget, read(a.grid), nli),
            )
    elif a.command == "blind":
        rubrics = (
            {t["id"]: t["perspectives"] for t in read(a.rubric_tasks)}
            if a.rubric_tasks
            else None
        )
        packet, key = blind_packet(
            [read(f) for f in a.runs], a.per_stratum, rubrics=rubrics
        )
        write(out / "reviewer.json", packet)
        write(out / "private-key.json", key)
    else:
        write(
            out / "adjudicated.json",
            adjudicate(read(a.first), read(a.second), read(a.resolutions)),
        )


def main(argv=None):
    p = parser()
    args = p.parse_args(argv)
    try:
        execute(args)
    except (ValueError, KeyError, OSError) as exc:
        p.exit(2, f"ampwm: {exc}\n")
    print(f"AMP-WM {args.command}: {args.out}")


if __name__ == "__main__":
    main()
