# fever300-v4

- tasks: 300
- data: runs\benchmarks\fever300
- config: configs/fever-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 13.110296800005017
- seconds: 1153.261467400007

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | fever_score | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.685 | 0.738 | 0.740 | 0.447 | 0.670 | 0.509 | 0.178 | 0.940 | 1.757 | 2.943 | 1.793 | 0.221 |
| hybrid | 0.661 | 0.728 | 0.727 | 0.443 | 0.637 | 0.473 | 0.219 | 0.961 | 4.000 | 5.750 | 4.380 | 0.281 |
| multiquery | 0.664 | 0.721 | 0.720 | 0.440 | 0.640 | 0.475 | 0.207 | 0.968 | 4.000 | 5.790 | 4.403 | 0.392 |
| storm | 0.668 | 0.721 | 0.720 | 0.441 | 0.643 | 0.477 | 0.207 | 0.977 | 4.000 | 5.650 | 4.267 | 0.318 |
| graphrag | 0.658 | 0.718 | 0.717 | 0.439 | 0.640 | 0.478 | 0.208 | 0.962 | 4.000 | 5.707 | 4.353 | 0.272 |
| confidence | 0.681 | 0.735 | 0.737 | 0.447 | 0.663 | 0.519 | 0.184 | 0.930 | 2.203 | 3.307 | 2.287 | 0.175 |
| without_planner | 0.674 | 0.732 | 0.733 | 0.445 | 0.657 | 0.512 | 0.191 | 0.930 | 1.777 | 2.973 | 1.817 | 0.156 |
| without_feedback | 0.668 | 0.721 | 0.720 | 0.441 | 0.643 | 0.477 | 0.207 | 0.977 | 3.620 | 5.617 | 4.240 | 0.293 |
| without_dependencies | 0.685 | 0.738 | 0.740 | 0.447 | 0.670 | 0.509 | 0.178 | 0.940 | 1.757 | 2.943 | 1.793 | 0.183 |
| without_contradiction | 0.668 | 0.728 | 0.730 | 0.442 | 0.657 | 0.518 | 0.199 | 0.910 | 1.293 | 2.243 | 1.227 | 0.157 |
| without_stopping | 0.661 | 0.725 | 0.723 | 0.440 | 0.640 | 0.472 | 0.208 | 0.950 | 2.873 | 4.557 | 3.330 | 0.311 |
| without_planner_feedback | 0.671 | 0.718 | 0.717 | 0.438 | 0.653 | 0.491 | 0.178 | 0.941 | 1.937 | 3.303 | 2.050 | 0.165 |
| without_dependencies_contradiction | 0.668 | 0.728 | 0.730 | 0.442 | 0.657 | 0.518 | 0.199 | 0.910 | 1.293 | 2.243 | 1.227 | 0.156 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 298 | +0.023 | [-0.010, +0.057] | 0.243 | 0.973 |
| hybrid | status_accuracy | 298 | +0.010 | [-0.017, +0.037] | 0.635 | 1.000 |
| hybrid | verdict_accuracy | 300 | +0.013 | [-0.017, +0.040] | 0.474 | 1.000 |
| hybrid | fever_score | 300 | +0.033 | [+0.000, +0.070] | 0.083 | 0.416 |
| hybrid | citation_precision_soft | 168 | +0.015 | [-0.007, +0.040] | 0.212 | 1.000 |
| hybrid | unsupported_claim_rate | 168 | -0.030 | [-0.071, +0.012] | 0.266 | 1.000 |
| hybrid | recall_at_k | 200 | -0.021 | [-0.051, +0.004] | 0.186 | 0.394 |
| hybrid | search_calls | 300 | -2.243 | [-2.310, -2.173] | 0.000 | 0.000 |
| hybrid | pages_fetched | 300 | -2.807 | [-3.057, -2.560] | 0.000 | 0.000 |
| hybrid | wasted_pages | 300 | -2.587 | [-2.833, -2.333] | 0.000 | 0.000 |
| hybrid | latency_seconds | 300 | -0.060 | [-0.067, -0.052] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 298 | +0.020 | [-0.013, +0.057] | 0.341 | 1.000 |
| multiquery | status_accuracy | 298 | +0.017 | [-0.013, +0.047] | 0.380 | 1.000 |
| multiquery | verdict_accuracy | 300 | +0.020 | [-0.010, +0.050] | 0.289 | 1.000 |
| multiquery | fever_score | 300 | +0.030 | [-0.007, +0.063] | 0.138 | 0.503 |
| multiquery | citation_precision_soft | 167 | +0.014 | [-0.009, +0.037] | 0.265 | 1.000 |
| multiquery | unsupported_claim_rate | 167 | -0.018 | [-0.060, +0.024] | 0.548 | 1.000 |
| multiquery | recall_at_k | 200 | -0.028 | [-0.055, -0.010] | 0.035 | 0.138 |
| multiquery | search_calls | 300 | -2.243 | [-2.310, -2.173] | 0.000 | 0.000 |
| multiquery | pages_fetched | 300 | -2.847 | [-3.087, -2.603] | 0.000 | 0.000 |
| multiquery | wasted_pages | 300 | -2.610 | [-2.847, -2.373] | 0.000 | 0.000 |
| multiquery | latency_seconds | 300 | -0.171 | [-0.179, -0.163] | 0.000 | 0.000 |
| storm | grounded_accuracy | 298 | +0.017 | [-0.017, +0.050] | 0.421 | 1.000 |
| storm | status_accuracy | 298 | +0.017 | [-0.013, +0.047] | 0.378 | 1.000 |
| storm | verdict_accuracy | 300 | +0.020 | [-0.010, +0.050] | 0.287 | 1.000 |
| storm | fever_score | 300 | +0.027 | [-0.007, +0.060] | 0.178 | 0.503 |
| storm | citation_precision_soft | 167 | +0.012 | [-0.013, +0.038] | 0.378 | 1.000 |
| storm | unsupported_claim_rate | 167 | -0.018 | [-0.054, +0.018] | 0.509 | 1.000 |
| storm | recall_at_k | 200 | -0.037 | [-0.066, -0.014] | 0.009 | 0.043 |
| storm | search_calls | 300 | -2.243 | [-2.310, -2.173] | 0.000 | 0.000 |
| storm | pages_fetched | 300 | -2.707 | [-2.953, -2.460] | 0.000 | 0.000 |
| storm | wasted_pages | 300 | -2.473 | [-2.710, -2.233] | 0.000 | 0.000 |
| storm | latency_seconds | 300 | -0.097 | [-0.105, -0.089] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 298 | +0.027 | [-0.007, +0.060] | 0.183 | 0.914 |
| graphrag | status_accuracy | 298 | +0.020 | [-0.010, +0.047] | 0.260 | 1.000 |
| graphrag | verdict_accuracy | 300 | +0.023 | [-0.007, +0.053] | 0.182 | 0.909 |
| graphrag | fever_score | 300 | +0.030 | [-0.007, +0.063] | 0.126 | 0.503 |
| graphrag | citation_precision_soft | 167 | +0.013 | [-0.009, +0.036] | 0.282 | 1.000 |
| graphrag | unsupported_claim_rate | 167 | -0.024 | [-0.066, +0.012] | 0.387 | 1.000 |
| graphrag | recall_at_k | 200 | -0.022 | [-0.048, +0.000] | 0.131 | 0.394 |
| graphrag | search_calls | 300 | -2.243 | [-2.310, -2.173] | 0.000 | 0.000 |
| graphrag | pages_fetched | 300 | -2.763 | [-3.013, -2.520] | 0.000 | 0.000 |
| graphrag | wasted_pages | 300 | -2.560 | [-2.810, -2.310] | 0.000 | 0.000 |
| graphrag | latency_seconds | 300 | -0.051 | [-0.059, -0.043] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 298 | +0.003 | [-0.023, +0.030] | 1.000 | 1.000 |
| confidence | status_accuracy | 298 | +0.003 | [-0.023, +0.027] | 1.000 | 1.000 |
| confidence | verdict_accuracy | 300 | +0.003 | [-0.023, +0.030] | 1.000 | 1.000 |
| confidence | fever_score | 300 | +0.007 | [-0.020, +0.033] | 0.797 | 0.797 |
| confidence | citation_precision_soft | 171 | -0.016 | [-0.044, +0.009] | 0.236 | 1.000 |
| confidence | unsupported_claim_rate | 171 | +0.000 | [-0.029, +0.029] | 1.000 | 1.000 |
| confidence | recall_at_k | 200 | +0.010 | [-0.015, +0.035] | 0.687 | 0.687 |
| confidence | search_calls | 300 | -0.447 | [-0.617, -0.277] | 0.000 | 0.000 |
| confidence | pages_fetched | 300 | -0.363 | [-0.637, -0.093] | 0.011 | 0.011 |
| confidence | wasted_pages | 300 | -0.493 | [-0.753, -0.233] | 0.000 | 0.000 |
| confidence | latency_seconds | 300 | +0.046 | [+0.035, +0.058] | 0.000 | 0.000 |
| without_planner | grounded_accuracy | 298 | +0.010 | [+0.000, +0.023] | 0.263 | — |
| without_planner | status_accuracy | 298 | +0.007 | [+0.000, +0.017] | 0.504 | — |
| without_planner | verdict_accuracy | 300 | +0.007 | [+0.000, +0.017] | 0.509 | — |
| without_planner | fever_score | 300 | +0.013 | [+0.003, +0.027] | 0.129 | — |
| without_planner | citation_precision_soft | 173 | -0.000 | [-0.005, +0.004] | 1.000 | — |
| without_planner | unsupported_claim_rate | 173 | -0.017 | [-0.040, +0.000] | 0.271 | — |
| without_planner | recall_at_k | 200 | +0.010 | [+0.000, +0.025] | 0.505 | — |
| without_planner | search_calls | 300 | -0.020 | [-0.040, -0.003] | 0.064 | — |
| without_planner | pages_fetched | 300 | -0.030 | [-0.070, +0.007] | 0.196 | — |
| without_planner | wasted_pages | 300 | -0.023 | [-0.060, +0.013] | 0.296 | — |
| without_planner | latency_seconds | 300 | +0.065 | [+0.060, +0.071] | 0.000 | — |
| without_feedback | grounded_accuracy | 298 | +0.017 | [-0.017, +0.050] | 0.421 | — |
| without_feedback | status_accuracy | 298 | +0.017 | [-0.013, +0.047] | 0.378 | — |
| without_feedback | verdict_accuracy | 300 | +0.020 | [-0.010, +0.050] | 0.287 | — |
| without_feedback | fever_score | 300 | +0.027 | [-0.007, +0.060] | 0.178 | — |
| without_feedback | citation_precision_soft | 167 | +0.012 | [-0.013, +0.038] | 0.378 | — |
| without_feedback | unsupported_claim_rate | 167 | -0.018 | [-0.054, +0.018] | 0.509 | — |
| without_feedback | recall_at_k | 200 | -0.037 | [-0.066, -0.014] | 0.009 | — |
| without_feedback | search_calls | 300 | -1.863 | [-1.970, -1.757] | 0.000 | — |
| without_feedback | pages_fetched | 300 | -2.673 | [-2.923, -2.430] | 0.000 | — |
| without_feedback | wasted_pages | 300 | -2.447 | [-2.687, -2.203] | 0.000 | — |
| without_feedback | latency_seconds | 300 | -0.072 | [-0.081, -0.064] | 0.000 | — |
| without_dependencies | grounded_accuracy | 298 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 298 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | fever_score | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision_soft | 174 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | unsupported_claim_rate | 174 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 200 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 300 | +0.038 | [+0.033, +0.043] | 0.000 | — |
| without_contradiction | grounded_accuracy | 298 | +0.017 | [-0.007, +0.040] | 0.267 | — |
| without_contradiction | status_accuracy | 298 | +0.010 | [-0.010, +0.030] | 0.507 | — |
| without_contradiction | verdict_accuracy | 300 | +0.010 | [-0.010, +0.030] | 0.511 | — |
| without_contradiction | fever_score | 300 | +0.013 | [-0.010, +0.037] | 0.377 | — |
| without_contradiction | citation_precision_soft | 174 | -0.003 | [-0.024, +0.017] | 0.771 | — |
| without_contradiction | unsupported_claim_rate | 174 | -0.023 | [-0.057, +0.006] | 0.293 | — |
| without_contradiction | recall_at_k | 200 | +0.030 | [+0.010, +0.055] | 0.034 | — |
| without_contradiction | search_calls | 300 | +0.463 | [+0.397, +0.530] | 0.000 | — |
| without_contradiction | pages_fetched | 300 | +0.700 | [+0.563, +0.833] | 0.000 | — |
| without_contradiction | wasted_pages | 300 | +0.567 | [+0.443, +0.690] | 0.000 | — |
| without_contradiction | latency_seconds | 300 | +0.064 | [+0.056, +0.071] | 0.000 | — |
| without_stopping | grounded_accuracy | 298 | +0.023 | [-0.003, +0.050] | 0.166 | — |
| without_stopping | status_accuracy | 298 | +0.013 | [-0.010, +0.037] | 0.427 | — |
| without_stopping | verdict_accuracy | 300 | +0.017 | [-0.010, +0.040] | 0.301 | — |
| without_stopping | fever_score | 300 | +0.030 | [+0.000, +0.060] | 0.073 | — |
| without_stopping | citation_precision_soft | 168 | +0.019 | [+0.002, +0.040] | 0.040 | — |
| without_stopping | unsupported_claim_rate | 168 | -0.024 | [-0.054, +0.000] | 0.219 | — |
| without_stopping | recall_at_k | 200 | -0.010 | [-0.025, +0.000] | 0.508 | — |
| without_stopping | search_calls | 300 | -1.117 | [-1.207, -1.027] | 0.000 | — |
| without_stopping | pages_fetched | 300 | -1.613 | [-1.810, -1.423] | 0.000 | — |
| without_stopping | wasted_pages | 300 | -1.537 | [-1.740, -1.340] | 0.000 | — |
| without_stopping | latency_seconds | 300 | -0.090 | [-0.104, -0.077] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 298 | +0.013 | [-0.017, +0.044] | 0.539 | — |
| without_planner_feedback | status_accuracy | 298 | +0.020 | [-0.007, +0.050] | 0.235 | — |
| without_planner_feedback | verdict_accuracy | 300 | +0.023 | [-0.003, +0.050] | 0.171 | — |
| without_planner_feedback | fever_score | 300 | +0.017 | [-0.017, +0.050] | 0.422 | — |
| without_planner_feedback | citation_precision_soft | 163 | +0.009 | [-0.017, +0.033] | 0.505 | — |
| without_planner_feedback | unsupported_claim_rate | 163 | -0.012 | [-0.049, +0.025] | 0.755 | — |
| without_planner_feedback | recall_at_k | 200 | -0.001 | [-0.030, +0.025] | 1.000 | — |
| without_planner_feedback | search_calls | 300 | -0.180 | [-0.297, -0.063] | 0.003 | — |
| without_planner_feedback | pages_fetched | 300 | -0.360 | [-0.570, -0.153] | 0.001 | — |
| without_planner_feedback | wasted_pages | 300 | -0.257 | [-0.443, -0.070] | 0.008 | — |
| without_planner_feedback | latency_seconds | 300 | +0.056 | [+0.047, +0.065] | 0.000 | — |
| without_dependencies_contradiction | grounded_accuracy | 298 | +0.017 | [-0.007, +0.040] | 0.267 | — |
| without_dependencies_contradiction | status_accuracy | 298 | +0.010 | [-0.010, +0.030] | 0.507 | — |
| without_dependencies_contradiction | verdict_accuracy | 300 | +0.010 | [-0.010, +0.030] | 0.511 | — |
| without_dependencies_contradiction | fever_score | 300 | +0.013 | [-0.010, +0.037] | 0.377 | — |
| without_dependencies_contradiction | citation_precision_soft | 174 | -0.003 | [-0.024, +0.017] | 0.771 | — |
| without_dependencies_contradiction | unsupported_claim_rate | 174 | -0.023 | [-0.057, +0.006] | 0.293 | — |
| without_dependencies_contradiction | recall_at_k | 200 | +0.030 | [+0.010, +0.055] | 0.034 | — |
| without_dependencies_contradiction | search_calls | 300 | +0.463 | [+0.397, +0.530] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 300 | +0.700 | [+0.563, +0.833] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 300 | +0.567 | [+0.443, +0.690] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 300 | +0.065 | [+0.057, +0.073] | 0.000 | — |
