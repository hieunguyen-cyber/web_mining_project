"""Offline regression tests for the optional snippet reranker."""

import unittest
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from ampwm.engine import Budget, select, study_signal
from ampwm.evidence_prior import EvidencePrior, features
from ampwm.retrieval import Hit


class TestStudyRanking(unittest.TestCase):
    def test_review_in_future_plans_is_not_an_audit(self):
        graph = SimpleNamespace(planner=None, nodes={}, pages=[], evidence={})
        plans = Hit(SimpleNamespace(title="Plans", publisher="A"), 0.8,
                    snippet="Officials plan to review this service.")
        audit = Hit(SimpleNamespace(title="Independent audit", publisher="B"), 0.6)
        chosen = select(
            [plans, audit], "ampwm", (), graph, Budget(review_bonus=1.2),
            "search", 1, lambda texts: np.zeros((len(texts), 2)),
        )
        self.assertEqual(chosen, [audit])

    def test_prior_uses_only_visible_words(self):
        prior = EvidencePrior(Path(__file__).resolve().parents[1] / "configs/fixture-prior.json")
        hit = Hit(SimpleNamespace(title="Trial report"), 0.1, snippet="Results 2025")
        self.assertEqual(set(features(hit)), {"title/trial", "title/report", "snippet/results"})
        self.assertGreater(prior(hit), 0)
        self.assertLess(prior(hit), 1)

    def test_visible_fields_only(self):
        page = SimpleNamespace(title="Transport update")
        self.assertEqual(study_signal(Hit(page, 1)), 0)
        self.assertEqual(study_signal(Hit(page, 1, snippet="We surveyed riders.")), 1)

    def test_relevance_weight_rescales_retrieval_score(self):
        graph = SimpleNamespace(planner=None, nodes={}, pages=[], evidence={})
        # Close retrieval scores, as in real hit lists: a bonus decides the raw order.
        best = Hit(SimpleNamespace(title="A", publisher="A"), 0.42, snippet="topic")
        finding = Hit(SimpleNamespace(title="B", publisher="B"), 0.38,
                      snippet="The study found a 12% increase.")

        def first(budget):
            return select(
                [best, finding], "ampwm", (), graph, budget, "search", 1,
                lambda texts: np.zeros((len(texts), 2)),
            )[0]

        self.assertIs(first(Budget()), finding)
        self.assertIs(first(Budget(relevance_weight=1.0)), best)

    def test_only_enabled_for_ampwm(self):
        graph = SimpleNamespace(planner=None, nodes={}, pages=[], evidence={})
        hits = [
            Hit(SimpleNamespace(title="Update", publisher="A"), 0.8),
            Hit(SimpleNamespace(title="Trial report", publisher="B"), 0.6),
        ]

        def first(system, budget, prior=None):
            return select(
                hits, system, (), graph, budget, "search", 1,
                lambda texts: np.zeros((len(texts), 2)),
                prior=prior,
            )[0]

        self.assertIs(first("ampwm", Budget()), hits[0])
        self.assertIs(first("hybrid", Budget(study_bonus=0.4)), hits[0])
        self.assertIs(first("ampwm", Budget(study_bonus=0.4)), hits[1])
        self.assertIs(first("ampwm", Budget(), lambda h: float(h is hits[1])), hits[1])
        self.assertIs(first("hybrid", Budget(), lambda h: float(h is hits[1])), hits[0])
