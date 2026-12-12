"""Deterministic text-similarity primitives: MinHash, shared figures, span overlap."""

import re
import zlib

import numpy as np

_PRIME = (1 << 31) - 1
_rng = np.random.RandomState(17)
_A = _rng.randint(1, _PRIME, size=64).astype(np.int64)
_B = _rng.randint(0, _PRIME, size=64).astype(np.int64)
_TOKEN = re.compile(r"[^\W_]+")
_YEAR = re.compile(r"^(?:19|20)\d{2}$")
_NUMBER = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)*(?:\s?%|\s?percent\b)?", re.I)


def tokens(text):
    return _TOKEN.findall(text.casefold())


def minhash(text, n=5):
    """64-permutation MinHash signature of word n-gram shingles (stable across runs)."""
    words = tokens(text)
    if not words:
        return None
    grams = (
        [" ".join(words[i : i + n]) for i in range(len(words) - n + 1)]
        if len(words) >= n
        else [" ".join(words)]
    )
    x = np.array(
        [zlib.crc32(g.encode()) & 0x7FFFFFFF for g in set(grams)], dtype=np.int64
    )
    return ((_A[:, None] * x[None, :] + _B[:, None]) % _PRIME).min(axis=1)


def minhash_jaccard(a, b):
    if a is None or b is None:
        return 0.0
    return float(np.mean(a == b))


def figures(text):
    """Specific figures (not years or small counts) that indicate a shared upstream source."""
    found = set()
    for match in _NUMBER.finditer(text):
        raw = match.group().lower().replace("percent", "%").replace(" ", "")
        digits = raw.rstrip("%").replace(",", "")
        if _YEAR.match(digits):
            continue
        if "%" in raw or "." in digits or len(digits) >= 2:
            found.add(raw)
    return found


def span_match(a_start, a_end, b_start, b_end, iou=0.5):
    """True when two character spans overlap enough (IoU) or one contains the other."""
    inter = max(0, min(a_end, b_end) - max(a_start, b_start))
    if inter <= 0:
        return False
    union = max(a_end, b_end) - min(a_start, b_start)
    return inter / union >= iou or inter == b_end - b_start or inter == a_end - a_start
