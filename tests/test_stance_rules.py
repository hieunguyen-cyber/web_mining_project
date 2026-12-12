"""v0.3 stance rules: subject gate for refutations and the namesake rule."""

import pytest

from ampwm.graph import Graph, GraphSettings
from ampwm.language import detokenize, namesakes, on_subject, profile, subject


@pytest.mark.parametrize(
    "claim, name",
    [
        ("Men in Black II is a financial success.", "Men in Black II"),
        ("In the End was a bowling ball.", "In the End"),
        ("Jack Falahee's middle name is Ryan.", "Jack Falahee"),
        ("The Mirny (sloop-of-war) was an expedition's second ship.", "Mirny"),
        ("In 1966, George Harrison got married.", "George Harrison"),
        ("James, Viscount Severn was born in the 2000s.", "James Viscount Severn"),
        ("Kate Walsh, an actress, was born in 1967.", "Kate Walsh"),
        ("Says the federal deficit doubled.", None),
        ("After the Kingsmere libraries began, energy use grew.", None),
        ("the deficit doubled.", None),
    ],
)
def test_subject(claim, name):
    assert subject(claim) == name


def test_on_subject_and_namesakes():
    claim = "Vincent D'Onofrio was nominated for an Emmy Award."
    assert not on_subject(claim, "Gary Kordan", "He was nominated for an Emmy Award.")
    assert on_subject(claim, "Vincent D'Onofrio", "He was nominated for an Emmy.")
    # A page whose title the claim names is on subject even if the sentence is not.
    assert on_subject(
        "Sydney is where Michael Hutchence died.", "Michael Hutchence", "He died."
    )
    assert namesakes("Kate Walsh -LRB-presenter-RRB-", "Kate Walsh -LRB-actress-RRB-")
    assert namesakes("Mirny Station", "Mirny (sloop-of-war)")
    assert not namesakes("Indiana Pacers", "Indiana State Warriors")
    assert not namesakes("Kate Walsh (actress)", "Kate Walsh (actress)")
    assert detokenize("Walsh -LRB- born 1981 -RRB- , an actor") == (
        "Walsh (born 1981), an actor"
    )


class StubNLI:
    """Contradicts anything about other people, entails the actress page."""

    version = "stub"
    wants_context = False

    def infer(self, claim, premise):
        if "Addison Montgomery" in premise:
            return "supports", 0.9, 0.6
        if "presenter" in premise or "Pompeo" in premise:
            return "refutes", 0.99, 0.6
        return "ambiguous", 0.5, 0.0


@pytest.mark.parametrize(
    "gate, names, status",
    [
        (False, False, "disputed"),
        (True, False, "disputed"),  # the presenter page still names Kate Walsh
        (True, True, "supported"),
    ],
)
def test_rules_in_graph(page, gate, names, status):
    claim = "Kate Walsh played Dr. Addison Montgomery on Grey's Anatomy."
    pages = [
        page(
            "actress",
            "Kate Walsh played Dr. Addison Montgomery on Grey's Anatomy.",
            title="Kate Walsh (actress)",
        ),
        page(
            "presenter",
            "Kate Walsh is an English television presenter born in 1981.",
            title="Kate Walsh (presenter)",
        ),
        page(
            "episode",
            "Meredith Grey is played by Ellen Pompeo in the hospital drama.",
            title="Going, Going, Gone (Grey's Anatomy)",
        ),
    ]
    settings = GraphSettings(subject_gate=gate, namesake_rule=names)
    g = Graph(profile({"question": claim}), pages, "s", StubNLI(), settings=settings)
    row = next(s for s in g.statements() if s["claim"] == claim.rstrip("."))
    assert row["status"] == status
    refuting = {c["document"] for c in row["citations"] if c["stance"] == "refutes"}
    assert (pages[2].id in refuting) is not gate
    assert (pages[1].id in refuting) is not names
