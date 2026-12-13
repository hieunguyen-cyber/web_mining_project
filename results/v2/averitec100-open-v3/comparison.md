# averitec100-open-v3

- tasks: 100
- data: runs\benchmarks\averitec100-open
- config: configs/averitec-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 89.22948879998876
- seconds: 714.0707030999765

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.263 | 0.263 | 0.250 | 0.182 | 0.019 | 2.120 | 4.170 | 3.040 | 0.445 |
| hybrid | 0.263 | 0.263 | 0.250 | 0.179 | 0.027 | 4.000 | 7.800 | 6.280 | 0.394 |
| multiquery | 0.274 | 0.274 | 0.260 | 0.187 | 0.027 | 4.000 | 7.780 | 6.350 | 0.753 |
| storm | 0.263 | 0.263 | 0.260 | 0.188 | 0.022 | 4.000 | 7.790 | 6.330 | 0.552 |
| graphrag | 0.263 | 0.263 | 0.250 | 0.175 | 0.027 | 4.000 | 7.790 | 6.300 | 0.381 |
| confidence | 0.263 | 0.263 | 0.250 | 0.182 | 0.022 | 2.900 | 5.610 | 4.550 | 0.285 |
| without_planner | 0.316 | 0.316 | 0.300 | 0.211 | 0.013 | 2.130 | 4.190 | 3.090 | 0.224 |
| without_feedback | 0.263 | 0.263 | 0.260 | 0.188 | 0.022 | 3.930 | 7.750 | 6.290 | 0.485 |
| without_dependencies | 0.263 | 0.263 | 0.250 | 0.182 | 0.019 | 2.120 | 4.170 | 3.040 | 0.301 |
| without_contradiction | 0.295 | 0.295 | 0.280 | 0.209 | 0.013 | 1.510 | 2.950 | 2.070 | 0.267 |
| without_stopping | 0.274 | 0.274 | 0.270 | 0.202 | 0.024 | 3.460 | 6.820 | 5.430 | 1.003 |
| without_planner_feedback | 0.305 | 0.305 | 0.300 | 0.208 | 0.027 | 1.840 | 3.650 | 2.470 | 0.218 |
| without_dependencies_contradiction | 0.295 | 0.295 | 0.280 | 0.209 | 0.013 | 1.510 | 2.950 | 2.070 | 0.261 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 95 | +0.000 | [-0.063, +0.053] | 1.000 | 1.000 |
| hybrid | status_accuracy | 95 | +0.000 | [-0.063, +0.053] | 1.000 | 1.000 |
| hybrid | verdict_accuracy | 100 | +0.000 | [-0.060, +0.050] | 1.000 | 1.000 |
| hybrid | recall_at_k | 99 | -0.008 | [-0.022, +0.000] | 0.490 | 1.000 |
| hybrid | search_calls | 100 | -1.880 | [-2.020, -1.740] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.630 | [-3.930, -3.320] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.240 | [-3.580, -2.900] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.052 | [+0.030, +0.075] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 95 | -0.011 | [-0.063, +0.042] | 1.000 | 1.000 |
| multiquery | status_accuracy | 95 | -0.011 | [-0.063, +0.042] | 1.000 | 1.000 |
| multiquery | verdict_accuracy | 100 | -0.010 | [-0.060, +0.040] | 1.000 | 1.000 |
| multiquery | recall_at_k | 99 | -0.008 | [-0.022, +0.000] | 0.490 | 1.000 |
| multiquery | search_calls | 100 | -1.880 | [-2.020, -1.740] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.610 | [-3.910, -3.300] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.310 | [-3.640, -2.980] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.308 | [-0.331, -0.283] | 0.000 | 0.000 |
| storm | grounded_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| storm | status_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| storm | verdict_accuracy | 100 | -0.010 | [-0.080, +0.050] | 1.000 | 1.000 |
| storm | recall_at_k | 99 | -0.003 | [-0.019, +0.012] | 1.000 | 1.000 |
| storm | search_calls | 100 | -1.880 | [-2.020, -1.740] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.620 | [-3.920, -3.310] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.290 | [-3.640, -2.930] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.107 | [-0.133, -0.080] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 95 | +0.000 | [-0.063, +0.053] | 1.000 | 1.000 |
| graphrag | status_accuracy | 95 | +0.000 | [-0.063, +0.053] | 1.000 | 1.000 |
| graphrag | verdict_accuracy | 100 | +0.000 | [-0.050, +0.050] | 1.000 | 1.000 |
| graphrag | recall_at_k | 99 | -0.008 | [-0.022, +0.000] | 0.490 | 1.000 |
| graphrag | search_calls | 100 | -1.880 | [-2.020, -1.740] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.620 | [-3.920, -3.300] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.260 | [-3.610, -2.910] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.064 | [+0.043, +0.088] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| confidence | status_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| confidence | verdict_accuracy | 100 | +0.000 | [-0.060, +0.060] | 1.000 | 1.000 |
| confidence | recall_at_k | 99 | -0.003 | [-0.019, +0.012] | 1.000 | 1.000 |
| confidence | search_calls | 100 | -0.780 | [-1.100, -0.450] | 0.000 | 0.000 |
| confidence | pages_fetched | 100 | -1.440 | [-2.060, -0.820] | 0.000 | 0.000 |
| confidence | wasted_pages | 100 | -1.510 | [-2.110, -0.890] | 0.000 | 0.000 |
| confidence | latency_seconds | 100 | +0.160 | [+0.126, +0.195] | 0.000 | 0.000 |
| without_planner | grounded_accuracy | 95 | -0.053 | [-0.105, -0.011] | 0.064 | — |
| without_planner | status_accuracy | 95 | -0.053 | [-0.105, -0.011] | 0.064 | — |
| without_planner | verdict_accuracy | 100 | -0.050 | [-0.100, -0.010] | 0.066 | — |
| without_planner | recall_at_k | 99 | +0.005 | [+0.000, +0.015] | 1.000 | — |
| without_planner | search_calls | 100 | -0.010 | [-0.060, +0.040] | 1.000 | — |
| without_planner | pages_fetched | 100 | -0.020 | [-0.120, +0.080] | 1.000 | — |
| without_planner | wasted_pages | 100 | -0.050 | [-0.180, +0.070] | 0.545 | — |
| without_planner | latency_seconds | 100 | +0.222 | [+0.206, +0.237] | 0.000 | — |
| without_feedback | grounded_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | — |
| without_feedback | status_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | — |
| without_feedback | verdict_accuracy | 100 | -0.010 | [-0.080, +0.050] | 1.000 | — |
| without_feedback | recall_at_k | 99 | -0.003 | [-0.019, +0.012] | 1.000 | — |
| without_feedback | search_calls | 100 | -1.810 | [-1.960, -1.660] | 0.000 | — |
| without_feedback | pages_fetched | 100 | -3.580 | [-3.890, -3.270] | 0.000 | — |
| without_feedback | wasted_pages | 100 | -3.250 | [-3.600, -2.880] | 0.000 | — |
| without_feedback | latency_seconds | 100 | -0.040 | [-0.062, -0.016] | 0.001 | — |
| without_dependencies | grounded_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 100 | +0.144 | [+0.131, +0.159] | 0.000 | — |
| without_contradiction | grounded_accuracy | 95 | -0.032 | [-0.084, +0.021] | 0.460 | — |
| without_contradiction | status_accuracy | 95 | -0.032 | [-0.084, +0.021] | 0.460 | — |
| without_contradiction | verdict_accuracy | 100 | -0.030 | [-0.080, +0.020] | 0.451 | — |
| without_contradiction | recall_at_k | 99 | +0.005 | [+0.000, +0.015] | 1.000 | — |
| without_contradiction | search_calls | 100 | +0.610 | [+0.460, +0.770] | 0.000 | — |
| without_contradiction | pages_fetched | 100 | +1.220 | [+0.920, +1.540] | 0.000 | — |
| without_contradiction | wasted_pages | 100 | +0.970 | [+0.700, +1.290] | 0.000 | — |
| without_contradiction | latency_seconds | 100 | +0.178 | [+0.157, +0.202] | 0.000 | — |
| without_stopping | grounded_accuracy | 95 | -0.011 | [-0.063, +0.042] | 1.000 | — |
| without_stopping | status_accuracy | 95 | -0.011 | [-0.063, +0.042] | 1.000 | — |
| without_stopping | verdict_accuracy | 100 | -0.020 | [-0.080, +0.030] | 0.730 | — |
| without_stopping | recall_at_k | 99 | -0.005 | [-0.015, +0.000] | 1.000 | — |
| without_stopping | search_calls | 100 | -1.340 | [-1.490, -1.190] | 0.000 | — |
| without_stopping | pages_fetched | 100 | -2.650 | [-2.950, -2.340] | 0.000 | — |
| without_stopping | wasted_pages | 100 | -2.390 | [-2.690, -2.080] | 0.000 | — |
| without_stopping | latency_seconds | 100 | -0.558 | [-0.731, -0.398] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 95 | -0.042 | [-0.116, +0.021] | 0.383 | — |
| without_planner_feedback | status_accuracy | 95 | -0.042 | [-0.116, +0.021] | 0.383 | — |
| without_planner_feedback | verdict_accuracy | 100 | -0.050 | [-0.120, +0.010] | 0.266 | — |
| without_planner_feedback | recall_at_k | 99 | -0.008 | [-0.022, +0.000] | 0.490 | — |
| without_planner_feedback | search_calls | 100 | +0.280 | [+0.070, +0.490] | 0.010 | — |
| without_planner_feedback | pages_fetched | 100 | +0.520 | [+0.100, +0.940] | 0.017 | — |
| without_planner_feedback | wasted_pages | 100 | +0.570 | [+0.220, +0.940] | 0.002 | — |
| without_planner_feedback | latency_seconds | 100 | +0.228 | [+0.199, +0.258] | 0.000 | — |
| without_dependencies_contradiction | grounded_accuracy | 95 | -0.032 | [-0.084, +0.021] | 0.460 | — |
| without_dependencies_contradiction | status_accuracy | 95 | -0.032 | [-0.084, +0.021] | 0.460 | — |
| without_dependencies_contradiction | verdict_accuracy | 100 | -0.030 | [-0.080, +0.020] | 0.451 | — |
| without_dependencies_contradiction | recall_at_k | 99 | +0.005 | [+0.000, +0.015] | 1.000 | — |
| without_dependencies_contradiction | search_calls | 100 | +0.610 | [+0.460, +0.770] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 100 | +1.220 | [+0.920, +1.540] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 100 | +0.970 | [+0.700, +1.290] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 100 | +0.185 | [+0.164, +0.207] | 0.000 | — |
