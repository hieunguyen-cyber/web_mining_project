"""Report synthesis behind one interface, and an audit of citation faithfulness.

Every policy's result goes through the same synthesizer, so differences in the audit
come from the evidence each policy gathered. The audit follows ALCE (Gao et al., 2023):
a sentence is supported when the concatenation of its cited passages entails it;
a citation is precise unless it neither entails the sentence alone nor is needed by
the others.
"""

import hashlib
import json
import re
from pathlib import Path

from .common import write

CITE = re.compile(r"\[(E\d+)\]")
# A sentence runs to its final punctuation (a decimal point does not end it) and
# keeps the citation markers that follow.
SENTENCE_WITH_CITES = re.compile(r"(?:[^.!?]|\.(?=\d))+(?:[.!?]+|$)(?:\s*\[E\d+\])*")
CONTRAST = re.compile(
    r"\b(however|but|whereas|while|although|disagree|contradict|dispute)", re.I
)


def evidence_table(result):
    """Stable evidence ids [E1].. for every cited passage in the result."""
    table, ids = {}, {}
    for row in result["statements"]:
        for c in row["citations"]:
            key = (c["document"], c["start"], c["end"])
            if key not in ids:
                ids[key] = f"E{len(ids) + 1}"
                table[ids[key]] = dict(
                    quote=c["quote"],
                    url=c["url"],
                    publisher=c["publisher"],
                    stance=c["stance"],
                )
    return table, ids


def split_sentences(text):
    """Sentences with their citation ids; lines starting with 'Gap:' are meta."""
    out = []
    for line in text.splitlines():
        line = line.strip().lstrip("-*• ").strip()
        if not line or line.startswith("#"):
            continue
        meta = line.lower().startswith(("gap:", "note:", "missing:"))
        # A sentence keeps the citation markers that follow its final punctuation.
        for sentence in SENTENCE_WITH_CITES.findall(line):
            cites = list(dict.fromkeys(CITE.findall(sentence)))
            body = re.sub(
                r"\s+([.,;:!?])", r"\1", " ".join(CITE.sub("", sentence).split())
            )
            if len(body.split()) >= 3:
                out.append(dict(text=body, citations=cites, meta=meta))
    return out


class ExtractiveSynthesizer:
    """Deterministic text: each assessment becomes sentences built from the evidence."""

    version = "extractive-v1"

    def __call__(self, result):
        table, ids = evidence_table(result)
        lines = []
        for row in result["statements"]:
            by_stance = {}
            for c in sorted(row["citations"], key=lambda c: -c["confidence"]):
                by_stance.setdefault(c["stance"], []).append(
                    ids[c["document"], c["start"], c["end"]]
                )
            status = row["status"]
            if status == "supported":
                cites = by_stance.get("supports", [])[:3]
                lines.append(f"{row['claim']}. " + "".join(f"[{e}]" for e in cites))
            elif status == "insufficient":
                continue
            elif status == "disputed":
                yes, no = (
                    by_stance.get("supports", [])[:1],
                    by_stance.get("refutes", [])[:1],
                )
                text = (
                    " ".join(f"{table[e]['quote']} [{e}]" for e in yes)
                    + " However, "
                    + " ".join(f"{table[e]['quote']} [{e}]" for e in no)
                )
                lines.append(text)
            else:
                stance = "qualifies" if status == "qualified" else "refutes"
                cites = by_stance.get(stance, [])[:1]
                lines.extend(f"{table[e]['quote']} [{e}]" for e in cites)
        gaps = result["graph"].get("gaps", [])
        if gaps:
            lines.append(
                "Gap: no evidence was found for " + ", ".join(sorted(gaps)) + "."
            )
        return "\n".join(lines), table


PROMPT = (
    "Write a short evidence report answering the question. Use only the evidence "
    "listed. End every sentence that states a fact with the ids of the evidence "
    "that supports it, like [E1][E3]. If sources disagree, say so and cite both "
    "sides. Do not state anything the evidence does not say. Finish with one line "
    "starting 'Gap:' naming perspectives without evidence, if any.\n\n"
    "Question: {question}\n\nAssessments:\n{assessments}\n\nEvidence:\n{evidence}\n\n"
    "Report:"
)


def build_prompt(result):
    """The generation prompt for one result (no policy name, only its evidence)."""
    table, _ = evidence_table(result)
    assessments = (
        "\n".join(f"- {row['claim']}: {row['status']}" for row in result["statements"])
        or "- none"
    )
    evidence = (
        "\n".join(
            f"[{e}] ({v['publisher']}, {v['stance']}) {v['quote']}"
            for e, v in table.items()
        )
        or "none"
    )
    gaps = result["graph"].get("gaps", [])
    if gaps:
        assessments += "\nPerspectives without evidence: " + ", ".join(sorted(gaps))
    text = PROMPT.format(
        question=result["question"], assessments=assessments, evidence=evidence
    )
    return text, table


def prompt_id(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


class CachedSynthesizer:
    """Reports written elsewhere (e.g. by a hosted model) and stored by prompt id.

    The cache file maps prompt id to report text, so the audit can be re-run exactly
    even when the generator itself is not deterministic.
    """

    def __init__(self, path, version):
        self.path = Path(path)
        self.reports = json.loads(self.path.read_text(encoding="utf-8"))
        self.version = version

    def __call__(self, result):
        text, table = build_prompt(result)
        key = prompt_id(text)
        if key not in self.reports:
            raise KeyError(f"No cached report for prompt {key}")
        return self.reports[key], table


class LLMSynthesizer:
    """A local instruction model, greedy decoding, cached by prompt hash.

    Weights are loaded from a local directory only (safetensors, no remote code).
    """

    def __init__(self, model_dir, device=None, max_new_tokens=400, cache=None):
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer

        from .backends import checkpoint_digest

        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        kwargs = dict(local_files_only=True, trust_remote_code=False)
        self.tokenizer = AutoTokenizer.from_pretrained(model_dir, **kwargs)
        self.model = AutoModelForCausalLM.from_pretrained(
            model_dir,
            use_safetensors=True,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            **kwargs,
        ).to(self.device)
        self.model.eval()
        self.max_new_tokens = max_new_tokens
        self.version = (
            f"llm/{checkpoint_digest(model_dir)[:16]}/greedy/{max_new_tokens}"
        )
        self.cache_path = Path(cache) if cache else None
        self.cache = (
            json.loads(self.cache_path.read_text(encoding="utf-8"))
            if self.cache_path and self.cache_path.exists()
            else {}
        )

    def prompt(self, result):
        return build_prompt(result)

    def __call__(self, result):
        import torch

        text, table = self.prompt(result)
        key = hashlib.sha256((self.version + "\0" + text).encode()).hexdigest()
        if key not in self.cache:
            messages = [{"role": "user", "content": text}]
            ids = self.tokenizer.apply_chat_template(
                messages, add_generation_prompt=True, return_tensors="pt"
            ).to(self.device)
            with torch.no_grad():
                out = self.model.generate(
                    ids,
                    max_new_tokens=self.max_new_tokens,
                    do_sample=False,
                    pad_token_id=self.tokenizer.eos_token_id,
                )
            self.cache[key] = self.tokenizer.decode(
                out[0, ids.shape[1] :], skip_special_tokens=True
            )
            if self.cache_path:
                write(self.cache_path, self.cache)
        return self.cache[key], table


def audit(text, table, nli):
    """ALCE-style citation recall and precision plus unsupported-sentence rate."""
    sentences = [s for s in split_sentences(text) if not s["meta"]]

    def entails(hypothesis, ids):
        premise = " ".join(table[e]["quote"] for e in ids if e in table)
        return bool(premise) and nli.infer(hypothesis, premise)[0] == "supports"

    supported, cited, precise, invalid = 0, 0, 0, 0
    for s in sentences:
        valid = [e for e in s["citations"] if e in table]
        invalid += len(s["citations"]) - len(valid)
        ok = entails(s["text"], valid)
        supported += ok
        for e in valid:
            cited += 1
            alone = entails(s["text"], [e])
            needed = ok and not entails(s["text"], [x for x in valid if x != e])
            precise += alone or needed
    n = len(sentences)
    return {
        "sentences": n,
        "citation_recall": supported / n if n else None,
        "unsupported_sentence_rate": 1 - supported / n if n else None,
        "citation_precision": precise / cited if cited else None,
        "invalid_citations": invalid,
        "contrast_sentences": sum(bool(CONTRAST.search(s["text"])) for s in sentences),
    }


# Clause-level audit -------------------------------------------------------------
# Generated prose mixes facts with remarks about the evidence and the assessment
# ("so that claim is refuted", "two items say so"). Those remarks restate the
# system's own labels, which the audit cannot check against a passage, so they are
# set aside and counted; every factual clause must be entailed by the cited passages.

CLAUSE_SPLIT = re.compile(
    r"\s*(?:;|:|,?\s+so\s+|,\s*which\s+|,\s*but\s+|,\s*while\s+|,\s*whereas\s+|"
    r",\s*although\s+|,\s*and\s+)\s*",
    re.I,
)
META = re.compile(
    r"\b(claims?|statements?|evidence|items?|sources?|assessments?|prompt|listed|"
    r"labell?ed|ratings?|rated|supported|refuted|qualified|disputed|insufficient|"
    r"perspectives?)\b",
    re.I,
)
LEAD = re.compile(
    r"^(?:so|which|but|and|while|whereas|although|however|also)\b[,\s]*", re.I
)


def clauses(sentence, names=()):
    """Factual and meta clauses of one sentence; `names` (publishers) are not meta."""
    facts, meta = [], []
    for part in CLAUSE_SPLIT.split(sentence):
        part = LEAD.sub("", part.strip(" ,.")).strip()
        if len(part.split()) < 3:
            continue
        masked = part
        for name in names:
            masked = re.sub(re.escape(name), " ", masked, flags=re.I)
        (meta if META.search(masked) else facts).append(part)
    return facts, meta


def audit_clauses(text, table, nli):
    """Clause-level variant of `audit`.

    A factual clause is supported when the concatenated cited passages, or any one of
    them, entail it; each passage is also tried with its publisher attribution
    ("According to X, ...") because the writer saw the publisher. A sentence is
    supported when all its factual clauses are; sentences with only meta clauses are
    counted separately and not scored.
    """
    sentences = [s for s in split_sentences(text) if not s["meta"]]
    names = sorted({v["publisher"] for v in table.values()}, key=len, reverse=True)
    memo = {}

    def premises(ids):
        quotes = [table[e] for e in ids if e in table]
        if not quotes:
            return []
        forms = [" ".join(q["quote"] for q in quotes)]
        forms += [q["quote"] for q in quotes] if len(quotes) > 1 else []
        forms += [f"According to {q['publisher']}, {q['quote']}" for q in quotes]
        return forms

    def entails(hypothesis, ids):
        key = (hypothesis, tuple(ids))
        if key not in memo:
            memo[key] = any(
                nli.infer(hypothesis, p)[0] == "supports" for p in premises(ids)
            )
        return memo[key]

    scored, supported, meta_only, cited, precise, invalid, n_facts, n_meta = (
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
    )
    for s in sentences:
        facts, meta = clauses(s["text"], names)
        n_facts += len(facts)
        n_meta += len(meta)
        valid = [e for e in s["citations"] if e in table]
        invalid += len(s["citations"]) - len(valid)
        if not facts:
            meta_only += 1
            continue
        scored += 1
        ok = all(entails(f, valid) for f in facts)
        supported += ok
        for e in valid:
            cited += 1
            alone = any(entails(f, [e]) for f in facts)
            rest = [x for x in valid if x != e]
            needed = ok and not all(entails(f, rest) for f in facts)
            precise += alone or needed
    return {
        "sentences": len(sentences),
        "scored_sentences": scored,
        "meta_only_sentences": meta_only,
        "meta_clause_share": n_meta / (n_meta + n_facts) if n_meta + n_facts else None,
        "citation_recall": supported / scored if scored else None,
        "unsupported_sentence_rate": 1 - supported / scored if scored else None,
        "citation_precision": precise / cited if cited else None,
        "invalid_citations": invalid,
    }
