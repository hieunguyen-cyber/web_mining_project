"""Closed-loop controller and budget-matched comparison policies."""

import time
from datetime import datetime, timezone
from functools import lru_cache
from collections import Counter
from dataclasses import asdict, dataclass, fields

from .common import bounded_number
from .graph import Graph
from .language import LexicalNLI, profile

SYSTEMS = ("ampwm", "hybrid", "multiquery", "storm", "graphrag", "confidence")
ABLATIONS = {"planner", "feedback", "dependencies", "contradiction", "stopping"}


@dataclass(frozen=True)
class Budget:
    calls: int = 5
    pages: int = 10
    batch: int = 2
    tokens: int = 12000
    seconds: float = 90
    cost_limit: float = 0
    search_price: float = 0
    page_price: float = 0
    coverage_weight: float = 1
    independence_weight: float = 0.8
    conflict_weight: float = 1.2
    cost_weight: float = 0.15
    redundancy_weight: float = 0.45
    min_gain: float = 0.12

    def __post_init__(self):
        for f in fields(self):
            bounded_number(f.name, getattr(self, f.name), integer=f.type is int)
        if self.batch < 1:
            raise ValueError("batch must be positive")


def actions(graph, system, disabled, history, b):
    question = graph.profile.question
    candidates = []
    used = Counter((r["action"], r["target"]) for r in history)
    lenses = list(graph.lenses.items())

    def add(action, target, query, coverage=0, independence=0, dispute=0):
        repeat = used[action, target]
        redundancy = sum(
            1
            for r in history
            if r["action"] == action and r["target"] == target and not r["added"]
        )
        gain = (
            b.coverage_weight * coverage
            + b.independence_weight * independence
            + b.conflict_weight * dispute
        ) / (1 + repeat)
        score = (
            gain
            - b.cost_weight * (1 + b.search_price)
            - b.redundancy_weight * redundancy
        )
        candidates.append(
            dict(action=action, target=target, query=query, score=round(score, 6))
        )

    if not history or system == "hybrid":
        add("search", "question", question, 1)
    elif system == "confidence":
        weak = min(
            graph.claims,
            key=lambda c: max((e["confidence"] for e in graph.evidence[c]), default=0),
            default=None,
        )
        confidence = (
            max((e["confidence"] for e in graph.evidence[weak]), default=0)
            if weak
            else 0
        )
        if confidence < 0.9:
            add("relevance", weak or "question", graph.claims.get(weak, question), 1)
    elif system == "graphrag":
        # Expand the current graph neighborhood via named sources and most connected claims.
        key = max(graph.claims, key=lambda c: len(graph.evidence[c]), default=None)
        add(
            "neighborhood",
            key or "question",
            question + " " + graph.claims.get(key, ""),
            1,
        )
    elif system in {"multiquery", "storm"} or "feedback" in disabled:
        plan = (
            list(graph.profile.lenses.items())
            if system != "multiquery"
            else [
                ("evidence", "evidence findings"),
                ("comparison", "comparative outcomes"),
                ("limitations", "limitations conflicting results"),
            ]
        )
        if plan:
            name, desc = plan[(len(history) - 1) % len(plan)]
            add(
                "perspective" if system == "storm" else "aspect",
                name,
                question + " " + desc,
                1,
            )
        else:
            add("search", "question", question, 1)
    else:
        for name, desc in lenses:
            if name in graph.gaps:
                add("aspect", name, question + " " + desc, 1)
        for key, claim in graph.claims.items():
            links = graph.evidence[key]
            labels = {e["stance"] for e in links}
            independent = {e["origin_cluster"] for e in links}
            if "contradiction" not in disabled and {"refutes", "supports"} <= labels:
                add(
                    "cross-check",
                    key,
                    claim + " independent replication comparison disagreement",
                    dispute=1.5,
                )
            if len(independent) < 2:
                add(
                    "primary",
                    key,
                    claim + " primary study original data method",
                    independence=1.2,
                )
        if len(graph.covered) >= 2:
            name = ", ".join(sorted(graph.covered)[:2])
            add("compare", name, question + " " + name + " comparison", coverage=0.45)
        if not candidates or not graph.pages:
            add("search", "question", question, coverage=0.35)
    return sorted(candidates, key=lambda a: -a["score"])


def run(
    task,
    index,
    budget=None,
    system="ampwm",
    disabled=(),
    nli=None,
    clock=time.monotonic,
):
    if system not in SYSTEMS or set(disabled) - ABLATIONS:
        raise ValueError("Unknown policy or ablation")
    b, nli = budget or Budget(), nli or LexicalNLI()
    planner = "planner" not in disabled and system in {"ampwm", "storm"}
    prof = profile(task, planner)
    started = clock()
    if hasattr(index, "collector"):
        index.collector.deadline = index.collector.clock() + b.seconds
    history, pages, retrieved = [], {}, []
    fetched = set()
    spent, tokens = 0.0, 0

    class CachedInference:
        version = nli.version
        infer = staticmethod(lru_cache(maxsize=8192)(nli.infer))

    inference = CachedInference()

    def build():
        return Graph(
            prof,
            list(pages.values()),
            index.snapshot.version,
            inference,
            "dependencies" not in disabled,
            planner,
            expired=lambda: clock() - started >= b.seconds,
        )

    graph = build()
    while True:
        remaining = b.pages - len(fetched)
        if clock() - started >= b.seconds:
            reason = "time_budget"
        elif len(history) >= b.calls:
            reason = "search_budget"
        elif remaining <= 0:
            reason = "page_budget"
        elif tokens >= b.tokens:
            reason = "token_budget"
        elif spent + b.search_price > b.cost_limit + 1e-12 or (
            b.page_price
            and spent + b.search_price + b.page_price > b.cost_limit + 1e-12
        ):
            reason = "cost_budget"
        else:
            reason = ""
        if reason:
            break
        options = actions(graph, system, disabled, history, b)
        if not options or (
            system == "ampwm"
            and "stopping" not in disabled
            and history
            and options[0]["score"] < b.min_gain
        ):
            reason = "low_marginal_gain" if options else "sufficient_confidence"
            break
        action = options[0]
        offset = sum(len(r["hits"]) for r in history if r["query"] == action["query"])
        k = min(b.batch, remaining)
        if b.page_price:
            k = min(
                k, int((b.cost_limit - spent - b.search_price + 1e-12) / b.page_price)
            )
        boosted = {}
        if (
            system == "ampwm"
            and "feedback" not in disabled
            and history
            and not hasattr(index, "collector")
        ):
            # Suppress already-read pages on follow-up searches, while keeping the raw hits.
            boosted = {key: -1.0 for key in fetched}
            offset = 0
        if system == "graphrag":
            for edge in graph.edges:
                if edge["type"] == "cites":
                    boosted[edge["to"]] = 0.25
        hits = index.search(
            action["query"],
            k,
            offset=offset,
            diversify=system == "multiquery" or (not history and planner),
            prefer_primary=action["action"] == "primary",
            boosts=boosted,
        )
        spent += b.search_price
        added = []
        for page, score in hits:
            if page.id in fetched:
                continue
            fetched.add(page.id)
            spent += b.page_price
            if clock() - started >= b.seconds:
                continue
            count = len(page.text.split())
            if tokens + count > b.tokens:
                continue
            pages[page.id] = page
            tokens += count
            added.append(page.id)
            retrieved.append(page.id)
        history.append(
            dict(
                step=len(history) + 1,
                timestamp=datetime.now(timezone.utc).isoformat(),
                **action,
                candidates=options,
                hits=[p.id for p, _ in hits],
                scores=[s for _, s in hits],
                added=added,
                gaps_before=graph.gaps,
            )
        )
        if added or graph.snapshot != index.snapshot.version:
            graph = build()
    statements = graph.statements()
    return {
        "task": task.get("id", prof.question),
        "question": prof.question,
        "profile": asdict(prof),
        "system": system,
        "disabled": sorted(disabled),
        "model": nli.version,
        "budget": asdict(b),
        "snapshot": index.snapshot.version,
        "retrieved": retrieved,
        "decisions": [
            *history,
            {
                "action": "STOP",
                "reason": reason,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            },
        ],
        "graph": graph.export(),
        "statements": statements,
        "resources": {
            "search_calls": len(history),
            "pages_fetched": len(fetched),
            "pages_admitted": len(pages),
            "retrieval_tokens": tokens,
            "latency_seconds": clock() - started,
            "estimated_cost": round(spent, 10),
        },
    }


def report(result):
    lines = [
        "# " + result["question"],
        "",
        f"Policy: {result['system']} | Snapshot: {result['snapshot']}",
        "",
    ]
    for row in result["statements"]:
        counts = row["independent_origins"]
        if row["status"] == "disputed":
            interpretation = "Sources disagree. The available passages support both the claim and its negation."
        elif row["status"] == "insufficient":
            interpretation = "No retrieved passage establishes this proposition."
        elif row["status"] == "qualified":
            interpretation = (
                "The cited evidence limits the scope or certainty of this claim."
            )
        elif row["status"] == "refuted":
            interpretation = "The cited evidence contradicts this claim."
        elif counts.get("supports", 0) == 1:
            interpretation = "Support traces to one estimated source group."
        else:
            interpretation = f"Supporting passages trace to {counts.get('supports', 0)} estimated source groups."
        lines.extend(
            [
                f"## {row['claim']}",
                "",
                f"Assessment: **{row['status']}**. {interpretation}",
            ]
        )
        for stance, count in row["independent_origins"].items():
            lines.append(f"- {stance}: {count} distinct estimated origin group(s).")
        for e in row["citations"]:
            lines.append(
                f"- {e['stance']} · {e['publisher']} · [{e['start']}, {e['end']}) · "
                f"{e['timestamp']} · “{e['quote'][:180]}” [source]({e['url']})"
            )
        lines.append("")
    if not result["statements"]:
        lines.append("Insufficient relevant evidence to formulate a conclusion.")
    lines.extend(
        [
            "## Unresolved questions",
            "",
            "Missing perspectives: "
            + (", ".join(result["graph"]["gaps"]) or "none identified")
            + ".",
            "Disputed claims: "
            + str(sum(s["status"] == "disputed" for s in result["statements"]))
            + ".",
            "Stopped: " + result["decisions"][-1]["reason"] + ".",
        ]
    )
    return "\n".join(lines) + "\n"
