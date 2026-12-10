"""Import published split files without exposing gold answers to retrieval."""

import json
from pathlib import Path
from urllib.parse import quote

from .common import url_key
from .data import Page, Snapshot


def rows(path):
    with Path(path).open(encoding="utf-8-sig") as f:
        ch = f.read(1)
        while ch and ch.isspace():
            ch = f.read(1)
        f.seek(0)
        if ch == "[":
            yield from json.load(f)
        else:
            yield from (json.loads(line) for line in f if line.strip())


def wiki_url(title):
    return "https://en.wikipedia.org/wiki/" + quote(
        title.replace(" ", "_"), safe="()_-"
    )


def wiki_snapshot(files, captured):
    pages, lookup = [], {}
    for file in files:
        for row in rows(file):
            title = row["id"]
            text, offset = [], 0
            for line in row["lines"].splitlines():
                fields = line.split("\t")
                if len(fields) < 2 or not fields[1].strip():
                    continue
                sentence = fields[1].strip()
                lookup[(title, int(fields[0]))] = (offset, offset + len(sentence))
                text.append(sentence)
                offset += len(sentence) + 1
            if text:
                pages.append(
                    Page(
                        wiki_url(title),
                        title.replace("_", " "),
                        "\n".join(text),
                        captured,
                        "Wikipedia",
                        license="Wikipedia attribution and applicable dump license",
                    )
                )
    return Snapshot(pages), lookup


def convert(track, path, split, lookup=None):
    if split not in {"train", "dev", "test"}:
        raise ValueError("Preserve the published train/dev/test split")
    tasks, gold = [], {}
    for pos, row in enumerate(rows(path)):
        identifier = f"{track}/{split}/{row.get('id', pos)}"
        task = {"id": identifier, "split": split, "track": track}
        g = {}
        if track == "deepresearch":
            task.update(
                question=row["prompt"],
                type="research",
                language=row.get("language"),
                topic=row.get("topic"),
            )
        elif track in {"averitec", "fever"}:
            task.update(question=row["claim"], type="verification")
            if "label" in row:
                g["verdict"] = row["label"]
            if track == "averitec":
                answers = [
                    a
                    for q in row.get("questions", [])
                    for a in q.get("answers", [])
                    if a.get("source_url")
                ]
                evidence = []
                for a in answers:
                    try:
                        url_key(a["source_url"])
                    except ValueError:
                        continue
                    evidence.append(
                        {
                            "url": a["source_url"],
                            "cached_url": a.get("cached_source_url"),
                        }
                    )
                if answers:
                    g["evidence"] = evidence
                g["questions"] = row.get("questions", [])
                task["claim_date"] = row.get("claim_date")
            else:
                groups, edges = [], []
                for group in row.get("evidence", []):
                    items = []
                    for _, _, title, line in group:
                        if title is None or line is None:
                            continue
                        item = {"url": wiki_url(title), "line": line}
                        if lookup and (title, line) in lookup:
                            item["start"], item["end"] = lookup[title, line]
                        items.append(item)
                    if items:
                        groups.append(items)
                        # A member of a multi-hop set need not entail the claim alone.
                        if (
                            len(items) == 1
                            and "start" in items[0]
                            and row.get("label") in {"SUPPORTS", "REFUTES"}
                        ):
                            edges.append(
                                dict(
                                    items[0],
                                    claim=row["claim"],
                                    stance=row["label"].lower(),
                                )
                            )
                g["evidence_sets"] = groups
                g["evidence"] = [e for group in groups for e in group]
                if edges:
                    g["edges"] = edges
        else:
            raise ValueError("Unsupported benchmark")
        if identifier in gold:
            raise ValueError(f"Duplicate task: {identifier}")
        tasks.append(task)
        gold[identifier] = g
    return tasks, gold


def averitec_snapshot(files, captured):
    """Read knowledge-store JSONL, ignoring its ranking, gold flags and retrieval queries."""
    pages = {}
    for file in files:
        for row in rows(file):
            text = "\n".join(
                t.strip()
                for t in (row.get("url2text") or [])
                if isinstance(t, str) and t.strip()
            )
            if not text:
                continue
            try:
                canonical = url_key(row["url"])
            except ValueError:
                continue
            if canonical not in pages:
                pages[canonical] = Page(
                    row["url"],
                    text.splitlines()[0][:220],
                    text,
                    captured,
                    license="AVeriTeC research knowledge store; original page rights apply",
                )
    return Snapshot(pages.values())
