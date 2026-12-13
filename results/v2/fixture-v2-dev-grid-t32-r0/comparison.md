# fixture-v2-dev-grid-t32-r0

- tasks: 24
- data: data\fixture_v2
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/fx/t32-r0.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 8.882545000000391
- seconds: 38.20377490000101

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.662 | 0.721 | 0.640 | 0.688 | 0.722 | 0.320 | 0.000 | 0.987 | 0.486 | 2.917 | 5.833 | 1.583 | 0.588 |
| hybrid | 0.529 | 0.529 | 0.587 | 0.634 | 0.740 | 0.343 | 0.000 | 0.990 | 0.380 | 3.000 | 6.000 | 2.625 | 0.436 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 12 | +0.133 | [+0.021, +0.246] | 0.094 | 0.094 |
| hybrid | perspective_recall_at_k | 12 | +0.192 | [+0.062, +0.325] | 0.047 | 0.047 |
| hybrid | grounded_accuracy | 24 | +0.053 | [-0.050, +0.157] | 0.358 | 0.358 |
| hybrid | status_accuracy | 24 | +0.053 | [-0.047, +0.160] | 0.335 | 0.335 |
| hybrid | citation_precision_soft | 24 | -0.019 | [-0.090, +0.050] | 0.615 | 0.615 |
| hybrid | unsupported_claim_rate | 24 | -0.023 | [-0.106, +0.064] | 0.639 | 0.639 |
| hybrid | false_corroboration_rate | 6 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | cluster_bcubed_f1 | 24 | -0.002 | [-0.022, +0.017] | 1.000 | 1.000 |
| hybrid | recall_at_k | 24 | +0.106 | [+0.044, +0.170] | 0.005 | 0.005 |
| hybrid | search_calls | 24 | -0.083 | [-0.208, +0.000] | 0.498 | 0.498 |
| hybrid | pages_fetched | 24 | -0.167 | [-0.417, +0.000] | 0.498 | 0.498 |
| hybrid | wasted_pages | 24 | -1.042 | [-1.583, -0.500] | 0.004 | 0.004 |
| hybrid | latency_seconds | 24 | +0.152 | [+0.100, +0.222] | 0.000 | 0.000 |
