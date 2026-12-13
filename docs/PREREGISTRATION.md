# AMP-WM v0.2: preregistered analysis plan

Frozen on 2026-12-12, before any v0.2 policy was run on a test split. Everything below
was fixed using development data only (fixture v2 dev topics and the dev NLI pairs).
Any change after this point is reported as a deviation in `docs/REPORT.md`.

## Frozen artefacts

| Artefact | Identifier |
|---|---|
| Code (`ampwm/*.py`, file names and bytes, sorted) | SHA-256 `e9cb4c8a846b3fb1dae713c6d472b8f8ad3a84058efc7c0e34adb978ec487c8a` |
| Policy and budget configuration | `configs/fixture-v2-tuned.json`, SHA-256 `8800dc51d5ae97a797414294d3ff4385bd6546881a43c37b22c52f59caa08ce5` |
| Untuned budget (same limits) | `configs/fixture-v2.json`, SHA-256 `dc5fad3e4d2bade36eb5c0ec9d2a5d31ee5c17788a90d307132b9ae2368c3705` |
| Stance model | `cross-encoder/nli-deberta-v3-base` @ `6c749ce3`, temperature 2.0 (fit on dev pairs by NLL), threshold 0.5 |
| Embedder | `BAAI/bge-small-en-v1.5` @ `5c38ec7c`, CLS pooling |
| Fixture v2 | seed 2026; `snapshot.json` `6aa2c1ec…05d42`, `gold.json` `d14fb968…032c`, `tasks.test.json` `236faa5d…f5c5` |

Coefficients chosen on dev (`results/v2/tuning.json`, 12-point grid):
`coverage_weight = 1.0`, `independence_weight = 0.4`, `conflict_weight = 1.2`. All other
coefficients keep their defaults. The fixture difficulty was calibrated with baselines
only; AMP-WM took no part in that step (`data/fixture_v2/GENERATION.md`).

## Data

1. **Fixture v2 test split**: 24 topics from 8 programme types not seen in dev, each
   with one open research task and one verification task (48 tasks).
2. **FEVER dev slice**: 300 claims (100 SUPPORTS, 100 REFUTES, 100 NOT ENOUGH INFO)
   whose evidence pages lie in six seeded Wikipedia shards, plus 20 BM25 distractor
   pages per claim (`scripts/fetch_benchmarks.py fever`, seed 17).
3. **AVeriTeC dev slice**: 100 claims stratified by label, in two settings: *gold*
   (gold-typed knowledge-store documents kept, as in the official setting) and *open*
   (gold-typed documents removed). Each claim keeps the top 30 BM25 documents of its
   store (`scripts/fetch_benchmarks.py averitec`, seed 17).

## Policies

Six policies under identical budgets, index, relevance gates, stance model and
synthesis: `ampwm`, `hybrid` (B1), `multiquery` (B2), `storm` (B3), `graphrag` (B4),
`confidence` (B5). Ablations: `without_planner`, `without_feedback`,
`without_dependencies`, `without_contradiction`, `without_stopping`, and two pairs.
Oracle variants (`ampwm_oracle`, `storm_oracle`) receive the rubric perspectives and
are reported separately; they are not used for any hypothesis.

## Hypotheses (fixture v2 test split)

| ID | Research question | Prediction | Metric | Comparison |
|---|---|---|---|---|
| H1 | RQ1/RQ2 adaptive multi-perspective retrieval | AMP-WM covers more rubric perspectives | `aspect_coverage`, research tasks | ≥ +0.10 absolute over the strongest baseline |
| H2 | RQ3 grounded synthesis | AMP-WM makes fewer unsupported assessments | `unsupported_claim_rate`, all tasks | ≥ 15% relative reduction vs the strongest baseline |
| H3 | RQ3 provenance | Dependency modelling avoids counting copies as corroboration | `false_corroboration_rate`, `cluster_bcubed_f1` | AMP-WM better than `without_dependencies` |
| H4 | RQ4 efficiency | AMP-WM wastes fewer reads and degrades more gracefully under budget | `wasted_pages`; area under the coverage–budget curve, calls ∈ {1, 2, 3, 5, 8} | AMP-WM lower waste than `hybrid`; AUBC ≥ `hybrid` |

"Strongest baseline" is chosen per metric, after the fact, as the best of B1–B5 on the
test split (the conservative choice the evaluator implements).

Secondary, exploratory: FEVER label accuracy, FEVER score and verdict macro-F1;
AVeriTeC verdict accuracy, macro-F1 and evidence URL recall@10 in both settings. Here
we expect differences between policies to be small, because a single claim needs one
or two pages and the stance model dominates.

## Statistics

- Unit of analysis: the task. Policies are deterministic given the frozen
  configuration, so each task runs once (`repeats = 1`).
- Paired differences (AMP-WM minus comparison) with 95% bootstrap intervals (2,000
  resamples, seed 17) and sign-flip permutation p-values (exact for n ≤ 12, otherwise
  5,000 random flips).
- Holm–Bonferroni adjustment across the five baselines for each metric.
- A hypothesis is supported when the effect meets its threshold and the Holm-adjusted
  p-value is below 0.05. Effects that meet the threshold without significance are
  reported as such.

## Reporting

All metrics for all variants are reported, including those where AMP-WM is worse.
No task is excluded; a run that fails counts with its recorded metrics. Fixture v2
results are reported separately from the real benchmarks, because the fixture is
synthetic and lexically regular (the lexical stance heuristic scores macro-F1 0.98 on
its pairs, `results/v2/nli_eval.json`).

## Deviations after freezing

Recorded in the order they were made. None was motivated by a test-split result.

1. **Fixture v2 test split run with the frozen code** (hash above), before any of the
   changes below. Its results in `results/v2/fixture-v2-test/` are the confirmatory
   results.
2. **Identical-text joins need at least 12 tokens** (`ampwm/graph.py`). Planned in
   `docs/IMPROVEMENT_PLAN.md` but missing at freeze. Fixture v2 pages are all longer,
   so fixture results are unaffected.
3. **Heading-only passages are down-weighted** (`ampwm/retrieval.py`: a passage's score
   is multiplied by 0.5 + 0.5 × the share of its lines with ≥ 6 words). Found when the
   Python Docs replay in the acceptance script read the page's table of contents and
   cited nothing. Every passage of fixture v2 and of the demo corpus has weight 1, so
   their results are unaffected; FEVER and AVeriTeC runs use the changed code.
4. **The acceptance script records its numeric targets instead of asserting them**
   (n = 2 hand-written tasks is a pipeline check, not a hypothesis test).
5. **`ruff format`** across the code base (no behavioural change).
6. **FEVER budget** (`configs/fever.json`): the tuned configuration with `calls = 4`,
   `pages = 8`, `tokens = 6000`, fixed before the FEVER run (a 12-claim smoke run
   checked only that the pipeline works).
7. **Evaluation-only additions** after the confirmatory run: `ampwm/synthesis.py`,
   `scripts/synthesis_eval.py` (citation audit of generated reports) and
   `scripts/make_review_packets.py`. They read saved runs and do not change any policy.
8. **Generated reports by Claude Haiku 5.5** (run as Claude Code agents, prompts
   anonymised and shuffled across policies) and a **clause-level citation audit**
   (`audit_clauses`), added after the strict ALCE audit was found to reject faithful
   attributed sentences. Both audits are reported; neither changes any policy.
9. **AVeriTeC slice details**, fixed before any AVeriTeC run: pages are capped at
   their first 400 text lines; the selected pages of all 100 claims form one shared
   corpus per setting (other claims' pages act as distractors); the top-30 selection
   is recorded per page when the archive member is read; the budget is
   `configs/averitec.json`, identical to `configs/fever.json`.
10. **v0.3 stance rules (exploratory, added after every v0.2 result above).** Two
    rules in the shared graph, off by default and switched on in `configs/*-v3.json`
    for every policy alike:
    - *subject gate*: a refuting sentence counts only if the claim names its page
      title, or the sentence with its page title contains every word of the name the
      claim opens with (`language.subject`); otherwise it becomes `ambiguous`.
    - *namesake rule*: refutation from a page that shares a name with a page strongly
      supporting the claim (Kate Walsh (presenter) against Kate Walsh (actress)) is
      dropped before the verdict.

    Both were chosen on a separate FEVER tuning slice (150 claims, seed 23, built
    from the same six shards with `--reuse` and disjoint from the 300 evaluation
    claims). No threshold was tuned. A Penn-Treebank detokenisation of NLI inputs
    was tried on the tuning slice and dropped (no gain). On the fixture dev split
    the first version of the gate changed three claims that open with a clause
    ("After the Kingsmere libraries began, …"); such claims now have no subject,
    after which fixture dev results are identical with and without the rules. The
    v0.3 runs are exploratory and do not replace the preregistered v0.2 results.
11. **v0.4 stance model (exploratory).** The NLI checkpoint is replaced by
    `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (pinned in `configs/models.json`,
    trained on MultiNLI, FEVER-NLI from the FEVER train split, and ANLI; FEVER is
    evaluated on dev claims only). The temperature (1.0) was fitted on the fixture
    dev pairs with `scripts/nli_eval.py`; the choice of model plus the v0.3 rules was
    made on the FEVER tuning slice. Runs without the rules are reported as an
    ablation only.
12. **AVeriTeC tuning slice and diagnosis (exploratory).** 100 claims (25 per label,
    seed 29) from the published train split, built with the same recipe as the dev
    slice (`fetch_benchmarks.py averitec --split train`; only `train_0_999.zip` is
    read). All diagnosis runs on this slice only (`scripts/averitec_diagnosis.py`).
    On it, the v0.3 rules lowered verdict accuracy for five of six policies, so the
    AVeriTeC configuration is `configs/averitec.json` (no rules) with the v0.4 model.
    The dev runs of that configuration already existed as the v0.4 ablation and had
    been seen before this choice; they are reported as such. Retrieval changes were
    not run on dev, because even oracle evidence did not raise verdict accuracy on
    the tuning slice.
13. **Perspectrum benchmark (exploratory, added after every result above).** Debate
    claims from Perspectrum (Chen et al., 2019; CC BY-SA 4.0), pinned at commit
    `b42c27b8`, with the published dev/test split (`fetch_benchmarks.py perspectrum`;
    claims with at least two supporting or undermining perspective clusters that have
    evidence). Each claim is a research task; each perspective cluster is a gold lens
    whose rubric rows are its evidence paragraphs; the corpus is the evidence
    paragraphs of the split. Policies never see the clusters (the oracle variants
    read only the first perspective sentence of each). Every choice below was made on
    the 114 dev claims; the 184 test claims were run once, with the locked
    configuration `configs/perspectrum.json`:
    - `require_entity` off: debate claims rarely name an entity, and the gate removed
      on-topic arguments for every policy;
    - 6 search calls and 12 pages (tokens 6000): a claim has 7 clusters on average;
    - stance `contrastive-max` (`ampwm/language.py`, `ContrastiveNLI`): an argument
      supports the claim when the sentence entails it or contradicts its negation,
      and refutes it in the reverse case. Plain NLI recognised 15% of supporting
      paragraphs on dev; this rule was compared with plain NLI and a mean variant by
      the mean of aspect coverage and grounded accuracy over all six policies;
    - AMP-WM `coverage_weight` 2.0, chosen with `evaluation.tune` and the
      preregistered objective over `min_gain` x `coverage_weight` (8 settings,
      `results/v2/perspectrum-tuning.json`; the four `min_gain` values tied).
    A retrieval-level metric is added, `perspective_recall_at_k`: the share of gold
    lenses with an evidence page among the first k pages read, whatever stance the
    graph gave it (the proposal's per-perspective recall). It does not change any
    other metric.
