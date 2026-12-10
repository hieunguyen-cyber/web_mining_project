"""Make a bounded FEVER diagnostic from the official archive prefix and dev split."""

import argparse
import json
import struct
import zlib
from pathlib import Path
from ampwm.benchmarks import rows, convert, wiki_snapshot
from ampwm.common import write, write_text


def build(prefix, dev, out, captured):
    raw = Path(prefix).read_bytes()
    name = b"wiki-pages/wiki-025.jsonl"
    header = raw.index(name) - 30
    if raw[header : header + 4] != b"PK\x03\x04":
        raise ValueError("Unexpected FEVER archive layout")
    n, extra = struct.unpack_from("<HH", raw, header + 26)
    text = zlib.decompressobj(-15).decompress(raw[header + 30 + n + extra :])
    docs = [json.loads(line) for line in text.split(b"\n")[:-1]]
    docs = [row for row in docs if row["id"] and row["lines"]]
    titles = {row["id"] for row in docs}
    tasks = []
    for row in rows(dev):
        evidence = [e[2] for group in row["evidence"] for e in group if e[2]]
        if evidence and all(title in titles for title in evidence):
            tasks.append(row)
            if len(tasks) == 12:
                break
    if not tasks:
        raise ValueError("No complete evidence sets in archive prefix")
    gold_titles = {e[2] for t in tasks for group in t["evidence"] for e in group}
    docs = [d for i, d in enumerate(docs) if i < 400 or d["id"] in gold_titles]
    for filename, data in [("wiki.jsonl", docs), ("dev.jsonl", tasks)]:
        write_text(out / filename, "".join(json.dumps(r) + "\n" for r in data))
    snapshot, lookup = wiki_snapshot([out / "wiki.jsonl"], captured)
    snapshot.save(out / "snapshot.json")
    inputs, gold = convert("fever", out / "dev.jsonl", "dev", lookup)
    write(out / "tasks.json", inputs)
    write(out / "gold.json", gold)
    print(
        f"{len(inputs)} official dev claims, {len(snapshot.pages)} Wikipedia documents"
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("prefix", type=Path)
    p.add_argument("dev", type=Path)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--captured", required=True)
    a = p.parse_args()
    build(a.prefix, a.dev, a.out, a.captured)
