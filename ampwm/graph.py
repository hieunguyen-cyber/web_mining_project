"""Typed evidence graph, dependency-aware source grouping and independence-weighted synthesis."""

import re
from collections import defaultdict
from dataclasses import asdict, dataclass, fields
from itertools import combinations
from urllib.parse import urlsplit

import numpy as np

from .backends import Encoder, LSAEmbedder
from .common import overlap, terms, uid, url_key
from .language import (
    NEG,
    YEARS,
    atomic_claims,
    adjust_stance,
    attributions,
    effect_hypothesis,
    finding_clause,
    generalize,
    is_finding,
    matches_outcome,
    namesakes,
    on_subject,
    premise_for,
    temporal_fit,
)
from .planner import Planner
from .similarity import figures, minhash, minhash_jaccard


@dataclass
class GraphSettings:
    top_m: int = 8
    min_relevance: float = 0.0
    strong_confidence: float = 0.7
    duplicate_jaccard: float = 0.8
    shared_figure_overlap: float = 0.25
    claim_merge: float = 0.9
    claims_per_page: int = 3
    subject_gate: bool = False
    namesake_rule: bool = False
    effect_matching: bool = False

    @classmethod
    def from_budget(cls, budget):
        return cls(
            **{
                f.name: getattr(budget, f.name)
                for f in fields(cls)
                if hasattr(budget, f.name)
            }
        )


class Cache:
    """State shared across graph rebuilds inside one run (NLI, MinHash, pair checks)."""

    def __init__(self):
        self.nli, self.minhash, self.pairs, self.lenses = {}, {}, {}, {}


class Groups:
    def __init__(self):
        self.parent = {}

    def root(self, key):
        parent = self.parent.setdefault(key, key)
        while key != parent:
            self.parent[key] = self.parent[parent]
            key, parent = parent, self.parent[parent]
        return key

    def join(self, a, b):
        a, b = sorted((self.root(a), self.root(b)))
        self.parent[b] = a


def _name_match(name, publisher):
    a, b = set(terms(name)), set(terms(publisher))
    if not a or not b:
        return False
    return len(a & b) / len(a | b) >= 0.6 or a <= b or b <= a


class Graph:
    def __init__(
        self,
        profile,
        pages,
        snapshot,
        nli,
        dependencies=True,
        planner=True,
        expired=None,
        *,
        reads=None,
        encode=None,
        cache=None,
        settings=None,
    ):
        self.profile, self.pages, self.snapshot, self.nli = (
            profile,
            pages,
            snapshot,
            nli,
        )
        self.settings = settings or GraphSettings()
        self.cache = cache or Cache()
        self.reads = reads or {}
        self.expired = expired
        self.nodes, self.edges, self.evidence, self.claims = (
            {},
            [],
            defaultdict(list),
            {},
        )
        self.groups = Groups()
        self.claim_sources = defaultdict(set)
        self.by_id = {p.id: p for p in pages}
        spans = [(p, i, j, s) for p in pages for i, j, s in self.read_spans(p)]
        if encode is None:
            corpus = [s for *_, s in spans] + list(profile.claims) + [profile.question]
            encode = Encoder(LSAEmbedder().fit(corpus))
        self.encode = encode
        if planner is True:
            planner = Planner(encode).start(profile)
            planner.observe(
                [s for *_, s in spans if not profile.effect_question or is_finding(s)]
            )
        self.planner = planner or None
        self.lenses = dict(self.planner.active) if self.planner else {}
        self.covered = set()
        self.query = self.node("query", profile.question, **asdict(profile))
        for subquestion in profile.aspects:
            aspect = self.node("aspect", subquestion, subquestion=subquestion)
            self.edge("addresses", aspect, self.query)
        for lens, definition in self.lenses.items():
            aspect = self.node(
                "aspect", lens, subquestion=f"{profile.question} ({definition})"
            )
            perspective = self.node(
                "perspective",
                lens,
                name=lens,
                definition=definition,
                origin=self.planner.origin.get(lens) if self.planner else None,
            )
            self.edge("addresses", perspective, aspect)
            self.edge("addresses", aspect, self.query)
        for wording in profile.claims:
            self.claim(wording)
        for page in pages:
            self.document(page)
        if profile.task_type == "research" and not profile.claims:
            self.extract_claims(spans)
        pending = self.link(spans)
        self.dependencies = dependencies
        if dependencies:
            self.cluster(pending)
        self.finalize(pending)
        self.gaps = sorted(set(self.lenses) - self.covered)

    # ----------------------------------------------------------------- structure
    def read_spans(self, page):
        ranges = self.reads.get(page.id)
        for start, end, text in page.spans():
            if ranges is None or any(s <= start and end <= e for s, e in ranges):
                yield start, end, text

    def node(self, kind, key, **attrs):
        identifier = uid(kind, key)
        self.nodes[identifier] = {"id": identifier, "type": kind, **attrs}
        return identifier

    def edge(self, kind, source, target, **attrs):
        self.edges.append({"type": kind, "from": source, "to": target, **attrs})

    def claim(self, wording):
        canonical = " ".join(wording.split()).strip().rstrip(".")
        if not canonical:
            return None
        claim_id = uid("claim", canonical.casefold())
        if claim_id in self.claims or claim_id in self.nodes:
            return claim_id
        parts = atomic_claims(canonical)
        if len(parts) == 1:
            self.claims[claim_id] = canonical
        self.node(
            "claim",
            canonical.casefold(),
            wording=canonical,
            subclaims=[uid("claim", part.casefold()) for part in parts]
            if len(parts) > 1
            else [],
            entities=re.findall(r"\b[A-Z][\w-]*\b", canonical),
            time_scope=re.findall(YEARS, canonical),
            polarity="negative" if set(terms(canonical)) & NEG else "positive",
        )
        self.edge("addresses", claim_id, self.query)
        if len(parts) > 1:
            for part in parts:
                self.claim(part)
                self.edge("subclaim-of", uid("claim", part.casefold()), claim_id)
        return claim_id

    def document(self, p):
        self.node(
            "document",
            p.canonical,
            **{k: v for k, v in asdict(p).items() if k != "text"},
            domain=urlsplit(p.canonical).hostname,
            archived=True,
            read=self.reads.get(p.id),
        )
        publisher = self.node("publisher", p.publisher.casefold(), name=p.publisher)
        timestamp = self.node("observation_time", p.captured, value=p.captured)
        self.edge("published-by", p.id, publisher)
        self.edge("observed-at", p.id, timestamp)
        for url in dict.fromkeys([*p.cites, *p.origins]):
            key = url_key(url)
            external = uid("document", key)
            if external not in self.nodes:
                self.node("document", key, canonical=key, archived=False)
            self.edge("cites", p.id, external, url=url)

    # ------------------------------------------------------------------ claims
    def extract_claims(self, spans):
        """Open questions: the most question-relevant sentences, merged across pages."""
        candidates = [
            (page, i, j, s)
            for page, i, j, s in spans
            if len(terms(s)) >= 3
            and s.endswith((".", "!", "。"))
            and not s.endswith("?")
            # Questions about effects are answered by sentences that report one.
            and (not self.profile.effect_question or is_finding(s))
        ]
        if not candidates:
            return
        q = self.encode([self.profile.question])[0]
        vectors = self.encode([s for *_, s in candidates])
        relevance = vectors @ q
        chosen = []
        for page in self.pages:
            local = [
                (float(relevance[n]) + overlap(c[3], self.profile.question), n)
                for n, c in enumerate(candidates)
                if c[0].id == page.id
            ]
            local.sort(key=lambda x: (-x[0], x[1]))
            for score, n in local[: self.settings.claims_per_page]:
                if score > 0 or overlap(page.title, self.profile.question):
                    chosen.append(n)
        canon = []
        for n in chosen:
            page, i, j, sentence = candidates[n]
            numbers = figures(sentence)
            match = next(
                (
                    c
                    for c, m in canon
                    if float(vectors[n] @ vectors[m]) >= self.settings.claim_merge
                    # Restatements of one finding share its specific figures.
                    or (
                        numbers & figures(candidates[m][3])
                        and overlap(sentence, candidates[m][3]) >= 0.3
                    )
                ),
                None,
            )
            wording = sentence
            if self.profile.effect_question:
                wording = generalize(finding_clause(sentence))
                if self.settings.effect_matching:
                    wording = effect_hypothesis(wording)
            claim_id = match or self.claim(wording)
            if claim_id is None:
                continue
            if match is None:
                canon.append((claim_id, n))
            self.claim_sources[claim_id].add((page.id, i, j))

    # ---------------------------------------------------------------- linking
    def link(self, spans):
        claims = list(self.claims.items())
        pending = []
        span_ids = {}
        for page, start, end, s in spans:
            span = self.node(
                "passage",
                (page.id, start, end),
                document=page.id,
                start=start,
                end=end,
                text=s,
                captured=page.captured,
            )
            span_ids[page.id, start, end] = span
            self.edge("extracted-from", span, page.id)
        if not claims or not spans:
            return pending
        claim_vectors = self.encode([w for _, w in claims])
        span_vectors = self.encode([s for *_, s in spans])
        sims = claim_vectors @ span_vectors.T
        selected = []
        for ci, (claim_id, wording) in enumerate(claims):
            lexical = [overlap(wording, s) for *_, s in spans]
            order = list(np.argsort(-sims[ci], kind="stable")[: self.settings.top_m])
            order += [n for n, v in enumerate(lexical) if v >= 0.5 and n not in order]
            for si in order:
                if sims[ci, si] < self.settings.min_relevance and lexical[si] < 0.5:
                    continue
                selected.append((ci, si))
        premises = {}
        for ci, si in selected:
            page, _, _, s = spans[si]
            text = premise_for(claims[ci][1], s)
            premises[ci, si] = (
                f"{page.title}: {text}"
                if getattr(self.nli, "wants_context", False)
                else text
            )
        todo = [
            (claims[ci][1], premises[ci, si])
            for ci, si in selected
            if (self.nli.version, claims[ci][1], premises[ci, si]) not in self.cache.nli
        ]
        todo = list(dict.fromkeys(todo))
        if todo:
            if hasattr(self.nli, "infer_many"):
                results = self.nli.infer_many(todo)
            else:
                results = [self.nli.infer(c, p) for c, p in todo]
            for pair, result in zip(todo, results):
                self.cache.nli[(self.nli.version, *pair)] = result
        for ci, si in selected:
            if self.expired and self.expired():
                break
            claim_id, wording = claims[ci]
            page, start, end, s = spans[si]
            label, confidence, lexical = self.cache.nli[
                (self.nli.version, wording, premises[ci, si])
            ]
            fit = temporal_fit(wording, s, page.published)
            label = adjust_stance(label, wording, s)
            if (
                self.settings.effect_matching
                and self.nli.version.startswith("lexical-nli")
                and label == "refutes"
                and not matches_outcome(wording, s)
            ):
                label = "ambiguous"
            if (
                self.settings.subject_gate
                and label == "refutes"
                and not on_subject(wording, page.title, s)
            ):
                # Contradiction from a sentence about another entity says nothing
                # about this claim (NLI models over-predict it there).
                label = "ambiguous"
            if label == "ambiguous" and lexical < 0.5:
                continue
            pending.append(
                dict(
                    claim=claim_id,
                    passage=span_ids[page.id, start, end],
                    document=page.id,
                    start=start,
                    end=end,
                    text=s,
                    label=label,
                    method=self.nli.version,
                    confidence=round(float(confidence), 6),
                    relevance=round(float(sims[ci, si]), 6),
                    lexical_relevance=round(float(lexical), 6),
                    temporal_fit=fit,
                    provenance_completeness=sum(
                        map(
                            bool,
                            [
                                page.author,
                                page.published,
                                page.publisher,
                                page.url,
                                page.captured,
                            ],
                        )
                    )
                    / 5,
                    extracted=(page.id, start, end) in self.claim_sources[claim_id],
                    timestamp=page.captured,
                    snapshot=self.snapshot,
                )
            )
        return pending

    # ------------------------------------------------------------- provenance
    def cluster(self, pending):
        aliases = {
            url_key(url): p
            for p in self.pages
            for url in (p.url, p.canonical, *p.redirects)
        }
        for p in self.pages:
            for url in p.origins:
                key = url_key(url)
                other = aliases[key].id if key in aliases else uid("document", key)
                self.edge(
                    "depends-on", p.id, other, reason="declared upstream", url=url
                )
                self.groups.join(p.id, other)
        upstream = defaultdict(set)
        for p in self.pages:
            for _, _, sentence in self.read_spans(p):
                for name in attributions(sentence):
                    targets = [
                        q
                        for q in self.pages
                        if q.id != p.id and _name_match(name, q.publisher)
                    ]
                    if targets:
                        best = max(
                            targets, key=lambda q: (overlap(sentence, q.text), q.id)
                        )
                        if overlap(sentence, best.text) >= 0.05:
                            self.edge(
                                "depends-on",
                                p.id,
                                best.id,
                                reason=f"attribution: {name}",
                            )
                            self.groups.join(p.id, best.id)
                            continue
                    external = self.node("publisher", name.casefold(), name=name)
                    self.edge(
                        "depends-on", p.id, external, reason=f"attribution: {name}"
                    )
                    upstream[name.casefold()].add(p.id)
        stances = defaultdict(set)
        for item in pending:
            if item["label"] != "ambiguous":
                stances[item["document"]].add((item["claim"], item["label"]))
        for pages in upstream.values():
            for a, b in combinations(sorted(pages), 2):
                if stances[a] & stances[b]:
                    self.edge("depends-on", b, a, reason="same attributed upstream")
                    self.groups.join(a, b)
        for p in self.pages:
            if p.id not in self.cache.minhash:
                self.cache.minhash[p.id] = (
                    minhash(p.text) if len(terms(p.text)) >= 12 else None
                )

        def normal(text):
            return " ".join(terms(text))

        for a, b in combinations(sorted(self.pages, key=lambda p: p.id), 2):
            # Identical wording is a copy only when there is enough of it to be
            # unlikely by chance (short boilerplate pages are not joined).
            if normal(a.text) == normal(b.text) and len(normal(a.text).split()) >= 12:
                self.edge("near-duplicate-of", b.id, a.id, reason="identical text")
                self.groups.join(a.id, b.id)
                if a.publisher.strip().casefold() == b.publisher.strip().casefold():
                    self.edge("same-publisher", b.id, a.id)
                continue
            key = ("dup", a.id, b.id)
            if key not in self.cache.pairs:
                self.cache.pairs[key] = minhash_jaccard(
                    self.cache.minhash[a.id], self.cache.minhash[b.id]
                )
            if self.cache.pairs[key] >= self.settings.duplicate_jaccard:
                self.edge(
                    "near-duplicate-of",
                    b.id,
                    a.id,
                    reason="MinHash 5-gram similarity",
                    estimate=round(self.cache.pairs[key], 3),
                )
                self.groups.join(a.id, b.id)
            if a.publisher.strip().casefold() == b.publisher.strip().casefold():
                self.edge("same-publisher", b.id, a.id)
        by_claim = defaultdict(list)
        for item in pending:
            if item["label"] != "ambiguous":
                by_claim[item["claim"], item["label"]].append(item)
        for items in by_claim.values():
            for x, y in combinations(items, 2):
                if x["document"] == y["document"]:
                    continue
                shared = self._figures(x) & self._figures(y)
                if (
                    shared
                    and overlap(x["text"], y["text"])
                    >= self.settings.shared_figure_overlap
                ):
                    self.edge(
                        "depends-on",
                        y["document"],
                        x["document"],
                        reason="shared specific figures for the same claim (estimated)",
                        figures=sorted(shared),
                    )
                    self.groups.join(x["document"], y["document"])

    def _figures(self, item):
        page = self.by_id[item["document"]]
        spans = list(page.spans())
        index = next(
            (n for n, (s, e, _) in enumerate(spans) if s == item["start"]), None
        )
        if index is None:
            return figures(item["text"])
        window = spans[max(0, index - 1) : index + 2]
        return figures(" ".join(t for *_, t in window))

    def finalize(self, pending):
        decided = [item for item in pending if item["label"] != "ambiguous"]
        texts = list(dict.fromkeys(item["text"] for item in decided))
        missing = [t for t in texts if t not in self.cache.lenses]
        if self.planner and missing:
            for text, names in zip(missing, self.planner.assign(missing)):
                self.cache.lenses[text] = names
        for item in pending:
            features = {
                k: v for k, v in item.items() if k not in {"claim", "label", "text"}
            }
            features["origin_cluster"] = self.groups.root(item["document"])
            self.edge(item["label"], item["passage"], item["claim"], **features)
            if item["label"] == "ambiguous":
                continue
            matched = (
                [
                    name
                    for name in self.cache.lenses.get(item["text"], [])
                    if name in self.lenses
                ]
                if self.planner
                else []
            )
            self.evidence[item["claim"]].append(
                dict(features, stance=item["label"], perspectives=matched)
            )
            self.covered.update(matched)
            for name in matched:
                self.edge("addresses", item["passage"], uid("perspective", name))

    # -------------------------------------------------------------- synthesis
    def statements(self):
        rows = []
        tau = self.settings.strong_confidence
        for key, claim in self.claims.items():
            links = self.evidence[key]
            if self.settings.namesake_rule:
                links = self._drop_namesake_refutes(links, tau)
            groups = defaultdict(dict)
            publishers = defaultdict(set)
            for e in links:
                current = groups[e["stance"]].get(e["origin_cluster"], 0)
                groups[e["stance"]][e["origin_cluster"]] = max(current, e["confidence"])
                publishers[e["stance"]].add(
                    self.by_id[e["document"]].publisher.casefold()
                )
            strong = {s: max(g.values()) >= tau for s, g in groups.items()}
            has = set(groups)
            if {"supports", "refutes"} <= has:
                if strong["supports"] == strong["refutes"]:
                    status = "disputed"
                else:
                    status = "supported" if strong["supports"] else "refuted"
            elif "refutes" in has:
                status = "refuted"
            elif "qualifies" in has:
                status = "qualified"
            elif "supports" in has:
                status = "supported"
            else:
                status = "insufficient"
            weak = sorted(
                s
                for s in has
                if s in {"supports", "refutes"}
                and not strong[s]
                and status != "disputed"
                and not status.startswith(s[:6])
            )
            counts = {s: len(groups[s]) for s in sorted(has)}
            if status == "supported" and counts.get("supports", 0) >= 2:
                level = "high"
            elif status in {"supported", "refuted"}:
                level = "moderate"
            else:
                level = "low"
            citations = []
            for e in links:
                p = self.by_id[e["document"]]
                span = self.nodes[e["passage"]]
                if p.text[e["start"] : e["end"]] != span["text"] or not span["text"]:
                    raise ValueError("Citation failed exact span audit")
                citations.append(
                    dict(
                        e,
                        url=p.url,
                        canonical=p.canonical,
                        publisher=p.publisher,
                        quote=span["text"],
                    )
                )
            rows.append(
                dict(
                    id=key,
                    claim=claim,
                    status=status,
                    confidence_level=level,
                    independent_origins=counts,
                    publisher_groups={s: len(v) for s, v in sorted(publishers.items())},
                    strength={
                        s: round(sum(g.values()), 4) for s, g in sorted(groups.items())
                    },
                    weak_dissent=weak,
                    citations=citations,
                )
            )
        return rows

    def _drop_namesake_refutes(self, links, tau):
        """Refutation from a namesake of a page that strongly supports the claim
        (Kate Walsh (presenter) against Kate Walsh (actress)) is about another
        entity: entailment picks the sense, contradiction across senses is noise."""
        backers = {
            self.by_id[e["document"]].title
            for e in links
            if e["stance"] == "supports" and e["confidence"] >= tau
        }
        return [
            e
            for e in links
            if e["stance"] != "refutes"
            or not any(namesakes(self.by_id[e["document"]].title, t) for t in backers)
        ]

    def export(self):
        return {
            "schema": 2,
            "snapshot": self.snapshot,
            "nodes": list(self.nodes.values()),
            "edges": self.edges,
            "clusters": {p.id: self.groups.root(p.id) for p in self.pages},
            "perspectives": self.lenses,
            "perspective_origins": dict(self.planner.origin) if self.planner else {},
            "covered": sorted(self.covered),
            "gaps": self.gaps,
        }
