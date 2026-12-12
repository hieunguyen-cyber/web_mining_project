"""Generate fixture v2: a deterministic synthetic corpus with a hidden generating process.

Usage:
    python scripts/build_fixture_v2.py [--out data/fixture_v2] [--seed 2026]

Every page, gold edge, origin group and rubric criterion is derived from one hidden
process per topic (which propositions exist, which are disputed or hedged, which pages
copy which). The system never reads the process, the gold or the rubric: pages carry
only text, title, publisher, dates and, for about half of the reprints, a real
upstream link (the `origins` field the HTML extractor fills from blockquote[cite]).

Design (docs/IMPROVEMENT_PLAN.md, section 1c):
- 36 topics (12 dev, 24 test), split by programme type so tuning never sees a test
  programme. Each topic has 4-5 perspectives with one proposition each.
- Evidence pages are 6-15 sentences: one evidence sentence, a method sentence and
  background or near-miss filler. Each topic also has 10-18 on-topic noise pages.
- Reprints (2-4 per topic) are reworded; half carry an upstream link, a quarter an
  "according to" attribution, a quarter only the copied figures.
- About half the topics have an independent refutation, worded and titled so it ranks
  low for the plain question. One proposition per topic has only hedged evidence.
- Hard provenance cases: an independent corroboration from the same publisher as the
  original study (one topic in three).
"""

import argparse
import hashlib
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ampwm.common import terms, write, write_text  # noqa: E402
from ampwm.data import Page, Snapshot  # noqa: E402

CAPTURED = "2026-11-01T00:00:00Z"
VERB = {"reduce": "reduced", "increase": "increased", "improve": "improved"}
REVERSE = {"reduce": "increased", "increase": "reduced", "improve": "worsened"}

# Hand-written paraphrase bank (structure level). {E} entity, {o} outcome, {O} outcome
# with a capital letter, {pct} a specific figure.
PARAPHRASES = {
    "reduce": {
        "support": [
            "The {E} reduced {o} by {pct} percent.",
            "{O} fell by {pct}% after the {E} was introduced.",
            "After the {E} began, {o} dropped {pct} percent.",
            "The {E} cut {o} by roughly {pct}%.",
            "There was a {pct} percent decrease in {o} following the {E}.",
        ],
        "refute": [
            "The {E} did not reduce {o}.",
            "{O} did not fall after the {E} was introduced.",
            "The audit found no reduction in {o} that could be attributed to the {E}.",
        ],
        "hedge": [
            "The {E} may have reduced {o}, although the evidence is preliminary.",
            "{O} appears to have fallen after the {E} began, but the sample was small.",
            "It is possible that the {E} reduced {o}.",
        ],
    },
    "increase": {
        "support": [
            "The {E} increased {o} by {pct} percent.",
            "{O} rose by {pct}% after the {E} was introduced.",
            "After the {E} began, {o} grew {pct} percent.",
            "The {E} raised {o} by roughly {pct}%.",
            "There was a {pct} percent increase in {o} following the {E}.",
        ],
        "refute": [
            "The {E} did not increase {o}.",
            "{O} did not rise after the {E} was introduced.",
            "The audit found no increase in {o} that could be attributed to the {E}.",
        ],
        "hedge": [
            "The {E} may have increased {o}, although the evidence is preliminary.",
            "{O} appears to have risen after the {E} began, but the sample was small.",
            "It is possible that the {E} increased {o}.",
        ],
    },
    "improve": {
        "support": [
            "The {E} improved {o}.",
            "{O} got better after the {E} was introduced.",
            "The {E} led to better {o}.",
            "Since the {E} began, {o} has improved markedly.",
            "Users reported better {o} under the {E}.",
        ],
        "refute": [
            "The {E} did not improve {o}.",
            "{O} did not get better after the {E} was introduced.",
            "The audit found no improvement in {o} under the {E}.",
        ],
        "hedge": [
            "The {E} may have improved {o}, although the evidence is preliminary.",
            "{O} appears to have improved after the {E} began, but the sample was small.",
            "It is possible that the {E} improved {o}.",
        ],
    },
    "method": [
        "Researchers at the {org} measured {o} at {n} sites over {m} months.",
        "The {org} collected data on {o} from {n} locations for {m} months.",
        "A team from the {org} analysed {o} records covering {n} sites and {m} months.",
    ],
    "method_survey": [
        "Researchers at the {org} surveyed {n} residents about {o} over {m} months.",
        "The {org} interviewed {n} people about {o} during {m} months of fieldwork.",
    ],
    "restate": [
        "The study covered {n} sites over {m} months.",
        "The findings were based on {n} sites tracked for {m} months.",
    ],
    "restate_survey": [
        "The study surveyed {n} residents over {m} months.",
        "The findings were based on interviews with {n} people.",
    ],
    "audit": [
        "Auditors from the {org} reviewed {o} records for {m} months.",
        "The {org} examined official figures on {o} across {n} sites.",
    ],
}

BACKGROUND = [
    "The {E} began operating in {month} {year}.",
    "The {operator} runs the {E}.",
    "The {E} serves the {district} district of {place}.",
    "Councillors approved the {E} after a public consultation.",
    "Local groups helped design the {E}.",
    "A launch event for the {E} was held in {month}.",
    "Staff received training before the {E} started.",
    "Leaflets about the {E} were posted across {district}.",
    "The pilot phase of the {E} lasted {weeks} weeks.",
    "The {operator} plans to review the {E} in {year2}.",
    "A website with details of the {E} went live in {month}.",
    "The {E} was one of several schemes announced that year.",
    "Questions about the {E} can be sent to the {operator}.",
    "Signs for the {E} were installed in {month}.",
]
NEAR_MISS = [
    "Officials said they would keep monitoring {o}.",
    "Residents asked at a public meeting how the {E} might affect {o}.",
    "The {operator} has not yet published figures on {o}.",
    "A consultation on {o} closed in {month}.",
    "Campaigners want more data on {o} before the {E} is extended.",
    "Councillors debated {o} at length but reached no conclusion.",
]
NOISE_TITLES = [
    "{E} timetable and opening details",
    "{E} community meeting notes",
    "History of the {E}",
    "{E} frequently asked questions",
    "Photos from the {E} launch",
    "{E} volunteer recruitment",
    "Council minutes mentioning the {E}",
    "{E} contract award notice",
    "{E} branding and signage",
    "{E} public consultation summary",
    "Letters to the editor about the {E}",
    "{E} staffing announcement",
    "{E} map and locations",
    "{E} press kit",
    "{Place} council newsletter",
    "{E} anniversary event",
    "Feedback invitation for {E} users",
    "{E} accessibility statement",
]
MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]
DISTRICTS = [
    "Northside",
    "Eastgate",
    "Old Town",
    "Riverside",
    "Hillcrest",
    "Westfield",
    "Southmead",
    "Harbour",
]

# (rubric lens, rubric description, outcome as written in sources, direction)
PROGRAMS = [
    (
        "night buses",
        "Transit Authority",
        [
            (
                "affordability",
                "what riders pay for trips after dark",
                "late-night travel costs",
                "reduce",
            ),
            (
                "workers",
                "journeys of people on late shifts",
                "commute times for shift workers",
                "reduce",
            ),
            (
                "accessibility",
                "use by riders with mobility impairments",
                "wheelchair access at night stops",
                "improve",
            ),
            (
                "security",
                "personal security while waiting",
                "reported assaults at bus stops",
                "reduce",
            ),
            (
                "reliability",
                "keeping to the published timetable",
                "on-time departures",
                "improve",
            ),
        ],
    ),
    (
        "refill stations",
        "Water Board",
        [
            (
                "affordability",
                "household outlay on drinks",
                "household spending on bottled water",
                "reduce",
            ),
            (
                "environment",
                "single-use packaging discarded",
                "plastic bottle litter",
                "reduce",
            ),
            (
                "equity",
                "provision for people without stable housing",
                "drinking water access for homeless residents",
                "improve",
            ),
            (
                "health",
                "illness during heatwaves",
                "heat-related illness on hot days",
                "reduce",
            ),
            (
                "high street",
                "custom for neighbouring retailers",
                "footfall at nearby shops",
                "increase",
            ),
        ],
    ),
    (
        "cool roofs",
        "Housing Department",
        [
            (
                "comfort",
                "how hot dwellings get",
                "indoor summer temperatures",
                "reduce",
            ),
            ("bills", "what tenants pay for power", "household energy bills", "reduce"),
            (
                "health",
                "hospital use in heatwaves",
                "heat-related hospital admissions",
                "reduce",
            ),
            (
                "equity",
                "benefits for poorer tenants",
                "comfort in low-income housing",
                "improve",
            ),
            (
                "upkeep",
                "maintenance of building fabric",
                "roof repair requests",
                "increase",
            ),
        ],
    ),
    (
        "evening libraries",
        "Library Service",
        [
            ("learners", "study habits of pupils", "student attendance", "increase"),
            (
                "access",
                "opening for people who work days",
                "access for shift workers",
                "improve",
            ),
            (
                "budget",
                "outlay for the extra hours",
                "library staffing costs",
                "increase",
            ),
            (
                "order",
                "disorder in the vicinity",
                "antisocial behaviour near libraries",
                "reduce",
            ),
            (
                "energy",
                "power consumption in cold months",
                "winter energy use",
                "increase",
            ),
        ],
    ),
    (
        "fare cap",
        "Transport Executive",
        [
            (
                "affordability",
                "money riders hand over each week",
                "weekly travel spending",
                "reduce",
            ),
            ("patronage", "how many people ride", "bus ridership", "increase"),
            (
                "equity",
                "mobility of poorer households",
                "travel by low-income households",
                "increase",
            ),
            (
                "congestion",
                "private vehicles entering the core",
                "car journeys into the centre",
                "reduce",
            ),
            (
                "operator finances",
                "money collected by the operator",
                "fare revenue",
                "reduce",
            ),
        ],
    ),
    (
        "bike share",
        "Active Travel Team",
        [
            (
                "emissions",
                "replacing brief motor journeys",
                "short car trips",
                "reduce",
            ),
            ("injuries", "people hurt while riding", "cycling injuries", "increase"),
            ("costs", "outlay for getting to work", "commuting costs", "reduce"),
            ("rail links", "connections to trains", "trips to the station", "increase"),
            (
                "older people",
                "uptake among seniors",
                "use by older residents",
                "increase",
            ),
        ],
    ),
    (
        "school meals programme",
        "Education Department",
        [
            ("attendance", "pupils turning up", "pupil attendance", "increase"),
            (
                "family budgets",
                "grocery outlay of parents",
                "family food spending",
                "reduce",
            ),
            ("nutrition", "children going without", "child hunger", "reduce"),
            (
                "inclusion",
                "uptake by poorer pupils",
                "participation by low-income pupils",
                "increase",
            ),
            ("waste", "uneaten food discarded", "food waste in schools", "increase"),
        ],
    ),
    (
        "street lighting upgrade",
        "Highways Department",
        [
            (
                "road safety",
                "crashes after dark",
                "night-time road collisions",
                "reduce",
            ),
            (
                "council budget",
                "power bills paid by the authority",
                "council electricity costs",
                "reduce",
            ),
            (
                "sky glow",
                "artificial brightness overhead",
                "light pollution",
                "increase",
            ),
            ("nightlife", "people out in the evening", "evening footfall", "increase"),
            ("wildlife", "nocturnal animals", "bat activity", "reduce"),
        ],
    ),
    (
        "flood barriers",
        "Rivers Agency",
        [
            (
                "property",
                "harm to dwellings when rivers rise",
                "flood damage to homes",
                "reduce",
            ),
            (
                "insurance",
                "cover prices for homeowners",
                "home insurance premiums",
                "reduce",
            ),
            ("habitat", "ecology of the waterway", "river habitat quality", "reduce"),
            (
                "downstream",
                "communities further along the waterway",
                "flooding downstream",
                "increase",
            ),
            (
                "business",
                "firms on the riverbank",
                "riverside business closures",
                "reduce",
            ),
        ],
    ),
    (
        "community clinics",
        "Health Board",
        [
            (
                "hospital demand",
                "pressure on emergency care",
                "emergency department visits",
                "reduce",
            ),
            (
                "equity",
                "care for people lacking cover",
                "care access for uninsured residents",
                "improve",
            ),
            ("costs", "outlay for running sites", "clinic running costs", "increase"),
            ("waits", "delay before seeing staff", "patient waiting times", "reduce"),
            (
                "prevention",
                "jabs in the cold season",
                "winter flu vaccinations",
                "increase",
            ),
        ],
    ),
    (
        "food waste collection",
        "Waste Services",
        [
            ("landfill", "material sent for burial", "landfill waste", "reduce"),
            ("council costs", "disposal outlay", "council disposal costs", "reduce"),
            (
                "participation",
                "households taking part",
                "household recycling participation",
                "increase",
            ),
            ("pests", "vermin complaints", "rat sightings", "increase"),
            (
                "emissions",
                "climate gases from rubbish",
                "methane emissions from waste",
                "reduce",
            ),
        ],
    ),
    (
        "low-traffic neighbourhoods",
        "Streets Team",
        [
            ("safety", "people hurt on streets", "road injuries", "reduce"),
            ("air", "pollutants people breathe", "nitrogen dioxide levels", "reduce"),
            (
                "displacement",
                "vehicles on perimeter routes",
                "traffic on boundary roads",
                "increase",
            ),
            ("trade", "takings of small retailers", "trade at local shops", "increase"),
            (
                "emergency services",
                "ambulance and fire timings",
                "emergency response times",
                "increase",
            ),
        ],
    ),
]
DEV_PROGRAMS = {"refill stations", "evening libraries", "bike share", "flood barriers"}
PLACES = [
    "Ashcombe",
    "Brindlewick",
    "Corravale",
    "Dunholt",
    "Elverby",
    "Fennick",
    "Garrowmere",
    "Haldane Cross",
    "Ilsmoor",
    "Jessop Hythe",
    "Kestrelby",
    "Larkholm",
    "Merriton",
    "Norbridge",
    "Ostwell",
    "Pellingham",
    "Quenby",
    "Ravensholt",
    "Saltmarsh End",
    "Tolverton",
    "Ullswick",
    "Varrington",
    "Wexmoor",
    "Yarlow",
    "Zelbourne",
    "Amberleigh",
    "Calderwick",
    "Dovemere",
    "Eastholt",
    "Fallowmere",
    "Greystow",
    "Iverholt",
    "Juniper Vale",
    "Kingsmere",
    "Lowenby",
    "Marrowfield",
]
ORGS = [
    "Records Laboratory",
    "Survey Cooperative",
    "Field Research Unit",
    "Civic Data Office",
    "Northgate Institute",
    "Halden Policy Group",
    "Public Evidence Centre",
    "Urban Observatory",
    "Community Research Trust",
    "Statistics Bureau",
    "Applied Policy Lab",
    "Evaluation Collective",
]
AUDITORS = [
    "Audit Observatory",
    "Independent Review Panel",
    "Accounts Commission",
    "Watchdog Trust",
]
OUTLETS = [
    "Regional Wire",
    "Weekly Digest",
    "Morning Ledger",
    "City Herald",
    "Community Newsletter",
    "Evening Courier",
    "Valley Post",
    "Metro Bulletin",
]
DECOY = ("tourism", "visitors from elsewhere", "tourist visits", "increase")


def slug(text):
    return "-".join(terms(text.replace("-", " "))) or "x"


def cap(text):
    return text[0].upper() + text[1:]


def fill(template, **slots):
    o = slots.get("o", "")
    return template.format(O=cap(o) if o else "", Place=slots.get("place", ""), **slots)


class Topic:
    def __init__(self, number, place, program, seed):
        self.number, self.place = number, place
        self.name, self.operator, aspects = program
        self.split = "dev" if self.name in DEV_PROGRAMS else "test"
        self.rng = random.Random(f"{seed}:{place}:{self.name}")
        self.E = f"{place} {self.name}"
        self.slug = slug(self.E)
        self.pages, self.origin, self.evidence = [], {}, []
        self.orgs = self.rng.sample(ORGS, len(ORGS))
        k = self.rng.choice([4, 5])
        chosen = sorted(self.rng.sample(range(len(aspects)), k))
        self.props = [
            dict(zip(("lens", "rubric", "o", "direction"), aspects[i])) for i in chosen
        ]
        unused = [aspects[i] for i in range(len(aspects)) if i not in chosen]
        self.decoy = dict(
            zip(("lens", "rubric", "o", "direction"), unused[0] if unused else DECOY)
        )
        for p in self.props:
            p["status"] = "supported"
            p["claim"] = f"{self.E} {VERB[p['direction']]} {p['o']}"
        hedged = self.rng.randrange(k)
        self.props[hedged]["status"] = "qualified"
        others = [i for i in range(k) if i != hedged]
        if self.rng.random() < 0.5:
            self.props[self.rng.choice(others)]["status"] = "disputed"
        plain = [i for i in range(k) if self.props[i]["status"] == "supported"]
        self.reversed = self.rng.choice(plain) if plain else None
        self.district = self.rng.choice(DISTRICTS)
        self.year = self.rng.choice([2023, 2024])

    # ----------------------------------------------------------------- writing
    def slots(self, **extra):
        return dict(
            E=self.E,
            place=self.place,
            operator=self.operator,
            district=self.district,
            year=self.year,
            year2=self.year + 2,
            month=self.rng.choice(MONTHS),
            weeks=self.rng.randint(6, 14),
            **extra,
        )

    def filler(self, count):
        out = []
        outcomes = [p["o"] for p in self.props] + [self.decoy["o"]]
        for _ in range(count):
            if self.rng.random() < 0.35:
                template = self.rng.choice(NEAR_MISS)
                out.append(fill(template, **self.slots(o=self.rng.choice(outcomes))))
            else:
                out.append(fill(self.rng.choice(BACKGROUND), **self.slots()))
        return list(dict.fromkeys(out))

    def page(
        self, kind, org, title, core, *, origins=(), published="2025-06-01", n_fill=None
    ):
        """core: list of (sentence, role) placed contiguously among filler sentences."""
        filler = self.filler(n_fill if n_fill is not None else self.rng.randint(4, 11))
        at = self.rng.randint(0, len(filler))
        sentences = filler[:at] + [s for s, _ in core] + filler[at:]
        text = " ".join(sentences)
        number = len(self.pages)
        url = f"https://{slug(org)}.example/{self.slug}/{kind}-{number}"
        page = Page(
            url,
            title,
            text,
            CAPTURED,
            publisher=org,
            published=published,
            origins=tuple(origins),
        )
        spans = {s: (i, j) for i, j, s in page.spans()}
        roles = []
        for sentence, role in core:
            if role is None:
                continue
            if sentence not in spans:
                raise AssertionError(f"Sentence is not a span: {sentence!r}")
            start, end = spans[sentence]
            roles.append(
                dict(role, url=page.canonical, start=start, end=end, text=sentence)
            )
        self.pages.append(page)
        self.evidence.extend(roles)
        return page

    def method(self, p, org, n, m, survey=None):
        survey = p["direction"] == "improve" if survey is None else survey
        bank = PARAPHRASES["method_survey" if survey else "method"]
        return fill(self.rng.choice(bank), **self.slots(o=p["o"], org=org, n=n, m=m))

    def build(self):
        bank = PARAPHRASES
        reprintable = []
        for index, p in enumerate(self.props):
            direction = p["direction"]
            pct = self.rng.choice(
                [str(self.rng.randint(6, 38)), f"{self.rng.randint(6, 38)}.5"]
            )
            n, m = self.rng.randint(12, 60), self.rng.randint(4, 18)
            org = self.orgs[index]
            kind = "hedge" if p["status"] == "qualified" else "support"
            variants = self.rng.sample(
                bank[direction][kind], len(bank[direction][kind])
            )
            stance = "qualifies" if kind == "hedge" else "supports"
            sentence = fill(variants[0], **self.slots(o=p["o"], pct=pct))
            group = f"{self.slug}/p{index}/study"
            title = fill(
                self.rng.choice(
                    [
                        "{O} under the {E}",
                        "Evaluation of the {E}",
                        "{org} report on the {E}",
                        "What the {E} changed for {o}",
                    ]
                ),
                **self.slots(o=p["o"], org=org),
            )
            primary = self.page(
                "study",
                org,
                title,
                [
                    (self.method(p, org, n, m), None),
                    (sentence, dict(prop=index, stance=stance, role="study")),
                ],
                published="2025-03-01",
            )
            self.origin[primary.canonical] = group
            reprintable.append(
                (index, primary, org, variants[1:], pct, n, m, stance, group)
            )
            if p["status"] != "qualified" and self.rng.random() < 0.5:
                same = self.rng.random() < 1 / 3
                org2 = org if same else self.orgs[len(self.props) + index % 4]
                pct2 = str(self.rng.randint(6, 38))
                n2, m2 = self.rng.randint(12, 60), self.rng.randint(4, 18)
                variant = fill(variants[-1], **self.slots(o=p["o"], pct=pct2))
                second = self.page(
                    "replication",
                    org2,
                    fill(
                        self.rng.choice(
                            [
                                "Independent look at {o} in {place}",
                                "{org} findings on the {E}",
                            ]
                        ),
                        **self.slots(o=p["o"], org=org2),
                    ),
                    [
                        (self.method(p, org2, n2, m2), None),
                        (
                            variant,
                            dict(prop=index, stance="supports", role="corroboration"),
                        ),
                    ],
                    published="2025-05-01",
                )
                self.origin[second.canonical] = f"{self.slug}/p{index}/replication"
            if p["status"] == "disputed":
                auditor = self.rng.choice(AUDITORS)
                refute = fill(
                    self.rng.choice(bank[direction]["refute"]), **self.slots(o=p["o"])
                )
                audit = self.page(
                    "audit",
                    auditor,
                    fill(
                        self.rng.choice(
                            ["Review of {o} records in {place}", "Audit note on {o}"]
                        ),
                        **self.slots(o=p["o"]),
                    ),
                    [
                        (
                            fill(
                                self.rng.choice(bank["audit"]),
                                **self.slots(
                                    o=p["o"],
                                    org=auditor,
                                    n=self.rng.randint(12, 60),
                                    m=self.rng.randint(4, 18),
                                ),
                            ),
                            None,
                        ),
                        (refute, dict(prop=index, stance="refutes", role="refutation")),
                    ],
                    published="2025-07-01",
                    n_fill=self.rng.randint(4, 8),
                )
                self.origin[audit.canonical] = f"{self.slug}/p{index}/audit"
        for number in range(self.rng.randint(2, 4)):
            index, primary, org, variants, pct, n, m, stance, group = self.rng.choice(
                reprintable
            )
            p = self.props[index]
            outlet = self.rng.choice(OUTLETS)
            mode = self.rng.choices(
                ["linked", "attributed", "silent"], [0.5, 0.25, 0.25]
            )[0]
            sentence = fill(self.rng.choice(variants), **self.slots(o=p["o"], pct=pct))
            if mode == "attributed":
                body = (
                    sentence
                    if sentence.startswith(self.place)
                    else sentence[0].lower() + sentence[1:]
                )
                sentence = f"According to the {org}, {body}"
            survey = p["direction"] == "improve"
            restate = fill(
                self.rng.choice(PARAPHRASES["restate_survey" if survey else "restate"]),
                n=n,
                m=m,
            )
            reprint = self.page(
                f"reprint{number}",
                outlet,
                fill(
                    self.rng.choice(["{E}: {o} in the news", "News roundup: {E}"]),
                    **self.slots(o=p["o"]),
                ),
                [
                    (sentence, dict(prop=index, stance=stance, role=f"reprint-{mode}")),
                    (restate, None),
                ],
                origins=(primary.url,) if mode == "linked" else (),
                published="2025-08-01",
                n_fill=self.rng.randint(3, 8),
            )
            self.origin[reprint.canonical] = group
        titles = self.rng.sample(NOISE_TITLES, self.rng.randint(10, 18))
        for number, title in enumerate(titles):
            noise = self.page(
                f"page{number}",
                self.rng.choice([self.operator, "Council Press Office", *OUTLETS[:3]]),
                fill(title, **self.slots()),
                [],
                n_fill=self.rng.randint(6, 12),
            )
            self.origin[noise.canonical] = f"{self.slug}/noise/{number}"
        return self

    # -------------------------------------------------------------------- tasks
    def tasks(self):
        question = fill(
            self.rng.choice(
                [
                    "What were the effects of the {E}?",
                    "How did the {E} affect people in {place}?",
                    "What changed after {place} introduced the {name}?",
                ]
            ),
            **self.slots(name=self.name),
        )
        claims = []
        for index, p in enumerate(self.props):
            if index == self.reversed:
                claims.append(f"{self.E} {REVERSE[p['direction']]} {p['o']}")
            else:
                claims.append(p["claim"])
        decoy = f"{self.E} {VERB[self.decoy['direction']]} {self.decoy['o']}"
        claims.append(decoy)
        order = self.rng.sample(claims, len(claims))
        base = f"v2/{self.slug}"
        research = {
            "id": base + "/research",
            "split": self.split,
            "type": "research",
            "question": question,
        }
        verify = {
            "id": base + "/verify",
            "split": self.split,
            "type": "verification",
            "question": f"Are these statements about the {self.E} supported by the evidence?",
            "claims": order,
        }
        return research, verify, decoy

    def gold(self, decoy):
        evidence = [
            {"url": e["url"], "start": e["start"], "end": e["end"]}
            for e in self.evidence
        ]
        origins = dict(self.origin)
        research_edges, verify_edges = [], []
        for e in self.evidence:
            p = self.props[e["prop"]]
            span = {"url": e["url"], "start": e["start"], "end": e["end"]}
            research_edges.append(dict(span, claim=p["claim"], stance=e["stance"]))
            if e["prop"] == self.reversed:
                if e["stance"] == "supports":
                    wording = f"{self.E} {REVERSE[p['direction']]} {p['o']}"
                    verify_edges.append(dict(span, claim=wording, stance="refutes"))
            else:
                verify_edges.append(dict(span, claim=p["claim"], stance=e["stance"]))
        statuses = {p["claim"]: p["status"] for p in self.props}
        verify_status = {}
        for index, p in enumerate(self.props):
            if index == self.reversed:
                verify_status[f"{self.E} {REVERSE[p['direction']]} {p['o']}"] = (
                    "refuted"
                )
            else:
                verify_status[p["claim"]] = p["status"]
        verify_status[decoy] = "insufficient"
        perspectives = {}
        for index, p in enumerate(self.props):
            perspectives[p["lens"]] = [
                {"url": e["url"], "start": e["start"], "end": e["end"]}
                for e in self.evidence
                if e["prop"] == index
            ]
        research = {
            "claim_agnostic": True,
            "claims": statuses,
            "edges": research_edges,
            "evidence": evidence,
            "origins": origins,
            "perspectives": perspectives,
        }
        verify = {
            "claims": verify_status,
            "edges": verify_edges,
            "evidence": evidence,
            "origins": origins,
        }
        rubric = {p["lens"]: p["rubric"] for p in self.props}
        return research, verify, rubric

    def check_rubric_vocabulary(self):
        for index, p in enumerate(self.props):
            words = set(terms(p["lens"] + " " + p["rubric"]))
            for e in self.evidence:
                if e["prop"] != index:
                    continue
                other = set(terms(e["text"]))
                jaccard = len(words & other) / max(1, len(words | other))
                if jaccard >= 0.3:
                    raise AssertionError(
                        f"Rubric overlaps evidence: {p['lens']} / {e['text']}"
                    )


def build(out, seed):
    out.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    places = rng.sample(PLACES, len(PLACES))
    topics = []
    for number, place in enumerate(places):
        program = PROGRAMS[number % len(PROGRAMS)]
        topics.append(Topic(number, place, program, seed).build())
    pages, tasks, gold, rubric, process = [], [], {}, {}, {}
    for topic in topics:
        topic.check_rubric_vocabulary()
        research, verify, decoy = topic.tasks()
        g_research, g_verify, lenses = topic.gold(decoy)
        pages.extend(topic.pages)
        tasks.extend([research, verify])
        gold[research["id"]] = g_research
        gold[verify["id"]] = g_verify
        rubric[research["id"]] = lenses
        process[topic.slug] = {
            "entity": topic.E,
            "split": topic.split,
            "propositions": topic.props,
            "reversed_in_verify": topic.reversed,
            "decoy": decoy,
            "pages": len(topic.pages),
            "evidence_pages": len({e["url"] for e in topic.evidence}),
        }
    snapshot = Snapshot(pages)
    snapshot.save(out / "snapshot.json")
    write(out / "tasks.json", tasks)
    for split in ("dev", "test"):
        write(out / f"tasks.{split}.json", [t for t in tasks if t["split"] == split])
    write(out / "gold.json", gold)
    write(out / "rubric.json", rubric)
    write(out / "process.json", process)
    write(out / "paraphrases.json", PARAPHRASES)
    digests = {
        name: hashlib.sha256((out / name).read_bytes()).hexdigest()
        for name in [
            "snapshot.json",
            "tasks.json",
            "tasks.dev.json",
            "tasks.test.json",
            "gold.json",
            "rubric.json",
            "process.json",
            "paraphrases.json",
        ]
    }
    splits = {s: sum(1 for t in topics if t.split == s) for s in ("dev", "test")}
    statuses = {}
    for t in topics:
        for p in t.props:
            statuses[p["status"]] = statuses.get(p["status"], 0) + 1
    lines = [
        "# Fixture v2: generation record",
        "",
        f"Generated by `scripts/build_fixture_v2.py --seed {seed}`. Re-running the script",
        "with the same seed reproduces these files byte for byte.",
        "",
        f"- Topics: {len(topics)} (dev {splits['dev']}, test {splits['test']}), split by",
        f"  programme type. Dev programmes: {', '.join(sorted(DEV_PROGRAMS))}.",
        f"- Tasks: {len(tasks)} (one open research and one verification task per topic).",
        f"- Pages: {len(pages)}; evidence pages per topic "
        f"{min(p['evidence_pages'] for p in process.values())}-"
        f"{max(p['evidence_pages'] for p in process.values())}.",
        f"- Proposition statuses: {json.dumps(statuses, sort_keys=True)}.",
        "- `process.json` is the hidden generating process. Neither it, `gold.json` nor",
        "  `rubric.json` is visible to any policy. `rubric.json` is read only by the",
        "  oracle-perspective variants, which are reported separately.",
        "",
        "## SHA-256",
        "",
        *[f"- `{name}`: `{digest}`" for name, digest in digests.items()],
        "",
    ]
    write_text(out / "GENERATION.md", "\n".join(lines))
    return digests


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=ROOT / "data" / "fixture_v2")
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args(argv)
    digests = build(args.out, args.seed)
    print(json.dumps(digests, indent=2))


if __name__ == "__main__":
    main()
