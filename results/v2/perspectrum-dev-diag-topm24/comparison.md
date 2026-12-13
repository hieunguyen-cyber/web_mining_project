# perspectrum-dev-diag-topm24

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/diag/topm24.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 11.466390900000988
- seconds: 499.89196219999576

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.526 | 0.637 | 0.430 | 0.640 | 0.476 | 0.398 | 0.447 | 5.974 | 11.754 | 6.342 | 0.779 |
| hybrid | 0.600 | 0.760 | 0.526 | 0.693 | 0.528 | 0.342 | 0.597 | 6.000 | 11.763 | 6.018 | 0.626 |
| multiquery | 0.599 | 0.757 | 0.526 | 0.693 | 0.541 | 0.333 | 0.597 | 6.000 | 11.754 | 6.096 | 0.801 |
| storm | 0.591 | 0.760 | 0.544 | 0.667 | 0.522 | 0.292 | 0.590 | 6.000 | 11.693 | 6.044 | 0.676 |
| graphrag | 0.602 | 0.762 | 0.535 | 0.684 | 0.530 | 0.315 | 0.596 | 6.000 | 11.763 | 6.088 | 0.607 |
| confidence | 0.375 | 0.436 | 0.237 | 0.439 | 0.614 | 0.455 | 0.250 | 1.289 | 2.579 | 0.711 | 0.194 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.073 | [-0.102, -0.046] | 0.000 | 0.000 |
| hybrid | perspective_recall_at_k | 114 | -0.123 | [-0.159, -0.089] | 0.000 | 0.000 |
| hybrid | grounded_accuracy | 114 | -0.096 | [-0.167, -0.026] | 0.020 | 0.040 |
| hybrid | status_accuracy | 114 | -0.053 | [-0.123, +0.018] | 0.208 | 0.753 |
| hybrid | citation_precision_soft | 111 | -0.053 | [-0.086, -0.020] | 0.001 | 0.002 |
| hybrid | unsupported_claim_rate | 111 | +0.054 | [-0.018, +0.135] | 0.241 | 0.514 |
| hybrid | recall_at_k | 114 | -0.150 | [-0.180, -0.122] | 0.000 | 0.000 |
| hybrid | search_calls | 114 | -0.026 | [-0.070, +0.000] | 0.504 | 1.000 |
| hybrid | pages_fetched | 114 | -0.009 | [-0.026, +0.000] | 1.000 | 1.000 |
| hybrid | wasted_pages | 114 | +0.325 | [+0.079, +0.570] | 0.007 | 0.026 |
| hybrid | latency_seconds | 114 | +0.153 | [+0.130, +0.176] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.073 | [-0.100, -0.045] | 0.000 | 0.000 |
| multiquery | perspective_recall_at_k | 114 | -0.120 | [-0.157, -0.084] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 114 | -0.096 | [-0.167, -0.026] | 0.020 | 0.040 |
| multiquery | status_accuracy | 114 | -0.053 | [-0.123, +0.009] | 0.188 | 0.753 |
| multiquery | citation_precision_soft | 111 | -0.065 | [-0.104, -0.031] | 0.000 | 0.000 |
| multiquery | unsupported_claim_rate | 111 | +0.063 | [-0.009, +0.144] | 0.171 | 0.514 |
| multiquery | recall_at_k | 114 | -0.151 | [-0.186, -0.120] | 0.000 | 0.000 |
| multiquery | search_calls | 114 | -0.026 | [-0.070, +0.000] | 0.504 | 1.000 |
| multiquery | pages_fetched | 114 | +0.000 | [-0.026, +0.026] | 1.000 | 1.000 |
| multiquery | wasted_pages | 114 | +0.246 | [+0.009, +0.482] | 0.044 | 0.088 |
| multiquery | latency_seconds | 114 | -0.022 | [-0.046, +0.003] | 0.083 | 0.083 |
| storm | aspect_coverage | 114 | -0.064 | [-0.098, -0.032] | 0.000 | 0.000 |
| storm | perspective_recall_at_k | 114 | -0.123 | [-0.161, -0.087] | 0.000 | 0.000 |
| storm | grounded_accuracy | 114 | -0.114 | [-0.184, -0.044] | 0.005 | 0.021 |
| storm | status_accuracy | 114 | -0.026 | [-0.105, +0.053] | 0.656 | 0.753 |
| storm | citation_precision_soft | 113 | -0.046 | [-0.080, -0.014] | 0.005 | 0.005 |
| storm | unsupported_claim_rate | 113 | +0.106 | [+0.044, +0.177] | 0.005 | 0.024 |
| storm | recall_at_k | 114 | -0.144 | [-0.178, -0.114] | 0.000 | 0.000 |
| storm | search_calls | 114 | -0.026 | [-0.070, +0.000] | 0.504 | 1.000 |
| storm | pages_fetched | 114 | +0.061 | [+0.018, +0.114] | 0.032 | 0.128 |
| storm | wasted_pages | 114 | +0.298 | [+0.061, +0.544] | 0.013 | 0.038 |
| storm | latency_seconds | 114 | +0.103 | [+0.074, +0.132] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 114 | -0.075 | [-0.106, -0.046] | 0.000 | 0.000 |
| graphrag | perspective_recall_at_k | 114 | -0.125 | [-0.165, -0.087] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 114 | -0.105 | [-0.184, -0.035] | 0.011 | 0.034 |
| graphrag | status_accuracy | 114 | -0.044 | [-0.123, +0.026] | 0.329 | 0.753 |
| graphrag | citation_precision_soft | 111 | -0.055 | [-0.088, -0.022] | 0.001 | 0.002 |
| graphrag | unsupported_claim_rate | 111 | +0.081 | [+0.009, +0.153] | 0.064 | 0.254 |
| graphrag | recall_at_k | 114 | -0.149 | [-0.184, -0.120] | 0.000 | 0.000 |
| graphrag | search_calls | 114 | -0.026 | [-0.070, +0.000] | 0.504 | 1.000 |
| graphrag | pages_fetched | 114 | -0.009 | [-0.026, +0.000] | 1.000 | 1.000 |
| graphrag | wasted_pages | 114 | +0.254 | [-0.018, +0.509] | 0.057 | 0.088 |
| graphrag | latency_seconds | 114 | +0.172 | [+0.139, +0.205] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | +0.151 | [+0.109, +0.191] | 0.000 | 0.000 |
| confidence | perspective_recall_at_k | 114 | +0.202 | [+0.156, +0.246] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 114 | +0.193 | [+0.088, +0.298] | 0.001 | 0.004 |
| confidence | status_accuracy | 114 | +0.202 | [+0.105, +0.298] | 0.000 | 0.001 |
| confidence | citation_precision_soft | 111 | -0.144 | [-0.198, -0.093] | 0.000 | 0.000 |
| confidence | unsupported_claim_rate | 111 | -0.054 | [-0.153, +0.036] | 0.350 | 0.514 |
| confidence | recall_at_k | 114 | +0.196 | [+0.155, +0.235] | 0.000 | 0.000 |
| confidence | search_calls | 114 | +4.684 | [+4.482, +4.851] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +9.175 | [+8.746, +9.561] | 0.000 | 0.000 |
| confidence | wasted_pages | 114 | +5.632 | [+5.175, +6.070] | 0.000 | 0.000 |
| confidence | latency_seconds | 114 | +0.585 | [+0.553, +0.619] | 0.000 | 0.000 |
