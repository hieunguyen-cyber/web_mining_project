"""Regression checks for evidence selection and effect polarity."""

import unittest

from ampwm.language import LexicalNLI, effect_hypothesis, matches_outcome


class TestEffectMatching(unittest.TestCase):
    def test_negation_kept_in_evidence(self):
        evidence = "The library did not increase attendance"
        hypothesis = effect_hypothesis(evidence)
        self.assertEqual(hypothesis, "The library increased attendance")
        self.assertEqual(LexicalNLI().infer(hypothesis, evidence)[0], "refutes")

    def test_hedged_or_unrelated_text_is_preserved(self):
        for text in ["The pilot possibly did not reduce delays", "The trial did not start"]:
            self.assertEqual(effect_hypothesis(text), text)

    def test_outcome_distinguishes_two_trip_types(self):
        claim = "Bike sharing increased trips to the station"
        self.assertFalse(matches_outcome(claim, "Bike sharing reduced short car trips."))
        self.assertTrue(matches_outcome(claim, "Trips to the station fell after bike sharing."))
