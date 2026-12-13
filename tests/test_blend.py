"""Fusion invariants independent of GPU and local checkpoint availability."""

import unittest

import numpy as np

from ampwm.backends import BlendedEmbedder, load_embedder


class FixedEmbedder:
    version = "fixed"

    def fit(self, texts):
        return self

    def encode(self, texts, *, query=False):
        return np.tile([0.6, 0.8] if query else [1.0, 0.0], (len(texts), 1))


class TestBlend(unittest.TestCase):
    def setUp(self):
        self.docs = ["road transport", "water supply", "new methods"]
        self.model = BlendedEmbedder(FixedEmbedder()).fit(self.docs)

    def test_similarity_is_average_when_both_channels_present(self):
        query = ["road transport"]
        dense = self.model.encode(self.docs)
        q = self.model.encode(query, query=True)
        sparse = self.model.lsa.encode(self.docs)
        lexical = sparse @ self.model.lsa.encode(query).T
        np.testing.assert_allclose(dense @ q.T, (lexical + 0.6) / 2, atol=1e-6)

    def test_empty_and_unseen_queries(self):
        vec = self.model.encode(["zzunknown"], query=True)
        self.assertEqual(self.model.encode([]).shape, (0, vec.shape[1]))
        self.assertAlmostEqual(float(np.linalg.norm(vec)), 1.0)

    def test_requires_checkpoint(self):
        with self.assertRaisesRegex(ValueError, "--embedder"):
            load_embedder(blend_lsa=True)
