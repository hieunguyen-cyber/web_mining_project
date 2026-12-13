# fever300-smoke

- tasks: 12
- data: runs\benchmarks\fever300
- config: configs/fever.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 14.943971000000602
- seconds: 23.273602600005688

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | fever_score | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.333 | 0.500 | 0.500 | 0.333 | 0.333 | 0.266 | 0.600 | 0.900 | 1.917 | 3.167 | 1.083 | 0.282 |
| hybrid | 0.333 | 0.500 | 0.500 | 0.333 | 0.333 | 0.249 | 0.600 | 1.000 | 4.000 | 6.333 | 3.333 | 0.326 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 12 | +0.000 | [-0.250, +0.250] | 1.000 | 1.000 |
| hybrid | status_accuracy | 12 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | verdict_accuracy | 12 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | fever_score | 12 | +0.000 | [-0.250, +0.250] | 1.000 | 1.000 |
| hybrid | citation_precision_soft | 10 | +0.017 | [-0.058, +0.092] | 1.000 | 1.000 |
| hybrid | unsupported_claim_rate | 10 | +0.000 | [-0.300, +0.300] | 1.000 | 1.000 |
| hybrid | recall_at_k | 10 | -0.100 | [-0.300, +0.000] | 1.000 | 1.000 |
| hybrid | search_calls | 12 | -2.083 | [-2.583, -1.500] | 0.001 | 0.001 |
| hybrid | pages_fetched | 12 | -3.167 | [-4.667, -1.667] | 0.008 | 0.008 |
| hybrid | wasted_pages | 12 | -2.250 | [-3.417, -1.083] | 0.016 | 0.016 |
| hybrid | latency_seconds | 12 | -0.045 | [-0.106, +0.026] | 0.242 | 0.242 |
