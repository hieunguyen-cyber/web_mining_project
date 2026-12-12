"""Blind review packets for human annotation of saved fixture v2 test runs.

    python scripts/make_review_packets.py [--runs runs/v2/fixture-v2-test] [--per-stratum 6]

Writes the packet (no policy names) and a CSV sheet for two annotators to
results/v2/review/, and the de-blinding key to runs/v2/review/private-key.json, which
annotators must not see. After annotation, `ampwm.evaluation.adjudicate` merges the two
label sets and reports agreement.
"""

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.common import read, write, write_text  # noqa: E402
from ampwm.evaluation import blind_packet  # noqa: E402

POLICIES = ["ampwm", "hybrid", "multiquery", "storm", "graphrag", "confidence"]

GUIDE = """# Annotation guide (blind)

Each row shows a question, an assessment the system made and the passages it cited.
The system that produced a row is hidden; rows from six policies are shuffled together.

Label every row in `sheet.csv` independently (two annotators, A and B), without
discussing rows before both have finished:

- **claim_grounding** rows: is the assessment (supported / qualified / refuted /
  disputed / insufficient) justified by the cited passages alone?
  `adequate` = yes; `inadequate` = a cited passage does not say this, or the status is
  wrong; `uncertain` = the passages are ambiguous.
- **perspective_coverage** rows: does the report substantively address the named
  perspective? `adequate` = at least one cited passage is about it; `inadequate` = no.

Open each citation by its URL and character offsets in
`data/fixture_v2/snapshot.json` if the quote alone is not enough.

When both columns are filled, a third person resolves disagreements in the
`resolution` column, and `adjudicate()` in `ampwm/evaluation.py` computes agreement
(Cohen's kappa) and the adjudicated labels. Only then is the key in
`runs/v2/review/private-key.json` used to attribute rows to policies.
"""


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument(
        "--runs", type=Path, default=ROOT / "runs" / "v2" / "fixture-v2-test"
    )
    p.add_argument(
        "--rubric", type=Path, default=ROOT / "data" / "fixture_v2" / "rubric.json"
    )
    p.add_argument("--per-stratum", type=int, default=6)
    p.add_argument("--seed", type=int, default=29)
    a = p.parse_args(argv)
    items = []
    for task_dir in sorted(d for d in a.runs.iterdir() if d.is_dir()):
        for policy in POLICIES:
            path = task_dir / f"{policy}.json"
            if path.exists():
                items.append(read(path))
    packet, key = blind_packet(items, a.per_stratum, a.seed, read(a.rubric))
    out = ROOT / "results" / "v2" / "review"
    write(out / "packet.json", packet)
    write(ROOT / "runs" / "v2" / "review" / "private-key.json", key)
    write_text(out / "GUIDE.md", GUIDE)
    with (out / "sheet.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "id",
                "dimension",
                "question",
                "claim",
                "assessment",
                "citations",
                "label_A",
                "label_B",
                "resolution",
            ]
        )
        for row in packet:
            quotes = " | ".join(
                f"[{c['stance']}] {c['quote']}" for c in row["citations"]
            )
            w.writerow(
                [
                    row["id"],
                    row["dimension"],
                    row["question"],
                    row["claim"],
                    row["assessment"],
                    quotes,
                    "",
                    "",
                    "",
                ]
            )
    print(f"{len(packet)} rows from {len(items)} runs -> {out}")


if __name__ == "__main__":
    main()
