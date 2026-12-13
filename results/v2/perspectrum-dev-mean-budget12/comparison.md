# perspectrum-dev-mean-budget12

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: configs/perspectrum-dev-grid.json#mean-budget12
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 16.37132930000007
- seconds: 514.6698302000004

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.305 | 0.593 | 0.211 | 0.281 | 0.617 | 0.739 | 0.410 | 4.404 | 8.711 | 6.842 | 0.726 |
| hybrid | 0.362 | 0.760 | 0.202 | 0.298 | 0.652 | 0.758 | 0.597 | 6.000 | 11.763 | 9.500 | 0.594 |
| multiquery | 0.367 | 0.757 | 0.211 | 0.298 | 0.656 | 0.745 | 0.597 | 6.000 | 11.754 | 9.491 | 0.987 |
| storm | 0.357 | 0.760 | 0.228 | 0.377 | 0.632 | 0.723 | 0.590 | 6.000 | 11.693 | 9.465 | 0.705 |
| graphrag | 0.359 | 0.762 | 0.219 | 0.307 | 0.648 | 0.737 | 0.596 | 6.000 | 11.763 | 9.509 | 0.556 |
| confidence | 0.323 | 0.594 | 0.202 | 0.272 | 0.634 | 0.768 | 0.416 | 3.544 | 6.991 | 5.237 | 0.358 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.057 | [-0.085, -0.030] | 0.000 | 0.001 |
| hybrid | perspective_recall_at_k | 114 | -0.167 | [-0.202, -0.132] | 0.000 | 0.000 |
| hybrid | grounded_accuracy | 114 | +0.009 | [-0.053, +0.070] | 1.000 | 1.000 |
| hybrid | status_accuracy | 114 | -0.018 | [-0.088, +0.053] | 0.813 | 1.000 |
| hybrid | citation_precision_soft | 90 | -0.024 | [-0.075, +0.027] | 0.375 | 1.000 |
| hybrid | unsupported_claim_rate | 90 | -0.022 | [-0.100, +0.056] | 0.767 | 1.000 |
| hybrid | recall_at_k | 114 | -0.186 | [-0.219, -0.155] | 0.000 | 0.000 |
| hybrid | search_calls | 114 | -1.596 | [-1.781, -1.404] | 0.000 | 0.000 |
| hybrid | pages_fetched | 114 | -3.053 | [-3.439, -2.658] | 0.000 | 0.000 |
| hybrid | wasted_pages | 114 | -2.658 | [-3.035, -2.254] | 0.000 | 0.000 |
| hybrid | latency_seconds | 114 | +0.132 | [+0.098, +0.168] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.062 | [-0.090, -0.033] | 0.000 | 0.000 |
| multiquery | perspective_recall_at_k | 114 | -0.164 | [-0.201, -0.127] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 114 | +0.000 | [-0.061, +0.061] | 1.000 | 1.000 |
| multiquery | status_accuracy | 114 | -0.018 | [-0.088, +0.053] | 0.804 | 1.000 |
| multiquery | citation_precision_soft | 90 | -0.032 | [-0.084, +0.019] | 0.241 | 1.000 |
| multiquery | unsupported_claim_rate | 90 | -0.011 | [-0.078, +0.056] | 1.000 | 1.000 |
| multiquery | recall_at_k | 114 | -0.187 | [-0.221, -0.152] | 0.000 | 0.000 |
| multiquery | search_calls | 114 | -1.596 | [-1.781, -1.404] | 0.000 | 0.000 |
| multiquery | pages_fetched | 114 | -3.044 | [-3.430, -2.649] | 0.000 | 0.000 |
| multiquery | wasted_pages | 114 | -2.649 | [-3.026, -2.254] | 0.000 | 0.000 |
| multiquery | latency_seconds | 114 | -0.261 | [-0.307, -0.213] | 0.000 | 0.000 |
| storm | aspect_coverage | 114 | -0.052 | [-0.077, -0.028] | 0.000 | 0.001 |
| storm | perspective_recall_at_k | 114 | -0.167 | [-0.206, -0.129] | 0.000 | 0.000 |
| storm | grounded_accuracy | 114 | -0.018 | [-0.079, +0.044] | 0.791 | 1.000 |
| storm | status_accuracy | 114 | -0.096 | [-0.167, -0.026] | 0.013 | 0.064 |
| storm | citation_precision_soft | 90 | +0.004 | [-0.047, +0.055] | 0.893 | 1.000 |
| storm | unsupported_claim_rate | 90 | +0.000 | [-0.078, +0.078] | 1.000 | 1.000 |
| storm | recall_at_k | 114 | -0.180 | [-0.214, -0.147] | 0.000 | 0.000 |
| storm | search_calls | 114 | -1.596 | [-1.781, -1.404] | 0.000 | 0.000 |
| storm | pages_fetched | 114 | -2.982 | [-3.360, -2.579] | 0.000 | 0.000 |
| storm | wasted_pages | 114 | -2.623 | [-3.000, -2.237] | 0.000 | 0.000 |
| storm | latency_seconds | 114 | +0.022 | [-0.022, +0.073] | 0.392 | 0.392 |
| graphrag | aspect_coverage | 114 | -0.054 | [-0.079, -0.030] | 0.000 | 0.000 |
| graphrag | perspective_recall_at_k | 114 | -0.169 | [-0.208, -0.131] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 114 | -0.009 | [-0.070, +0.053] | 1.000 | 1.000 |
| graphrag | status_accuracy | 114 | -0.026 | [-0.096, +0.044] | 0.631 | 1.000 |
| graphrag | citation_precision_soft | 90 | -0.009 | [-0.057, +0.041] | 0.735 | 1.000 |
| graphrag | unsupported_claim_rate | 90 | -0.011 | [-0.078, +0.067] | 1.000 | 1.000 |
| graphrag | recall_at_k | 114 | -0.186 | [-0.219, -0.152] | 0.000 | 0.000 |
| graphrag | search_calls | 114 | -1.596 | [-1.781, -1.404] | 0.000 | 0.000 |
| graphrag | pages_fetched | 114 | -3.053 | [-3.439, -2.658] | 0.000 | 0.000 |
| graphrag | wasted_pages | 114 | -2.667 | [-3.044, -2.272] | 0.000 | 0.000 |
| graphrag | latency_seconds | 114 | +0.170 | [+0.126, +0.219] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | -0.017 | [-0.046, +0.011] | 0.230 | 0.230 |
| confidence | perspective_recall_at_k | 114 | -0.000 | [-0.053, +0.054] | 0.989 | 0.989 |
| confidence | grounded_accuracy | 114 | +0.009 | [-0.044, +0.061] | 1.000 | 1.000 |
| confidence | status_accuracy | 114 | +0.009 | [-0.061, +0.079] | 1.000 | 1.000 |
| confidence | citation_precision_soft | 92 | -0.011 | [-0.065, +0.044] | 0.705 | 1.000 |
| confidence | unsupported_claim_rate | 92 | -0.033 | [-0.098, +0.033] | 0.501 | 1.000 |
| confidence | recall_at_k | 114 | -0.006 | [-0.058, +0.049] | 0.840 | 0.840 |
| confidence | search_calls | 114 | +0.860 | [+0.360, +1.334] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +1.719 | [+0.763, +2.649] | 0.000 | 0.000 |
| confidence | wasted_pages | 114 | +1.605 | [+0.745, +2.421] | 0.000 | 0.000 |
| confidence | latency_seconds | 114 | +0.368 | [+0.308, +0.430] | 0.000 | 0.000 |
