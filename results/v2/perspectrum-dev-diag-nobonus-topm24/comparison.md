# perspectrum-dev-diag-nobonus-topm24

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/diag/nobonus-topm24.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 10.207268700003624
- seconds: 154.84808989999874

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.596 | 0.756 | 0.526 | 0.667 | 0.514 | 0.363 | 0.575 | 5.974 | 11.737 | 6.053 | 0.617 |
| without_feedback | 0.591 | 0.760 | 0.544 | 0.667 | 0.522 | 0.292 | 0.590 | 5.982 | 11.693 | 6.044 | 0.530 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| without_feedback | aspect_coverage | 114 | +0.005 | [-0.014, +0.024] | 0.652 | — |
| without_feedback | perspective_recall_at_k | 114 | -0.004 | [-0.021, +0.013] | 0.654 | — |
| without_feedback | grounded_accuracy | 114 | -0.018 | [-0.061, +0.027] | 0.730 | — |
| without_feedback | status_accuracy | 114 | +0.000 | [-0.053, +0.053] | 1.000 | — |
| without_feedback | citation_precision_soft | 112 | +0.001 | [-0.026, +0.023] | 0.943 | — |
| without_feedback | unsupported_claim_rate | 112 | +0.062 | [+0.027, +0.107] | 0.012 | — |
| without_feedback | recall_at_k | 114 | -0.015 | [-0.034, +0.002] | 0.096 | — |
| without_feedback | search_calls | 114 | -0.009 | [-0.035, +0.000] | 1.000 | — |
| without_feedback | pages_fetched | 114 | +0.044 | [+0.009, +0.096] | 0.124 | — |
| without_feedback | wasted_pages | 114 | +0.009 | [-0.175, +0.202] | 1.000 | — |
| without_feedback | latency_seconds | 114 | +0.087 | [+0.076, +0.099] | 0.000 | — |
