"""Perspective planner: a provisional taxonomy activated and extended by observed text.

The system never sees the evaluation rubric. It starts from a generic, domain-neutral
taxonomy of impact lenses (fixed before any v2 fixture was written; see
docs/PREREGISTRATION.md), activates the lenses that observed snippets and passages
actually touch, and proposes new lenses from recurring themes that no lens explains.

A text matches a lens when it contains one of the lens's keywords (stemmed) or when
the lens is the text's nearest lens by embedding similarity with a clear margin over
the average lens. Margins, not absolute cosines, are used because absolute similarity
levels differ widely between embedders (LSA vs. BGE).
"""

import re
from collections import Counter

import numpy as np

from .common import terms
from .language import _stem

SEEDS = {
    "stakeholder": "residents users customers workers employees patients households "
    "families students riders consumers businesses community members",
    "methodological": "study design method measurement sample survey trial audit data "
    "quality replication bias error evaluation",
    "geographic": "district region neighbourhood neighborhood urban rural city town "
    "county area local national regional",
    "temporal": "trend trends seasonal season winter summer long-term follow-up "
    "duration annual decade",
    "economic": "cost costs price prices spending budget revenue funding fees fares "
    "affordability financial income tax savings",
    "environmental": "emissions pollution energy waste noise wildlife green climate "
    "carbon water air plastic",
    "equity": "fairness access accessibility disabled disability wheelchair low-income "
    "elderly disadvantaged minority inclusion",
    "safety": "injury injuries accident accidents crime health risk harm danger safety",
}
GENERIC = {
    "effect",
    "effects",
    "impact",
    "impacts",
    "report",
    "reported",
    "result",
    "results",
    "change",
    "changes",
    "program",
    "programme",
    "service",
    "percent",
    "roughly",
    "about",
    "around",
    "introduced",
    "began",
    "begun",
    "following",
    "after",
    "since",
    "increase",
    "increased",
    "increases",
    "reduced",
    "reduce",
    "reduces",
    "reduction",
    "rose",
    "risen",
    "fell",
    "fallen",
    "cut",
    "cuts",
    "raised",
    "lowered",
    "dropped",
    "grew",
    "decrease",
    "decreased",
    "improved",
    "improve",
    "improvement",
    "better",
    "worse",
    "markedly",
    "there",
    "possible",
    "may",
    "might",
    "appears",
    "led",
}


def keywords(name, definition):
    words = set(terms(name.replace("-", " ") + " " + definition)) - GENERIC
    return {_stem(w) for w in words if len(w) > 2}


class Planner:
    def __init__(
        self,
        encode,
        seeds=None,
        *,
        activate=0.08,
        assign=0.08,
        discover=0.75,
        max_new=3,
    ):
        self.encode = encode
        self.seeds = dict(SEEDS if seeds is None else seeds)
        self.activate_at, self.assign_at = activate, assign
        self.discover_at, self.max_new = discover, max_new
        self.active, self.origin = {}, {}
        self.observed = []
        self._vectors, self._keys = {}, {}

    def start(self, profile):
        for name, definition in profile.lenses.items():
            self.active[name], self.origin[name] = definition, "oracle"
        return self

    def definition(self, name):
        return self.active.get(name) or self.seeds.get(name, "")

    def _lens_vectors(self, names):
        missing = [n for n in names if n not in self._vectors]
        if missing:
            texts = [f"{n}: {self.definition(n)}" for n in missing]
            for name, vector in zip(missing, self.encode(texts)):
                self._vectors[name] = vector
        return np.stack([self._vectors[n] for n in names]) if names else None

    def _keywords(self, name):
        if name not in self._keys:
            self._keys[name] = keywords(name, self.definition(name))
        return self._keys[name]

    def match(self, texts, names, margin):
        """Boolean matrix texts x names: keyword hit, or nearest lens with a margin."""
        everything = list(dict.fromkeys([*self.seeds, *self.active]))
        sims = self.encode(texts) @ self._lens_vectors(everything).T
        relative = sims - sims.mean(axis=1, keepdims=True)
        best = relative.argmax(axis=1)
        out = np.zeros((len(texts), len(names)), bool)
        stems = [{_stem(w) for w in terms(t)} for t in texts]
        for j, name in enumerate(names):
            column = everything.index(name)
            keys = self._keywords(name)
            for i in range(len(texts)):
                lexical = bool(keys & stems[i])
                dense = best[i] == column and relative[i, column] >= margin
                out[i, j] = lexical or dense
        return out

    def observe(self, texts):
        """Activate seeds touched by the texts; propose lenses for unexplained themes."""
        texts = [t for t in dict.fromkeys(texts) if len(terms(t)) >= 4]
        if not texts:
            return []
        self.observed.extend(t for t in texts if t not in self.observed)
        added = []
        dormant = [n for n in self.seeds if n not in self.active]
        if dormant:
            hits = self.match(texts, dormant, self.activate_at)
            for j, name in enumerate(dormant):
                if hits[:, j].any():
                    self.active[name], self.origin[name] = self.seeds[name], "seed"
                    added.append(name)
        discovered = sum(1 for o in self.origin.values() if o == "discovered")
        if discovered >= self.max_new:
            return added
        known = list(self.active)
        explained = (
            self.match(texts, known, self.assign_at).any(axis=1)
            if known
            else np.zeros(len(texts), bool)
        )
        loose = [i for i in range(len(texts)) if not explained[i]]
        if len(loose) < 2:
            return added
        vectors = self.encode([texts[i] for i in loose])
        clusters = []
        for n in range(len(loose)):
            for cluster in clusters:
                if float(vectors[n] @ vectors[cluster[0]]) >= self.discover_at:
                    cluster.append(n)
                    break
            else:
                clusters.append([n])
        background = Counter(w for t in self.observed for w in set(terms(t)))
        # Words shared by nearly every observed sentence (the entity) do not name a theme.
        common = {w for w, c in background.items() if c >= 0.6 * len(self.observed)}
        # Proper names (organisations, places) do not name a theme either.
        proper = {
            w.casefold()
            for t in texts
            for w in re.findall(r"(?<=[\w,] )[A-Z][a-z]+", t)
        }
        for cluster in sorted(clusters, key=len, reverse=True):
            if len(cluster) < 2 or discovered >= self.max_new:
                break
            counts = Counter(
                w
                for n in cluster
                for w in set(terms(texts[loose[n]])) - GENERIC - common - proper
                if not any(ch.isdigit() for ch in w)
            )
            ranked = sorted(
                counts,
                key=lambda w: (-counts[w] / (1 + background[w] - counts[w]), w),
            )
            words = [w for w in ranked if len(w) > 3][:6]
            if len(words) < 2:
                continue
            name = "-".join(words[:2])
            if name in self.active:
                continue
            self.active[name], self.origin[name] = " ".join(words), "discovered"
            self._vectors.pop(name, None)
            self._keys.pop(name, None)
            added.append(name)
            discovered += 1
        return added

    def assign(self, sentences):
        """Lens names each sentence substantively addresses."""
        names = list(self.active)
        if not names or not sentences:
            return [[] for _ in sentences]
        hits = self.match(sentences, names, self.assign_at)
        return [[names[j] for j in np.flatnonzero(row)] for row in hits]
