"""Closed-loop controller and budget-matched comparison policies.

One search call returns a result page (hits with snippets). A policy then chooses which
unread hits to read, within the page and token budgets. All policies share the index,
the relevance floor, the reading rules, the evidence graph and the synthesis; they
differ only in which queries they issue, which hits they read and when they stop.
"""

import re
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, fields
from datetime import datetime, timezone

import numpy as np

from .backends import Encoder, LSAEmbedder
from .common import bounded_number
from .graph import Cache, Graph, GraphSettings
from .language import ContrastiveNLI, LexicalNLI, entities, is_finding, looks_primary, profile
from .planner import Planner
from .retrieval import as_hit, best_ranges
from .similarity import figures

SYSTEMS = ("ampwm", "hybrid", "multiquery", "storm", "graphrag", "confidence")
ABLATIONS = {"planner", "feedback", "dependencies", "contradiction", "stopping"}
STANCE_MODES = {"plain", "contrastive-mean", "contrastive-max"}
MULTIQUERY = [
    ("evidence", "evidence findings"),
    ("comparison", "comparative outcomes"),
    ("limitations", "limitations conflicting results"),
]


@dataclass(frozen=True)
class Budget:
    # Resource limits (identical for every policy in a comparison).
    calls: int = 5
    pages: int = 10
    batch: int = 2
    serp: int = 10
    tokens: int = 12000
    seconds: float = 90
    cost_limit: float = 0
    search_price: float = 0
    page_price: float = 0
    min_hit_score: float = 0.0
    min_topic_ratio: float = 0.6
    require_entity: bool = True
    page_read_tokens: int = 400
    # AMP-WM controller coefficients (tuned on development tasks only).
    coverage_weight: float = 1
    independence_weight: float = 0.8
    conflict_weight: float = 1.2
    cost_weight: float = 0.15
    redundancy_weight: float = 0.45
    min_gain: float = 0.12
    prior_success: float = 1.0
    prior_failure: float = 1.0
    exhaust_after: int = 2
    gap_bonus: float = 0.3
    source_bonus: float = 0.1
    duplicate_penalty: float = 0.3
    copy_penalty: float = 0.3
    finding_bonus: float = 0.2
    study_bonus: float = 0.0
    review_bonus: float = 0.0
    effect_matching: bool = False
    # 0 keeps the raw retrieval score (v0.2-v0.4 runs replay unchanged). Above 0,
    # the score is min-max scaled within the hit list and multiplied by this weight,
    # so it lives on the same 0-1 scale as the bonus and penalty terms below.
    relevance_weight: float = 0.0
    # Shared graph and planner thresholds.
    top_m: int = 8
    min_relevance: float = 0.0
    strong_confidence: float = 0.7
    duplicate_jaccard: float = 0.8
    shared_figure_overlap: float = 0.25
    claim_merge: float = 0.9
    claims_per_page: int = 3
    # v0.3 stance rules (off by default so v0.2 runs replay unchanged).
    subject_gate: bool = False
    namesake_rule: bool = False
    # Stance from the claim alone ("plain") or contrasted with its negation (Perspectrum).
    stance_mode: str = "plain"
    lens_activate: float = 0.08
    lens_assign: float = 0.08
    lens_discover: float = 0.75

    def __post_init__(self):
        for f in fields(self):
            if f.type is str:
                if getattr(self, f.name) not in STANCE_MODES:
                    raise ValueError(f"{f.name} must be one of {sorted(STANCE_MODES)}")
                continue
            if f.type is bool:
                if not isinstance(getattr(self, f.name), bool):
                    raise ValueError(f"{f.name} must be true or false")
                continue
            bounded_number(f.name, getattr(self, f.name), integer=f.type is int)
        if self.batch < 1 or self.serp < 1:
            raise ValueError("batch and serp must be positive")


class Tracker:
    """Online yield estimates per action type and exhaustion of fruitless targets."""

    def __init__(self, b):
        self.b = b
        self.outcomes = defaultdict(lambda: [0, 0])
        self.failures = Counter()
        self.exhausted = set()
        self.empty_streak = 0

    def p_yield(self, action):
        success, failure = self.outcomes[action]
        a, f = self.b.prior_success, self.b.prior_failure
        return (success + a) / (success + failure + a + f) if a + f else 1.0

    def record(self, action, target, success, empty):
        self.empty_streak = self.empty_streak + 1 if empty else 0
        self.outcomes[action][0 if success else 1] += 1
        if success:
            self.failures[action, target] = 0
            return
        self.failures[action, target] += 1
        if empty or self.failures[action, target] >= self.b.exhaust_after:
            self.exhausted.add((action, target))


def actions(graph, system, disabled, history, b, tracker=None):
    tracker = tracker or Tracker(b)
    question = graph.profile.question
    if graph.profile.task_type == "verification":
        # The task text of a verification request includes the claims to check.
        extra = [
            c for c in graph.profile.claims if c.casefold() not in question.casefold()
        ]
        question = " ".join([question, *extra])
    candidates = []
    adaptive = system == "ampwm" and "feedback" not in disabled

    def add(action, target, query, value):
        if adaptive and (action, target) in tracker.exhausted:
            return
        repeat = sum(
            1 for r in history if r["action"] == action and r["target"] == target
        )
        p = tracker.p_yield(action) if adaptive else 1.0
        gain = value * p / (1 + repeat)
        score = (
            gain
            - b.cost_weight * (1 + b.search_price)
            - b.redundancy_weight * tracker.failures[action, target]
        )
        candidates.append(
            dict(
                action=action,
                target=target,
                query=query,
                score=round(score, 6),
                value=round(value, 6),
                p_yield=round(p, 4),
            )
        )

    if not history or system == "hybrid":
        add("search", "question", question, b.coverage_weight)
    elif system == "confidence":

        def best(c):
            return max((e["confidence"] for e in graph.evidence[c]), default=0)

        weak = min(graph.claims, key=best, default=None)
        if weak is None or best(weak) < 0.9:
            add("relevance", weak or "question", graph.claims.get(weak, question), 1)
    elif system == "graphrag":
        key = max(graph.claims, key=lambda c: len(graph.evidence[c]), default=None)
        add(
            "neighborhood",
            key or "question",
            question + " " + graph.claims.get(key, ""),
            1,
        )
    elif system in {"multiquery", "storm"} or "feedback" in disabled:
        plan = (
            MULTIQUERY
            if system == "multiquery"
            else [(name, desc) for name, desc in graph.lenses.items()]
        )
        if plan:
            name, desc = plan[(len(history) - 1) % len(plan)]
            add(
                "perspective" if system != "multiquery" else "aspect",
                name,
                question + " " + desc,
                1,
            )
        else:
            add("search", "question", question, 1)
    else:
        research = graph.profile.task_type == "research"
        # Perspective gaps steer open research; a verification request is about its
        # claims, so its actions target the claims only.
        for name in graph.gaps if research else ():
            add("aspect", name, question + " " + graph.lenses[name], b.coverage_weight)
        if research:
            # Breadth: the next unread results for the question itself.
            add("explore", "question", question, b.coverage_weight * 0.5)
        uncovered = [
            (key, claim)
            for key, claim in graph.claims.items()
            if not graph.evidence[key]
            and not (adaptive and ("claim", key) in tracker.exhausted)
        ]
        if len(uncovered) >= 2:
            # One query for several unevidenced claims: each read page can serve a
            # different claim, so the call is worth up to `batch` claims.
            add(
                "claims",
                "uncovered",
                " ".join(c for _, c in uncovered),
                b.coverage_weight * min(b.batch, len(uncovered)) * 0.6,
            )
        for key, claim in graph.claims.items():
            links = graph.evidence[key]
            labels = {e["stance"] for e in links}
            independent = {e["origin_cluster"] for e in links}
            if not links:
                add("claim", key, claim, b.coverage_weight)
                continue
            if "contradiction" not in disabled:
                if {"refutes", "supports"} <= labels:
                    add(
                        "cross-check",
                        key,
                        claim + " independent replication comparison",
                        b.conflict_weight,
                    )
                elif "refutes" not in labels:
                    add(
                        "challenge",
                        key,
                        claim + " replication audit contrary evidence",
                        b.conflict_weight * 0.5,
                    )
            if len(independent) < 2:
                add(
                    "primary",
                    key,
                    claim + " original study data method",
                    b.independence_weight,
                )
        if not candidates and not graph.pages:
            add("search", "question", question, b.coverage_weight * 0.35)
    return sorted(
        candidates, key=lambda a: (-a["score"], a["action"], str(a["target"]))
    )


def _progress(old, new, action, target):
    """Did the last call add what its action was for?"""

    def signature(g, claim):
        return {(e["origin_cluster"], e["stance"]) for e in g.evidence.get(claim, [])}

    if action == "aspect":
        return target in new.covered and target not in old.covered
    if action == "claims":
        return any(new.evidence.get(c) and not old.evidence.get(c) for c in new.claims)
    if (
        action in {"claim", "cross-check", "challenge", "primary", "relevance"}
        and target in new.claims
    ):
        return bool(signature(new, target) - signature(old, target))
    before = {(c, s) for c in old.claims for s in signature(old, c)}
    after = {(c, s) for c in new.claims for s in signature(new, c)}
    return bool(after - before) or bool(new.covered - old.covered)


STUDY_TITLE = re.compile(
    r"\b(?:study|analysis|evaluation|findings|report|survey|trial|review|"
    r"independent|impact|effects?|outcomes?|changed)\b", re.I
)
STUDY_METHOD = re.compile(
    r"\b(?:surveyed|measured|interviewed|tracked|collected|fieldwork|"
    r"compared|analy[sz]ed|participants|respondents)\b", re.I
)


REVIEW_CUE = re.compile(
    r"\b(?:audits?|auditors?|review|replication|reanalysis|fact[ -]check|"
    r"counterevidence|no (?:significant )?(?:effect|change|difference))\b", re.I
)


def study_signal(hit):
    """Prefer research leads using only the result title and visible snippet."""
    method = looks_primary(hit.snippet) or bool(STUDY_METHOD.search(hit.snippet))
    return float(bool(STUDY_TITLE.search(hit.page.title))) + float(method)


def select(hits, system, disabled, graph, b, action, k, encode, prior=None):
    """Choose which unread hits to read. Baselines read the top-ranked hits."""
    if k <= 0 or not hits:
        return []
    if system != "ampwm" or "feedback" in disabled:
        return hits[:k]
    vectors = encode([h.snippet or h.page.title for h in hits])
    gap = np.zeros(len(hits))
    if graph.planner and graph.gaps:
        gap = (vectors @ graph.planner._lens_vectors(graph.gaps).T).max(axis=1)
    duplicate = np.zeros(len(hits))
    read = [n["text"] for n in graph.nodes.values() if n["type"] == "passage"]
    if read and action in {"search", "aspect", "explore"}:
        duplicate = (vectors @ encode(read).T).max(axis=1)
    known = {p.publisher.strip().casefold() for p in graph.pages}
    # Specific figures already seen in read evidence: a hit repeating them is most
    # likely a copy of a study we hold, which adds no independent evidence.
    seen = set()
    for links in graph.evidence.values():
        for e in links:
            seen |= figures(graph.nodes[e["passage"]]["text"])
    copies = [bool(figures(h.snippet) & seen) for h in hits]
    # Snippets that state a finding are more likely to hold evidence than ones that
    # only mention the topic (meeting notes, announcements).
    findings = [is_finding(h.snippet) for h in hits]
    relevance = [h.score for h in hits]
    if b.relevance_weight:
        # Retrieval scores in one hit list span only a few hundredths of cosine;
        # unscaled, the bonuses below decide the order on their own.
        low, high = min(relevance), max(relevance)
        span = high - low
        relevance = [
            b.relevance_weight * ((r - low) / span if span > 0 else 1.0)
            for r in relevance
        ]
    utility = [
        relevance[i]
        + b.gap_bonus * max(0.0, float(gap[i]))
        + b.source_bonus * (h.page.publisher.strip().casefold() not in known)
        - b.duplicate_penalty * max(0.0, float(duplicate[i]))
        - b.copy_penalty * copies[i]
        + b.finding_bonus * findings[i]
        + (b.study_bonus * study_signal(h) if b.study_bonus else 0.0)
        + (b.review_bonus if b.review_bonus and REVIEW_CUE.search(h.page.title) else 0.0)
        + (prior(h) if prior is not None else 0.0)
        for i, h in enumerate(hits)
    ]
    order = sorted(range(len(hits)), key=lambda i: (-utility[i], i))
    if action == "claims":
        # Spread the reads over different unevidenced claims.
        open_claims = [c for key, c in graph.claims.items() if not graph.evidence[key]]
        if open_claims:
            best = (vectors @ encode(open_claims).T).argmax(axis=1)
            chosen, used = [], set()
            for i in order:
                if best[i] not in used:
                    chosen.append(i)
                    used.add(best[i])
                if len(chosen) == k:
                    break
            chosen += [i for i in order if i not in chosen][: k - len(chosen)]
            return [hits[i] for i in chosen]
    return [hits[i] for i in order[:k]]


def run(
    task,
    index,
    budget=None,
    system="ampwm",
    disabled=(),
    nli=None,
    clock=time.perf_counter,
    *,
    oracle=False,
):
    if system not in SYSTEMS or set(disabled) - ABLATIONS:
        raise ValueError("Unknown policy or ablation")
    b, nli = budget or Budget(), nli or LexicalNLI()
    if b.stance_mode != "plain":
        nli = ContrastiveNLI(nli, b.stance_mode.split("-", 1)[1])
    use_planner = "planner" not in disabled and system in {"ampwm", "storm"}
    prof = profile(task, use_planner, oracle)
    live = hasattr(index, "collector")
    encode = getattr(index, "encode", None)
    if encode is None:
        encode = Encoder(LSAEmbedder().fit([prof.question, *prof.claims]))
    planner = (
        Planner(
            encode,
            activate=b.lens_activate,
            assign=b.lens_assign,
            discover=b.lens_discover,
        ).start(prof)
        if use_planner
        else None
    )
    settings = GraphSettings.from_budget(b)
    started = clock()
    if live:
        index.collector.deadline = index.collector.clock() + b.seconds
    history, pages, reads, retrieved = [], {}, {}, []
    fetched = set()
    spent, tokens = 0.0, 0
    tracker = Tracker(b)
    cache = Cache()

    def build():
        return Graph(
            prof,
            list(pages.values()),
            index.snapshot.version,
            nli,
            "dependencies" not in disabled,
            planner,
            expired=lambda: clock() - started >= b.seconds,
            reads=reads,
            encode=encode,
            cache=cache,
            settings=settings,
        )

    # Shared topicality gate: a page must be about the task question (relative to the
    # best-matching page in the corpus), whatever query surfaced it. Live search
    # engines rank by their own relevance, so the gate applies to frozen corpora only.
    topic_scores = (
        index.page_scores(prof.question) if hasattr(index, "page_scores") else {}
    )
    top_topic = max(topic_scores.values(), default=0.0)

    names = [n.casefold() for n in entities(prof.question)] if b.require_entity else []

    def topical(hit):
        if names:
            text = (hit.page.title + " " + hit.page.text).casefold()
            if not any(n in text for n in names):
                return False
        if not topic_scores or top_topic <= 0:
            return True
        return topic_scores.get(hit.page.id, 0.0) >= b.min_topic_ratio * top_topic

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
        options = actions(graph, system, disabled, history, b, tracker)
        if not options:
            reason = (
                "sufficient_confidence" if system == "confidence" else "no_candidates"
            )
            break
        if system == "ampwm" and "stopping" not in disabled and history:
            if options[0]["score"] < b.min_gain:
                reason = "low_marginal_gain"
                break
            if tracker.empty_streak >= b.exhaust_after:
                reason = "no_new_relevant_results"
                break
        action = options[0]
        boosts = {}
        if system == "graphrag":
            for edge in graph.edges:
                if edge["type"] == "cites":
                    boosts[edge["to"]] = 0.25
        hits = index.search(
            action["query"],
            b.serp,
            exclude=fetched,
            min_score=0.0 if live else b.min_hit_score,
            diversify=system == "multiquery" or (not history and planner is not None),
            prefer_primary=action["action"] == "primary",
            boosts=boosts,
        )
        hits = [as_hit(h) for h in hits]
        hits = [h for h in hits if h.page.id not in fetched and topical(h)]
        spent += b.search_price

        def relevant_sentences(texts):
            sentences = [
                s.strip() for t in texts for s in re.split(r"(?<=[.!?])\s+", t)
            ]
            if prof.effect_question:
                sentences = [s for s in sentences if is_finding(s)]
            return [s for s in sentences if s]

        if planner is not None:
            planner.observe(relevant_sentences(h.snippet for h in hits))
        k = min(b.batch, remaining)
        if b.page_price:
            k = min(k, int((b.cost_limit - spent + 1e-12) / b.page_price))
        chosen = select(
            hits, system, disabled, graph, b, action["action"], k, encode,
            prior=getattr(index, "evidence_prior", None),
        )
        added, read_tokens = [], 0
        for hit in chosen:
            page = hit.page
            fetched.add(page.id)
            spent += b.page_price
            if clock() - started >= b.seconds:
                continue
            ranges = None
            count = len(page.text.split())
            if count > b.page_read_tokens:
                if hit.passages and hasattr(index, "read_ranges"):
                    ranges = index.read_ranges(hit)
                else:
                    ranges = best_ranges(page, action["query"], b.page_read_tokens)
                count = sum(len(page.text[s:e].split()) for s, e in ranges)
            if tokens + count > b.tokens:
                continue
            pages[page.id], reads[page.id] = page, ranges
            tokens += count
            read_tokens += count
            added.append(page.id)
            retrieved.append(page.id)
        if planner is not None and added:
            planner.observe(
                relevant_sentences(
                    s for pid in added for _, _, s in pages[pid].spans()
                )[:200]
            )
        record = dict(
            step=len(history) + 1,
            timestamp=datetime.now(timezone.utc).isoformat(),
            **action,
            candidates=options[:12],
            hits=[h.page.id for h in hits],
            scores=[round(h.score, 6) for h in hits],
            added=added,
            read_tokens=read_tokens,
            gaps_before=graph.gaps,
        )
        if added or graph.snapshot != index.snapshot.version:
            new = build()
            success = _progress(graph, new, action["action"], action["target"])
            graph = new
        else:
            success = False
        tracker.record(action["action"], action["target"], success, empty=not hits)
        record["useful"] = success
        history.append(record)
    statements = graph.statements()
    evidenced = {e["document"] for links in graph.evidence.values() for e in links}
    return {
        "task": task.get("id", prof.question),
        "question": prof.question,
        "profile": asdict(prof),
        "system": system,
        "disabled": sorted(disabled),
        "oracle_perspectives": prof.oracle,
        "model": nli.version,
        "retriever": getattr(index, "version", type(index).__name__),
        "budget": asdict(b),
        "snapshot": index.snapshot.version,
        "retrieved": retrieved,
        "reads": {k: v for k, v in reads.items() if v is not None},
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
            "wasted_pages": len(set(pages) - evidenced),
            "retrieval_tokens": tokens,
            "latency_seconds": clock() - started,
            "estimated_cost": round(spent, 10),
        },
    }


def report(result):
    lines = [
        "# " + result["question"],
        "",
        f"Policy: {result['system']} | Snapshot: {result['snapshot']} | "
        f"Inference: {result['model']}",
        "",
    ]
    for row in result["statements"]:
        counts = row["independent_origins"]
        if row["status"] == "disputed":
            interpretation = (
                "Independent sources disagree: both the claim and its negation have "
                "strong support."
            )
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
            interpretation = (
                f"Supporting passages trace to {counts.get('supports', 0)} "
                "estimated independent source groups."
            )
        lines.extend(
            [
                f"## {row['claim']}",
                "",
                f"Assessment: **{row['status']}** (confidence: "
                f"{row.get('confidence_level', 'n/a')}). {interpretation}",
            ]
        )
        for stance, count in row["independent_origins"].items():
            publishers = row.get("publisher_groups", {}).get(stance, count)
            lines.append(
                f"- {stance}: {count} independent origin group(s), "
                f"{publishers} publisher(s)."
            )
        if row.get("weak_dissent"):
            lines.append(
                "- Weak dissent (below the confidence threshold): "
                + ", ".join(row["weak_dissent"])
                + "."
            )
        for e in row["citations"]:
            lines.append(
                f"- {e['stance']} · {e['publisher']} · [{e['start']}, {e['end']}) · "
                f"{e['timestamp']} · “{e['quote'][:180]}” [source]({e['url']})"
            )
        lines.append("")
    if not result["statements"]:
        lines.append("Insufficient relevant evidence to formulate a conclusion.")
    origins = result["graph"].get("perspective_origins", {})
    lines.extend(
        [
            "## Unresolved questions",
            "",
            "Perspectives considered: "
            + (
                ", ".join(f"{k} ({v})" for k, v in origins.items())
                or "none (planner disabled)"
            )
            + ".",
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
