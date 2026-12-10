from pathlib import Path

import pytest
from ampwm.common import read
from ampwm.data import Page, Snapshot
from ampwm.retrieval import Index

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def page():
    def make(host="news", text="Transit fares reduced travel costs.", **kw):
        return Page(
            kw.pop("url", f"https://{host}.example/item"),
            kw.pop("title", "Transit fares"),
            text,
            kw.pop("captured", "2026-10-01T00:00:00Z"),
            **kw,
        )

    return make


@pytest.fixture(scope="session")
def index():
    return Index(Snapshot.load(ROOT / "data/demo.snapshot.json"))


@pytest.fixture(scope="session")
def task():
    return read(ROOT / "data/demo.tasks.json")[0]
