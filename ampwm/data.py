"""Versioned, immutable snapshots. Offsets index the stored Unicode text."""

from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

from .common import read, uid, url_key, write


@dataclass(frozen=True)
class Page:
    url: str
    title: str
    text: str
    captured: str
    publisher: str = ""
    published: str = ""
    author: str = ""
    canonical: str = ""
    redirects: tuple = ()
    cites: tuple = ()
    origins: tuple = ()
    license: str = ""
    primary: bool = False

    def __post_init__(self):
        canonical = url_key(self.canonical or self.url)
        url_key(self.url)
        if not self.text.strip() or not self.title.strip():
            raise ValueError("Page needs readable text and a title")
        dt = datetime.fromisoformat(self.captured.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            raise ValueError("Capture timestamp must include timezone")
        object.__setattr__(self, "canonical", canonical)
        object.__setattr__(
            self, "publisher", self.publisher or urlsplit(canonical).hostname
        )
        for key in ("cites", "origins", "redirects"):
            links = tuple(getattr(self, key))
            for link in links:
                url_key(link)
            object.__setattr__(self, key, links)

    @property
    def id(self):
        return uid("document", self.canonical)

    def spans(self):
        import re

        # Split on trailing punctuation only. Decimal points and URLs stay intact.
        start = 0
        for boundary in re.finditer(r"(?:[.!?]+(?=\s|$)|;|\n+|$)", self.text):
            end = (
                boundary.start()
                if boundary.group() in {";", ""} or "\n" in boundary.group()
                else boundary.end()
            )
            fragment = self.text[start:end]
            left = start + len(fragment) - len(fragment.lstrip())
            right = end - len(fragment) + len(fragment.rstrip())
            if left < right:
                yield left, right, self.text[left:right]
            start = boundary.end()


class Snapshot:
    def __init__(self, pages):
        self.pages = {}
        for page in pages:
            if page.id in self.pages:
                raise ValueError(
                    f"Duplicate canonical URL in snapshot: {page.canonical}"
                )
            self.pages[page.id] = page
        self.version = uid(
            "snapshot",
            [asdict(p) for p in sorted(self.pages.values(), key=lambda p: p.id)],
        )

    def save(self, path):
        write(
            path,
            {
                "schema": 1,
                "version": self.version,
                "pages": [asdict(p) for p in self.pages.values()],
            },
        )

    def archive(self, directory):
        path = Path(directory) / "snapshots" / (self.version.split(":", 1)[1] + ".json")
        if not path.exists():
            self.save(path)
        return path

    @classmethod
    def load(cls, path):
        data = read(path)
        if data["schema"] != 1:
            raise ValueError("Unsupported snapshot schema")
        snapshot = cls(Page(**row) for row in data["pages"])
        if snapshot.version != data["version"]:
            raise ValueError("Snapshot fingerprint mismatch")
        return snapshot
