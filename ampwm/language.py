"""Task profiling, text heuristics and interchangeable stance inference."""

import re
from dataclasses import dataclass, field

from .common import overlap, terms

NEG = {"not", "no", "never", "cannot", "neither", "without", "nor"}
NON_NEGATING = re.compile(
    r"\b(?:not only|no doubt|without doubt|not least|never before)\b", re.I
)
OPPOSITES = [
    (
        {
            "increase",
            "increases",
            "increased",
            "higher",
            "rose",
            "rise",
            "rises",
            "grew",
            "grow",
            "grows",
            "more",
            "raised",
            "raises",
            "gain",
            "gained",
        },
        {
            "decrease",
            "decreases",
            "decreased",
            "lower",
            "lowered",
            "fell",
            "fall",
            "falls",
            "reduced",
            "reduces",
            "reduce",
            "cut",
            "cuts",
            "less",
            "fewer",
            "dropped",
            "drop",
            "declined",
            "decline",
            "loss",
            "lost",
        },
    ),
    (
        {"improves", "improved", "improve", "better"},
        {"worsens", "worsened", "worsen", "worse", "harmed", "hurt"},
    ),
    (
        {"major", "large", "larger", "big", "bigger", "long", "longer"},
        {"minor", "small", "smaller", "little", "short", "shorter"},
    ),
    ({"safe", "safer", "harmless"}, {"dangerous", "unsafe", "harmful", "risky"}),
    (
        {"succeeded", "success", "successful", "succeeds"},
        {"failed", "failure", "fails", "unsuccessful"},
    ),
    (
        {"approved", "accepted", "allowed", "permitted"},
        {"rejected", "refused", "banned", "prohibited"},
    ),
    ({"expanded", "extended", "widened"}, {"shrank", "narrowed", "contracted"}),
    ({"true", "correct", "accurate"}, {"false", "incorrect", "inaccurate"}),
]
ANTONYM_WORDS = set().union(*(a | b for a, b in OPPOSITES))
HEDGE = re.compile(
    r"\b(?:may|might|could|possibl[ey]|perhaps|appears? to|seems? to|suggests?|"
    r"preliminary|inconclusive|uncertain|unclear|limited evidence|tentative(?:ly)?)\b",
    re.I,
)
HEDGES = {
    "may",
    "might",
    "could",
    "possibly",
    "perhaps",
    "uncertain",
    "inconclusive",
    "preliminary",
    "unclear",
    "tentative",
    "tentatively",
}
CLAUSE = re.compile(
    r",?\s+(?:and|but|whereas|although|though|while|however|unlike|yet)\s+|;\s*",
    re.I,
)
YEARS = r"\b(?:19|20)\d{2}\b"
MIN_NLI_TOPIC_OVERLAP = 0.08
METHOD = re.compile(
    r"\b(?:we|researchers|the team|investigators|analysts)\s+(?:surveyed|measured|"
    r"collected|analy[sz]ed|interviewed|tracked|compared|recruited|monitored)\b|"
    r"\b(?:sample of|methodology|data (?:were|was) collected|randomi[sz]ed|"
    r"control group|respondents|participants|field measurements)\b",
    re.I,
)
ATTRIBUTION = re.compile(
    r"\b(?i:according to|reported by|as reported by|citing|cited by|a study by|"
    r"research by|findings (?:from|by)|figures from|data from|analysis by|"
    r"a report (?:from|by))\s+(?:[Tt]he\s+)?"
    r"((?:[A-Z][\w&'.-]*)(?:\s+(?:of|for|and|&|on)?\s*[A-Z][\w&'.-]*){0,5})"
)
ATTRIBUTION_AFTER = re.compile(
    r"((?:[A-Z][\w&'.-]*)(?:\s+(?:of|for|and|&|on)?\s*[A-Z][\w&'.-]*){0,5})\s+"
    r"(?:reported|found|said|published|estimated|concluded|noted)\b"
)


FINDING = re.compile(
    r"\b(?:reduc\w*|increas\w*|improv\w*|decreas\w*|fell|fallen|rose|risen|cut|cuts|"
    r"rais(?:e|ed|es)|lower(?:ed|s)?|drop(?:ped|s)?|grew|grown|declin\w*|worsen\w*|"
    r"better|worse|higher|fewer|doubled|halved|led to|"
    r"no (?:change|effect|reduction|increase|improvement|difference|decline)|"
    r"did not \w+)\b",
    re.I,
)
EFFECT_QUESTION = re.compile(
    r"\b(?:effects?|impacts?|affect\w*|chang\w*|results?|outcomes?|consequences?|"
    r"benefits?|harms?|differences?)\b",
    re.I,
)


QUANTITY = re.compile(
    r"\s*\bby (?:roughly |about |around |nearly |almost |some )?\d+(?:[.,]\d+)?\s?(?:%|percent)"
    r"|\b\d+(?:[.,]\d+)?\s?(?:%|percent)\s*",
    re.I,
)
QUESTION_WORDS = {
    "What",
    "How",
    "Why",
    "When",
    "Where",
    "Which",
    "Who",
    "Did",
    "Does",
    "Do",
    "Is",
    "Are",
    "Was",
    "Were",
    "Has",
    "Have",
    "Can",
    "Should",
    "The",
}


def entities(question):
    """Proper names in a question (capitalised words that are not question words)."""
    found = re.findall(r"\b[A-Z][\w-]*(?: [A-Z][\w-]*)*", question)
    names = []
    for name in found:
        words = [w for w in name.split() if w not in QUESTION_WORDS]
        if words:
            names.append(" ".join(words))
    return names


PTB = {
    "-LRB-": "(",
    "-RRB-": ")",
    "-LSB-": "[",
    "-RSB-": "]",
    "-LCB-": "{",
    "-RCB-": "}",
}


def detokenize(text):
    """Undo Penn-Treebank escapes and spacing (FEVER dumps) before NLI."""
    for token, char in PTB.items():
        text = text.replace(token, char)
    text = re.sub(r"``\s*|\s*''", '"', text)
    text = re.sub(r"\s+([,.;:!?%)\]}]|'s\b|n't\b)", r"\1", text)
    text = re.sub(r"([(\[{$])\s+", r"\1", text)
    return " ".join(text.split())


NOT_NAMES = {
    "says",
    "said",
    "claims",
    "there",
    "this",
    "that",
    "these",
    "those",
    "it",
    "they",
    "we",
    "he",
    "she",
    "i",
    "you",
    "some",
    "many",
    "most",
    "all",
}
CLAUSE_OPENERS = {
    "after",
    "since",
    "before",
    "during",
    "when",
    "while",
    "because",
    "although",
    "though",
    "if",
    "once",
    "until",
    "following",
    "despite",
    "as",
    "unless",
    "whereas",
}
INTRO = {"in", "on", "at", "during", "after", "before", "since", "by"}
NAME_GLUE = {
    "of",
    "the",
    "in",
    "at",
    "on",
    "and",
    "for",
    "de",
    "la",
    "le",
    "von",
    "van",
    "&",
}


def subject(claim):
    """The name a claim opens with ("Men in Black II", "Kate Walsh"), or None.

    Capitalised words, numerals and inner function words, up to the first other
    word; a sentence-initial article is dropped. Claims that open with a
    lower-case word or a quotation have no subject and are never gated."""
    words = detokenize(claim).split()
    if words and words[0].strip(",").casefold() in CLAUSE_OPENERS:
        return None  # "After the Kingsmere libraries began, energy use grew"
    name = []
    for i, word in enumerate(words):
        bare = re.sub(r"'s$", "", word.strip(",.;:\"'"))
        if not bare:
            break
        if (
            bare[0].isupper()
            or bare[0].isdigit()
            or (bare.casefold() in NAME_GLUE and name)
        ):
            name.append(bare)
            if word.endswith(","):
                if name[0].casefold() in INTRO:  # "In 1966, George Harrison ..."
                    name = []
                    continue
                following = words[i + 1] if i + 1 < len(words) else ""
                if not following[:1].isupper():  # "James, Viscount Severn" goes on
                    break
            continue
        break
    while name and name[-1].casefold() in NAME_GLUE:
        name.pop()
    if name and name[0].casefold() in {"the", "a", "an"}:
        name = name[1:]
    if len(name) == 1 and name[0].casefold() in NOT_NAMES:
        return None
    return " ".join(name) or None


def title_base(title):
    """A page title without its disambiguation: "Kate Walsh (actress)" -> "kate walsh"."""
    text = re.sub(r"\s*\([^)]*\)\s*$", "", detokenize(title))
    return text.split(",")[0].strip().casefold()


def on_subject(claim, title, sentence):
    """Whether evidence is about the entity the claim opens with.

    True when the page title names something the claim mentions, or when the
    sentence (with its page title) contains every word of the claim's subject."""
    name = subject(claim)
    if not name:
        return True
    base = title_base(title)
    if base and re.search(
        rf"(?<!\w){re.escape(base)}(?!\w)", detokenize(claim).casefold()
    ):
        return True
    wanted = set(terms(name))
    return wanted <= set(terms(f"{detokenize(title)} {detokenize(sentence)}"))


def namesakes(a, b):
    """Two different pages for things that share a name (Kate Walsh (actress) /
    Kate Walsh (presenter), Mirny / Mirny Station)."""
    if not a or not b or a == b:
        return False
    x, y = title_base(a).split(), title_base(b).split()
    n = min(len(x), len(y))
    return n > 0 and x[:n] == y[:n]


def finding_clause(sentence):
    """The clause of a sentence that reports the finding, without caveat tails."""
    clauses = [c.strip(" ,") for c in CLAUSE.split(sentence) if c and c.strip(" ,")]
    for clause in clauses:
        if FINDING.search(clause):
            return clause.rstrip(".")
    return sentence.rstrip(".")


def generalize(claim):
    """Drop specific magnitudes so independent studies with other figures can agree."""
    text = QUANTITY.sub(" ", claim)
    text = re.sub(r"\ba (?=[aeiou])", "an ", text)
    return " ".join(text.split()).rstrip(" ,.")


def effect_hypothesis(text):
    """Form a testable proposition. Negation stays in the original evidence."""
    verbs = {"increase": "increased", "decrease": "decreased", "reduce": "reduced",
             "improve": "improved", "worsen": "worsened", "raise": "raised"}
    match = re.fullmatch(
        r"(.+?) did not (increase|decrease|reduce|improve|worsen|raise) (.+)", text, re.I
    )
    if match and not HEDGE.search(text):
        subject, verb, outcome = match.groups()
        return f"{subject} {verbs[verb.lower()]} {outcome}"
    return text


def matches_outcome(claim, sentence):
    """Require the object of a direct effect claim in lexical contradictions."""
    match = re.search(
        r"\b(?:increased|decreased|reduced|improved|worsened|raised|lowered)\s+(.+)",
        claim, re.I,
    )
    if not match:
        return True
    obj = re.split(r"\b(?:after|before|by|since|during|following)\b", match[1], flags=re.I)[0]
    required = {_stem(w) for w in terms(obj) if w.isalpha()}
    return required <= {_stem(w) for w in terms(sentence)}


def dehedge(sentence):
    """The asserted content of a tentative sentence, for stance inference only.

    "It is possible that X reduced Y" does not entail "X reduced Y", so an NLI model
    returns neutral; the evidence still bears on the claim, with limited certainty.
    The graph scores the de-hedged clause and records the edge as `qualifies`.
    """
    text = finding_clause(sentence)
    text = re.sub(
        r"^(?:it is possible|it is likely|it appears|it seems) that\s+",
        "",
        text,
        flags=re.I,
    )
    text = re.sub(r"\b(?:may|might|could) have (\w+)", r"\1", text, flags=re.I)
    text = re.sub(r"\b(?:appears?|seems?) to have (\w+)", r"\1", text, flags=re.I)
    text = re.sub(
        r"\b(?:may|might|could|possibly|perhaps|tentatively) ", "", text, flags=re.I
    )
    text = " ".join(text.split())
    return (text[0].upper() + text[1:] + ".") if text else sentence


def premise_for(claim, sentence):
    """The text given to the stance model for one evidence sentence."""
    return dehedge(sentence) if hedged(claim, sentence) else sentence


def adjust_stance(label, claim, sentence):
    """Shared, model-independent rules applied after stance inference."""
    if temporal_fit(claim, sentence) == "mismatch":
        return "ambiguous"
    if (
        label in {"supports", "refutes"}
        and is_finding(claim)
        and not is_finding(sentence)
    ):
        # An effect claim needs a sentence that reports an effect (or its absence):
        # "figures have not been published" is not a refutation.
        return "ambiguous"
    if label == "supports" and hedged(claim, sentence):
        # Tentative evidence limits certainty, even when the wording matches.
        return "qualifies"
    return label


def is_finding(sentence):
    """A sentence reporting a change or an effect (or its absence)."""
    return bool(FINDING.search(sentence))


def looks_primary(text):
    """Text-only cue for an original study: method language, no attribution to others."""
    return bool(METHOD.search(text)) and not ATTRIBUTION.search(text)


def attributions(text):
    names = [m.group(1) for m in ATTRIBUTION.finditer(text)]
    names += [m.group(1) for m in ATTRIBUTION_AFTER.finditer(text)]
    skip = {"The", "This", "That", "It", "They", "We", "He", "She", "A", "An"}
    return [n.strip(" .") for n in names if n.split()[0] not in skip]


def hedged(claim, sentence):
    """Is the clause of the sentence that matches the claim tentative (may, suggests...)?"""
    clauses = [c for c in CLAUSE.split(sentence) if c and c.strip()] or [sentence]
    best = max(clauses, key=lambda c: overlap(claim, c))
    return bool(HEDGE.search(best))


def gate_prediction(label, confidence, claim, passage):
    """Require lexical topic overlap before trusting an NLI stance edge."""
    relevance = overlap(claim, passage)
    if label != "ambiguous" and relevance < MIN_NLI_TOPIC_OVERLAP:
        label = "ambiguous"
    return label, confidence, relevance


PREDICATE = re.compile(
    r"\b(?:is|are|was|were|has|have|had|did|does|can|may|might|will|could|"
    r"increase[ds]?|reduce[ds]?|improve[ds]?|decrease[ds]?|cut|cuts|"
    r"raise[ds]?|lower(?:s|ed)?|support(?:s|ed)?|require[ds]?|"
    r"provide[ds]?|allow(?:s|ed)?|remain(?:s|ed)?|lead|led|caused?|"
    r"grew|fell|rose|became|covered|dates?)\b",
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
    oracle: bool = False
    seeds: dict = field(default_factory=dict)
    effect_question: bool = False


def profile(task, planner=True, oracle=False):
    """Build the system-visible profile. Rubric perspectives are read only in oracle mode."""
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
    lenses = dict(task.get("perspectives") or {}) if (planner and oracle) else {}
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
        oracle=bool(oracle and lenses),
        effect_question=bool(EFFECT_QUESTION.search(question)),
    )


def temporal_fit(claim, text, published=""):
    required = set(re.findall(YEARS, claim))
    observed = set(re.findall(YEARS, text))
    if not required:
        return "unconstrained"
    if observed:
        return "matched" if required <= observed else "mismatch"
    return "unknown"


def _stem(word):
    for suffix in ("ies", "es", "s"):
        if len(word) > 4 and word.endswith(suffix):
            return word[: -len(suffix)] + ("y" if suffix == "ies" else "")
    return word


def _numbers(text):
    found = re.findall(r"\b\d+(?:[.,]\d+)?\s?(?:%|percent\b)?", text, re.I)
    return {n.lower().replace("percent", "%").replace(" ", "") for n in found}


def _negated(text):
    words = set(terms(NON_NEGATING.sub(" ", text)))
    return bool(words & NEG) or bool(re.search(r"\b\w+n't\b", text))


def _subject(claim):
    """Content tokens before the main predicate, e.g. 'City A' in 'City A reduced crime'."""
    match = PREDICATE.search(claim)
    head = claim[: match.start()] if match else ""
    return {_stem(w) for w in re.findall(r"[^\W_]+", head.casefold())}


class LexicalNLI:
    """Rule-based English stance heuristics: transparent, offline and weak.

    Kept as a fallback and as the v0.1 reference. It handles explicit negation in the
    matching clause, listed antonyms, hedges near the claim, figures and a subject check,
    but it does not understand paraphrase. Prefer TransformerNLI for experiments.
    """

    version = "lexical-nli-en/2"
    wants_context = False

    def infer(self, claim, passage):
        clauses = [c for c in CLAUSE.split(passage) if c and c.strip()]
        if len(clauses) > 1:
            predictions = [self._clause(claim, c) for c in clauses]
            return max(predictions, key=lambda p: (p[2], p[0] != "ambiguous", p[1]))
        return self._clause(claim, passage)

    def _clause(self, claim, passage):
        left = {_stem(w) for w in terms(claim)}
        right = {_stem(w) for w in terms(passage)}
        excluded = NEG | HEDGES | {_stem(w) for w in ANTONYM_WORDS}
        subject = left - excluded
        relevance = len(subject & right) / max(1, len(subject))
        if not subject or relevance < 0.72:
            return "ambiguous", relevance, relevance
        head = _subject(claim) - excluded
        passage_words = {_stem(w) for w in re.findall(r"[^\W_]+", passage.casefold())}
        if head and not head <= passage_words:
            return "ambiguous", relevance * 0.5, relevance
        claimed = _numbers(claim)
        if claimed and not claimed <= _numbers(passage):
            return "ambiguous", 0.5, relevance
        stems = {
            (frozenset(map(_stem, a)), frozenset(map(_stem, b))) for a, b in OPPOSITES
        }
        shared_antonyms = left & right & {_stem(w) for w in ANTONYM_WORDS}
        if relevance < 1 and not shared_antonyms and len(subject - right) >= 2:
            return "ambiguous", relevance, relevance
        inverse = any(
            (left & a and right & b and not right & a)
            or (left & b and right & a and not right & b)
            for a, b in stems
        )
        negative = _negated(claim) != _negated(passage)
        if HEDGE.search(passage) and not HEDGE.search(claim):
            label = "qualifies"
        elif inverse != negative:
            label = "refutes"
        elif len(left & right) / max(1, len(left)) >= 0.72:
            label = "supports"
        else:
            label = "ambiguous"
        return label, min(0.9, 0.5 + 0.4 * relevance), relevance


class TransformerNLI:
    """A pinned, local 3-way NLI cross-encoder, batched, with temperature calibration."""

    wants_context = True

    def __init__(
        self,
        model_path,
        threshold=0.5,
        temperature=1.0,
        device=None,
        batch=32,
        max_length=320,
        min_overlap=0.0,
    ):
        from pathlib import Path

        import torch
        from transformers import AutoModelForSequenceClassification, AutoTokenizer

        from .backends import checkpoint_digest

        root = Path(model_path)
        if not root.is_dir():
            raise ValueError("Provide a local NLI checkpoint directory")
        self.torch = torch
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.tokenizer = AutoTokenizer.from_pretrained(root, local_files_only=True)
        model = AutoModelForSequenceClassification.from_pretrained(
            root, local_files_only=True, use_safetensors=True
        )
        self.model = model.to(self.device).eval()
        self.labels = {
            int(k): str(v).lower() for k, v in self.model.config.id2label.items()
        }
        if set(self.labels.values()) != {"entailment", "neutral", "contradiction"}:
            raise ValueError(
                "NLI checkpoint needs explicit entailment/neutral/contradiction labels"
            )
        self.threshold, self.temperature = threshold, temperature
        self.batch, self.max_length, self.min_overlap = batch, max_length, min_overlap
        self.version = f"transformer/{checkpoint_digest(root)[:16]}/t{temperature:g}/p{threshold:g}"

    def probabilities(self, pairs):
        """Calibrated [entailment, neutral, contradiction] probabilities per (claim, premise)."""
        order = {"entailment": 0, "neutral": 1, "contradiction": 2}
        out = []
        for i in range(0, len(pairs), self.batch):
            chunk = pairs[i : i + self.batch]
            inputs = self.tokenizer(
                [p for _, p in chunk],
                [c for c, _ in chunk],
                return_tensors="pt",
                truncation="only_first",
                max_length=self.max_length,
                padding=True,
            ).to(self.device)
            with self.torch.inference_mode():
                logits = self.model(**inputs).logits.float() / self.temperature
            probs = logits.softmax(-1).cpu().numpy()
            for row in probs:
                ordered = [0.0, 0.0, 0.0]
                for ix, value in enumerate(row):
                    ordered[order[self.labels[ix]]] = float(value)
                out.append(ordered)
        return out

    def label(self, probs):
        names = ["supports", "ambiguous", "refutes"]
        ix = max(range(3), key=lambda i: probs[i])
        label = names[ix] if probs[ix] >= self.threshold else "ambiguous"
        return label, probs[ix]

    def infer_many(self, pairs):
        results = []
        for (claim, passage), probs in zip(pairs, self.probabilities(pairs)):
            label, confidence = self.label(probs)
            relevance = overlap(claim, passage)
            if label != "ambiguous" and relevance < self.min_overlap:
                label = "ambiguous"
            results.append((label, confidence, relevance))
        return results

    def infer(self, claim, passage):
        return self.infer_many([(claim, passage)])[0]


AUXILIARY = re.compile(
    r"\b(should|must|can|could|will|would|shall|may|might|is|are|was|were|has|have|"
    r"does|do|did)\b",
    re.I,
)


def negate(claim):
    """The claim's negation: "not" after its first auxiliary, otherwise a prefix."""
    text = " ".join(claim.split())
    m = AUXILIARY.search(text)
    if m:
        return text[: m.end()] + " not" + text[m.end() :]
    return "It is not the case that " + text[:1].lower() + text[1:]


class ContrastiveNLI:
    """Stance from a claim and its negation, for argumentative text.

    An argument for a normative claim ("X should be banned") seldom entails the claim
    but often contradicts its negation, and an argument against it the reverse. With
    p = P(claim | sentence) and q = P(negation | sentence) over [entail, neutral,
    contradict], support combines p_entail and q_contradict, refutation p_contradict
    and q_entail, by their mean or their maximum. Needs a model with probabilities.
    """

    def __init__(self, base, combine="mean"):
        if not hasattr(base, "probabilities"):
            raise ValueError("Contrastive stance needs an NLI model with probabilities")
        if combine not in {"mean", "max"}:
            raise ValueError("combine must be mean or max")
        self.base, self.combine = base, combine
        self.threshold = getattr(base, "threshold", 0.5)
        self.min_overlap = getattr(base, "min_overlap", 0.0)
        self.wants_context = getattr(base, "wants_context", False)
        self.version = f"{base.version}/contrastive-{combine}"

    def scores(self, pos, neg):
        if self.combine == "mean":
            return (pos[0] + neg[2]) / 2, (pos[2] + neg[0]) / 2
        return max(pos[0], neg[2]), max(pos[2], neg[0])

    def infer_many(self, pairs):
        both = [q for c, s in pairs for q in ((c, s), (negate(c), s))]
        probs = self.base.probabilities(both)
        results = []
        for n, (claim, passage) in enumerate(pairs):
            support, refute = self.scores(probs[2 * n], probs[2 * n + 1])
            if support >= self.threshold and support > refute:
                label, confidence = "supports", support
            elif refute >= self.threshold and refute > support:
                label, confidence = "refutes", refute
            else:
                label, confidence = "ambiguous", max(1 - support - refute, 0.0)
            relevance = overlap(claim, passage)
            if label != "ambiguous" and relevance < self.min_overlap:
                label = "ambiguous"
            results.append((label, confidence, relevance))
        return results

    def infer(self, claim, passage):
        return self.infer_many([(claim, passage)])[0]
