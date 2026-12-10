"""Reproducible hybrid retrieval over a frozen, shared corpus."""

import numpy as np
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize

from .common import terms


class Index:
    def __init__(self, snapshot):
        self.snapshot = snapshot
        self.pages = sorted(snapshot.pages.values(), key=lambda p: p.id)
        self.vectorizer = TfidfVectorizer(
            strip_accents="unicode",
            sublinear_tf=True,
            token_pattern=r"(?u)\b\w+\b",
            ngram_range=(1, 2),
        )
        self.word_sets = {}
        self.svd = None
        self.matrix = None
        if self.pages:
            texts = [p.title + " " + p.text for p in self.pages]
            if any(self.vectorizer.build_analyzer()(t) for t in texts):
                self.matrix = self.vectorizer.fit_transform(texts)
                rank = min(64, len(texts) - 1, self.matrix.shape[1] - 1)
                if rank > 0:
                    self.svd = TruncatedSVD(rank, random_state=17)
                    self.dense = normalize(self.svd.fit_transform(self.matrix))

    def similarity(self, a, b):
        for page in (a, b):
            if page.id not in self.word_sets:
                self.word_sets[page.id] = set(terms(page.text))
        left, right = self.word_sets[a.id], self.word_sets[b.id]
        return len(left & right) / max(1, len(left | right))

    def search(
        self, query, k, *, offset=0, diversify=False, prefer_primary=False, boosts=None
    ):
        if self.matrix is None or not k:
            return []
        q = self.vectorizer.transform([query])
        sparse = (self.matrix @ q.T).toarray().ravel()
        scores = sparse.copy()
        if self.svd is not None:
            dense = self.dense @ normalize(self.svd.transform(q))[0]
            scores = 0.65 * sparse + 0.35 * np.maximum(0, dense)
        candidates = [
            (
                p,
                float(score)
                + (0.12 if prefer_primary and p.primary else 0)
                + (boosts or {}).get(p.id, 0),
            )
            for p, score in zip(self.pages, scores)
            if score > 1e-8
        ]
        candidates.sort(key=lambda pair: (-pair[1], pair[0].id))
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
        return candidates[offset : offset + k]
