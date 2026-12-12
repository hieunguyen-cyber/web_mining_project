"""Synthesize reports from saved runs and audit their citations (same text generator
and the same stance model for every policy).

    python -I scripts/synthesis_eval.py --runs runs/v2/fixture-v2-test --nli-model DIR \
        [--llm-model DIR] [--name extractive]
"""

import argparse
import sys
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.common import read, write, write_text  # noqa: E402
from ampwm.language import LexicalNLI, TransformerNLI  # noqa: E402
from ampwm.synthesis import (  # noqa: E402
    CachedSynthesizer,
    ExtractiveSynthesizer,
    LLMSynthesizer,
    audit,
    audit_clauses,
)

POLICIES = ["ampwm", "hybrid", "multiquery", "storm", "graphrag", "confidence"]
METRICS = [
    "sentences",
    "citation_recall",
    "citation_precision",
    "clause_citation_recall",
    "clause_citation_precision",
    "clause_meta_clause_share",
    "clause_meta_only_sentences",
]


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--runs", type=Path, required=True)
    p.add_argument("--nli-model")
    p.add_argument("--llm-model")
    p.add_argument("--cache", type=Path, help="Reports cached by prompt id")
    p.add_argument("--cache-version", default="cached")
    p.add_argument("--device")
    p.add_argument("--name", default=None)
    a = p.parse_args(argv)
    nli = TransformerNLI(a.nli_model, device=a.device) if a.nli_model else LexicalNLI()
    if a.cache:
        synth = CachedSynthesizer(a.cache, a.cache_version)
    elif a.llm_model:
        synth = LLMSynthesizer(
            a.llm_model, a.device, cache=ROOT / "runs" / "llm-cache.json"
        )
    else:
        synth = ExtractiveSynthesizer()
    name = a.name or synth.version.split("/")[0]
    out = ROOT / "results" / "v2" / f"{a.runs.name}-synthesis-{name}"
    rows = []
    for task_dir in sorted(d for d in a.runs.iterdir() if d.is_dir()):
        for policy in POLICIES:
            path = task_dir / f"{policy}.json"
            if not path.exists():
                continue
            result = read(path)
            text, table = synth(result)
            row = dict(task=task_dir.name, policy=policy, **audit(text, table, nli))
            row.update(
                {f"clause_{k}": v for k, v in audit_clauses(text, table, nli).items()}
            )
            rows.append(row)
            write_text(out / "reports" / task_dir.name / f"{policy}.md", text + "\n")
    summary = {}
    for policy in POLICIES:
        mine = [r for r in rows if r["policy"] == policy]
        summary[policy] = {
            m: mean(r[m] for r in mine if r[m] is not None)
            if any(r[m] is not None for r in mine)
            else None
            for m in METRICS
        }
        summary[policy]["reports"] = len(mine)
    write(
        out / "summary.json",
        {
            "synthesizer": synth.version,
            "nli": nli.version,
            "summary": summary,
            "rows": rows,
        },
    )
    lines = [
        f"Synthesizer `{synth.version}`, audit model `{nli.version}`.",
        "",
        "| Policy | Reports | " + " | ".join(METRICS) + " |",
        "|---|---:|" + "---:|" * len(METRICS),
    ]
    for policy, s in summary.items():
        lines.append(
            f"| {policy} | {s['reports']} | "
            + " | ".join("—" if s[m] is None else f"{s[m]:.3f}" for m in METRICS)
            + " |"
        )
    write_text(out / "summary.md", "\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
