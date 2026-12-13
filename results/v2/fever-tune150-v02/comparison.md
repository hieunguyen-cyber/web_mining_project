# fever-tune150-v02

- tasks: 150
- data: runs\benchmarks\fever-tune150
- config: configs/fever.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 11.371189500001492
- seconds: 78.89990310001303

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | fever_score | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.416 | 0.523 | 0.527 | 0.414 | 0.413 | 0.342 | 0.500 | 0.883 | 1.747 | 2.880 | 1.400 | 0.177 |
| hybrid | 0.396 | 0.503 | 0.507 | 0.328 | 0.387 | 0.294 | 0.551 | 0.943 | 4.000 | 5.720 | 3.773 | 0.205 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 149 | +0.020 | [-0.027, +0.074] | 0.627 | 0.627 |
| hybrid | status_accuracy | 149 | +0.020 | [-0.013, +0.054] | 0.455 | 0.455 |
| hybrid | verdict_accuracy | 150 | +0.020 | [-0.013, +0.053] | 0.450 | 0.450 |
| hybrid | fever_score | 150 | +0.027 | [-0.027, +0.080] | 0.452 | 0.452 |
| hybrid | citation_precision_soft | 89 | +0.052 | [+0.014, +0.096] | 0.013 | 0.013 |
| hybrid | unsupported_claim_rate | 89 | -0.056 | [-0.135, +0.022] | 0.266 | 0.266 |
| hybrid | recall_at_k | 100 | -0.060 | [-0.120, -0.010] | 0.075 | 0.075 |
| hybrid | search_calls | 150 | -2.253 | [-2.387, -2.120] | 0.000 | 0.000 |
| hybrid | pages_fetched | 150 | -2.840 | [-3.240, -2.447] | 0.000 | 0.000 |
| hybrid | wasted_pages | 150 | -2.373 | [-2.727, -2.020] | 0.000 | 0.000 |
| hybrid | latency_seconds | 150 | -0.027 | [-0.038, -0.017] | 0.000 | 0.000 |
