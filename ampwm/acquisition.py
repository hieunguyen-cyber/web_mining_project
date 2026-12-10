"""Bounded collection of explicitly permitted public pages for snapshot replay."""

import re
import time
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.parse import urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from protego import Protego

from bs4 import BeautifulSoup

from .common import bounded_number, url_key
from .data import Page, Snapshot

AGENT = "AMPWM/0.1"
REDIRECT = {301, 302, 303, 307, 308}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def extract(html, requested, final, redirects, captured, entry, hosts):
    soup = BeautifulSoup(html, "html.parser")

    def meta(name):
        tag = soup.find("meta", attrs={"property": name}) or soup.find(
            "meta", attrs={"name": name}
        )
        return tag.get("content", "").strip() if tag else ""

    def link(raw):
        try:
            value = urljoin(final, raw)
            url_key(value)
            return value
        except ValueError:
            return ""

    canonical = soup.select_one('link[rel~="canonical"][href]')
    preferred = link(canonical["href"]) if canonical else final
    if urlsplit(preferred).hostname not in hosts:
        preferred = final
    title = meta("og:title") or (
        soup.title.get_text(" ", strip=True) if soup.title else final
    )
    publisher = entry.get("publisher") or meta("og:site_name")
    published = meta("article:published_time")
    author = meta("author")
    for tag in soup.select(
        "script, style, header, nav, footer, aside, form, noscript, template"
    ):
        tag.decompose()
    body = soup.find("article") or soup.find("main") or soup.body or soup
    refs = [
        link(a["href"]) for a in body.select("a[href]") if not a["href"].startswith("#")
    ]
    origins = [link(a["cite"]) for a in body.select("blockquote[cite], q[cite]")]
    for anchor in body.select("a[href]"):
        context = anchor.parent.get_text(" ", strip=True)
        if re.search(
            r"originally (?:published|reported) (?:by|at|in)|republished (?:from|with permission from)",
            context,
            re.I,
        ):
            origins.append(link(anchor["href"]))
    blocks = body.select("p,li,h1,h2,h3,tr")
    text = (
        "\n".join(
            t.get_text(" ", strip=True) for t in blocks if not t.find(["p", "li", "tr"])
        )
        if blocks
        else body.get_text(" ", strip=True)
    )
    return Page(
        requested,
        title,
        text,
        captured,
        publisher,
        published,
        author,
        preferred,
        tuple(redirects),
        tuple(dict.fromkeys(filter(None, refs))),
        tuple(dict.fromkeys([*filter(None, origins), *entry.get("origins", [])])),
        entry["license"],
        entry.get("primary", False),
    )


class Collector:
    def __init__(
        self, manifest, *, opener=None, clock=time.monotonic, sleep=time.sleep
    ):
        self.hosts = set(manifest["allowed_hosts"])
        self.delay = manifest.get("delay_seconds", 1.0)
        self.timeout = manifest.get("timeout_seconds", 10)
        self.max_bytes = manifest.get("max_bytes", 2_000_000)
        self.limit = manifest.get("max_requests", 100)
        for name, val in [
            ("delay_seconds", self.delay),
            ("timeout_seconds", self.timeout),
            ("max_bytes", self.max_bytes),
            ("max_requests", self.limit),
        ]:
            bounded_number(name, val, integer=name in {"max_requests", "max_bytes"})
        if self.timeout <= 0:
            raise ValueError("timeout_seconds must be positive")
        self.opener = opener or build_opener(NoRedirect())
        self.clock, self.sleep = clock, sleep
        self.last, self.robots = {}, {}
        self.requests = 0
        self.deadline = float("inf")

    def _request(self, url):
        url_key(url)
        host = urlsplit(url).hostname
        if host not in self.hosts:
            raise ValueError(f"Host outside permitted manifest: {host}")
        if self.requests >= self.limit:
            raise ValueError("HTTP request budget exhausted")
        delay = self.delay
        robots = self.robots.get(urlsplit(url)[:2])
        if robots:
            delay = max(delay, robots.crawl_delay(AGENT) or 0)
            rate = robots.request_rate(AGENT)
            if rate and rate.requests:
                delay = max(delay, rate.seconds / rate.requests)
        wait = self.last.get(host, float("-inf")) + delay - self.clock()
        if self.clock() + max(0, wait) >= self.deadline:
            raise ValueError("Retrieval time budget exhausted")
        if wait > 0:
            self.sleep(wait)
        self.requests += 1
        self.last[host] = self.clock()
        try:
            response = self.opener.open(
                Request(url, headers={"User-Agent": AGENT}),
                timeout=min(self.timeout, max(0.001, self.deadline - self.clock())),
            )
        except HTTPError as exc:
            response = exc
        with response as r:
            data = r.read(self.max_bytes + 1)
            if len(data) > self.max_bytes:
                raise ValueError("Response exceeds byte budget")
            return r.status, r.headers, data

    def _allowed(self, url):
        parts = urlsplit(url)
        key = parts[:2]
        if key not in self.robots:
            status, _, raw = self._request(
                f"{parts.scheme}://{parts.netloc}/robots.txt"
            )
            if status in (404, 410):
                robots = Protego.parse("")
            elif status == 200:
                robots = Protego.parse(raw.decode("utf-8", "replace"))
            else:
                raise ValueError(f"Cannot establish robots policy (HTTP {status})")
            self.robots[key] = robots
        return self.robots[key].can_fetch(url, AGENT)

    def fetch(self, entry):
        url = entry["url"]
        if not entry.get("license") or entry.get("permitted") is not True:
            raise ValueError(
                "Manifest requires a permission record and license/terms basis"
            )
        redirects = []
        for _ in range(6):
            if not self._allowed(url):
                raise ValueError(f"robots.txt disallows {url}")
            status, headers, body = self._request(url)
            if status in REDIRECT and headers.get("Location"):
                url = urljoin(url, headers["Location"])
                redirects.append(url)
                continue
            if status != 200 or headers.get_content_type() not in {
                "text/html",
                "application/xhtml+xml",
            }:
                raise ValueError(
                    f"Expected HTML page, got HTTP {status} {headers.get_content_type()}"
                )
            return extract(
                body,
                entry["url"],
                url,
                redirects,
                datetime.now(timezone.utc).isoformat(),
                entry,
                self.hosts,
            )
        raise ValueError("Redirect limit reached")


def capture(manifest, cache=None, refresh=False, collector=None):
    collector = collector or Collector(manifest)
    by_url = {p.url: p for p in cache.pages.values()} if cache and not refresh else {}
    pages, log = {}, []
    for entry in manifest["pages"]:
        url = entry["url"]
        try:
            if (
                urlsplit(url).hostname not in collector.hosts
                or entry.get("permitted") is not True
                or not entry.get("license")
            ):
                raise ValueError("Source is outside the permitted manifest")
            page = by_url.get(url)
            cached = page is not None
            page = page or collector.fetch(entry)
            pages.setdefault(page.id, page)
            log.append(
                {
                    "url": url,
                    "state": "cached" if cached else "fetched",
                    "document": page.id,
                }
            )
        except (OSError, ValueError) as exc:
            log.append({"url": url, "state": "error", "reason": str(exc)})
    return Snapshot(pages.values()), log
