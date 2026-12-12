"""Regression probes for stance inference (the 15 cases from the v0.1 review).

LexicalNLI is a weak fallback: three probes need real paraphrase or reasoning and are
marked as known failures. The transformer probe runs only when a local checkpoint is
available (set AMPWM_NLI_MODEL); it requires that no probe is wrong with confidence
>= 0.9.
"""

import os
from pathlib import Path

import pytest
from ampwm.language import LexicalNLI, adjust_stance, dehedge, hedged, premise_for

FIRST = (
    "The Cordilleran ice sheet was a major ice sheet that periodically covered "
    "large parts of North America during glacial periods over the last ~2.6 million years."
)
PROBES = [
    (
        "FEVER 101985 antonym",
        "Cordilleran Ice Sheet was a minor ice sheet",
        FIRST,
        "refutes",
    ),
    (
        "FEVER 103833 number+paraphrase",
        "2.6 million years is how far Cordilleran Ice Sheet dates back to",
        FIRST,
        "supports",
    ),
    (
        "FEVER 149038 reasoning",
        "Cordilleran Ice Sheet has a short history of a few years",
        FIRST,
        "refutes",
    ),
    (
        "FEVER 136213 paraphrase",
        "Cordilleran Ice Sheet covered a large portion of North America",
        FIRST,
        "supports",
    ),
    (
        "Paraphrase",
        "Night buses reduced rider waiting times",
        "Riders waited less after the night bus service began.",
        "supports",
    ),
    (
        "Synonym verb",
        "The program cut household travel costs",
        "The program reduced household travel costs.",
        "supports",
    ),
    (
        "Extra number in passage",
        "Ridership rose 12%",
        "Ridership rose 12% in 2024, after 3 new routes opened.",
        "supports",
    ),
    ("Number format", "Ridership rose 12%", "Ridership rose 12 percent.", "supports"),
    (
        "Hedge word off-topic",
        "The clinic improved patient access",
        "The clinic, run by a limited company, improved patient access.",
        "supports",
    ),
    (
        "'not only' construction",
        "The policy reduced emissions",
        "The policy not only reduced emissions but also cut costs.",
        "supports",
    ),
    (
        "Negated other clause",
        "Buses reduced waiting times",
        "Buses reduced waiting times, although they did not reduce crowding.",
        "supports",
    ),
    (
        "Unrelated negation",
        "Vaccine X reduced hospitalisations",
        "Vaccine X reduced hospitalisations; no serious side effects were seen.",
        "supports",
    ),
    ("Antonym not in list", "The drug was safe", "The drug was dangerous.", "refutes"),
    ("Antonym 'failed'", "The reform succeeded", "The reform failed.", "refutes"),
    (
        "Different subject same words",
        "City A reduced crime",
        "City B reduced crime, unlike City A.",
        "ambiguous/refutes",
    ),
]
LEXICAL_LIMITS = {
    "FEVER 103833 number+paraphrase",
    "FEVER 149038 reasoning",
    "Paraphrase",
}


@pytest.mark.parametrize(
    "name,claim,passage,expected", PROBES, ids=[p[0] for p in PROBES]
)
def test_lexical_probe(name, claim, passage, expected):
    if name in LEXICAL_LIMITS:
        pytest.xfail("needs paraphrase or reasoning: use TransformerNLI")
    label, confidence, _ = LexicalNLI().infer(claim, passage)
    assert label in expected.split("/")
    assert confidence <= 0.9  # the heuristic never claims near-certainty


def test_hedge_rules_are_model_independent():
    claim = "The X reduced late costs"
    sentence = "It is possible that the X reduced late costs."
    assert hedged(claim, sentence)
    assert (
        premise_for(claim, sentence) == dehedge(sentence) == "The X reduced late costs."
    )
    assert adjust_stance("supports", claim, sentence) == "qualifies"
    # An effect claim is not refuted by a sentence that reports no effect at all.
    assert (
        adjust_stance(
            "refutes", claim, "The office has not yet published figures on late costs."
        )
        == "ambiguous"
    )
    assert (
        adjust_stance("refutes", claim, "The X did not reduce late costs.") == "refutes"
    )


MODEL = os.environ.get("AMPWM_NLI_MODEL")


@pytest.mark.skipif(
    not MODEL or not Path(MODEL).is_dir(), reason="no local NLI checkpoint"
)
def test_transformer_probes_are_never_confidently_wrong():
    from ampwm.language import TransformerNLI

    nli = TransformerNLI(MODEL)
    results = nli.infer_many([(claim, passage) for _, claim, passage, _ in PROBES])
    wrong = [
        (name, label, round(conf, 3))
        for (name, _, _, expected), (label, conf, _) in zip(PROBES, results)
        if label not in expected.split("/")
    ]
    assert not [w for w in wrong if w[2] >= 0.9], wrong
