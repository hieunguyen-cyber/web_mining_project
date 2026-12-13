# perspectrum-dev-noentity-budget12

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: configs/perspectrum-dev-grid.json#noentity-budget12
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 15.011787799998274
- seconds: 583.0771077999998

| Variant | aspect_coverage | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.300 | 0.184 | 0.281 | 0.645 | 0.779 | 0.405 | 4.167 | 8.272 | 6.535 | 0.762 |
| hybrid | 0.338 | 0.167 | 0.246 | 0.603 | 0.812 | 0.597 | 6.000 | 11.763 | 9.632 | 0.640 |
| multiquery | 0.340 | 0.175 | 0.254 | 0.607 | 0.800 | 0.597 | 6.000 | 11.754 | 9.596 | 1.106 |
| storm | 0.346 | 0.184 | 0.289 | 0.611 | 0.788 | 0.590 | 6.000 | 11.693 | 9.588 | 0.816 |
| graphrag | 0.344 | 0.175 | 0.272 | 0.614 | 0.800 | 0.596 | 6.000 | 11.763 | 9.579 | 0.625 |
| confidence | 0.302 | 0.123 | 0.237 | 0.635 | 0.865 | 0.320 | 2.149 | 4.237 | 2.728 | 0.251 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.038 | [-0.065, -0.011] | 0.007 | 0.013 |
| hybrid | grounded_accuracy | 114 | +0.018 | [-0.026, +0.061] | 0.689 | 1.000 |
| hybrid | status_accuracy | 114 | +0.035 | [-0.018, +0.088] | 0.343 | 1.000 |
| hybrid | citation_precision_soft | 91 | +0.024 | [-0.028, +0.077] | 0.378 | 1.000 |
| hybrid | unsupported_claim_rate | 91 | -0.011 | [-0.055, +0.033] | 1.000 | 1.000 |
| hybrid | recall_at_k | 114 | -0.192 | [-0.226, -0.159] | 0.000 | 0.000 |
| hybrid | search_calls | 114 | -1.833 | [-2.026, -1.632] | 0.000 | 0.000 |
| hybrid | pages_fetched | 114 | -3.491 | [-3.868, -3.070] | 0.000 | 0.000 |
| hybrid | wasted_pages | 114 | -3.096 | [-3.474, -2.693] | 0.000 | 0.000 |
| hybrid | latency_seconds | 114 | +0.122 | [+0.088, +0.161] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.041 | [-0.067, -0.014] | 0.004 | 0.011 |
| multiquery | grounded_accuracy | 114 | +0.009 | [-0.026, +0.053] | 1.000 | 1.000 |
| multiquery | status_accuracy | 114 | +0.026 | [-0.018, +0.079] | 0.502 | 1.000 |
| multiquery | citation_precision_soft | 91 | +0.032 | [-0.018, +0.086] | 0.227 | 1.000 |
| multiquery | unsupported_claim_rate | 91 | +0.000 | [-0.044, +0.044] | 1.000 | 1.000 |
| multiquery | recall_at_k | 114 | -0.192 | [-0.229, -0.158] | 0.000 | 0.000 |
| multiquery | search_calls | 114 | -1.833 | [-2.026, -1.632] | 0.000 | 0.000 |
| multiquery | pages_fetched | 114 | -3.482 | [-3.860, -3.070] | 0.000 | 0.000 |
| multiquery | wasted_pages | 114 | -3.061 | [-3.448, -2.667] | 0.000 | 0.000 |
| multiquery | latency_seconds | 114 | -0.344 | [-0.377, -0.307] | 0.000 | 0.000 |
| storm | aspect_coverage | 114 | -0.046 | [-0.073, -0.021] | 0.000 | 0.002 |
| storm | grounded_accuracy | 114 | +0.000 | [-0.053, +0.053] | 1.000 | 1.000 |
| storm | status_accuracy | 114 | -0.009 | [-0.070, +0.053] | 1.000 | 1.000 |
| storm | citation_precision_soft | 92 | +0.025 | [-0.024, +0.078] | 0.344 | 1.000 |
| storm | unsupported_claim_rate | 92 | +0.000 | [-0.065, +0.065] | 1.000 | 1.000 |
| storm | recall_at_k | 114 | -0.185 | [-0.220, -0.153] | 0.000 | 0.000 |
| storm | search_calls | 114 | -1.833 | [-2.026, -1.632] | 0.000 | 0.000 |
| storm | pages_fetched | 114 | -3.421 | [-3.807, -3.009] | 0.000 | 0.000 |
| storm | wasted_pages | 114 | -3.053 | [-3.430, -2.640] | 0.000 | 0.000 |
| storm | latency_seconds | 114 | -0.054 | [-0.090, -0.014] | 0.006 | 0.006 |
| graphrag | aspect_coverage | 114 | -0.044 | [-0.071, -0.017] | 0.002 | 0.006 |
| graphrag | grounded_accuracy | 114 | +0.009 | [-0.026, +0.053] | 1.000 | 1.000 |
| graphrag | status_accuracy | 114 | +0.009 | [-0.035, +0.061] | 1.000 | 1.000 |
| graphrag | citation_precision_soft | 91 | +0.024 | [-0.030, +0.079] | 0.398 | 1.000 |
| graphrag | unsupported_claim_rate | 91 | -0.011 | [-0.055, +0.033] | 1.000 | 1.000 |
| graphrag | recall_at_k | 114 | -0.191 | [-0.227, -0.156] | 0.000 | 0.000 |
| graphrag | search_calls | 114 | -1.833 | [-2.026, -1.632] | 0.000 | 0.000 |
| graphrag | pages_fetched | 114 | -3.491 | [-3.868, -3.070] | 0.000 | 0.000 |
| graphrag | wasted_pages | 114 | -3.044 | [-3.413, -2.640] | 0.000 | 0.000 |
| graphrag | latency_seconds | 114 | +0.137 | [+0.104, +0.176] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | -0.002 | [-0.029, +0.025] | 0.894 | 0.894 |
| confidence | grounded_accuracy | 114 | +0.061 | [+0.018, +0.114] | 0.034 | 0.172 |
| confidence | status_accuracy | 114 | +0.044 | [-0.018, +0.105] | 0.253 | 1.000 |
| confidence | citation_precision_soft | 94 | +0.014 | [-0.057, +0.087] | 0.710 | 1.000 |
| confidence | unsupported_claim_rate | 94 | -0.074 | [-0.138, -0.011] | 0.038 | 0.190 |
| confidence | recall_at_k | 114 | +0.085 | [+0.044, +0.128] | 0.000 | 0.000 |
| confidence | search_calls | 114 | +2.018 | [+1.605, +2.404] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +4.035 | [+3.237, +4.798] | 0.000 | 0.000 |
| confidence | wasted_pages | 114 | +3.807 | [+3.053, +4.553] | 0.000 | 0.000 |
| confidence | latency_seconds | 114 | +0.511 | [+0.467, +0.556] | 0.000 | 0.000 |
