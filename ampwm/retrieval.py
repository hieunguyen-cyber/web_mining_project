"""Passage-level hybrid retrieval (BM25 + dense) over a frozen, shared corpus."""

import math
from dataclasses import dataclass

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer

from .backends import Encoder, LSAEmbedder
from .common import terms
from .language import looks_primary


@dataclass(frozen=True)
class Hit:
    """A search result: the page, its score, its best passages and a SERP snippet."""

    page: object
    score: float
    passages: tuple = ()
    snippet: str = ""

    def __iter__(self):
        # Backward compatible with code that unpacks ``page, score``.
        yield self.page
        yield self.score


def as_hit(item):
    if isinstance(item, Hit):
        return item
    page, score = item
    return Hit(page, float(score), (), " ".join(page.text.split()[:40]))


class Index:
    """Sentence-window passages; page score = best passage score.

    Every policy uses the same index, the same relevance floor and the same exclusion
    of already-read pages, so differences between policies come from their queries
    and source choices alone.
    """

    def __init__(
        self, snapshot, embedder=None, *, window=3, stride=2, dense_weight=0.5,
        evidence_prior=None,
    ):
        self.snapshot = snapshot
        self.pages = sorted(snapshot.pages.values(), key=lambda p: p.id)
        self.embedder = embedder or LSAEmbedder()
        self.dense_weight = dense_weight
        self.k1, self.b = 1.2, 0.75
        self.version = f"bm25+{self.embedder.version}/w{window}s{stride}"
        self.evidence_prior = None
        if evidence_prior:
            from .evidence_prior import EvidencePrior

            self.evidence_prior = EvidencePrior(evidence_prior)
            self.version += "+" + self.evidence_prior.version
        self.passages = []
        self.pointer = []
        prose = []
        for number, page in enumerate(self.pages):
            spans = list(page.spans())
            self.pointer.append(len(self.passages))
            if not spans:
                spans = [(0, len(page.text), page.text)]
            starts = list(range(0, max(1, len(spans) - window + 1), stride))
            if starts[-1] + window < len(spans):
                starts.append(len(spans) - window)
            for s in starts:
                chunk = spans[s : s + window]
                start, end = chunk[0][0], chunk[-1][1]
                self.passages.append((number, start, end, page.text[start:end]))
                # Navigation, tables of contents and footers are runs of short
                # heading lines; they match many queries but state nothing.
                prose.append(sum(len(t.split()) >= 6 for *_, t in chunk) / len(chunk))
        self.prose = 0.5 + 0.5 * np.asarray(prose, dtype=float)
        self.word_sets = {}
        self.vectorizer = None
        texts = [self.pages[n].title + ". " + t for n, _, _, t in self.passages]
        if texts:
            vectorizer = CountVectorizer(analyzer=terms)
            try:
                tf = vectorizer.fit_transform(texts)
            except ValueError:
                tf = None
            if tf is not None and tf.shape[1]:
                self.vectorizer = vectorizer
                n = tf.shape[0]
                df = np.asarray((tf > 0).sum(0)).ravel()
                self.idf = np.log(1 + (n - df + 0.5) / (df + 0.5))
                self.max_idf = math.log(1 + (n + 0.5) / 0.5)
                lengths = np.asarray(tf.sum(1)).ravel()
                self.norm = self.k1 * (1 - self.b + self.b * lengths / lengths.mean())
                self.tf = tf.tocsc()
        self.embedder.fit(texts)
        self.encode = Encoder(self.embedder)
        self.dense = self.embedder.encode(texts) if texts else None

    def bm25(self, query):
        scores = np.zeros(len(self.passages))
        if self.vectorizer is None:
            return scores
        vocab = self.vectorizer.vocabulary_
        words = set(terms(query))
        if not words:
            return scores
        upper = 0.0
        for word in words:
            column = vocab.get(word)
            if column is None:
                upper += self.max_idf * (self.k1 + 1)
                continue
            col = self.tf[:, column]
            rows, values = col.indices, col.data.astype(float)
            scores[rows] += (
                self.idf[column] * values * (self.k1 + 1) / (values + self.norm[rows])
            )
            upper += self.idf[column] * (self.k1 + 1)
        return scores / upper if upper else scores

    def passage_scores(self, query):
        sparse = self.bm25(query)
        if self.dense is None or self.dense.shape[1] <= 1:
            return sparse * self.prose
        q = self.embedder.encode([query], query=True)[0]
        dense = np.maximum(0, self.dense @ q)
        w = self.dense_weight
        return ((1 - w) * sparse + w * dense) * self.prose

    def page_scores(self, query):
        """Best fused passage score per page id (used as a shared topicality signal)."""
        if not self.passages:
            return {}
        best = np.maximum.reduceat(self.passage_scores(query), self.pointer)
        return {page.id: float(s) for page, s in zip(self.pages, best)}

    def similarity(self, a, b):
        for page in (a, b):
            if page.id not in self.word_sets:
                self.word_sets[page.id] = set(terms(page.text))
        left, right = self.word_sets[a.id], self.word_sets[b.id]
        return len(left & right) / max(1, len(left | right))

    def search(
        self,
        query,
        k,
        *,
        offset=0,
        exclude=(),
        min_score=0.0,
        diversify=False,
        prefer_primary=False,
        boosts=None,
    ):
        if not self.passages or not k:
            return []
        fused = self.passage_scores(query)
        page_scores = np.maximum.reduceat(fused, self.pointer)
        boosts = boosts or {}
        candidates = []
        for number, (page, score) in enumerate(zip(self.pages, page_scores)):
            if page.id in exclude or score <= max(min_score, 1e-8):
                continue
            score = float(score) + boosts.get(page.id, 0.0)
            if prefer_primary and looks_primary(page.text):
                score += 0.05
            candidates.append((page, score, number))
        candidates.sort(key=lambda c: (-c[1], c[0].id))
        if diversify:
            pool = candidates[: max(50, 4 * (k + offset))]
            selected = []
            while pool and len(selected) < k + offset:

                def utility(item):
                    redundancy = max(
                        (self.similarity(item[0], s[0]) for s in selected), default=0
                    )
                    return 0.7 * item[1] - 0.3 * redundancy

                best = max(pool, key=utility)
                pool.remove(best)
                selected.append(best)
            candidates = selected
        hits = []
        for page, score, number in candidates[offset : offset + k]:
            end = (
                self.pointer[number + 1]
                if number + 1 < len(self.pointer)
                else len(self.passages)
            )
            local = sorted(range(self.pointer[number], end), key=lambda i: -fused[i])
            top = fused[local[0]]
            chosen = tuple(i for i in local[:3] if fused[i] >= 0.6 * top) or (local[0],)
            snippet = " ".join(self.passages[local[0]][3].split()[:40])
            hits.append(Hit(page, score, chosen, snippet))
        return hits

    def read_ranges(self, hit, context=1):
        """Character ranges to read on a long page: best passages plus one sentence."""
        page = hit.page
        spans = list(page.spans())
        ranges = []
        for i in hit.passages:
            _, start, end, _ = self.passages[i]
            inside = [n for n, (s, e, _) in enumerate(spans) if s >= start and e <= end]
            if not inside:
                ranges.append((start, end))
                continue
            lo = max(0, inside[0] - context)
            hi = min(len(spans) - 1, inside[-1] + context)
            ranges.append((spans[lo][0], spans[hi][1]))
        ranges.sort()
        merged = []
        for start, end in ranges:
            if merged and start <= merged[-1][1] + 1:
                merged[-1] = (merged[-1][0], max(merged[-1][1], end))
            else:
                merged.append((start, end))
        return merged


def best_ranges(page, query, max_tokens, context=1):
    """Read windows for a long page without an index: the sentences most like the query."""
    from .common import overlap

    spans = list(page.spans())
    if not spans:
        return [(0, len(page.text))]
    order = sorted(range(len(spans)), key=lambda n: (-overlap(query, spans[n][2]), n))
    chosen, used = set(), 0
    for n in order:
        window = range(max(0, n - context), min(len(spans), n + context + 1))
        cost = sum(len(spans[m][2].split()) for m in window if m not in chosen)
        if chosen and used + cost > max_tokens:
            break
        chosen.update(window)
        used += cost
    merged = []
    for n in sorted(chosen):
        start, end, _ = spans[n]
        if merged and merged[-1][2] == n - 1:
            merged[-1] = (merged[-1][0], end, n)
        else:
            merged.append((start, end, n))
    return [(s, e) for s, e, _ in merged]
