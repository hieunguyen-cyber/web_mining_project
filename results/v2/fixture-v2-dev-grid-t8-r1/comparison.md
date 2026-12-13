# fixture-v2-dev-grid-t8-r1

- tasks: 24
- data: data\fixture_v2
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/fx/t8-r1.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 8.851104300003499
- seconds: 25.492506700000376

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.467 | 0.542 | 0.719 | 0.747 | 0.920 | 0.111 | 0.000 | 0.996 | 0.446 | 2.917 | 5.833 | 2.083 | 0.304 |
| hybrid | 0.508 | 0.529 | 0.740 | 0.747 | 0.948 | 0.069 | 0.000 | 0.991 | 0.380 | 3.000 | 6.000 | 2.750 | 0.201 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 12 | -0.042 | [-0.125, +0.042] | 0.625 | 0.625 |
| hybrid | perspective_recall_at_k | 12 | +0.012 | [-0.088, +0.108] | 1.000 | 1.000 |
| hybrid | grounded_accuracy | 24 | -0.020 | [-0.099, +0.058] | 0.635 | 0.635 |
| hybrid | status_accuracy | 24 | +0.001 | [-0.090, +0.097] | 1.000 | 1.000 |
| hybrid | citation_precision_soft | 24 | -0.028 | [-0.069, +0.005] | 0.249 | 0.249 |
| hybrid | unsupported_claim_rate | 24 | +0.042 | [+0.000, +0.094] | 0.249 | 0.249 |
| hybrid | false_corroboration_rate | 6 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | cluster_bcubed_f1 | 24 | +0.005 | [-0.008, +0.021] | 0.757 | 0.757 |
| hybrid | recall_at_k | 24 | +0.066 | [+0.001, +0.125] | 0.050 | 0.050 |
| hybrid | search_calls | 24 | -0.083 | [-0.208, +0.000] | 0.498 | 0.498 |
| hybrid | pages_fetched | 24 | -0.167 | [-0.417, +0.000] | 0.498 | 0.498 |
| hybrid | wasted_pages | 24 | -0.667 | [-1.250, -0.083] | 0.050 | 0.050 |
| hybrid | latency_seconds | 24 | +0.103 | [+0.089, +0.118] | 0.000 | 0.000 |
