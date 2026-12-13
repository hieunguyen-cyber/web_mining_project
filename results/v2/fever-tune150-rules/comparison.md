# fever-tune150-rules

- tasks: 150
- data: runs\benchmarks\fever-tune150
- config: configs/fever-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 11.569041299982928
- seconds: 79.47100200000568

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | fever_score | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.544 | 0.651 | 0.653 | 0.502 | 0.540 | 0.487 | 0.326 | 0.883 | 1.680 | 2.767 | 1.633 | 0.175 |
| hybrid | 0.517 | 0.624 | 0.627 | 0.393 | 0.507 | 0.458 | 0.360 | 0.943 | 4.000 | 5.720 | 4.320 | 0.206 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 149 | +0.027 | [-0.027, +0.081] | 0.466 | 0.466 |
| hybrid | status_accuracy | 149 | +0.027 | [-0.007, +0.067] | 0.291 | 0.291 |
| hybrid | verdict_accuracy | 150 | +0.027 | [-0.007, +0.067] | 0.289 | 0.289 |
| hybrid | fever_score | 150 | +0.033 | [-0.020, +0.087] | 0.330 | 0.330 |
| hybrid | citation_precision_soft | 86 | +0.023 | [-0.021, +0.074] | 0.357 | 0.357 |
| hybrid | unsupported_claim_rate | 86 | -0.035 | [-0.116, +0.035] | 0.542 | 0.542 |
| hybrid | recall_at_k | 100 | -0.060 | [-0.120, -0.010] | 0.075 | 0.075 |
| hybrid | search_calls | 150 | -2.320 | [-2.427, -2.213] | 0.000 | 0.000 |
| hybrid | pages_fetched | 150 | -2.953 | [-3.334, -2.587] | 0.000 | 0.000 |
| hybrid | wasted_pages | 150 | -2.687 | [-3.047, -2.340] | 0.000 | 0.000 |
| hybrid | latency_seconds | 150 | -0.031 | [-0.040, -0.022] | 0.000 | 0.000 |
