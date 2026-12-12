"""Hand report prompts to an external writer (e.g. Claude Haiku agents) and collect them.

    python scripts/llm_batches.py export --runs runs/v2/fixture-v2-test --batches 6
    python scripts/llm_batches.py collect --out results/v2/llm/haiku-reports.json

`export` writes runs/v2/llm/batch-NN.txt. Prompts carry only the question and the
evidence, identified by a hash; identical prompts from different policies are sent
once, and the order is shuffled so the writer cannot tell which policy produced a
prompt. The writer answers in runs/v2/llm/out-NN.txt with one block per prompt:

    === REPORT <id> ===
    <report text>

`collect` checks that every prompt has exactly one report and writes the cache that
`scripts/synthesis_eval.py --cache` reads.
"""

import argparse
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.common import read, write, write_text  # noqa: E402
from ampwm.synthesis import build_prompt, prompt_id  # noqa: E402

POLICIES = ["ampwm", "hybrid", "multiquery", "storm", "graphrag", "confidence"]
WORK = ROOT / "runs" / "v2" / "llm"
BLOCK = re.compile(r"^=== REPORT ([0-9a-f]{16}) ===[ \t]*$", re.M)


def export(runs, batches, seed):
    prompts, index = {}, {}
    for task_dir in sorted(d for d in runs.iterdir() if d.is_dir()):
        for policy in POLICIES:
            path = task_dir / f"{policy}.json"
            if not path.exists():
                continue
            text, _ = build_prompt(read(path))
            key = prompt_id(text)
            prompts[key] = text
            index.setdefault(task_dir.name, {})[policy] = key
    order = sorted(prompts)
    random.Random(seed).shuffle(order)
    WORK.mkdir(parents=True, exist_ok=True)
    for n in range(batches):
        chunk = order[n::batches]
        body = "".join(f"=== PROMPT {key} ===\n{prompts[key]}\n\n" for key in chunk)
        write_text(WORK / f"batch-{n + 1:02d}.txt", body)
    write(WORK / "index.json", {"prompts": len(prompts), "index": index})
    print(f"{len(prompts)} unique prompts from {sum(map(len, index.values()))} runs")


def collect(out):
    index = read(WORK / "index.json")["index"]
    expected = {key for policies in index.values() for key in policies.values()}
    reports, duplicates = {}, []
    for path in sorted(WORK.glob("out-*.txt")):
        text = path.read_text(encoding="utf-8")
        marks = list(BLOCK.finditer(text))
        for m, nxt in zip(marks, marks[1:] + [None]):
            body = text[m.end() : nxt.start() if nxt else len(text)].strip()
            if m.group(1) in reports:
                duplicates.append(m.group(1))
            reports[m.group(1)] = body
    missing = sorted(expected - set(reports))
    extra = sorted(set(reports) - expected)
    empty = sorted(k for k, v in reports.items() if not v)
    print(
        f"{len(reports)} reports; missing {len(missing)}, unknown {len(extra)}, "
        f"duplicate {len(duplicates)}, empty {len(empty)}"
    )
    if missing:
        write_text(WORK / "missing.txt", "\n".join(missing) + "\n")
    write(out, {k: reports[k] for k in sorted(expected & set(reports))})
    return missing


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="command", required=True)
    e = sub.add_parser("export")
    e.add_argument(
        "--runs", type=Path, default=ROOT / "runs" / "v2" / "fixture-v2-test"
    )
    e.add_argument("--batches", type=int, default=6)
    e.add_argument("--seed", type=int, default=31)
    c = sub.add_parser("collect")
    c.add_argument(
        "--out",
        type=Path,
        default=ROOT / "results" / "v2" / "llm" / "haiku-reports.json",
    )
    a = p.parse_args(argv)
    if a.command == "export":
        export(a.runs, a.batches, a.seed)
    else:
        sys.exit(1 if collect(a.out) else 0)


if __name__ == "__main__":
    main()
