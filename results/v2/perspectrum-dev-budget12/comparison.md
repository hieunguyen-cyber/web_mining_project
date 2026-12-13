# perspectrum-dev-budget12

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: configs/perspectrum-dev-grid.json#budget12
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 9.818660900000395
- seconds: 256.45440200000303

| Variant | aspect_coverage | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.275 | 0.167 | 0.246 | 0.576 | 0.776 | 0.358 | 3.825 | 6.263 | 4.614 | 0.283 |
| hybrid | 0.278 | 0.149 | 0.228 | 0.570 | 0.807 | 0.440 | 6.000 | 8.254 | 6.526 | 0.232 |
| multiquery | 0.276 | 0.158 | 0.228 | 0.577 | 0.795 | 0.428 | 6.000 | 8.377 | 6.649 | 0.429 |
| storm | 0.275 | 0.158 | 0.219 | 0.578 | 0.795 | 0.433 | 6.000 | 8.237 | 6.544 | 0.278 |
| graphrag | 0.278 | 0.149 | 0.228 | 0.568 | 0.807 | 0.435 | 6.000 | 8.298 | 6.561 | 0.216 |
| confidence | 0.257 | 0.096 | 0.167 | 0.597 | 0.879 | 0.258 | 2.702 | 3.412 | 2.114 | 0.109 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.003 | [-0.022, +0.014] | 0.738 | 1.000 |
| hybrid | grounded_accuracy | 114 | +0.018 | [+0.000, +0.044] | 0.496 | 1.000 |
| hybrid | status_accuracy | 114 | +0.018 | [-0.018, +0.053] | 0.626 | 1.000 |
| hybrid | citation_precision_soft | 83 | -0.011 | [-0.044, +0.026] | 0.583 | 1.000 |
| hybrid | unsupported_claim_rate | 83 | -0.012 | [-0.036, +0.000] | 1.000 | 1.000 |
| hybrid | recall_at_k | 114 | -0.082 | [-0.108, -0.059] | 0.000 | 0.000 |
| hybrid | search_calls | 114 | -2.175 | [-2.404, -1.939] | 0.000 | 0.000 |
| hybrid | pages_fetched | 114 | -1.991 | [-2.439, -1.544] | 0.000 | 0.000 |
| hybrid | wasted_pages | 114 | -1.912 | [-2.368, -1.456] | 0.000 | 0.000 |
| hybrid | latency_seconds | 114 | +0.051 | [+0.037, +0.066] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.001 | [-0.020, +0.017] | 0.929 | 1.000 |
| multiquery | grounded_accuracy | 114 | +0.009 | [+0.000, +0.026] | 1.000 | 1.000 |
| multiquery | status_accuracy | 114 | +0.018 | [+0.000, +0.044] | 0.501 | 1.000 |
| multiquery | citation_precision_soft | 83 | -0.012 | [-0.046, +0.024] | 0.536 | 1.000 |
| multiquery | unsupported_claim_rate | 83 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | recall_at_k | 114 | -0.070 | [-0.099, -0.044] | 0.000 | 0.000 |
| multiquery | search_calls | 114 | -2.175 | [-2.404, -1.939] | 0.000 | 0.000 |
| multiquery | pages_fetched | 114 | -2.114 | [-2.553, -1.684] | 0.000 | 0.000 |
| multiquery | wasted_pages | 114 | -2.035 | [-2.500, -1.605] | 0.000 | 0.000 |
| multiquery | latency_seconds | 114 | -0.146 | [-0.159, -0.131] | 0.000 | 0.000 |
| storm | aspect_coverage | 114 | -0.000 | [-0.015, +0.014] | 0.985 | 1.000 |
| storm | grounded_accuracy | 114 | +0.009 | [-0.018, +0.035] | 1.000 | 1.000 |
| storm | status_accuracy | 114 | +0.026 | [-0.009, +0.061] | 0.375 | 1.000 |
| storm | citation_precision_soft | 84 | -0.004 | [-0.040, +0.036] | 0.838 | 1.000 |
| storm | unsupported_claim_rate | 84 | -0.012 | [-0.060, +0.024] | 1.000 | 1.000 |
| storm | recall_at_k | 114 | -0.076 | [-0.103, -0.052] | 0.000 | 0.000 |
| storm | search_calls | 114 | -2.175 | [-2.404, -1.939] | 0.000 | 0.000 |
| storm | pages_fetched | 114 | -1.974 | [-2.421, -1.526] | 0.000 | 0.000 |
| storm | wasted_pages | 114 | -1.930 | [-2.386, -1.509] | 0.000 | 0.000 |
| storm | latency_seconds | 114 | +0.005 | [-0.008, +0.019] | 0.488 | 0.488 |
| graphrag | aspect_coverage | 114 | -0.003 | [-0.022, +0.014] | 0.738 | 1.000 |
| graphrag | grounded_accuracy | 114 | +0.018 | [+0.000, +0.044] | 0.496 | 1.000 |
| graphrag | status_accuracy | 114 | +0.018 | [-0.018, +0.053] | 0.626 | 1.000 |
| graphrag | citation_precision_soft | 83 | -0.008 | [-0.042, +0.028] | 0.679 | 1.000 |
| graphrag | unsupported_claim_rate | 83 | -0.012 | [-0.036, +0.000] | 1.000 | 1.000 |
| graphrag | recall_at_k | 114 | -0.077 | [-0.104, -0.054] | 0.000 | 0.000 |
| graphrag | search_calls | 114 | -2.175 | [-2.404, -1.939] | 0.000 | 0.000 |
| graphrag | pages_fetched | 114 | -2.035 | [-2.474, -1.596] | 0.000 | 0.000 |
| graphrag | wasted_pages | 114 | -1.947 | [-2.404, -1.500] | 0.000 | 0.000 |
| graphrag | latency_seconds | 114 | +0.067 | [+0.051, +0.084] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | +0.018 | [-0.005, +0.043] | 0.147 | 0.734 |
| confidence | grounded_accuracy | 114 | +0.070 | [+0.026, +0.123] | 0.005 | 0.025 |
| confidence | status_accuracy | 114 | +0.079 | [+0.026, +0.140] | 0.012 | 0.061 |
| confidence | citation_precision_soft | 84 | -0.016 | [-0.067, +0.036] | 0.564 | 1.000 |
| confidence | unsupported_claim_rate | 84 | -0.083 | [-0.143, -0.024] | 0.015 | 0.073 |
| confidence | recall_at_k | 114 | +0.099 | [+0.068, +0.130] | 0.000 | 0.000 |
| confidence | search_calls | 114 | +1.123 | [+0.605, +1.650] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +2.851 | [+2.123, +3.614] | 0.000 | 0.000 |
| confidence | wasted_pages | 114 | +2.500 | [+1.842, +3.202] | 0.000 | 0.000 |
| confidence | latency_seconds | 114 | +0.174 | [+0.148, +0.204] | 0.000 | 0.000 |
