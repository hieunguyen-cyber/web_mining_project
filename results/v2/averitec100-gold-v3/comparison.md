# averitec100-gold-v3

- tasks: 100
- data: runs\benchmarks\averitec100-gold
- config: configs/averitec-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 92.00900200000615
- seconds: 720.0769746000005

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.284 | 0.284 | 0.270 | 0.203 | 0.069 | 2.140 | 4.210 | 3.070 | 0.455 |
| hybrid | 0.263 | 0.263 | 0.250 | 0.179 | 0.108 | 4.000 | 7.800 | 6.270 | 0.397 |
| multiquery | 0.284 | 0.284 | 0.270 | 0.196 | 0.128 | 4.000 | 7.780 | 6.310 | 0.749 |
| storm | 0.274 | 0.274 | 0.270 | 0.197 | 0.144 | 4.000 | 7.790 | 6.310 | 0.545 |
| graphrag | 0.263 | 0.263 | 0.250 | 0.175 | 0.113 | 4.000 | 7.790 | 6.270 | 0.384 |
| confidence | 0.295 | 0.295 | 0.280 | 0.210 | 0.108 | 2.900 | 5.610 | 4.530 | 0.289 |
| without_planner | 0.326 | 0.326 | 0.310 | 0.230 | 0.059 | 2.130 | 4.190 | 3.040 | 0.225 |
| without_feedback | 0.274 | 0.274 | 0.270 | 0.197 | 0.144 | 3.930 | 7.750 | 6.270 | 0.486 |
| without_dependencies | 0.284 | 0.284 | 0.270 | 0.203 | 0.069 | 2.140 | 4.210 | 3.070 | 0.305 |
| without_contradiction | 0.305 | 0.305 | 0.290 | 0.222 | 0.064 | 1.520 | 2.970 | 2.070 | 0.266 |
| without_stopping | 0.295 | 0.295 | 0.290 | 0.218 | 0.094 | 3.470 | 6.850 | 5.430 | 1.011 |
| without_planner_feedback | 0.326 | 0.326 | 0.320 | 0.233 | 0.072 | 1.880 | 3.730 | 2.510 | 0.230 |
| without_dependencies_contradiction | 0.305 | 0.305 | 0.290 | 0.222 | 0.064 | 1.520 | 2.970 | 2.070 | 0.263 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.750 | 1.000 |
| hybrid | status_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.750 | 1.000 |
| hybrid | verdict_accuracy | 100 | +0.020 | [-0.040, +0.080] | 0.758 | 1.000 |
| hybrid | recall_at_k | 99 | -0.039 | [-0.079, +0.002] | 0.063 | 0.127 |
| hybrid | search_calls | 100 | -1.860 | [-1.990, -1.720] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.590 | [-3.870, -3.280] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.200 | [-3.520, -2.870] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.058 | [+0.035, +0.081] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| multiquery | status_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| multiquery | verdict_accuracy | 100 | +0.000 | [-0.060, +0.060] | 1.000 | 1.000 |
| multiquery | recall_at_k | 99 | -0.059 | [-0.104, -0.017] | 0.007 | 0.036 |
| multiquery | search_calls | 100 | -1.860 | [-1.990, -1.720] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.570 | [-3.860, -3.270] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.240 | [-3.560, -2.910] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.294 | [-0.317, -0.271] | 0.000 | 0.000 |
| storm | grounded_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | 1.000 |
| storm | status_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | 1.000 |
| storm | verdict_accuracy | 100 | +0.000 | [-0.070, +0.070] | 1.000 | 1.000 |
| storm | recall_at_k | 99 | -0.075 | [-0.128, -0.021] | 0.007 | 0.036 |
| storm | search_calls | 100 | -1.860 | [-1.990, -1.720] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.580 | [-3.860, -3.280] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.240 | [-3.570, -2.890] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.090 | [-0.114, -0.065] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.740 | 1.000 |
| graphrag | status_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.740 | 1.000 |
| graphrag | verdict_accuracy | 100 | +0.020 | [-0.040, +0.080] | 0.763 | 1.000 |
| graphrag | recall_at_k | 99 | -0.044 | [-0.084, -0.003] | 0.039 | 0.118 |
| graphrag | search_calls | 100 | -1.860 | [-1.990, -1.720] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.580 | [-3.860, -3.260] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.200 | [-3.530, -2.860] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.071 | [+0.051, +0.092] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 95 | -0.011 | [-0.084, +0.053] | 1.000 | 1.000 |
| confidence | status_accuracy | 95 | -0.011 | [-0.084, +0.053] | 1.000 | 1.000 |
| confidence | verdict_accuracy | 100 | -0.010 | [-0.070, +0.050] | 1.000 | 1.000 |
| confidence | recall_at_k | 99 | -0.039 | [-0.081, +0.003] | 0.083 | 0.127 |
| confidence | search_calls | 100 | -0.760 | [-1.070, -0.440] | 0.000 | 0.000 |
| confidence | pages_fetched | 100 | -1.400 | [-2.001, -0.780] | 0.000 | 0.000 |
| confidence | wasted_pages | 100 | -1.460 | [-2.020, -0.850] | 0.000 | 0.000 |
| confidence | latency_seconds | 100 | +0.166 | [+0.133, +0.200] | 0.000 | 0.000 |
| without_planner | grounded_accuracy | 95 | -0.042 | [-0.084, -0.011] | 0.128 | — |
| without_planner | status_accuracy | 95 | -0.042 | [-0.084, -0.011] | 0.128 | — |
| without_planner | verdict_accuracy | 100 | -0.040 | [-0.080, -0.010] | 0.125 | — |
| without_planner | recall_at_k | 99 | +0.010 | [-0.020, +0.041] | 0.752 | — |
| without_planner | search_calls | 100 | +0.010 | [-0.050, +0.070] | 1.000 | — |
| without_planner | pages_fetched | 100 | +0.020 | [-0.100, +0.140] | 1.000 | — |
| without_planner | wasted_pages | 100 | +0.030 | [-0.100, +0.170] | 0.780 | — |
| without_planner | latency_seconds | 100 | +0.230 | [+0.214, +0.246] | 0.000 | — |
| without_feedback | grounded_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | — |
| without_feedback | status_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | — |
| without_feedback | verdict_accuracy | 100 | +0.000 | [-0.070, +0.070] | 1.000 | — |
| without_feedback | recall_at_k | 99 | -0.075 | [-0.128, -0.021] | 0.007 | — |
| without_feedback | search_calls | 100 | -1.790 | [-1.930, -1.640] | 0.000 | — |
| without_feedback | pages_fetched | 100 | -3.540 | [-3.840, -3.230] | 0.000 | — |
| without_feedback | wasted_pages | 100 | -3.200 | [-3.540, -2.840] | 0.000 | — |
| without_feedback | latency_seconds | 100 | -0.031 | [-0.052, -0.011] | 0.005 | — |
| without_dependencies | grounded_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 100 | +0.150 | [+0.136, +0.164] | 0.000 | — |
| without_contradiction | grounded_accuracy | 95 | -0.021 | [-0.074, +0.042] | 0.725 | — |
| without_contradiction | status_accuracy | 95 | -0.021 | [-0.074, +0.042] | 0.725 | — |
| without_contradiction | verdict_accuracy | 100 | -0.020 | [-0.080, +0.030] | 0.733 | — |
| without_contradiction | recall_at_k | 99 | +0.005 | [+0.000, +0.015] | 1.000 | — |
| without_contradiction | search_calls | 100 | +0.620 | [+0.480, +0.780] | 0.000 | — |
| without_contradiction | pages_fetched | 100 | +1.240 | [+0.960, +1.560] | 0.000 | — |
| without_contradiction | wasted_pages | 100 | +1.000 | [+0.730, +1.320] | 0.000 | — |
| without_contradiction | latency_seconds | 100 | +0.189 | [+0.169, +0.212] | 0.000 | — |
| without_stopping | grounded_accuracy | 95 | -0.011 | [-0.074, +0.053] | 1.000 | — |
| without_stopping | status_accuracy | 95 | -0.011 | [-0.074, +0.053] | 1.000 | — |
| without_stopping | verdict_accuracy | 100 | -0.020 | [-0.080, +0.040] | 0.761 | — |
| without_stopping | recall_at_k | 99 | -0.025 | [-0.054, -0.005] | 0.059 | — |
| without_stopping | search_calls | 100 | -1.330 | [-1.470, -1.180] | 0.000 | — |
| without_stopping | pages_fetched | 100 | -2.640 | [-2.940, -2.340] | 0.000 | — |
| without_stopping | wasted_pages | 100 | -2.360 | [-2.660, -2.060] | 0.000 | — |
| without_stopping | latency_seconds | 100 | -0.557 | [-0.741, -0.385] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 95 | -0.042 | [-0.116, +0.032] | 0.422 | — |
| without_planner_feedback | status_accuracy | 95 | -0.042 | [-0.116, +0.032] | 0.422 | — |
| without_planner_feedback | verdict_accuracy | 100 | -0.050 | [-0.130, +0.020] | 0.305 | — |
| without_planner_feedback | recall_at_k | 99 | -0.003 | [-0.045, +0.040] | 0.960 | — |
| without_planner_feedback | search_calls | 100 | +0.260 | [+0.050, +0.460] | 0.017 | — |
| without_planner_feedback | pages_fetched | 100 | +0.480 | [+0.060, +0.880] | 0.024 | — |
| without_planner_feedback | wasted_pages | 100 | +0.560 | [+0.210, +0.930] | 0.002 | — |
| without_planner_feedback | latency_seconds | 100 | +0.224 | [+0.195, +0.256] | 0.000 | — |
| without_dependencies_contradiction | grounded_accuracy | 95 | -0.021 | [-0.074, +0.042] | 0.725 | — |
| without_dependencies_contradiction | status_accuracy | 95 | -0.021 | [-0.074, +0.042] | 0.725 | — |
| without_dependencies_contradiction | verdict_accuracy | 100 | -0.020 | [-0.080, +0.030] | 0.733 | — |
| without_dependencies_contradiction | recall_at_k | 99 | +0.005 | [+0.000, +0.015] | 1.000 | — |
| without_dependencies_contradiction | search_calls | 100 | +0.620 | [+0.480, +0.780] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 100 | +1.240 | [+0.960, +1.560] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 100 | +1.000 | [+0.730, +1.320] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 100 | +0.192 | [+0.171, +0.215] | 0.000 | — |
