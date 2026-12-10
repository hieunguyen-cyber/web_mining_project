"""Task profiling, provisional lenses and interchangeable stance inference."""

import re
from dataclasses import dataclass

from .common import overlap, terms

LENSES = {
    "stakeholder": "residents workers patients households riders access affordability equity survey",
    "methodological": "method trial study measurement sample audit monitoring bias uncertainty",
    "geographic": "regional urban rural district location geographic local national",
    "temporal": "trend seasonal historical long term follow up annual before after",
}
NEG = {"not", "no", "never", "cannot", "neither", "without"}
OPPOSITES = [
    (
        {"increase", "increases", "increased", "higher", "rose"},
        {"decrease", "decreases", "decreased", "lower", "fell", "reduced", "reduces"},
    ),
    ({"improves", "improved", "better"}, {"worsens", "worsened", "worse"}),
]
HEDGES = {
    "may",
    "might",
    "uncertain",
    "inconclusive",
    "possibly",
    "limited",
    "preliminary",
}
YEARS = r"\b(?:19|20)\d{2}\b"
MIN_NLI_TOPIC_OVERLAP = 0.08


def gate_prediction(label, confidence, claim, passage):
    """Require lexical topic overlap before trusting an NLI stance edge."""
    relevance = overlap(claim, passage)
    if label != "ambiguous" and relevance < MIN_NLI_TOPIC_OVERLAP:
        label = "ambiguous"
    return label, confidence, relevance


PREDICATE = re.compile(
    r"\b(?:is|are|was|were|has|have|did|does|can|may|might|will|"
    r"increase[ds]?|reduce[ds]?|improve[ds]?|decrease[ds]?|"
    r"raise[ds]?|lower(?:s|ed)?|support(?:s|ed)?|require[ds]?|"
    r"provide[ds]?|allow(?:s|ed)?|remain(?:s|ed)?|"
    r"grew|fell|rose|became)\b",
    re.I,
)


def atomic_claims(text):
    """Split explicit coordinated predicates, retaining a shared subject when clear."""
    parts = re.split(r"\s+(?:and|but|whereas)\s+", text.strip().rstrip("."), flags=re.I)
    first = PREDICATE.search(parts[0])
    if len(parts) == 1 or not first:
        return [text.strip().rstrip(".")]
    subject = parts[0][: first.start()].strip()
    result = [parts[0]]
    for part in parts[1:]:
        verb = PREDICATE.search(part)
        if not verb:
            result[-1] += " and " + part
        elif verb.start() == 0 and subject:
            result.append(subject + " " + part)
        else:
            result.append(part)
    return result


@dataclass
class Profile:
    question: str
    task_type: str
    claims: list
    lenses: dict
    entities: list
    years: list
    granularity: str
    aspects: list


def profile(task, planner=True):
    question = task["question"].strip()
    if not question:
        raise ValueError("Question cannot be empty")
    kind = task.get("type") or (
        "research" if question.endswith("?") else "verification"
    )
    if kind not in {"research", "verification"}:
        raise ValueError("Unknown task type")
    claims = list(
        dict.fromkeys(
            task.get("claims", [])
            or ([question.rstrip(".")] if kind == "verification" else [])
        )
    )
    lenses = dict(task.get("perspectives") or LENSES) if planner else {}
    return Profile(
        question,
        kind,
        claims,
        lenses,
        re.findall(r"\b[A-Z][\w-]*(?: [A-Z][\w-]*)*\b", question),
        re.findall(YEARS, question),
        task.get("granularity", "atomic claim"),
        task.get("aspects")
        or [
            part.strip()
            for part in re.split(r"(?<=[?？])\s+|\n+", question)
            if part.strip()
        ],
    )


def lenses_for(text, lenses):
    words = set(terms(text))
    return [
        name for name, desc in lenses.items() if words & set(terms(name + " " + desc))
    ]


def temporal_fit(claim, text, published=""):
    required = set(re.findall(YEARS, claim))
    observed = set(re.findall(YEARS, text))
    if not required:
        return "unconstrained"
    if observed:
        return "matched" if required <= observed else "mismatch"
    return "unknown"


class LexicalNLI:
    version = "lexical-nli-en/1"

    def infer(self, claim, passage):
        clauses = atomic_claims(passage)
        if len(clauses) > 1:
            predictions = [self.infer(claim, clause) for clause in clauses]
            return max(predictions, key=lambda p: (p[2], p[0] != "ambiguous", p[1]))
        left, right = set(terms(claim)), set(terms(passage))
        excluded = NEG | HEDGES | set().union(*(x | y for x, y in OPPOSITES))
        subject = left - excluded
        relevance = len(subject & right) / max(1, len(subject))
        if not subject or relevance < 0.72:
            return "ambiguous", relevance, relevance

        def numbers(t):
            return set(re.findall(r"\b\d+(?:[.,]\d+)?%?", t))

        if numbers(claim) and numbers(claim) != numbers(passage):
            return "ambiguous", 0.5, relevance
        if relevance < 1 and not (
            left & right & set().union(*(x | y for x, y in OPPOSITES))
        ):
            # Differing outcomes that share a topic should not inherit each other's stance.
            if len(subject - right) >= 2:
                return "ambiguous", relevance, relevance
        inverse = any(
            (left & a and right & b) or (left & b and right & a) for a, b in OPPOSITES
        )
        negative = bool(left & NEG) != bool(right & NEG)
        if right & HEDGES:
            label = "qualifies"
        elif bool(inverse) != negative:
            label = "refutes"
        elif len(left & right) / max(1, len(left)) >= 0.72:
            label = "supports"
        else:
            label = "ambiguous"
        return label, min(0.97, 0.5 + 0.47 * relevance), relevance


class TransformerNLI:
    """Runs a pinned, local sequence-classification checkpoint without remote code."""

    def __init__(self, model_path, threshold=0.75):
        from pathlib import Path
        import hashlib
        import torch
        from transformers import AutoModelForSequenceClassification, AutoTokenizer

        root = Path(model_path)
        if not root.is_dir():
            raise ValueError("Provide a local NLI checkpoint directory")
        self.tokenizer = AutoTokenizer.from_pretrained(root, local_files_only=True)
        self.model = AutoModelForSequenceClassification.from_pretrained(
            root, local_files_only=True
        ).eval()
        self.torch = torch
        self.labels = {
            int(k): str(v).lower() for k, v in self.model.config.id2label.items()
        }
        if set(self.labels.values()) != {"entailment", "neutral", "contradiction"}:
            raise ValueError(
                "NLI checkpoint needs explicit entailment/neutral/contradiction labels"
            )
        digest = hashlib.sha256()
        for path in sorted(p for p in root.iterdir() if p.is_file()):
            digest.update(path.name.encode())
            with path.open("rb") as f:
                for block in iter(lambda: f.read(1024 * 1024), b""):
                    digest.update(block)
        self.version = f"transformer/{digest.hexdigest()}/topic-overlap-{MIN_NLI_TOPIC_OVERLAP:.2f}"
        self.threshold = threshold

    def infer(self, claim, passage):
        inputs = self.tokenizer(
            passage, claim, return_tensors="pt", truncation=True, max_length=512
        )
        with self.torch.inference_mode():
            probs = self.model(**inputs).logits[0].softmax(-1)
        ix = int(probs.argmax())
        label = {
            "entailment": "supports",
            "contradiction": "refutes",
            "neutral": "ambiguous",
        }[self.labels[ix]]
        if float(probs[ix]) < self.threshold:
            label = "ambiguous"
        return gate_prediction(label, float(probs[ix]), claim, passage)
