# fixture-v2-dev-grid-t32-r1

- tasks: 24
- data: data\fixture_v2
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/fx/t32-r1.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 8.43718799999624
- seconds: 36.94473039999866

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.487 | 0.542 | 0.624 | 0.667 | 0.761 | 0.296 | 0.000 | 0.983 | 0.443 | 2.917 | 5.833 | 1.958 | 0.561 |
| hybrid | 0.529 | 0.529 | 0.587 | 0.634 | 0.740 | 0.343 | 0.000 | 0.990 | 0.380 | 3.000 | 6.000 | 2.625 | 0.432 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 12 | -0.042 | [-0.125, +0.042] | 0.625 | 0.625 |
| hybrid | perspective_recall_at_k | 12 | +0.012 | [-0.088, +0.108] | 1.000 | 1.000 |
| hybrid | grounded_accuracy | 24 | +0.037 | [-0.049, +0.116] | 0.394 | 0.394 |
| hybrid | status_accuracy | 24 | +0.033 | [-0.057, +0.121] | 0.471 | 0.471 |
| hybrid | citation_precision_soft | 24 | +0.020 | [-0.039, +0.075] | 0.498 | 0.498 |
| hybrid | unsupported_claim_rate | 24 | -0.047 | [-0.092, +0.000] | 0.068 | 0.068 |
| hybrid | false_corroboration_rate | 6 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | cluster_bcubed_f1 | 24 | -0.006 | [-0.027, +0.016] | 0.689 | 0.689 |
| hybrid | recall_at_k | 24 | +0.064 | [+0.007, +0.119] | 0.045 | 0.045 |
| hybrid | search_calls | 24 | -0.083 | [-0.208, +0.000] | 0.498 | 0.498 |
| hybrid | pages_fetched | 24 | -0.167 | [-0.417, +0.000] | 0.498 | 0.498 |
| hybrid | wasted_pages | 24 | -0.667 | [-1.250, -0.125] | 0.051 | 0.051 |
| hybrid | latency_seconds | 24 | +0.130 | [+0.082, +0.196] | 0.000 | 0.000 |
