# perspectrum-dev-noentity

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: configs/perspectrum-dev-grid.json#noentity
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 15.280084800000623
- seconds: 303.2178994999995

| Variant | aspect_coverage | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.282 | 0.167 | 0.289 | 0.627 | 0.791 | 0.337 | 2.991 | 5.965 | 4.395 | 0.417 |
| hybrid | 0.337 | 0.184 | 0.263 | 0.640 | 0.792 | 0.483 | 3.018 | 5.965 | 3.991 | 0.265 |
| multiquery | 0.338 | 0.211 | 0.307 | 0.680 | 0.760 | 0.485 | 3.018 | 5.965 | 4.105 | 0.403 |
| storm | 0.343 | 0.202 | 0.298 | 0.666 | 0.768 | 0.478 | 3.018 | 5.965 | 4.079 | 0.327 |
| graphrag | 0.339 | 0.184 | 0.263 | 0.642 | 0.792 | 0.476 | 3.018 | 5.965 | 3.982 | 0.231 |
| confidence | 0.301 | 0.123 | 0.237 | 0.641 | 0.865 | 0.297 | 1.588 | 3.149 | 1.667 | 0.135 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.055 | [-0.085, -0.025] | 0.000 | 0.001 |
| hybrid | grounded_accuracy | 114 | -0.018 | [-0.070, +0.035] | 0.727 | 1.000 |
| hybrid | status_accuracy | 114 | +0.026 | [-0.035, +0.088] | 0.574 | 1.000 |
| hybrid | citation_precision_soft | 89 | -0.018 | [-0.061, +0.027] | 0.434 | 0.980 |
| hybrid | unsupported_claim_rate | 89 | +0.022 | [-0.045, +0.079] | 0.719 | 1.000 |
| hybrid | recall_at_k | 114 | -0.146 | [-0.179, -0.114] | 0.000 | 0.000 |
| hybrid | search_calls | 114 | -0.026 | [-0.070, +0.000] | 0.504 | 1.000 |
| hybrid | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | wasted_pages | 114 | +0.404 | [+0.228, +0.570] | 0.000 | 0.000 |
| hybrid | latency_seconds | 114 | +0.151 | [+0.125, +0.174] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.056 | [-0.082, -0.030] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 114 | -0.044 | [-0.096, +0.009] | 0.172 | 0.690 |
| multiquery | status_accuracy | 114 | -0.018 | [-0.079, +0.044] | 0.773 | 1.000 |
| multiquery | citation_precision_soft | 89 | -0.054 | [-0.118, +0.002] | 0.079 | 0.393 |
| multiquery | unsupported_claim_rate | 89 | +0.045 | [-0.011, +0.101] | 0.289 | 1.000 |
| multiquery | recall_at_k | 114 | -0.148 | [-0.181, -0.118] | 0.000 | 0.000 |
| multiquery | search_calls | 114 | -0.026 | [-0.070, +0.000] | 0.504 | 1.000 |
| multiquery | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | wasted_pages | 114 | +0.289 | [+0.114, +0.456] | 0.003 | 0.003 |
| multiquery | latency_seconds | 114 | +0.014 | [-0.002, +0.032] | 0.104 | 0.104 |
| storm | aspect_coverage | 114 | -0.062 | [-0.091, -0.034] | 0.000 | 0.000 |
| storm | grounded_accuracy | 114 | -0.035 | [-0.088, +0.009] | 0.284 | 0.853 |
| storm | status_accuracy | 114 | -0.009 | [-0.061, +0.044] | 1.000 | 1.000 |
| storm | citation_precision_soft | 89 | -0.037 | [-0.089, +0.016] | 0.185 | 0.739 |
| storm | unsupported_claim_rate | 89 | +0.034 | [-0.022, +0.090] | 0.450 | 1.000 |
| storm | recall_at_k | 114 | -0.141 | [-0.172, -0.111] | 0.000 | 0.000 |
| storm | search_calls | 114 | -0.026 | [-0.070, +0.000] | 0.504 | 1.000 |
| storm | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | wasted_pages | 114 | +0.316 | [+0.140, +0.482] | 0.001 | 0.001 |
| storm | latency_seconds | 114 | +0.090 | [+0.073, +0.109] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 114 | -0.057 | [-0.089, -0.025] | 0.000 | 0.001 |
| graphrag | grounded_accuracy | 114 | -0.018 | [-0.070, +0.035] | 0.727 | 1.000 |
| graphrag | status_accuracy | 114 | +0.026 | [-0.035, +0.088] | 0.576 | 1.000 |
| graphrag | citation_precision_soft | 89 | -0.025 | [-0.071, +0.023] | 0.327 | 0.980 |
| graphrag | unsupported_claim_rate | 89 | +0.022 | [-0.045, +0.079] | 0.719 | 1.000 |
| graphrag | recall_at_k | 114 | -0.139 | [-0.171, -0.109] | 0.000 | 0.000 |
| graphrag | search_calls | 114 | -0.026 | [-0.070, +0.000] | 0.504 | 1.000 |
| graphrag | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | wasted_pages | 114 | +0.412 | [+0.228, +0.588] | 0.000 | 0.000 |
| graphrag | latency_seconds | 114 | +0.186 | [+0.166, +0.210] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | -0.019 | [-0.048, +0.008] | 0.170 | 0.170 |
| confidence | grounded_accuracy | 114 | +0.044 | [+0.000, +0.088] | 0.114 | 0.570 |
| confidence | status_accuracy | 114 | +0.053 | [+0.000, +0.114] | 0.108 | 0.540 |
| confidence | citation_precision_soft | 91 | +0.001 | [-0.066, +0.069] | 0.986 | 0.986 |
| confidence | unsupported_claim_rate | 91 | -0.066 | [-0.121, -0.022] | 0.034 | 0.168 |
| confidence | recall_at_k | 114 | +0.040 | [+0.006, +0.075] | 0.026 | 0.026 |
| confidence | search_calls | 114 | +1.404 | [+1.246, +1.553] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +2.816 | [+2.509, +3.105] | 0.000 | 0.000 |
| confidence | wasted_pages | 114 | +2.728 | [+2.377, +3.061] | 0.000 | 0.000 |
| confidence | latency_seconds | 114 | +0.282 | [+0.252, +0.313] | 0.000 | 0.000 |
