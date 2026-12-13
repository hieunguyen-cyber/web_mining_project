import pytest

from ampwm.benchmarks import perspectrum_benchmark, perspectrum_question
from ampwm.engine import Budget, run
from ampwm.evaluation import score
from ampwm.language import ContrastiveNLI, LexicalNLI, negate
from ampwm.retrieval import Index

CAPTURED = "2026-12-12T00:00:00Z"
CLAIMS = [
    {
        "cId": 1,
        "text": "Vaccination must be made compulsory",
        "source": "idebate",
        "perspectives": [
            {"pids": [10], "stance_label_3": "SUPPORT", "evidence": [100]},
            {"pids": [11], "stance_label_3": "UNDERMINE", "evidence": [101, 102]},
            {"pids": [12], "stance_label_3": "SUPPORT", "evidence": [102]},
            {"pids": [13], "stance_label_3": "UNDERMINE", "evidence": []},
            {"pids": [14], "stance_label_3": "not-a-perspective", "evidence": [100]},
        ],
    },
    {
        "cId": 2,
        "text": "Zoos should be banned",
        "source": "debatewise",
        "perspectives": [
            {"pids": [20], "stance_label_3": "SUPPORT", "evidence": [200]},
        ],
    },
    {
        "cId": 3,
        "text": "Homework should be abolished",
        "source": "procon",
        "perspectives": [
            {"pids": [30], "stance_label_3": "SUPPORT", "evidence": [300]},
            {"pids": [31], "stance_label_3": "UNDERMINE", "evidence": [301]},
        ],
    },
]
PERSPECTIVES = [
    {"pId": 10, "text": "Herd immunity protects the vulnerable"},
    {"pId": 11, "text": "Compulsion violates bodily integrity"},
    {"pId": 12, "text": "Outbreaks cost health systems money"},
    {"pId": 13, "text": "No evidence for this one"},
    {"pId": 20, "text": "Animals suffer in captivity"},
]
EVIDENCE = [
    {
        "eId": 100,
        "text": "Vaccination protects whole communities. Herd immunity shields infants.",
        "source": "idebate",
    },
    {
        "eId": 101,
        "text": "Compulsory vaccination overrides bodily integrity. Consent matters.",
        "source": "idebate",
    },
    {
        "eId": 102,
        "text": "Measles outbreaks are expensive. Some argue costs are overstated.",
        "source": "idebate",
    },
    {
        "eId": 200,
        "text": "Zoo animals pace in small enclosures.",
        "source": "debatewise",
    },
    {"eId": 300, "text": "Homework adds stress for pupils.", "source": "procon"},
    {"eId": 301, "text": "Homework builds study habits.", "source": "procon"},
]
SPLIT = {"1": "dev", "2": "dev", "3": "test"}


def build(split="dev"):
    return perspectrum_benchmark(
        CLAIMS, PERSPECTIVES, EVIDENCE, SPLIT, split, CAPTURED, min_clusters=2
    )


def test_perspectrum_keeps_split_and_evidenced_stance_clusters():
    tasks, gold, rubric, snapshot = build()
    # Claim 2 has one cluster and claim 3 is in test: only claim 1 remains.
    assert [t["id"] for t in tasks] == ["perspectrum/dev/1"]
    task = tasks[0]
    assert task["type"] == "research"
    assert task["claims"] == ["Vaccination must be made compulsory"]
    assert task["question"] == perspectrum_question(task["claims"][0])
    assert "perspectives" not in task  # the rubric is not visible to policies
    g = gold["perspectrum/dev/1"]
    # Three evidenced SUPPORT/UNDERMINE clusters; the empty and non-stance ones are dropped.
    assert sorted(g["perspectives"]) == ["con-1", "pro-1", "pro-2"]
    assert (
        rubric["perspectrum/dev/1"]["con-1"] == "Compulsion violates bodily integrity"
    )
    # Paragraph 102 is shared by a pro and a con cluster: it counts for coverage of
    # both but carries no stance edge.
    stances = {e["url"].rsplit("/", 1)[-1]: e["stance"] for e in g["edges"]}
    assert stances == {"100": "supports", "101": "refutes"}
    assert g["claims"] == {"Vaccination must be made compulsory": "disputed"}
    assert len(snapshot.pages) == 3
    for page in snapshot.pages.values():
        assert ".perspectrum.invalid/evidence/" in page.url
        assert page.text in {e["text"] for e in EVIDENCE}
    for rows in g["perspectives"].values():
        for row in rows:
            page = next(p for p in snapshot.pages.values() if p.url == row["url"])
            assert row["end"] == len(page.text)


def test_perspectrum_tasks_run_and_score_coverage():
    tasks, gold, _, snapshot = build()
    result = run(tasks[0], Index(snapshot), Budget(calls=2, pages=3))
    metrics = score(result, gold[tasks[0]["id"]])["metrics"]
    assert metrics["aspect_coverage"] is not None
    assert 0.0 <= metrics["aspect_coverage"] <= 1.0
    # Retrieval-level recall counts read pages whatever their stance, so it is never
    # below the citation-based coverage.
    assert metrics["perspective_recall_at_k"] >= metrics["aspect_coverage"]


@pytest.mark.parametrize(
    "claim, negation",
    [
        ("Zoos should be banned", "Zoos should not be banned"),
        ("Homework is harmful.", "Homework is not harmful."),
        ("Gambling  harms society", "It is not the case that gambling harms society"),
    ],
)
def test_negate(claim, negation):
    assert negate(claim) == negation


class StubNLI:
    """[entail, neutral, contradict] by hypothesis: arguments for the ban contradict
    its negation but are neutral toward the ban itself."""

    version = "stub"
    threshold = 0.5

    def probabilities(self, pairs):
        table = {
            ("Zoos should be banned", "pro"): [0.2, 0.7, 0.1],
            ("Zoos should not be banned", "pro"): [0.0, 0.1, 0.9],
            ("Zoos should be banned", "con"): [0.0, 0.2, 0.8],
            ("Zoos should not be banned", "con"): [0.6, 0.3, 0.1],
            ("Zoos should be banned", "off"): [0.1, 0.8, 0.1],
            ("Zoos should not be banned", "off"): [0.1, 0.8, 0.1],
        }
        return [table[claim, passage] for claim, passage in pairs]


def test_contrastive_stance_reads_support_from_the_negation():
    claim = "Zoos should be banned"
    mean = ContrastiveNLI(StubNLI(), "mean")
    labels = [
        label
        for label, *_ in mean.infer_many([(claim, p) for p in ("pro", "con", "off")])
    ]
    assert labels == ["supports", "refutes", "ambiguous"]
    assert mean.version == "stub/contrastive-mean"
    # Plain NLI on the same pair would call the argument for the ban neutral.
    assert max(StubNLI().probabilities([(claim, "pro")])[0]) == 0.7


def test_stance_mode_is_validated_and_needs_probabilities():
    with pytest.raises(ValueError):
        Budget(stance_mode="sideways")
    with pytest.raises(ValueError):
        ContrastiveNLI(LexicalNLI())
