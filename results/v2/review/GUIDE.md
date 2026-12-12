# Annotation guide (blind)

Each row shows a question, an assessment the system made and the passages it cited.
The system that produced a row is hidden; rows from six policies are shuffled together.

Label every row in `sheet.csv` independently (two annotators, A and B), without
discussing rows before both have finished:

- **claim_grounding** rows: is the assessment (supported / qualified / refuted /
  disputed / insufficient) justified by the cited passages alone?
  `adequate` = yes; `inadequate` = a cited passage does not say this, or the status is
  wrong; `uncertain` = the passages are ambiguous.
- **perspective_coverage** rows: does the report substantively address the named
  perspective? `adequate` = at least one cited passage is about it; `inadequate` = no.

Open each citation by its URL and character offsets in
`data/fixture_v2/snapshot.json` if the quote alone is not enough.

When both columns are filled, a third person resolves disagreements in the
`resolution` column, and `adjudicate()` in `ampwm/evaluation.py` computes agreement
(Cohen's kappa) and the adjudicated labels. Only then is the key in
`runs/v2/review/private-key.json` used to attribute rows to policies.
