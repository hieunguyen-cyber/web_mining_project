from email.message import Message
from io import BytesIO
import json
import pytest
from ampwm.acquisition import Collector, capture
from ampwm.live import WikiSearch


class Response(BytesIO):
    def __init__(self, status, body, content_type="text/html", location=None):
        super().__init__(body.encode())
        self.status = status
        self.headers = Message()
        self.headers["Content-Type"] = content_type
        if location:
            self.headers["Location"] = location


class Opener:
    def __init__(self, mapping):
        self.mapping = mapping
        self.visited = []

    def open(self, req, timeout):
        url = req.full_url
        self.visited.append(url)
        return Response(*self.mapping[url.split("?")[0]])


ROOT = "https://web.example"
ENTRY = {"url": ROOT + "/article", "permitted": True, "license": "test fixture"}
MANIFEST = {"allowed_hosts": ["web.example"], "pages": [ENTRY], "delay_seconds": 0}
HTML = """<html><head><title>Original</title><meta name='author' content='A'><link rel='canonical' href='/canonical'></head>
<body><nav>noise</nav><article><p>Hello public transport.</p><p><a href='/reference'>Evidence</a></p>
<blockquote cite='/original'><p>Earlier result.</p></blockquote></article></body></html>"""


def test_capture_redirect_metadata_offsets_cache():
    opener = Opener(
        {
            ROOT + "/robots.txt": (404, ""),
            ROOT + "/article": (301, "", "text/html", "/final"),
            ROOT + "/final": (200, HTML),
        }
    )
    collector = Collector(MANIFEST, opener=opener)
    snap, log = capture(MANIFEST, collector=collector)
    assert log[0]["state"] == "fetched"
    page = next(iter(snap.pages.values()))
    assert (
        page.redirects == (ROOT + "/final",)
        and page.canonical == ROOT + "/canonical"
        and page.url == ENTRY["url"]
    )
    assert page.origins == (ROOT + "/original",) and page.cites == (
        ROOT + "/reference",
    )
    assert "noise" not in page.text and page.author == "A"
    cached, log = capture(MANIFEST, snap, collector=collector)
    assert (
        cached.version == snap.version
        and log[0]["state"] == "cached"
        and len(opener.visited) == 3
    )


@pytest.mark.parametrize(
    "robots,article,reason",
    [
        ((200, "User-agent: *\nDisallow: /article"), None, "disallows"),
        ((403, ""), None, "robots policy"),
        (
            (404, ""),
            (302, "", "text/html", "https://elsewhere.example/read"),
            "outside",
        ),
        ((404, ""), (200, "abc", "image/png"), "Expected HTML"),
        ((404, ""), (200, "x" * 501), "byte budget"),
    ],
)
def test_access_failures(robots, article, reason):
    opener = Opener({ROOT + "/robots.txt": robots, ROOT + "/article": article})
    _, log = capture(
        MANIFEST, collector=Collector(dict(MANIFEST, max_bytes=500), opener=opener)
    )
    assert log[0]["state"] == "error" and reason in log[0]["reason"]
    assert all(u.startswith(ROOT) for u in opener.visited)


def test_redirect_rechecks_robots_and_respects_budget():
    opener = Opener(
        {
            ROOT + "/robots.txt": (200, "User-agent: *\nDisallow: /hidden"),
            ROOT + "/article": (302, "", "text/html", "/hidden"),
        }
    )
    with pytest.raises(ValueError, match="disallows"):
        Collector(MANIFEST, opener=opener).fetch(ENTRY)
    with pytest.raises(ValueError, match="budget"):
        Collector(dict(MANIFEST, max_requests=1), opener=opener).fetch(ENTRY)
    with pytest.raises(ValueError, match="permission"):
        Collector(MANIFEST, opener=opener).fetch(dict(ENTRY, permitted=False))


def test_rate_limit_uses_robots_delay():
    opener = Opener(
        {
            ROOT + "/robots.txt": (200, "User-agent: *\nCrawl-delay: 3"),
            ROOT + "/article": (200, HTML),
        }
    )
    pauses = []
    Collector(MANIFEST, opener=opener, clock=lambda: 0, sleep=pauses.append).fetch(
        ENTRY
    )
    assert pauses == [3]


def test_live_query_cache_and_snapshot():
    mapping = {
        ROOT + "/robots.txt": (404, ""),
        ROOT + "/api": (
            200,
            json.dumps({"query": {"pages": [{"index": 1, "fullurl": ENTRY["url"]}]}}),
        ),
        ENTRY["url"]: (200, HTML),
    }
    opener = Opener(mapping)
    c = Collector(MANIFEST, opener=opener)
    provider = WikiSearch(
        dict(MANIFEST, endpoint=ROOT + "/api", permitted=True, license="fixture"), c
    )
    first = provider.search("transport", 1)
    assert first == provider.search("transport costs", 1)
    assert opener.visited.count(ENTRY["url"]) == 1
    assert len(provider.snapshot.pages) == 1


def test_wildcard_robots_rule_applies_to_query():
    opener = Opener(
        {ROOT + "/robots.txt": (200, "User-agent: *\nDisallow: /*?private=*")}
    )
    with pytest.raises(ValueError, match="disallows"):
        Collector(MANIFEST, opener=opener).fetch(
            dict(ENTRY, url=ROOT + "/read?private=1")
        )


def test_live_catalog_fetches_only_ranked_sources_and_reuses_pages():
    from ampwm.live import CatalogSearch

    opener = Opener({ROOT + "/robots.txt": (404, ""), ROOT + "/article": (200, HTML)})
    catalog = dict(
        MANIFEST,
        catalog_timestamp="2026-12-05T00:00:00Z",
        pages=[dict(ENTRY, title="Transit", description="Waiting times")],
    )
    provider = CatalogSearch(catalog, Collector(catalog, opener=opener))
    assert provider.search("transit", 1) and provider.search("transit", 1)
    assert opener.visited == [ROOT + "/robots.txt", ROOT + "/article"]
