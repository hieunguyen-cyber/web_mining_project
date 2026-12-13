# fixture-v2-dev-grid-t8-r0

- tasks: 24
- data: data\fixture_v2
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/fx/t8-r0.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 9.206982399999106
- seconds: 26.135112500000105

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.600 | 0.679 | 0.785 | 0.811 | 0.923 | 0.072 | 0.000 | 0.995 | 0.470 | 2.917 | 5.833 | 1.833 | 0.308 |
| hybrid | 0.508 | 0.529 | 0.740 | 0.747 | 0.948 | 0.069 | 0.000 | 0.991 | 0.380 | 3.000 | 6.000 | 2.750 | 0.207 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 12 | +0.092 | [-0.025, +0.200] | 0.234 | 0.234 |
| hybrid | perspective_recall_at_k | 12 | +0.150 | [+0.025, +0.279] | 0.094 | 0.094 |
| hybrid | grounded_accuracy | 24 | +0.046 | [-0.038, +0.135] | 0.344 | 0.344 |
| hybrid | status_accuracy | 24 | +0.065 | [-0.021, +0.161] | 0.185 | 0.185 |
| hybrid | citation_precision_soft | 24 | -0.024 | [-0.078, +0.028] | 0.413 | 0.413 |
| hybrid | unsupported_claim_rate | 24 | +0.003 | [-0.060, +0.053] | 0.944 | 0.944 |
| hybrid | false_corroboration_rate | 4 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | cluster_bcubed_f1 | 24 | +0.004 | [-0.012, +0.020] | 1.000 | 1.000 |
| hybrid | recall_at_k | 24 | +0.091 | [+0.031, +0.152] | 0.010 | 0.010 |
| hybrid | search_calls | 24 | -0.083 | [-0.208, +0.000] | 0.498 | 0.498 |
| hybrid | pages_fetched | 24 | -0.167 | [-0.417, +0.000] | 0.498 | 0.498 |
| hybrid | wasted_pages | 24 | -0.917 | [-1.458, -0.375] | 0.008 | 0.008 |
| hybrid | latency_seconds | 24 | +0.101 | [+0.085, +0.120] | 0.000 | 0.000 |
