"""Import published split files without exposing gold answers to retrieval."""

import json
import re
from collections import Counter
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


PERSPECTRUM_STANCE = {"SUPPORT": "supports", "UNDERMINE": "refutes"}
PERSPECTRUM_LICENSE = "CC BY-SA 4.0; Perspectrum (Chen et al., 2019), CogComp"


def perspectrum_question(claim):
    return (
        "What are the arguments for and against the claim: "
        + claim.strip().rstrip(".")
        + "?"
    )


def perspectrum_url(source, eid):
    # A reserved .invalid host: pages are dataset paragraphs, not live site copies.
    return f"https://{source or 'unknown'}.perspectrum.invalid/evidence/{eid}"


def perspectrum_benchmark(
    claims, perspectives, evidence, split_of, split, captured, min_clusters=2
):
    """Perspective discovery on debate claims (Perspectrum, Chen et al., 2019).

    Every claim of ``split`` with at least ``min_clusters`` perspective clusters that
    have evidence becomes a research task whose given claim is the debate claim.
    Pages are the evidence paragraphs of those claims, pooled into one corpus, so the
    other claims' paragraphs act as distractors. Gold perspectives are the annotated
    clusters (coverage counts a cluster once a citation lands in one of its
    paragraphs); edges carry the cluster stance toward the claim, except paragraphs
    that clusters of both stances share. The rubric (one perspective sentence per
    cluster) is read only by oracle variants.
    """
    perspective_text = {p["pId"]: p["text"].strip() for p in perspectives}
    paragraphs = {e["eId"]: e for e in evidence}
    tasks, gold, rubric, used = [], {}, {}, {}
    for claim in sorted(claims, key=lambda c: c["cId"]):
        if split_of.get(str(claim["cId"])) != split:
            continue
        clusters = [
            c
            for c in claim["perspectives"]
            if c["stance_label_3"] in PERSPECTRUM_STANCE
            and any(
                e in paragraphs and paragraphs[e]["text"].strip() for e in c["evidence"]
            )
        ]
        if len(clusters) < min_clusters:
            continue
        text = " ".join(claim["text"].split())
        identifier = f"perspectrum/{split}/{claim['cId']}"
        lenses, rows, stance_of = {}, {}, {}
        counts = Counter()
        for cluster in clusters:
            word = "pro" if cluster["stance_label_3"] == "SUPPORT" else "con"
            counts[word] += 1
            lens = f"{word}-{counts[word]}"
            sentence = next(
                (perspective_text[p] for p in cluster["pids"] if p in perspective_text),
                lens,
            )
            lenses[lens] = sentence
            rows[lens] = []
            for eid in cluster["evidence"]:
                para = paragraphs.get(eid)
                body = para["text"].strip() if para else ""
                if not body:
                    continue
                url = perspectrum_url(para.get("source"), eid)
                used[eid] = (url, body)
                rows[lens].append({"url": url, "start": 0, "end": len(body)})
                stance_of.setdefault(eid, set()).add(
                    PERSPECTRUM_STANCE[cluster["stance_label_3"]]
                )
        edges = [
            {
                "url": used[eid][0],
                "start": 0,
                "end": len(used[eid][1]),
                "claim": text,
                "stance": next(iter(stances)),
            }
            for eid, stances in sorted(stance_of.items())
            if len(stances) == 1
        ]
        found = {e["stance"] for e in edges}
        status = (
            "disputed"
            if found == {"supports", "refutes"}
            else "supported"
            if found == {"supports"}
            else "refuted"
            if found == {"refutes"}
            else "insufficient"
        )
        tasks.append(
            {
                "id": identifier,
                "split": split,
                "track": "perspectrum",
                "type": "research",
                "question": perspectrum_question(text),
                "claims": [text],
            }
        )
        gold[identifier] = {
            "claims": {text: status},
            "edges": edges,
            "evidence": [
                {"url": used[eid][0], "start": 0, "end": len(used[eid][1])}
                for eid in sorted(stance_of)
            ],
            "perspectives": rows,
        }
        rubric[identifier] = lenses
    pages = []
    for eid, (url, body) in sorted(used.items()):
        first = re.split(r"(?<=[.!?])\s", body, maxsplit=1)[0]
        pages.append(
            Page(
                url,
                " ".join(first.split()[:16]),
                body,
                captured,
                license=PERSPECTRUM_LICENSE,
            )
        )
    return tasks, gold, rubric, Snapshot(pages)
