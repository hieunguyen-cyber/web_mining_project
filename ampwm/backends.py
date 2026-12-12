"""Sentence/passage embedders. Neural backends load pinned local checkpoints only."""

import hashlib
from pathlib import Path

import numpy as np
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize


def checkpoint_digest(root):
    digest = hashlib.sha256()
    for path in sorted(p for p in Path(root).iterdir() if p.is_file()):
        digest.update(path.name.encode())
        with path.open("rb") as f:
            for block in iter(lambda: f.read(1 << 20), b""):
                digest.update(block)
    return digest.hexdigest()


class LSAEmbedder:
    """Corpus-fitted TF-IDF + truncated SVD: an offline, deterministic fallback."""

    version = "lsa-tfidf/2"

    def __init__(self, dims=128):
        self.dims = dims
        self.vectorizer = None
        self.svd = None

    def fit(self, texts):
        texts = [t for t in texts if t.strip()]
        if not texts:
            return self
        vectorizer = TfidfVectorizer(
            strip_accents="unicode",
            sublinear_tf=True,
            token_pattern=r"(?u)\b\w+\b",
            ngram_range=(1, 2),
        )
        try:
            matrix = vectorizer.fit_transform(texts)
        except ValueError:
            return self
        self.vectorizer = vectorizer
        rank = min(self.dims, matrix.shape[0] - 1, matrix.shape[1] - 1)
        self.svd = None
        if rank > 1:
            # Tiny corpora give zero total variance; the ratio is unused, so silence it.
            with np.errstate(divide="ignore", invalid="ignore"):
                self.svd = TruncatedSVD(rank, random_state=17).fit(matrix)
        return self

    def encode(self, texts, *, query=False):
        if self.vectorizer is None or not texts:
            return np.zeros((len(texts), 1), dtype=np.float32)
        matrix = self.vectorizer.transform(texts)
        dense = self.svd.transform(matrix) if self.svd is not None else matrix.toarray()
        return normalize(dense).astype(np.float32)


class HFEmbedder:
    """CLS-pooled, L2-normalized embeddings from a local BERT-style checkpoint (BGE)."""

    QUERY = "Represent this sentence for searching relevant passages: "

    def __init__(self, path, device=None, batch=64, max_length=256):
        import torch
        from transformers import AutoModel, AutoTokenizer

        root = Path(path)
        if not root.is_dir():
            raise ValueError("Provide a local embedding checkpoint directory")
        self.torch = torch
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(root, local_files_only=True)
        model = AutoModel.from_pretrained(
            root, local_files_only=True, use_safetensors=True
        )
        self.model = (model.half() if self.device == "cuda" else model).to(self.device)
        self.model.eval()
        self.batch, self.max_length = batch, max_length
        self.version = f"hf-embed/{checkpoint_digest(root)[:16]}"

    def fit(self, texts):
        return self

    def encode(self, texts, *, query=False):
        prefix = self.QUERY if query else ""
        out = []
        for i in range(0, len(texts), self.batch):
            chunk = [prefix + t for t in texts[i : i + self.batch]]
            inputs = self.tokenizer(
                chunk,
                padding=True,
                truncation=True,
                max_length=self.max_length,
                return_tensors="pt",
            ).to(self.device)
            with self.torch.inference_mode():
                hidden = self.model(**inputs).last_hidden_state[:, 0]
            vectors = self.torch.nn.functional.normalize(hidden.float(), dim=-1)
            out.append(vectors.cpu().numpy())
        if not out:
            return np.zeros((0, self.model.config.hidden_size), dtype=np.float32)
        return np.concatenate(out).astype(np.float32)


class Encoder:
    """Memoizing wrapper so graph rebuilds never re-embed the same text."""

    def __init__(self, embedder):
        self.embedder = embedder
        self.version = embedder.version
        self.cache = {}

    def __call__(self, texts, *, query=False):
        missing = [t for t in dict.fromkeys(texts) if (t, query) not in self.cache]
        if missing:
            for text, vector in zip(
                missing, self.embedder.encode(missing, query=query)
            ):
                self.cache[text, query] = vector
        if not texts:
            return np.zeros((0, 1), dtype=np.float32)
        return np.stack([self.cache[t, query] for t in texts])


def load_embedder(path=None, device=None):
    return HFEmbedder(path, device=device) if path else LSAEmbedder()
