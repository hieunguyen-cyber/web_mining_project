"""Build bounded FEVER and AVeriTeC benchmark slices with HTTP range reads.

Only the archive members that are needed are downloaded (zip central directory plus
selected members), never the full dumps. Downloaded files are data: they are parsed
as JSON and never executed. Keep them in their own directory (--data).

    python -I scripts/fetch_benchmarks.py fever --data DIR --out runs/benchmarks/fever300
    python -I scripts/fetch_benchmarks.py averitec --data DIR --out runs/benchmarks/averitec100
    python -I scripts/fetch_benchmarks.py averitec --split train --data DIR \
        --out runs/benchmarks/averitec-tune100   # tuning slice from the train split
    python -I scripts/fetch_benchmarks.py perspectrum --data DIR --out runs/benchmarks/perspectrum

Selection is seeded; the manifest (claim ids, page ids, sizes, SHA-256 digests) is
written next to the outputs so the slice can be rebuilt and checked.
"""

import argparse
import hashlib
import io
import json
import math
import random
import re
import sys
import time
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.benchmarks import (  # noqa: E402
    averitec_snapshot,
    convert,
    perspectrum_benchmark,
    rows,
    wiki_snapshot,
)
from ampwm.common import read, terms, write, write_text  # noqa: E402

AGENT = "ampwm-benchmark-fetch/0.2"
FEVER_DEV = "https://fever.ai/download/fever/shared_task_dev.jsonl"
FEVER_WIKI = "https://fever.ai/download/fever/wiki-pages.zip"
AVERITEC_DEV = "https://raw.githubusercontent.com/MichSchli/AVeriTeC/main/data/dev.json"
AVERITEC_STORE = (
    "https://huggingface.co/chenxwh/AVeriTeC/resolve/main/data_store/"
    "knowledge_store/dev_knowledge_store.zip"
)
# Tuning slices come from the published train split: claims 0-999 live in the first
# of three train archives, so only that archive is read.
AVERITEC_TRAIN = (
    "https://raw.githubusercontent.com/MichSchli/AVeriTeC/main/data/train.json"
)
AVERITEC_TRAIN_STORE = (
    "https://huggingface.co/chenxwh/AVeriTeC/resolve/main/data_store/"
    "knowledge_store/train/train_0_999.zip"
)
PERSPECTRUM_COMMIT = "b42c27b85f20f2a35c0a0895698fa242ccf160ab"
PERSPECTRUM = (
    "https://raw.githubusercontent.com/CogComp/perspectrum/"
    + PERSPECTRUM_COMMIT
    + "/data/dataset/"
)
PERSPECTRUM_FILES = (
    "perspectrum_with_answers_v1.0.json",
    "perspective_pool_v1.0.json",
    "evidence_pool_v1.0.json",
    "dataset_split_v1.0.json",
    "license.txt",
)
CAPTURED = "2026-12-12T00:00:00Z"


class RangeFile(io.RawIOBase):
    """A read-only, seekable view of a remote file using HTTP Range requests."""

    def __init__(self, url, block=1 << 20):
        super().__init__()
        self.block, self.pos, self.cache, self.fetched = block, 0, {}, 0
        request = urllib.request.Request(
            url, headers={"User-Agent": AGENT, "Range": "bytes=0-0"}
        )
        self.origin = url
        with urllib.request.urlopen(request, timeout=60) as response:
            if response.status != 206:
                raise ValueError(f"Server does not support range requests: {url}")
            self.url = response.geturl()
            self.size = int(response.headers["Content-Range"].rsplit("/", 1)[1])

    def _resolve(self):
        """Follow the redirect again (signed CDN URLs expire during long reads)."""
        request = urllib.request.Request(
            self.origin, headers={"User-Agent": AGENT, "Range": "bytes=0-0"}
        )
        with urllib.request.urlopen(request, timeout=60) as response:
            self.url = response.geturl()

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = {0: offset, 1: self.pos + offset, 2: self.size + offset}[whence]
        return self.pos

    def _block(self, number):
        if number not in self.cache:
            start = number * self.block
            end = min(self.size, start + self.block) - 1
            for attempt in range(5):
                try:
                    request = urllib.request.Request(
                        self.url,
                        headers={"User-Agent": AGENT, "Range": f"bytes={start}-{end}"},
                    )
                    with urllib.request.urlopen(request, timeout=120) as response:
                        data = response.read()
                    if len(data) != end - start + 1:
                        raise ValueError("Short range response")
                    break
                except (OSError, ValueError):
                    if attempt == 4:
                        raise
                    time.sleep(2**attempt)
                    self._resolve()
            self.fetched += len(data)
            if len(self.cache) > 256:
                self.cache.pop(next(iter(self.cache)))
            self.cache[number] = data
        return self.cache[number]

    def readinto(self, buffer):
        if self.pos >= self.size:
            return 0
        n = min(len(buffer), self.size - self.pos)
        out, pos = bytearray(), self.pos
        while len(out) < n:
            block = self._block(pos // self.block)
            offset = pos % self.block
            chunk = block[offset : offset + n - len(out)]
            out += chunk
            pos += len(chunk)
        buffer[:n] = out
        self.pos += n
        return n


def download(url, path):
    if path.exists():
        return path
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=120) as response:
        data = response.read()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def bm25_top(query_terms, docs, df, n_docs, avg, k=20, k1=1.2, b=0.75):
    scores = []
    for doc_id, counts, length in docs:
        s = 0.0
        for t in query_terms:
            f = counts.get(t)
            if f:
                idf = math.log(1 + (n_docs - df[t] + 0.5) / (df[t] + 0.5))
                s += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * length / avg))
        if s > 0:
            scores.append((s, doc_id))
    scores.sort(reverse=True)
    return [d for _, d in scores[:k]]


# ---------------------------------------------------------------------- FEVER
def fever(data, out, seed, shards, per_label, distractors, reuse=None):
    """`reuse` names the manifest of an earlier slice: its shards are read from
    `data` (no download) and its claims are excluded, giving a disjoint slice."""
    data.mkdir(parents=True, exist_ok=True)
    dev = download(FEVER_DEV, data / "shared_task_dev.jsonl")
    rng = random.Random(seed)
    excluded = set()
    if reuse:
        earlier = read(reuse)
        chosen = earlier["source"]["shards"]
        excluded = set(earlier["claim_ids"])
        remote = archive = None
    else:
        remote = RangeFile(FEVER_WIKI)
        archive = zipfile.ZipFile(remote)
        members = sorted(
            n
            for n in archive.namelist()
            if n.startswith("wiki-pages/") and n.endswith(".jsonl")
        )
        chosen = sorted(rng.sample(members, shards))
    pages = {}
    for name in chosen:
        local = data / Path(name).name
        if not local.exists():
            local.write_bytes(archive.read(name))
        for row in rows(local):
            if row["id"] and row["lines"]:
                pages[row["id"]] = row
    fetched = remote.fetched if remote else 0
    print(
        f"FEVER: {len(pages)} pages from {len(chosen)} shards, {fetched} bytes fetched"
    )
    claims = [r for r in rows(dev) if r["id"] not in excluded]
    titles = set(pages)
    by_label = {"SUPPORTS": [], "REFUTES": [], "NOT ENOUGH INFO": []}
    lowered = {t.replace("_", " ").casefold(): t for t in titles if len(t) >= 4}
    for row in claims:
        if row["label"] == "NOT ENOUGH INFO":
            # Keep NEI claims whose topic page exists, so retrieval has something
            # plausible to find and the right answer is still "insufficient".
            words = re.findall(r"[\w'-]+", row["claim"])
            hit = next(
                (
                    lowered[" ".join(words[:n]).casefold()]
                    for n in range(min(6, len(words)), 0, -1)
                    if " ".join(words[:n]).casefold() in lowered
                ),
                None,
            )
            if hit:
                by_label["NOT ENOUGH INFO"].append((row, [hit]))
            continue
        needed = {e[2] for group in row["evidence"] for e in group if e[2]}
        if needed and needed <= titles:
            by_label[row["label"]].append((row, sorted(needed)))
    selected = []
    for label, items in by_label.items():
        if len(items) < per_label:
            raise ValueError(f"Only {len(items)} {label} claims have complete evidence")
        selected += rng.sample(items, per_label)
    selected.sort(key=lambda x: x[0]["id"])
    # Distractors: BM25 over title and first lines of every page in the shards.
    docs, df = [], Counter()
    for title, row in pages.items():
        text = (
            title.replace("_", " ")
            + " "
            + " ".join(
                line.split("\t")[1]
                for line in row["lines"].splitlines()[:6]
                if "\t" in line
            )
        )
        counts = Counter(terms(text))
        docs.append((title, counts, sum(counts.values())))
        df.update(counts.keys())
    avg = sum(d[2] for d in docs) / len(docs)
    keep = set()
    for row, needed in selected:
        keep.update(needed)
        keep.update(
            bm25_top(set(terms(row["claim"])), docs, df, len(docs), avg, distractors)
        )
    out.mkdir(parents=True, exist_ok=True)
    write_text(
        out / "wiki.jsonl", "".join(json.dumps(pages[t]) + "\n" for t in sorted(keep))
    )
    write_text(out / "dev.jsonl", "".join(json.dumps(r) + "\n" for r, _ in selected))
    snapshot, lookup = wiki_snapshot([out / "wiki.jsonl"], CAPTURED)
    snapshot.save(out / "snapshot.json")
    tasks, gold = convert("fever", out / "dev.jsonl", "dev", lookup)
    write(out / "tasks.json", tasks)
    write(out / "gold.json", gold)
    manifest = {
        "source": {"dev": FEVER_DEV, "wiki": FEVER_WIKI, "shards": chosen},
        "seed": seed,
        "bytes_fetched": fetched,
        "excluded_from": str(reuse) if reuse else None,
        "claims": {lbl: per_label for lbl in by_label},
        "claim_ids": [r["id"] for r, _ in selected],
        "pages": len(snapshot.pages),
        "sha256": {
            n: sha256(out / n) for n in ["dev.jsonl", "wiki.jsonl", "snapshot.json"]
        },
        "dev_sha256": sha256(dev),
    }
    write(out / "manifest.json", manifest)
    print(json.dumps({k: v for k, v in manifest.items() if k != "claim_ids"}, indent=1))


# ------------------------------------------------------------------- AVeriTeC
AVERITEC_DEV_SHA256 = "499793726b4a5406780928a3d9dedc48d6dd53de778f22437d129cacdb08e300"
MAX_LINES = 400


def _bm25_rank(claim_terms, docs, k):
    counts = [Counter(terms(" ".join(d["url2text"][:40]))) for d in docs]
    df = Counter(t for c in counts for t in c)
    avg = sum(sum(c.values()) for c in counts) / max(1, len(counts))
    stats = [(n, c, sum(c.values())) for n, c in enumerate(counts)]
    return bm25_top(claim_terms, stats, df, len(docs), avg, k)


def averitec(data, out, seed, claims, pool, split="dev"):
    """Two settings over the same claims: `gold` keeps the store's gold-typed pages
    (the official setting), `open` removes them. Each claim contributes its top
    `pool` BM25 pages (ranked by claim text over the first 40 lines); all claims'
    pages form one shared corpus, so other claims' pages act as distractors.
    `split="train"` builds a tuning slice from the train split with the same recipe."""
    data.mkdir(parents=True, exist_ok=True)
    if split == "dev":
        source, store_url = AVERITEC_DEV, AVERITEC_STORE
        dev = download(source, data / "averitec_dev.json")
        if sha256(dev) != AVERITEC_DEV_SHA256:
            raise ValueError("AVeriTeC dev.json does not match the recorded digest")
    elif split == "train":
        source, store_url = AVERITEC_TRAIN, AVERITEC_TRAIN_STORE
        dev = download(source, data / "averitec_train.json")
    else:
        raise ValueError("AVeriTeC slices come from the dev or train split")
    remote = RangeFile(store_url)
    archive = zipfile.ZipFile(remote)
    names = {n.rsplit("/", 1)[-1]: n for n in archive.namelist() if n.endswith(".json")}
    rows_ = list(rows(dev))
    rng = random.Random(seed)
    by_label = {}
    for index, row in enumerate(rows_):
        if f"{index}.json" in names:
            by_label.setdefault(row["label"], []).append(index)
    labels = sorted(by_label)
    quota = {lbl: claims // len(labels) for lbl in labels}
    for lbl in sorted(labels, key=lambda x: -len(by_label[x]))[
        : claims - sum(quota.values())
    ]:
        quota[lbl] += 1
    chosen = sorted(
        i
        for lbl in labels
        for i in rng.sample(by_label[lbl], min(quota[lbl], len(by_label[lbl])))
    )
    stores = {}
    for count, index in enumerate(chosen, 1):
        # Members are tens of MB; keep the gold-typed pages and the top `pool` pages
        # of each setting, with the selection recorded on each kept page.
        local = data / "store" / f"{index}.reduced.jsonl"
        if not local.exists():
            raw = archive.read(names[f"{index}.json"])
            docs = []
            # Split on newline bytes only: str.splitlines() would also break on
            # U+2028 and similar characters that JSON strings may hold unescaped.
            for line in raw.split(b"\n"):
                if line.strip():
                    d = json.loads(line)
                    text = [t for t in d.get("url2text") or [] if isinstance(t, str)]
                    if text and d.get("url"):
                        docs.append(
                            dict(
                                url=d["url"],
                                url2text=text[:MAX_LINES],
                                type=d.get("type"),
                            )
                        )
            claim_terms = set(terms(rows_[index]["claim"]))
            top_all = set(_bm25_rank(claim_terms, docs, pool))
            open_docs = [n for n, d in enumerate(docs) if d["type"] != "gold"]
            top_open = {
                open_docs[n]
                for n in _bm25_rank(claim_terms, [docs[m] for m in open_docs], pool)
            }
            reduced = [
                dict(
                    d,
                    in_gold_setting=n in top_all or d["type"] == "gold",
                    in_open_setting=n in top_open,
                )
                for n, d in enumerate(docs)
                if n in top_all or n in top_open or d["type"] == "gold"
            ]
            local.parent.mkdir(parents=True, exist_ok=True)
            write_text(local, "".join(json.dumps(r) + "\n" for r in reduced))
            print(
                f"[{count}/{len(chosen)}] claim {index}: {len(docs)} pages -> {len(reduced)} kept; "
                f"{remote.fetched / 1e6:.0f} MB fetched",
                flush=True,
            )
        stores[index] = list(rows(local))
    print(f"AVeriTeC: {len(chosen)} claims, {remote.fetched} bytes fetched")
    for setting in ("gold", "open"):
        target = out.parent / f"{out.name}-{setting}"
        target.mkdir(parents=True, exist_ok=True)
        kept, in_pool = [], 0
        for index in chosen:
            subset = [d for d in stores[index] if d[f"in_{setting}_setting"]]
            gold_urls = {
                a.get("source_url")
                for q in rows_[index].get("questions", [])
                for a in q.get("answers", [])
            }
            in_pool += any(d["url"] in gold_urls for d in subset)
            kept.extend({"url": d["url"], "url2text": d["url2text"]} for d in subset)
        write_text(target / "store.jsonl", "".join(json.dumps(r) + "\n" for r in kept))
        snapshot = averitec_snapshot([target / "store.jsonl"], CAPTURED)
        snapshot.save(target / "snapshot.json")
        subset_rows = [dict(rows_[i], id=i) for i in chosen]
        write_text(
            target / f"{split}.jsonl",
            "".join(json.dumps(r) + "\n" for r in subset_rows),
        )
        tasks, gold = convert("averitec", target / f"{split}.jsonl", split)
        write(target / "tasks.json", tasks)
        write(target / "gold.json", gold)
        manifest = {
            "source": {split: source, "store": store_url},
            "split": split,
            "setting": setting,
            "seed": seed,
            "claims": len(chosen),
            "claim_indices": chosen,
            "labels": dict(Counter(rows_[i]["label"] for i in chosen)),
            "pool_per_claim": pool,
            "max_lines_per_page": MAX_LINES,
            "gold_url_in_pool_rate": in_pool / len(chosen),
            "pages": len(snapshot.pages),
            "bytes_fetched": remote.fetched,
            f"{split}_sha256": sha256(dev),
            "sha256": {n: sha256(target / n) for n in ["store.jsonl", "snapshot.json"]},
        }
        write(target / "manifest.json", manifest)
        print(
            json.dumps(
                {k: v for k, v in manifest.items() if k != "claim_indices"}, indent=1
            )
        )


# ---------------------------------------------------------------- Perspectrum
def perspectrum(data, out, min_clusters):
    """Dev and test slices of Perspectrum (CC BY-SA 4.0), pinned to one commit: every
    claim of the split with at least `min_clusters` evidenced perspective clusters."""
    data.mkdir(parents=True, exist_ok=True)
    files = {
        name: download(PERSPECTRUM + name, data / name) for name in PERSPECTRUM_FILES
    }
    claims = read(files["perspectrum_with_answers_v1.0.json"])
    perspectives = read(files["perspective_pool_v1.0.json"])
    evidence = read(files["evidence_pool_v1.0.json"])
    split_of = read(files["dataset_split_v1.0.json"])
    for split in ("dev", "test"):
        tasks, gold, rubric, snapshot = perspectrum_benchmark(
            claims, perspectives, evidence, split_of, split, CAPTURED, min_clusters
        )
        target = out.parent / f"{out.name}-{split}"
        target.mkdir(parents=True, exist_ok=True)
        snapshot.save(target / "snapshot.json")
        write(target / "tasks.json", tasks)
        write(target / "gold.json", gold)
        write(target / "rubric.json", rubric)
        statuses = Counter(s for g in gold.values() for s in g["claims"].values())
        manifest = {
            "source": PERSPECTRUM,
            "commit": PERSPECTRUM_COMMIT,
            "license": "CC BY-SA 4.0 (see license.txt in the source)",
            "split": split,
            "min_clusters": min_clusters,
            "claims": len(tasks),
            "clusters": sum(len(g["perspectives"]) for g in gold.values()),
            "gold_status": dict(statuses),
            "pages": len(snapshot.pages),
            "file_sha256": {name: sha256(path) for name, path in files.items()},
            "sha256": {
                n: sha256(target / n)
                for n in ["snapshot.json", "tasks.json", "gold.json", "rubric.json"]
            },
        }
        write(target / "manifest.json", manifest)
        print(json.dumps(manifest, indent=1))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("benchmark", choices=["fever", "averitec", "perspectrum"])
    p.add_argument(
        "--data", type=Path, required=True, help="Directory for downloaded files"
    )
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--seed", type=int, default=17)
    p.add_argument("--shards", type=int, default=6)
    p.add_argument("--per-label", type=int, default=100)
    p.add_argument("--distractors", type=int, default=20)
    p.add_argument("--claims", type=int, default=100)
    p.add_argument("--pool", type=int, default=30)
    p.add_argument(
        "--split",
        choices=["dev", "train"],
        default="dev",
        help="AVeriTeC: train builds a tuning slice from the train split",
    )
    p.add_argument(
        "--reuse", type=Path, help="FEVER: manifest of a slice to stay disjoint from"
    )
    p.add_argument(
        "--min-clusters",
        type=int,
        default=2,
        help="Perspectrum: evidenced perspective clusters a claim needs",
    )
    a = p.parse_args(argv)
    if a.benchmark == "fever":
        fever(a.data, a.out, a.seed, a.shards, a.per_label, a.distractors, a.reuse)
    elif a.benchmark == "perspectrum":
        perspectrum(a.data, a.out, a.min_clusters)
    else:
        averitec(a.data, a.out, a.seed, a.claims, a.pool, a.split)


if __name__ == "__main__":
    main()
