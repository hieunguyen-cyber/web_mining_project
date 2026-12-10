"""Shared identifiers, URL identity, text features and atomic JSON storage."""

import hashlib
import json
import math
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

STOP = set(
    "a an the this that it its is was are were be been has have had of to from by and or in at with as for on do does did what how which who according about during into under over their can could would should why whether there".split()
)


def terms(text):
    return [w for w in re.findall(r"[^\W_]+", text.casefold()) if w not in STOP]


def overlap(left, right):
    a, b = set(terms(left)), set(terms(right))
    return len(a & b) / max(1, len(a | b))


def uid(kind, *values):
    data = json.dumps(values, ensure_ascii=False, sort_keys=True).encode()
    return kind + ":" + hashlib.sha256(data).hexdigest()[:24]


def url_key(url):
    parts = urlsplit(url)
    if (
        parts.scheme.lower() not in {"http", "https"}
        or not parts.hostname
        or parts.username is not None
        or parts.password is not None
    ):
        raise ValueError(f"Expected an absolute HTTP(S) URL: {url!r}")
    host = parts.hostname.lower().rstrip(".")
    if ":" in host:
        host = f"[{host}]"
    if parts.port and (parts.scheme, parts.port) not in {("https", 443), ("http", 80)}:
        host += f":{parts.port}"
    query = [
        (k, v)
        for k, v in parse_qsl(parts.query, keep_blank_values=True)
        if not k.lower().startswith("utm_") and k.lower() not in {"fbclid", "gclid"}
    ]
    return urlunsplit(
        (parts.scheme.lower(), host, parts.path or "/", urlencode(query), "")
    )


def read(path):
    with Path(path).open(encoding="utf-8") as f:
        return json.load(f)


def write(path, value):
    write_text(
        path, json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    )


def write_text(path, content):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=path.parent, delete=False
    ) as f:
        try:
            f.write(content)
            f.close()
            os.replace(f.name, path)
        finally:
            Path(f.name).unlink(missing_ok=True)


def bounded_number(name, value, *, integer=False):
    if (
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value < 0
        or (integer and not isinstance(value, int))
    ):
        raise ValueError(
            f"{name} must be a nonnegative {'integer' if integer else 'finite number'}"
        )
