# perspectrum-dev-max

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: configs/perspectrum-dev-grid.json#max
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 10.306552699999884
- seconds: 246.66726589999962

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.375 | 0.500 | 0.246 | 0.404 | 0.573 | 0.741 | 0.321 | 3.000 | 5.965 | 3.614 | 0.361 |
| hybrid | 0.456 | 0.667 | 0.316 | 0.465 | 0.613 | 0.667 | 0.483 | 3.018 | 5.965 | 3.105 | 0.230 |
| multiquery | 0.454 | 0.670 | 0.342 | 0.482 | 0.633 | 0.639 | 0.485 | 3.018 | 5.965 | 3.228 | 0.340 |
| storm | 0.457 | 0.673 | 0.351 | 0.526 | 0.618 | 0.623 | 0.478 | 3.018 | 5.965 | 3.254 | 0.284 |
| graphrag | 0.456 | 0.671 | 0.298 | 0.447 | 0.611 | 0.685 | 0.476 | 3.018 | 5.965 | 3.088 | 0.211 |
| confidence | 0.365 | 0.443 | 0.228 | 0.377 | 0.647 | 0.764 | 0.255 | 1.237 | 2.447 | 0.702 | 0.105 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.081 | [-0.115, -0.047] | 0.000 | 0.000 |
| hybrid | perspective_recall_at_k | 114 | -0.167 | [-0.204, -0.131] | 0.000 | 0.000 |
| hybrid | grounded_accuracy | 114 | -0.070 | [-0.149, +0.009] | 0.130 | 0.391 |
| hybrid | status_accuracy | 114 | -0.061 | [-0.158, +0.035] | 0.280 | 0.839 |
| hybrid | citation_precision_soft | 105 | -0.013 | [-0.061, +0.034] | 0.596 | 1.000 |
| hybrid | unsupported_claim_rate | 105 | +0.057 | [-0.029, +0.143] | 0.263 | 0.790 |
| hybrid | recall_at_k | 114 | -0.162 | [-0.197, -0.131] | 0.000 | 0.000 |
| hybrid | search_calls | 114 | -0.018 | [-0.053, +0.000] | 1.000 | 1.000 |
| hybrid | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | wasted_pages | 114 | +0.509 | [+0.316, +0.693] | 0.000 | 0.000 |
| hybrid | latency_seconds | 114 | +0.131 | [+0.113, +0.149] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.079 | [-0.113, -0.047] | 0.000 | 0.000 |
| multiquery | perspective_recall_at_k | 114 | -0.170 | [-0.205, -0.137] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 114 | -0.096 | [-0.184, -0.009] | 0.042 | 0.168 |
| multiquery | status_accuracy | 114 | -0.079 | [-0.175, +0.018] | 0.153 | 0.610 |
| multiquery | citation_precision_soft | 105 | -0.034 | [-0.088, +0.019] | 0.218 | 0.872 |
| multiquery | unsupported_claim_rate | 105 | +0.086 | [-0.010, +0.171] | 0.092 | 0.369 |
| multiquery | recall_at_k | 114 | -0.165 | [-0.199, -0.134] | 0.000 | 0.000 |
| multiquery | search_calls | 114 | -0.018 | [-0.053, +0.000] | 1.000 | 1.000 |
| multiquery | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | wasted_pages | 114 | +0.386 | [+0.184, +0.579] | 0.000 | 0.000 |
| multiquery | latency_seconds | 114 | +0.021 | [+0.003, +0.041] | 0.030 | 0.030 |
| storm | aspect_coverage | 114 | -0.083 | [-0.116, -0.050] | 0.000 | 0.000 |
| storm | perspective_recall_at_k | 114 | -0.173 | [-0.209, -0.138] | 0.000 | 0.000 |
| storm | grounded_accuracy | 114 | -0.105 | [-0.184, -0.026] | 0.017 | 0.085 |
| storm | status_accuracy | 114 | -0.123 | [-0.211, -0.035] | 0.006 | 0.030 |
| storm | citation_precision_soft | 104 | -0.016 | [-0.065, +0.036] | 0.535 | 1.000 |
| storm | unsupported_claim_rate | 104 | +0.106 | [+0.019, +0.192] | 0.026 | 0.128 |
| storm | recall_at_k | 114 | -0.157 | [-0.191, -0.126] | 0.000 | 0.000 |
| storm | search_calls | 114 | -0.018 | [-0.053, +0.000] | 1.000 | 1.000 |
| storm | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | wasted_pages | 114 | +0.360 | [+0.167, +0.544] | 0.000 | 0.000 |
| storm | latency_seconds | 114 | +0.078 | [+0.056, +0.101] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 114 | -0.081 | [-0.116, -0.045] | 0.000 | 0.000 |
| graphrag | perspective_recall_at_k | 114 | -0.171 | [-0.207, -0.137] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 114 | -0.053 | [-0.132, +0.026] | 0.283 | 0.566 |
| graphrag | status_accuracy | 114 | -0.044 | [-0.132, +0.053] | 0.450 | 0.900 |
| graphrag | citation_precision_soft | 105 | -0.020 | [-0.069, +0.030] | 0.435 | 1.000 |
| graphrag | unsupported_claim_rate | 105 | +0.048 | [-0.038, +0.133] | 0.380 | 0.790 |
| graphrag | recall_at_k | 114 | -0.156 | [-0.189, -0.125] | 0.000 | 0.000 |
| graphrag | search_calls | 114 | -0.018 | [-0.053, +0.000] | 1.000 | 1.000 |
| graphrag | pages_fetched | 114 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | wasted_pages | 114 | +0.526 | [+0.333, +0.728] | 0.000 | 0.000 |
| graphrag | latency_seconds | 114 | +0.150 | [+0.128, +0.175] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | +0.010 | [-0.021, +0.041] | 0.542 | 0.542 |
| confidence | perspective_recall_at_k | 114 | +0.057 | [+0.017, +0.098] | 0.005 | 0.005 |
| confidence | grounded_accuracy | 114 | +0.018 | [-0.070, +0.096] | 0.826 | 0.826 |
| confidence | status_accuracy | 114 | +0.026 | [-0.053, +0.105] | 0.668 | 0.900 |
| confidence | citation_precision_soft | 107 | -0.073 | [-0.127, -0.017] | 0.011 | 0.053 |
| confidence | unsupported_claim_rate | 107 | -0.019 | [-0.103, +0.075] | 0.838 | 0.838 |
| confidence | recall_at_k | 114 | +0.066 | [+0.030, +0.100] | 0.000 | 0.000 |
| confidence | search_calls | 114 | +1.763 | [+1.658, +1.860] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +3.518 | [+3.298, +3.719] | 0.000 | 0.000 |
| confidence | wasted_pages | 114 | +2.912 | [+2.649, +3.158] | 0.000 | 0.000 |
| confidence | latency_seconds | 114 | +0.256 | [+0.229, +0.284] | 0.000 | 0.000 |
