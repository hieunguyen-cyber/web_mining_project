# fever-tune150-fnli--v3

- tasks: 150
- data: runs\benchmarks\fever-tune150
- config: configs/fever-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 11.342906600009883
- seconds: 80.70225609999034

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | fever_score | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.725 | 0.785 | 0.787 | 0.476 | 0.707 | 0.592 | 0.143 | 0.893 | 1.813 | 3.013 | 2.013 | 0.187 |
| hybrid | 0.685 | 0.752 | 0.753 | 0.459 | 0.660 | 0.549 | 0.171 | 0.943 | 4.000 | 5.720 | 4.487 | 0.208 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 149 | +0.040 | [+0.000, +0.087] | 0.149 | 0.149 |
| hybrid | status_accuracy | 149 | +0.034 | [+0.000, +0.067] | 0.128 | 0.128 |
| hybrid | verdict_accuracy | 150 | +0.033 | [+0.000, +0.067] | 0.126 | 0.126 |
| hybrid | fever_score | 150 | +0.047 | [+0.000, +0.093] | 0.091 | 0.091 |
| hybrid | citation_precision_soft | 81 | +0.028 | [-0.027, +0.086] | 0.325 | 0.325 |
| hybrid | unsupported_claim_rate | 81 | -0.012 | [-0.074, +0.049] | 1.000 | 1.000 |
| hybrid | recall_at_k | 100 | -0.050 | [-0.100, +0.000] | 0.129 | 0.129 |
| hybrid | search_calls | 150 | -2.187 | [-2.287, -2.087] | 0.000 | 0.000 |
| hybrid | pages_fetched | 150 | -2.707 | [-3.060, -2.380] | 0.000 | 0.000 |
| hybrid | wasted_pages | 150 | -2.473 | [-2.807, -2.153] | 0.000 | 0.000 |
| hybrid | latency_seconds | 150 | -0.022 | [-0.030, -0.013] | 0.000 | 0.000 |
