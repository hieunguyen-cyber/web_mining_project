"""Typed evidence graph and dependency-aware, citation-checked synthesis."""

import re
from collections import defaultdict
from dataclasses import asdict
from difflib import SequenceMatcher
from itertools import combinations
from urllib.parse import urlsplit

from .common import overlap, terms, uid, url_key
from .language import NEG, YEARS, atomic_claims, lenses_for, temporal_fit

EMERGENT = {
    "economic": "cost costs price prices investment funding",
    "environmental": "emissions biodiversity pollution carbon habitat",
    "accessibility": "disability wheelchair accessible accessibility",
}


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
    ):
        self.profile, self.pages, self.snapshot, self.nli = (
            profile,
            pages,
            snapshot,
            nli,
        )
        self.nodes, self.edges, self.evidence, self.claims = (
            {},
            [],
            defaultdict(list),
            {},
        )
        self.groups = Groups()
        self.lenses = dict(profile.lenses)
        if planner:
            for name in lenses_for(" ".join(p.text for p in pages), EMERGENT):
                self.lenses.setdefault(name, EMERGENT[name])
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
                "perspective", lens, name=lens, definition=definition
            )
            self.edge("addresses", perspective, aspect)
            self.edge("addresses", aspect, self.query)
        for wording in profile.claims:
            self.claim(wording)
        for page in pages:
            self.document(page)
        self.dependencies = dependencies
        if dependencies:
            self.cluster()
        spans = [(p, i, j, s) for p in pages for i, j, s in p.spans()]
        if profile.task_type == "research":
            for page in pages:
                candidates = [
                    (overlap(s, profile.question), i, s)
                    for i, _, s in page.spans()
                    if len(terms(s)) >= 3
                    and s.endswith((".", "!", "。"))
                    and not s.endswith("?")
                ]
                candidates.sort(key=lambda item: (-item[0], item[1]))
                for relevance, _, sentence in candidates[:3]:
                    if relevance or overlap(page.title, profile.question):
                        self.claim(sentence)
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
            self.edge("extracted-from", span, page.id)
            for claim_id, wording in self.claims.items():
                if expired and expired():
                    break
                label, confidence, relevance = nli.infer(wording, s)
                fit = temporal_fit(wording, s, page.published)
                if fit == "mismatch":
                    label = "ambiguous"
                if not relevance and label == "ambiguous":
                    continue
                features = dict(
                    passage=span,
                    document=page.id,
                    start=start,
                    end=end,
                    method=nli.version,
                    confidence=confidence,
                    relevance=relevance,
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
                    origin_cluster=self.groups.root(page.id),
                    timestamp=page.captured,
                    snapshot=snapshot,
                )
                self.edge(label, span, claim_id, **features)
                if label != "ambiguous":
                    matched = lenses_for(s, self.lenses)
                    self.evidence[claim_id].append(
                        dict(features, stance=label, perspectives=matched)
                    )
                    self.covered.update(matched)
                    for name in matched:
                        self.edge("addresses", span, uid("perspective", name))
        self.gaps = sorted(set(self.lenses) - self.covered)

    def node(self, kind, key, **attrs):
        identifier = uid(kind, key)
        self.nodes[identifier] = {"id": identifier, "type": kind, **attrs}
        return identifier

    def edge(self, kind, source, target, **attrs):
        self.edges.append({"type": kind, "from": source, "to": target, **attrs})

    def claim(self, wording):
        canonical = " ".join(wording.split()).strip().rstrip(".")
        if not canonical:
            return
        claim_id = uid("claim", canonical.casefold())
        if claim_id in self.claims:
            return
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

    def document(self, p):
        self.node(
            "document",
            p.canonical,
            **{k: v for k, v in asdict(p).items() if k != "text"},
            domain=urlsplit(p.canonical).hostname,
            archived=True,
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

    def cluster(self):
        seen_publishers = {}
        aliases = {
            url_key(url): p
            for p in self.pages
            for url in (p.url, p.canonical, *p.redirects)
        }
        for p in self.pages:
            publisher = p.publisher.strip().casefold()
            if publisher in seen_publishers:
                self.groups.join(p.id, seen_publishers[publisher])
            seen_publishers[publisher] = p.id
            for url in p.origins:
                key = url_key(url)
                other = aliases[key].id if key in aliases else uid("document", key)
                self.edge(
                    "depends-on", p.id, other, reason="attributed upstream", url=url
                )
                self.groups.join(p.id, other)
        for a, b in combinations(self.pages, 2):
            one, two = terms(a.text), terms(b.text)
            same_sign = bool(set(one) & NEG) == bool(set(two) & NEG)
            match = SequenceMatcher(None, one, two, autojunk=False)
            if one == two or (
                same_sign
                and min(len(one), len(two)) >= 10
                and match.real_quick_ratio() >= 0.86
                and match.quick_ratio() >= 0.86
                and match.ratio() >= 0.86
            ):
                self.edge(
                    "near-duplicate-of", b.id, a.id, reason="token sequence similarity"
                )
                self.groups.join(a.id, b.id)

    def statements(self):
        by_id = {p.id: p for p in self.pages}
        rows = []
        for key, claim in self.claims.items():
            links = self.evidence[key]
            stances = {e["stance"] for e in links}
            status = (
                "disputed"
                if {"supports", "refutes"} <= stances
                else "refuted"
                if "refutes" in stances
                else "qualified"
                if "qualifies" in stances
                else "supported"
                if "supports" in stances
                else "insufficient"
            )
            citations = []
            for e in links:
                p = by_id[e["document"]]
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
            counts = {
                stance: len(
                    {e["origin_cluster"] for e in links if e["stance"] == stance}
                )
                for stance in sorted(stances)
            }
            rows.append(
                dict(
                    id=key,
                    claim=claim,
                    status=status,
                    independent_origins=counts,
                    citations=citations,
                )
            )
        return rows

    def export(self):
        return {
            "schema": 1,
            "snapshot": self.snapshot,
            "nodes": list(self.nodes.values()),
            "edges": self.edges,
            "clusters": {p.id: self.groups.root(p.id) for p in self.pages},
            "perspectives": self.lenses,
            "covered": sorted(self.covered),
            "gaps": self.gaps,
        }
