"""Sentence/passage embedders. Neural backends load pinned local checkpoints only."""

import hashlib
import json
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
    """Local BGE or mean-pooled Sentence Transformers, with L2 normalization."""

    QUERY = "Represent this sentence for searching relevant passages: "

    def __init__(self, path, device=None, batch=64, max_length=256):
        import torch
        from transformers import AutoModel, AutoTokenizer

        root = Path(path)
        if not root.is_dir():
            raise ValueError("Provide a local embedding checkpoint directory")
        pooling = root / "1_Pooling" / "config.json"
        self.mean_pool = False
        if pooling.is_file():
            settings = json.loads(pooling.read_text(encoding="utf-8"))
            modes = {k for k, v in settings.items() if k.startswith("pooling_mode_") and v}
            if modes == {"pooling_mode_mean_tokens"}:
                self.mean_pool = True
            elif modes != {"pooling_mode_cls_token"}:
                raise ValueError(f"Unsupported pooling configuration in {pooling}")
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
        if self.mean_pool:
            self.version += "/mean-no-prefix"

    def fit(self, texts):
        return self

    def encode(self, texts, *, query=False):
        prefix = self.QUERY if query and not self.mean_pool else ""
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
                tokens = self.model(**inputs).last_hidden_state
                if self.mean_pool:
                    mask = inputs["attention_mask"].unsqueeze(-1).float()
                    hidden = (tokens * mask).sum(1) / mask.sum(1).clamp_min(1)
                else:
                    hidden = tokens[:, 0]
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


class BlendedEmbedder:
    """Equal-weight fusion of local semantic and corpus-specific LSA vectors."""

    def __init__(self, neural):
        self.neural = neural
        self.lsa = LSAEmbedder()
        self.version = f"blend50/{neural.version}+{self.lsa.version}"

    def fit(self, texts):
        self.neural.fit(texts)
        self.lsa.fit(texts)
        return self

    def encode(self, texts, *, query=False):
        semantic = self.neural.encode(texts, query=query)
        if not texts:
            width = self.lsa.encode([""]).shape[1]
            return np.empty((0, semantic.shape[1] + width), dtype=np.float32)
        lexical = self.lsa.encode(texts, query=query)
        return normalize(np.concatenate((semantic, lexical), axis=1))


def load_embedder(path=None, device=None, *, blend_lsa=False):
    if blend_lsa and not path:
        raise ValueError("--blend-lsa requires --embedder")
    model = HFEmbedder(path, device=device) if path else LSAEmbedder()
    return BlendedEmbedder(model) if blend_lsa else model
