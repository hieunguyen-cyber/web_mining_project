# AMP-WM acceptance demo

This is a controlled synthetic acceptance fixture. Its metric gains are evidence that the demo behavior works on authored cases; they are not real-benchmark performance claims.

- Snapshot: `snapshot:99282cc1d00134d6a7647db0`
- Budget: 3 search calls, 3 unique pages, batch 1, 1000 estimated tokens
- Runs: 90 (2 tasks × 15 variants × 3 repeats)
- Saved traces: 90; exact citation spans checked: 243

| Policy | Perspective coverage | Unsupported claim rate | Calls | Citation audit |
|---|---:|---:|---:|---:|
| ampwm | 0.833 | 0.000 | 3.000 | 1.000 |
| hybrid | 0.667 | 0.500 | 3.000 | 1.000 |
| multiquery | 0.667 | 0.500 | 3.000 | 1.000 |
| storm | 0.833 | 0.500 | 3.000 | 1.000 |
| graphrag | 0.667 | 0.500 | 3.000 | 1.000 |
| confidence | 0.667 | 0.500 | 1.000 | 1.000 |
| without_planner | 0.667 | 0.000 | 3.000 | 1.000 |
| without_feedback | 0.833 | 0.500 | 2.500 | 1.000 |
| without_dependencies | 0.833 | 0.000 | 3.000 | 1.000 |
| without_contradiction | 0.833 | 0.000 | 2.500 | 1.000 |
| without_stopping | 0.833 | 0.000 | 3.000 | 1.000 |
| without_planner_feedback | 0.667 | 0.500 | 2.000 | 1.000 |
| without_dependencies_contradiction | 0.833 | 0.000 | 2.500 | 1.000 |
| ampwm_oracle | 0.833 | 0.000 | 3.000 | 1.000 |
| storm_oracle | 0.833 | 0.500 | 3.000 | 1.000 |

## Numeric acceptance criteria

- Perspective coverage vs `storm`: +0.000 vs threshold +0.10; met=False on 2 paired tasks.
- Unsupported claim reduction vs `hybrid`: 100.0% vs threshold 15%; met=True on 2 paired tasks.

## What the fixture exercises

Aster checks whether the controller searches missing access, cost, and environment perspectives under a fixed budget. Meridian checks whether it finds an independent refutation when several pages repeat one claim. AMP-WM, five baseline policies, and seven ablations run against the same frozen pages and budget, with three repeats each.

The import audit checks these local, previously imported public split artifacts: fever 19998 rows, averitec 500 rows, deepresearch 100 rows. Input and output SHA-256 digests are in `import-audit.json`.

The live adapter is replayed offline from the saved Python Docs capture; the original capture log records two requests and one admitted page. The Transformer NLI check uses the saved FEVER smoke result with the 0.08 topic-overlap gate. No live request or model download is needed to repeat this acceptance command.

The reviewer packet and adjudication API are exercised with generated labels solely to verify the workflow. Those labels are not human annotation evidence. Real benchmark results and remaining evaluation limits are in `docs/REPORT.md`.
