# fever300-v4-norules

- tasks: 300
- data: runs\benchmarks\fever300
- config: configs/fever.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 12.875556499988306
- seconds: 1146.7029387999792

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | fever_score | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.611 | 0.671 | 0.670 | 0.412 | 0.587 | 0.459 | 0.246 | 0.935 | 1.757 | 2.930 | 1.653 | 0.218 |
| hybrid | 0.591 | 0.661 | 0.660 | 0.413 | 0.563 | 0.412 | 0.294 | 0.961 | 4.000 | 5.750 | 4.197 | 0.282 |
| multiquery | 0.591 | 0.648 | 0.643 | 0.405 | 0.560 | 0.415 | 0.284 | 0.968 | 4.000 | 5.790 | 4.217 | 0.391 |
| storm | 0.591 | 0.644 | 0.640 | 0.404 | 0.560 | 0.414 | 0.290 | 0.977 | 4.000 | 5.650 | 4.067 | 0.318 |
| graphrag | 0.584 | 0.648 | 0.647 | 0.406 | 0.563 | 0.412 | 0.288 | 0.962 | 4.000 | 5.707 | 4.153 | 0.271 |
| confidence | 0.624 | 0.678 | 0.677 | 0.419 | 0.600 | 0.465 | 0.246 | 0.925 | 2.153 | 3.213 | 2.093 | 0.171 |
| without_planner | 0.601 | 0.664 | 0.663 | 0.410 | 0.577 | 0.456 | 0.263 | 0.925 | 1.763 | 2.933 | 1.657 | 0.152 |
| without_feedback | 0.591 | 0.644 | 0.640 | 0.404 | 0.560 | 0.414 | 0.290 | 0.977 | 3.630 | 5.630 | 4.053 | 0.291 |
| without_dependencies | 0.611 | 0.671 | 0.670 | 0.412 | 0.587 | 0.459 | 0.246 | 0.935 | 1.757 | 2.930 | 1.653 | 0.182 |
| without_contradiction | 0.597 | 0.661 | 0.663 | 0.410 | 0.580 | 0.466 | 0.266 | 0.905 | 1.267 | 2.197 | 1.073 | 0.155 |
| without_stopping | 0.587 | 0.651 | 0.647 | 0.404 | 0.553 | 0.423 | 0.284 | 0.945 | 2.787 | 4.420 | 3.043 | 0.299 |
| without_planner_feedback | 0.607 | 0.658 | 0.653 | 0.409 | 0.580 | 0.433 | 0.255 | 0.946 | 2.040 | 3.490 | 2.067 | 0.171 |
| without_dependencies_contradiction | 0.597 | 0.661 | 0.663 | 0.410 | 0.580 | 0.466 | 0.266 | 0.905 | 1.267 | 2.197 | 1.073 | 0.153 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 298 | +0.020 | [-0.013, +0.054] | 0.332 | 1.000 |
| hybrid | status_accuracy | 298 | +0.010 | [-0.017, +0.034] | 0.636 | 1.000 |
| hybrid | verdict_accuracy | 300 | +0.010 | [-0.020, +0.037] | 0.642 | 1.000 |
| hybrid | fever_score | 300 | +0.023 | [-0.010, +0.057] | 0.260 | 0.996 |
| hybrid | citation_precision_soft | 169 | +0.025 | [+0.005, +0.047] | 0.018 | 0.083 |
| hybrid | unsupported_claim_rate | 169 | -0.036 | [-0.077, +0.006] | 0.172 | 0.858 |
| hybrid | recall_at_k | 200 | -0.026 | [-0.056, +0.000] | 0.120 | 0.241 |
| hybrid | search_calls | 300 | -2.243 | [-2.320, -2.170] | 0.000 | 0.000 |
| hybrid | pages_fetched | 300 | -2.820 | [-3.073, -2.573] | 0.000 | 0.000 |
| hybrid | wasted_pages | 300 | -2.543 | [-2.787, -2.307] | 0.000 | 0.000 |
| hybrid | latency_seconds | 300 | -0.064 | [-0.071, -0.057] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 298 | +0.020 | [-0.017, +0.054] | 0.344 | 1.000 |
| multiquery | status_accuracy | 298 | +0.023 | [-0.007, +0.054] | 0.187 | 0.654 |
| multiquery | verdict_accuracy | 300 | +0.027 | [-0.003, +0.057] | 0.130 | 0.521 |
| multiquery | fever_score | 300 | +0.027 | [-0.010, +0.063] | 0.210 | 0.996 |
| multiquery | citation_precision_soft | 168 | +0.018 | [-0.008, +0.044] | 0.136 | 0.332 |
| multiquery | unsupported_claim_rate | 168 | -0.024 | [-0.071, +0.018] | 0.423 | 1.000 |
| multiquery | recall_at_k | 200 | -0.033 | [-0.060, -0.013] | 0.018 | 0.070 |
| multiquery | search_calls | 300 | -2.243 | [-2.320, -2.170] | 0.000 | 0.000 |
| multiquery | pages_fetched | 300 | -2.860 | [-3.100, -2.620] | 0.000 | 0.000 |
| multiquery | wasted_pages | 300 | -2.563 | [-2.793, -2.330] | 0.000 | 0.000 |
| multiquery | latency_seconds | 300 | -0.173 | [-0.181, -0.165] | 0.000 | 0.000 |
| storm | grounded_accuracy | 298 | +0.020 | [-0.013, +0.054] | 0.329 | 1.000 |
| storm | status_accuracy | 298 | +0.027 | [-0.003, +0.057] | 0.128 | 0.642 |
| storm | verdict_accuracy | 300 | +0.030 | [-0.000, +0.060] | 0.091 | 0.453 |
| storm | fever_score | 300 | +0.027 | [-0.007, +0.060] | 0.199 | 0.996 |
| storm | citation_precision_soft | 168 | +0.019 | [-0.005, +0.044] | 0.111 | 0.332 |
| storm | unsupported_claim_rate | 168 | -0.030 | [-0.071, +0.012] | 0.259 | 1.000 |
| storm | recall_at_k | 200 | -0.042 | [-0.072, -0.018] | 0.004 | 0.019 |
| storm | search_calls | 300 | -2.243 | [-2.320, -2.170] | 0.000 | 0.000 |
| storm | pages_fetched | 300 | -2.720 | [-2.970, -2.477] | 0.000 | 0.000 |
| storm | wasted_pages | 300 | -2.413 | [-2.647, -2.183] | 0.000 | 0.000 |
| storm | latency_seconds | 300 | -0.100 | [-0.108, -0.092] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 298 | +0.027 | [-0.007, +0.060] | 0.162 | 0.810 |
| graphrag | status_accuracy | 298 | +0.023 | [-0.003, +0.050] | 0.163 | 0.654 |
| graphrag | verdict_accuracy | 300 | +0.023 | [-0.007, +0.053] | 0.185 | 0.556 |
| graphrag | fever_score | 300 | +0.023 | [-0.010, +0.057] | 0.256 | 0.996 |
| graphrag | citation_precision_soft | 169 | +0.025 | [+0.005, +0.047] | 0.017 | 0.083 |
| graphrag | unsupported_claim_rate | 169 | -0.030 | [-0.071, +0.012] | 0.253 | 1.000 |
| graphrag | recall_at_k | 200 | -0.027 | [-0.055, -0.005] | 0.074 | 0.221 |
| graphrag | search_calls | 300 | -2.243 | [-2.320, -2.170] | 0.000 | 0.000 |
| graphrag | pages_fetched | 300 | -2.777 | [-3.037, -2.533] | 0.000 | 0.000 |
| graphrag | wasted_pages | 300 | -2.500 | [-2.743, -2.260] | 0.000 | 0.000 |
| graphrag | latency_seconds | 300 | -0.053 | [-0.060, -0.046] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 298 | -0.013 | [-0.044, +0.013] | 0.504 | 1.000 |
| confidence | status_accuracy | 298 | -0.007 | [-0.037, +0.020] | 0.827 | 1.000 |
| confidence | verdict_accuracy | 300 | -0.007 | [-0.037, +0.023] | 0.827 | 1.000 |
| confidence | fever_score | 300 | -0.013 | [-0.040, +0.013] | 0.492 | 0.996 |
| confidence | citation_precision_soft | 172 | -0.012 | [-0.038, +0.013] | 0.382 | 0.382 |
| confidence | unsupported_claim_rate | 172 | +0.006 | [-0.029, +0.041] | 1.000 | 1.000 |
| confidence | recall_at_k | 200 | +0.010 | [-0.015, +0.035] | 0.705 | 0.705 |
| confidence | search_calls | 300 | -0.397 | [-0.570, -0.227] | 0.000 | 0.000 |
| confidence | pages_fetched | 300 | -0.283 | [-0.567, -0.007] | 0.053 | 0.053 |
| confidence | wasted_pages | 300 | -0.440 | [-0.703, -0.170] | 0.001 | 0.001 |
| confidence | latency_seconds | 300 | +0.047 | [+0.035, +0.058] | 0.000 | 0.000 |
| without_planner | grounded_accuracy | 298 | +0.010 | [+0.000, +0.023] | 0.263 | — |
| without_planner | status_accuracy | 298 | +0.007 | [+0.000, +0.017] | 0.504 | — |
| without_planner | verdict_accuracy | 300 | +0.007 | [+0.000, +0.017] | 0.509 | — |
| without_planner | fever_score | 300 | +0.010 | [+0.000, +0.023] | 0.255 | — |
| without_planner | citation_precision_soft | 175 | +0.003 | [-0.001, +0.007] | 0.304 | — |
| without_planner | unsupported_claim_rate | 175 | -0.017 | [-0.040, +0.000] | 0.257 | — |
| without_planner | recall_at_k | 200 | +0.010 | [+0.000, +0.025] | 0.505 | — |
| without_planner | search_calls | 300 | -0.007 | [-0.027, +0.013] | 0.762 | — |
| without_planner | pages_fetched | 300 | -0.003 | [-0.043, +0.040] | 1.000 | — |
| without_planner | wasted_pages | 300 | -0.003 | [-0.040, +0.037] | 1.000 | — |
| without_planner | latency_seconds | 300 | +0.066 | [+0.061, +0.071] | 0.000 | — |
| without_feedback | grounded_accuracy | 298 | +0.020 | [-0.013, +0.054] | 0.329 | — |
| without_feedback | status_accuracy | 298 | +0.027 | [-0.003, +0.057] | 0.128 | — |
| without_feedback | verdict_accuracy | 300 | +0.030 | [-0.000, +0.060] | 0.091 | — |
| without_feedback | fever_score | 300 | +0.027 | [-0.007, +0.060] | 0.199 | — |
| without_feedback | citation_precision_soft | 168 | +0.019 | [-0.005, +0.044] | 0.111 | — |
| without_feedback | unsupported_claim_rate | 168 | -0.030 | [-0.071, +0.012] | 0.259 | — |
| without_feedback | recall_at_k | 200 | -0.042 | [-0.072, -0.018] | 0.004 | — |
| without_feedback | search_calls | 300 | -1.873 | [-1.983, -1.763] | 0.000 | — |
| without_feedback | pages_fetched | 300 | -2.700 | [-2.953, -2.457] | 0.000 | — |
| without_feedback | wasted_pages | 300 | -2.400 | [-2.637, -2.163] | 0.000 | — |
| without_feedback | latency_seconds | 300 | -0.073 | [-0.081, -0.065] | 0.000 | — |
| without_dependencies | grounded_accuracy | 298 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 298 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | fever_score | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision_soft | 175 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | unsupported_claim_rate | 175 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 200 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 300 | +0.036 | [+0.031, +0.040] | 0.000 | — |
| without_contradiction | grounded_accuracy | 298 | +0.013 | [-0.013, +0.040] | 0.451 | — |
| without_contradiction | status_accuracy | 298 | +0.010 | [-0.013, +0.034] | 0.574 | — |
| without_contradiction | verdict_accuracy | 300 | +0.007 | [-0.017, +0.030] | 0.787 | — |
| without_contradiction | fever_score | 300 | +0.007 | [-0.020, +0.033] | 0.810 | — |
| without_contradiction | citation_precision_soft | 175 | -0.001 | [-0.021, +0.020] | 0.921 | — |
| without_contradiction | unsupported_claim_rate | 175 | -0.023 | [-0.063, +0.017] | 0.381 | — |
| without_contradiction | recall_at_k | 200 | +0.030 | [+0.010, +0.055] | 0.034 | — |
| without_contradiction | search_calls | 300 | +0.490 | [+0.413, +0.563] | 0.000 | — |
| without_contradiction | pages_fetched | 300 | +0.733 | [+0.590, +0.877] | 0.000 | — |
| without_contradiction | wasted_pages | 300 | +0.580 | [+0.453, +0.710] | 0.000 | — |
| without_contradiction | latency_seconds | 300 | +0.063 | [+0.055, +0.070] | 0.000 | — |
| without_stopping | grounded_accuracy | 298 | +0.023 | [-0.003, +0.050] | 0.142 | — |
| without_stopping | status_accuracy | 298 | +0.020 | [-0.003, +0.044] | 0.181 | — |
| without_stopping | verdict_accuracy | 300 | +0.023 | [-0.003, +0.047] | 0.120 | — |
| without_stopping | fever_score | 300 | +0.033 | [+0.003, +0.060] | 0.029 | — |
| without_stopping | citation_precision_soft | 169 | +0.016 | [+0.001, +0.034] | 0.052 | — |
| without_stopping | unsupported_claim_rate | 169 | -0.030 | [-0.059, +0.000] | 0.124 | — |
| without_stopping | recall_at_k | 200 | -0.010 | [-0.025, +0.000] | 0.501 | — |
| without_stopping | search_calls | 300 | -1.030 | [-1.127, -0.937] | 0.000 | — |
| without_stopping | pages_fetched | 300 | -1.490 | [-1.693, -1.297] | 0.000 | — |
| without_stopping | wasted_pages | 300 | -1.390 | [-1.593, -1.203] | 0.000 | — |
| without_stopping | latency_seconds | 300 | -0.081 | [-0.095, -0.067] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 298 | +0.003 | [-0.034, +0.037] | 1.000 | — |
| without_planner_feedback | status_accuracy | 298 | +0.013 | [-0.020, +0.047] | 0.543 | — |
| without_planner_feedback | verdict_accuracy | 300 | +0.017 | [-0.017, +0.047] | 0.419 | — |
| without_planner_feedback | fever_score | 300 | +0.007 | [-0.030, +0.040] | 0.851 | — |
| without_planner_feedback | citation_precision_soft | 165 | +0.011 | [-0.015, +0.034] | 0.409 | — |
| without_planner_feedback | unsupported_claim_rate | 165 | -0.012 | [-0.055, +0.030] | 0.785 | — |
| without_planner_feedback | recall_at_k | 200 | -0.011 | [-0.043, +0.017] | 0.553 | — |
| without_planner_feedback | search_calls | 300 | -0.283 | [-0.403, -0.160] | 0.000 | — |
| without_planner_feedback | pages_fetched | 300 | -0.560 | [-0.777, -0.340] | 0.000 | — |
| without_planner_feedback | wasted_pages | 300 | -0.413 | [-0.600, -0.227] | 0.000 | — |
| without_planner_feedback | latency_seconds | 300 | +0.047 | [+0.038, +0.056] | 0.000 | — |
| without_dependencies_contradiction | grounded_accuracy | 298 | +0.013 | [-0.013, +0.040] | 0.451 | — |
| without_dependencies_contradiction | status_accuracy | 298 | +0.010 | [-0.013, +0.034] | 0.574 | — |
| without_dependencies_contradiction | verdict_accuracy | 300 | +0.007 | [-0.017, +0.030] | 0.787 | — |
| without_dependencies_contradiction | fever_score | 300 | +0.007 | [-0.020, +0.033] | 0.810 | — |
| without_dependencies_contradiction | citation_precision_soft | 175 | -0.001 | [-0.021, +0.020] | 0.921 | — |
| without_dependencies_contradiction | unsupported_claim_rate | 175 | -0.023 | [-0.063, +0.017] | 0.381 | — |
| without_dependencies_contradiction | recall_at_k | 200 | +0.030 | [+0.010, +0.055] | 0.034 | — |
| without_dependencies_contradiction | search_calls | 300 | +0.490 | [+0.413, +0.563] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 300 | +0.733 | [+0.590, +0.877] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 300 | +0.580 | [+0.453, +0.710] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 300 | +0.065 | [+0.057, +0.073] | 0.000 | — |
