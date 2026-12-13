# perspectrum-dev-base

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: configs/fixture-v2-tuned.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 13.569521600000371
- seconds: 282.25006470000153

| Variant | aspect_coverage | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.259 | 0.149 | 0.228 | 0.576 | 0.795 | 0.310 | 2.930 | 4.702 | 3.193 | 0.415 |
| hybrid | 0.281 | 0.167 | 0.219 | 0.581 | 0.787 | 0.356 | 3.298 | 4.763 | 3.132 | 0.247 |
| multiquery | 0.276 | 0.167 | 0.228 | 0.608 | 0.787 | 0.359 | 3.316 | 4.825 | 3.246 | 0.432 |
| storm | 0.284 | 0.167 | 0.237 | 0.611 | 0.782 | 0.367 | 3.351 | 4.807 | 3.228 | 0.335 |
| graphrag | 0.283 | 0.167 | 0.211 | 0.589 | 0.787 | 0.356 | 3.307 | 4.789 | 3.149 | 0.243 |
| confidence | 0.261 | 0.105 | 0.175 | 0.608 | 0.868 | 0.243 | 1.921 | 2.640 | 1.351 | 0.145 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.022 | [-0.042, -0.004] | 0.034 | 0.138 |
| hybrid | grounded_accuracy | 114 | -0.018 | [-0.053, +0.018] | 0.620 | 1.000 |
| hybrid | status_accuracy | 114 | +0.009 | [-0.026, +0.044] | 1.000 | 1.000 |
| hybrid | citation_precision_soft | 82 | -0.002 | [-0.043, +0.039] | 0.911 | 1.000 |
| hybrid | unsupported_claim_rate | 82 | +0.024 | [-0.024, +0.073] | 0.634 | 1.000 |
| hybrid | recall_at_k | 114 | -0.046 | [-0.070, -0.023] | 0.000 | 0.000 |
| hybrid | search_calls | 114 | -0.368 | [-0.500, -0.237] | 0.000 | 0.000 |
| hybrid | pages_fetched | 114 | -0.061 | [-0.202, +0.070] | 0.460 | 0.498 |
| hybrid | wasted_pages | 114 | +0.061 | [-0.140, +0.272] | 0.629 | 1.000 |
| hybrid | latency_seconds | 114 | +0.168 | [+0.144, +0.194] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.017 | [-0.039, +0.006] | 0.157 | 0.314 |
| multiquery | grounded_accuracy | 114 | -0.018 | [-0.061, +0.018] | 0.680 | 1.000 |
| multiquery | status_accuracy | 114 | +0.000 | [-0.044, +0.044] | 1.000 | 1.000 |
| multiquery | citation_precision_soft | 82 | -0.026 | [-0.083, +0.029] | 0.382 | 1.000 |
| multiquery | unsupported_claim_rate | 82 | +0.024 | [-0.024, +0.085] | 0.693 | 1.000 |
| multiquery | recall_at_k | 114 | -0.049 | [-0.076, -0.025] | 0.000 | 0.000 |
| multiquery | search_calls | 114 | -0.386 | [-0.518, -0.254] | 0.000 | 0.000 |
| multiquery | pages_fetched | 114 | -0.123 | [-0.237, -0.009] | 0.058 | 0.230 |
| multiquery | wasted_pages | 114 | -0.053 | [-0.237, +0.132] | 0.658 | 1.000 |
| multiquery | latency_seconds | 114 | -0.017 | [-0.042, +0.007] | 0.168 | 0.168 |
| storm | aspect_coverage | 114 | -0.025 | [-0.046, -0.005] | 0.019 | 0.093 |
| storm | grounded_accuracy | 114 | -0.018 | [-0.053, +0.018] | 0.620 | 1.000 |
| storm | status_accuracy | 114 | -0.009 | [-0.035, +0.018] | 1.000 | 1.000 |
| storm | citation_precision_soft | 80 | -0.009 | [-0.060, +0.041] | 0.739 | 1.000 |
| storm | unsupported_claim_rate | 80 | +0.025 | [-0.025, +0.075] | 0.636 | 1.000 |
| storm | recall_at_k | 114 | -0.057 | [-0.082, -0.034] | 0.000 | 0.000 |
| storm | search_calls | 114 | -0.421 | [-0.553, -0.281] | 0.000 | 0.000 |
| storm | pages_fetched | 114 | -0.105 | [-0.237, +0.026] | 0.151 | 0.454 |
| storm | wasted_pages | 114 | -0.035 | [-0.228, +0.175] | 0.801 | 1.000 |
| storm | latency_seconds | 114 | +0.081 | [+0.060, +0.103] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 114 | -0.024 | [-0.047, -0.003] | 0.036 | 0.138 |
| graphrag | grounded_accuracy | 114 | -0.018 | [-0.053, +0.018] | 0.620 | 1.000 |
| graphrag | status_accuracy | 114 | +0.018 | [-0.026, +0.061] | 0.688 | 1.000 |
| graphrag | citation_precision_soft | 82 | -0.017 | [-0.063, +0.030] | 0.484 | 1.000 |
| graphrag | unsupported_claim_rate | 82 | +0.024 | [-0.024, +0.073] | 0.634 | 1.000 |
| graphrag | recall_at_k | 114 | -0.045 | [-0.070, -0.024] | 0.000 | 0.000 |
| graphrag | search_calls | 114 | -0.377 | [-0.509, -0.246] | 0.000 | 0.000 |
| graphrag | pages_fetched | 114 | -0.088 | [-0.219, +0.035] | 0.249 | 0.498 |
| graphrag | wasted_pages | 114 | +0.044 | [-0.167, +0.254] | 0.758 | 1.000 |
| graphrag | latency_seconds | 114 | +0.172 | [+0.148, +0.198] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | -0.002 | [-0.026, +0.021] | 0.837 | 0.837 |
| confidence | grounded_accuracy | 114 | +0.044 | [+0.009, +0.079] | 0.064 | 0.320 |
| confidence | status_accuracy | 114 | +0.053 | [+0.009, +0.105] | 0.070 | 0.352 |
| confidence | citation_precision_soft | 82 | -0.006 | [-0.061, +0.043] | 0.828 | 1.000 |
| confidence | unsupported_claim_rate | 82 | -0.061 | [-0.122, -0.012] | 0.066 | 0.329 |
| confidence | recall_at_k | 114 | +0.067 | [+0.042, +0.094] | 0.000 | 0.000 |
| confidence | search_calls | 114 | +1.009 | [+0.737, +1.272] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +2.061 | [+1.737, +2.395] | 0.000 | 0.000 |
| confidence | wasted_pages | 114 | +1.842 | [+1.500, +2.193] | 0.000 | 0.000 |
| confidence | latency_seconds | 114 | +0.271 | [+0.234, +0.308] | 0.000 | 0.000 |
