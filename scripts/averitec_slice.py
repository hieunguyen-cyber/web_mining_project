"""Recreate the bounded non-gold retrieval pool from the official dev archive prefix."""

import argparse
import json
from pathlib import Path
import struct
import zlib

from ampwm.benchmarks import averitec_snapshot, convert
from ampwm.common import write, write_text


def build(prefix, split, out, captured):
    raw = prefix.read_bytes()
    member = b"output_dev/133.json"
    header = raw.index(member) - 30
    if raw[header : header + 4] != b"PK\x03\x04":
        raise ValueError("Unexpected archive layout")
    n, extra = struct.unpack_from("<HH", raw, header + 26)
    data = zlib.decompressobj(-15).decompress(raw[header + 30 + n + extra :])
    source_rows = [json.loads(line) for line in data.split(b"\n")[:-1]]
    pool = [r for r in source_rows if r["type"] != "gold"]
    dst = out / "store.jsonl"
    write_text(dst, "".join(json.dumps(r) + "\n" for r in pool))
    snap = averitec_snapshot([dst], captured)
    snap.save(out / "snapshot.json")
    tasks, gold = convert("averitec", split, "dev")
    chosen = [t for t in tasks if t["id"] == "averitec/dev/133"]
    if not chosen or not snap.pages:
        raise ValueError("Sample is incomplete")
    write(out / "tasks.json", chosen)
    write(out / "gold.json", {t["id"]: gold[t["id"]] for t in chosen})
    print(f"{len(chosen)} official dev claim, {len(snap.pages)} unique source pages")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("prefix", type=Path)
    p.add_argument("dev", type=Path)
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--captured", required=True)
    a = p.parse_args()
    build(a.prefix, a.dev, a.out, a.captured)
