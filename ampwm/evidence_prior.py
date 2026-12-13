"""Optional, text-only evidence ranking prior for AMP-WM snippet selection."""

import math

from .common import read, terms, uid


def features(hit):
    return {
        f"{field}/{word}": 1
        for field, text in (("title", hit.page.title), ("snippet", hit.snippet))
        for word in terms(text)
        if word.isalpha()
    }


class EvidencePrior:
    def __init__(self, path):
        model = read(path)
        if model.get("schema") != "snippet-logit-v1":
            raise ValueError("Unsupported evidence prior")
        self.bias = model["bias"]
        self.weights = model["weights"]
        if not all(math.isfinite(x) for x in [self.bias, *self.weights.values()]):
            raise ValueError("Non-finite evidence prior")
        self.version = uid("snippet-logit-v1", model)

    def __call__(self, hit):
        score = self.bias + sum(self.weights.get(k, 0) for k in sorted(features(hit)))
        return 1 / (1 + math.exp(-max(-40, min(40, score))))
