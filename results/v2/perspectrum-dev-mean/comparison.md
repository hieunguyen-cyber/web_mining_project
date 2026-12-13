# perspectrum-dev-mean

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: configs/perspectrum-dev-grid.json#mean
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 12.672569999998814
- seconds: 305.2287068000005

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.287 | 0.517 | 0.219 | 0.298 | 0.628 | 0.725 | 0.328 | 3.000 | 5.965 | 4.342 | 0.454 |
| hybrid | 0.351 | 0.667 | 0.237 | 0.316 | 0.657 | 0.722 | 0.483 | 3.018 | 5.965 | 3.877 | 0.286 |
| multiquery | 0.341 | 0.670 | 0.263 | 0.351 | 0.678 | 0.681 | 0.485 | 3.018 | 5.965 | 4.009 | 0.432 |
| storm | 0.347 | 0.673 | 0.254 | 0.351 | 0.670 | 0.681 | 0.478 | 3.018 | 5.965 | 3.965 | 0.353 |
| graphrag | 0.351 | 0.671 | 0.246 | 0.333 | 0.657 | 0.711 | 0.476 | 3.018 | 5.965 | 3.868 | 0.259 |
| confidence | 0.315 | 0.542 | 0.211 | 0.289 | 0.650 | 0.747 | 0.361 | 2.114 | 4.202 | 2.526 | 0.187 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.065 | [-0.093, -0.035] | 0.000 | 0.000 |
| hybrid | perspective_recall_at_k | 114 | -0.151 | [-0.187, -0.115] | 0.000 | 0.000 |
| hybrid | grounded_accuracy | 114 | -0.018 | [-0.079, +0.044] | 0.791 | 1.000 |
| hybrid | status_accuracy | 114 | -0.018 | [-0.096, +0.070] | 0.840 | 1.000 |
| hybrid | citation_precision_soft | 88 | -0.011 | [-0.054, +0.033] | 0.643 | 1.000 |
| hybrid | unsupported_claim_rate | 88 | +0.000 | [-0.080, +0.080] | 1.000 | 1.000 |
| hybrid | recall_at_k | 114 | -0.155 | [-0.189, -0.124] | 0.000 | 0.000 |
| hybrid | search_calls | 114 | -0.018 | [-0.053, +0.000] | 1.000 | 1.000 |
| hybrid | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | wasted_pages | 114 | +0.465 | [+0.298, +0.632] | 0.000 | 0.000 |
| hybrid | latency_seconds | 114 | +0.168 | [+0.149, +0.187] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.054 | [-0.081, -0.027] | 0.000 | 0.000 |
| multiquery | perspective_recall_at_k | 114 | -0.153 | [-0.189, -0.119] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 114 | -0.044 | [-0.096, +0.009] | 0.227 | 1.000 |
| multiquery | status_accuracy | 114 | -0.053 | [-0.123, +0.026] | 0.257 | 1.000 |
| multiquery | citation_precision_soft | 87 | -0.033 | [-0.083, +0.017] | 0.200 | 1.000 |
| multiquery | unsupported_claim_rate | 87 | +0.034 | [-0.034, +0.103] | 0.499 | 1.000 |
| multiquery | recall_at_k | 114 | -0.158 | [-0.191, -0.127] | 0.000 | 0.000 |
| multiquery | search_calls | 114 | -0.018 | [-0.053, +0.000] | 1.000 | 1.000 |
| multiquery | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | wasted_pages | 114 | +0.333 | [+0.175, +0.500] | 0.000 | 0.000 |
| multiquery | latency_seconds | 114 | +0.021 | [+0.007, +0.039] | 0.004 | 0.004 |
| storm | aspect_coverage | 114 | -0.061 | [-0.089, -0.033] | 0.000 | 0.000 |
| storm | perspective_recall_at_k | 114 | -0.156 | [-0.192, -0.120] | 0.000 | 0.000 |
| storm | grounded_accuracy | 114 | -0.035 | [-0.096, +0.026] | 0.391 | 1.000 |
| storm | status_accuracy | 114 | -0.053 | [-0.132, +0.026] | 0.264 | 1.000 |
| storm | citation_precision_soft | 85 | -0.014 | [-0.062, +0.035] | 0.610 | 1.000 |
| storm | unsupported_claim_rate | 85 | +0.024 | [-0.059, +0.094] | 0.752 | 1.000 |
| storm | recall_at_k | 114 | -0.150 | [-0.183, -0.120] | 0.000 | 0.000 |
| storm | search_calls | 114 | -0.018 | [-0.053, +0.000] | 1.000 | 1.000 |
| storm | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | wasted_pages | 114 | +0.377 | [+0.219, +0.535] | 0.000 | 0.000 |
| storm | latency_seconds | 114 | +0.101 | [+0.083, +0.122] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 114 | -0.064 | [-0.093, -0.032] | 0.000 | 0.000 |
| graphrag | perspective_recall_at_k | 114 | -0.155 | [-0.190, -0.120] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 114 | -0.026 | [-0.096, +0.035] | 0.607 | 1.000 |
| graphrag | status_accuracy | 114 | -0.035 | [-0.123, +0.053] | 0.554 | 1.000 |
| graphrag | citation_precision_soft | 88 | -0.010 | [-0.053, +0.034] | 0.685 | 1.000 |
| graphrag | unsupported_claim_rate | 88 | +0.011 | [-0.068, +0.091] | 1.000 | 1.000 |
| graphrag | recall_at_k | 114 | -0.149 | [-0.181, -0.118] | 0.000 | 0.000 |
| graphrag | search_calls | 114 | -0.018 | [-0.053, +0.000] | 1.000 | 1.000 |
| graphrag | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | wasted_pages | 114 | +0.474 | [+0.307, +0.641] | 0.000 | 0.000 |
| graphrag | latency_seconds | 114 | +0.195 | [+0.172, +0.220] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | -0.028 | [-0.055, +0.002] | 0.048 | 0.048 |
| confidence | perspective_recall_at_k | 114 | -0.025 | [-0.067, +0.017] | 0.244 | 0.244 |
| confidence | grounded_accuracy | 114 | +0.009 | [-0.044, +0.061] | 1.000 | 1.000 |
| confidence | status_accuracy | 114 | +0.009 | [-0.070, +0.088] | 1.000 | 1.000 |
| confidence | citation_precision_soft | 88 | +0.001 | [-0.044, +0.047] | 0.961 | 1.000 |
| confidence | unsupported_claim_rate | 88 | -0.034 | [-0.102, +0.034] | 0.505 | 1.000 |
| confidence | recall_at_k | 114 | -0.033 | [-0.073, +0.008] | 0.101 | 0.101 |
| confidence | search_calls | 114 | +0.886 | [+0.711, +1.053] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +1.763 | [+1.421, +2.105] | 0.000 | 0.000 |
| confidence | wasted_pages | 114 | +1.816 | [+1.500, +2.123] | 0.000 | 0.000 |
| confidence | latency_seconds | 114 | +0.266 | [+0.234, +0.300] | 0.000 | 0.000 |
