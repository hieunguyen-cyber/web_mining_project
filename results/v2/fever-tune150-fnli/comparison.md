# fever-tune150-fnli

- tasks: 150
- data: runs\benchmarks\fever-tune150
- config: configs/fever.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 11.24947899999097
- seconds: 80.03563529998064

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | fever_score | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.685 | 0.752 | 0.753 | 0.462 | 0.667 | 0.505 | 0.212 | 0.893 | 1.840 | 3.040 | 1.907 | 0.186 |
| hybrid | 0.631 | 0.698 | 0.700 | 0.437 | 0.607 | 0.465 | 0.265 | 0.943 | 4.000 | 5.720 | 4.327 | 0.207 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 149 | +0.054 | [+0.000, +0.107] | 0.081 | 0.081 |
| hybrid | status_accuracy | 149 | +0.054 | [+0.013, +0.101] | 0.039 | 0.039 |
| hybrid | verdict_accuracy | 150 | +0.053 | [+0.013, +0.100] | 0.038 | 0.038 |
| hybrid | fever_score | 150 | +0.060 | [+0.007, +0.113] | 0.051 | 0.051 |
| hybrid | citation_precision_soft | 82 | +0.036 | [-0.003, +0.078] | 0.086 | 0.086 |
| hybrid | unsupported_claim_rate | 82 | -0.049 | [-0.134, +0.024] | 0.395 | 0.395 |
| hybrid | recall_at_k | 100 | -0.050 | [-0.100, +0.000] | 0.129 | 0.129 |
| hybrid | search_calls | 150 | -2.160 | [-2.267, -2.053] | 0.000 | 0.000 |
| hybrid | pages_fetched | 150 | -2.680 | [-3.040, -2.340] | 0.000 | 0.000 |
| hybrid | wasted_pages | 150 | -2.420 | [-2.753, -2.087] | 0.000 | 0.000 |
| hybrid | latency_seconds | 150 | -0.020 | [-0.029, -0.012] | 0.000 | 0.000 |
