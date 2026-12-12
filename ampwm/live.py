"""Query-driven MediaWiki discovery over an explicitly permitted origin."""

import json
from urllib.parse import urlencode, urlsplit

from .acquisition import Collector
from .common import url_key
from .data import Page, Snapshot
from .retrieval import Hit, Index


class WikiSearch:
    """Use the public search ranking; cache fetched pages across adaptive actions."""

    def __init__(self, manifest, collector=None):
        self.collector = collector or Collector(manifest)
        self.endpoint = manifest["endpoint"]
        url_key(self.endpoint)
        host = urlsplit(self.endpoint).hostname
        if (
            host not in self.collector.hosts
            or not manifest.get("license")
            or manifest.get("permitted") is not True
        ):
            raise ValueError("Search requires a permitted endpoint and license basis")
        self.permission = {
            "permitted": True,
            "license": manifest["license"],
            "publisher": manifest.get("publisher", host),
        }
        self.cache = {}
        self.snapshot = Snapshot([])
        self.log = []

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
        params = {
            "action": "query",
            "generator": "search",
            "gsrsearch": query,
            "gsrlimit": min(50, k + len(exclude)),
            "gsroffset": offset,
            "gsrnamespace": 0,
            "prop": "info",
            "inprop": "url",
            "format": "json",
            "formatversion": 2,
        }
        url = self.endpoint + "?" + urlencode(params)
        if not self.collector._allowed(url):
            raise ValueError("Search endpoint is disallowed by robots.txt")
        status, _, body = self.collector._request(url)
        if status != 200:
            raise ValueError(f"Search endpoint returned HTTP {status}")
        response = json.loads(body)
        if "error" in response:
            raise ValueError(
                f"Search API error: {response['error'].get('code', 'unknown')}"
            )
        hits = []
        entries = sorted(
            response.get("query", {}).get("pages", []), key=lambda r: r["index"]
        )
        for row in entries:
            if len(hits) >= k:
                break
            source = row["fullurl"]
            try:
                page = self.cache.get(source)
                if page is None:
                    page = self.collector.fetch(dict(self.permission, url=source))
                    self.cache[source] = page
                if page.id in exclude:
                    continue
                snippet = " ".join(page.text.split()[:40])
                hits.append(Hit(page, 1 / max(1, row["index"]), (), snippet))
            except (ValueError, OSError) as exc:
                self.log.append({"query": query, "url": source, "error": str(exc)})
        self.snapshot = Snapshot({p.id: p for p in self.cache.values()}.values())
        self.log.append(
            {"query": query, "offset": offset, "results": [p.url for p, _ in hits]}
        )
        return hits


class CatalogSearch:
    """Rank a declared source catalog, then fetch only the selected public pages."""

    def __init__(self, manifest, collector=None):
        self.collector = collector or Collector(manifest)
        self.entries = {}
        metadata = []
        for entry in manifest["pages"]:
            if entry.get("permitted") is not True or not entry.get("license"):
                raise ValueError("Catalog source lacks a permission record")
            doc = Page(
                entry["url"],
                entry["title"],
                entry["description"],
                manifest["catalog_timestamp"],
                primary=entry.get("primary", False),
            )
            self.entries[doc.id] = entry
            metadata.append(doc)
        self.index = Index(Snapshot(metadata))
        self.cache, self.log = {}, []
        self.snapshot = Snapshot([])

    def search(self, query, k, *, exclude=(), **kwargs):
        hidden = {m for m, page in self.cache.items() if page.id in exclude}
        hits = self.index.search(query, k, exclude=hidden | set(exclude), **kwargs)
        results = []
        for hit in hits:
            meta = hit.page
            try:
                page = self.cache.get(meta.id)
                if page is None:
                    page = self.collector.fetch(self.entries[meta.id])
                    self.cache[meta.id] = page
                results.append(Hit(page, hit.score, (), hit.snippet))
            except (ValueError, OSError) as exc:
                self.log.append({"query": query, "url": meta.url, "error": str(exc)})
        self.snapshot = Snapshot({p.id: p for p in self.cache.values()}.values())
        self.log.append({"query": query, "results": [p.url for p, _ in results]})
        return results


def live_provider(manifest):
    kind = manifest.get("provider", "mediawiki")
    if kind == "catalog":
        return CatalogSearch(manifest)
    if kind == "mediawiki":
        return WikiSearch(manifest)
    raise ValueError(f"Unknown live provider: {kind}")
