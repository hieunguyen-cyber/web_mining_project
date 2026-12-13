# averitec100-gold-v4-norules

- tasks: 100
- data: runs\benchmarks\averitec100-gold
- config: configs/averitec.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 90.10814900000696
- seconds: 710.1252621000167

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.295 | 0.295 | 0.290 | 0.222 | 0.069 | 2.140 | 4.210 | 2.510 | 0.455 |
| hybrid | 0.316 | 0.316 | 0.310 | 0.240 | 0.108 | 4.000 | 7.800 | 5.720 | 0.392 |
| multiquery | 0.316 | 0.316 | 0.310 | 0.243 | 0.128 | 4.000 | 7.780 | 5.620 | 0.734 |
| storm | 0.305 | 0.305 | 0.300 | 0.233 | 0.144 | 4.000 | 7.790 | 5.730 | 0.530 |
| graphrag | 0.305 | 0.305 | 0.300 | 0.231 | 0.113 | 4.000 | 7.790 | 5.770 | 0.379 |
| confidence | 0.316 | 0.316 | 0.310 | 0.244 | 0.076 | 2.220 | 4.250 | 3.020 | 0.222 |
| without_planner | 0.316 | 0.316 | 0.310 | 0.243 | 0.064 | 2.120 | 4.170 | 2.500 | 0.223 |
| without_feedback | 0.305 | 0.305 | 0.300 | 0.233 | 0.144 | 3.950 | 7.790 | 5.730 | 0.478 |
| without_dependencies | 0.295 | 0.295 | 0.290 | 0.222 | 0.069 | 2.140 | 4.210 | 2.510 | 0.297 |
| without_contradiction | 0.274 | 0.274 | 0.270 | 0.213 | 0.059 | 1.360 | 2.650 | 1.490 | 0.244 |
| without_stopping | 0.295 | 0.295 | 0.290 | 0.222 | 0.103 | 3.430 | 6.770 | 4.800 | 1.094 |
| without_planner_feedback | 0.316 | 0.316 | 0.320 | 0.248 | 0.081 | 2.140 | 4.250 | 2.510 | 0.242 |
| without_dependencies_contradiction | 0.274 | 0.274 | 0.270 | 0.213 | 0.059 | 1.360 | 2.650 | 1.490 | 0.247 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 95 | -0.021 | [-0.095, +0.042] | 0.766 | 1.000 |
| hybrid | status_accuracy | 95 | -0.021 | [-0.095, +0.042] | 0.766 | 1.000 |
| hybrid | verdict_accuracy | 100 | -0.020 | [-0.090, +0.050] | 0.769 | 1.000 |
| hybrid | recall_at_k | 99 | -0.039 | [-0.077, +0.003] | 0.066 | 0.131 |
| hybrid | search_calls | 100 | -1.860 | [-2.040, -1.670] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.590 | [-3.980, -3.190] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.210 | [-3.600, -2.800] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.063 | [+0.032, +0.095] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.782 | 1.000 |
| multiquery | status_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.782 | 1.000 |
| multiquery | verdict_accuracy | 100 | -0.020 | [-0.090, +0.050] | 0.793 | 1.000 |
| multiquery | recall_at_k | 99 | -0.059 | [-0.103, -0.017] | 0.006 | 0.032 |
| multiquery | search_calls | 100 | -1.860 | [-2.040, -1.670] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.570 | [-3.950, -3.170] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.110 | [-3.490, -2.720] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.279 | [-0.309, -0.247] | 0.000 | 0.000 |
| storm | grounded_accuracy | 95 | -0.011 | [-0.074, +0.063] | 1.000 | 1.000 |
| storm | status_accuracy | 95 | -0.011 | [-0.074, +0.063] | 1.000 | 1.000 |
| storm | verdict_accuracy | 100 | -0.010 | [-0.080, +0.050] | 1.000 | 1.000 |
| storm | recall_at_k | 99 | -0.075 | [-0.129, -0.020] | 0.008 | 0.032 |
| storm | search_calls | 100 | -1.860 | [-2.040, -1.670] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.580 | [-3.960, -3.180] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.220 | [-3.600, -2.820] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.075 | [-0.105, -0.042] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 95 | -0.011 | [-0.084, +0.074] | 1.000 | 1.000 |
| graphrag | status_accuracy | 95 | -0.011 | [-0.084, +0.074] | 1.000 | 1.000 |
| graphrag | verdict_accuracy | 100 | -0.010 | [-0.090, +0.070] | 1.000 | 1.000 |
| graphrag | recall_at_k | 99 | -0.044 | [-0.084, -0.002] | 0.041 | 0.124 |
| graphrag | search_calls | 100 | -1.860 | [-2.040, -1.670] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.580 | [-3.980, -3.180] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.260 | [-3.660, -2.850] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.076 | [+0.045, +0.109] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.770 | 1.000 |
| confidence | status_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.770 | 1.000 |
| confidence | verdict_accuracy | 100 | -0.020 | [-0.090, +0.040] | 0.767 | 1.000 |
| confidence | recall_at_k | 99 | -0.007 | [-0.040, +0.027] | 0.781 | 0.781 |
| confidence | search_calls | 100 | -0.080 | [-0.400, +0.250] | 0.679 | 0.679 |
| confidence | pages_fetched | 100 | -0.040 | [-0.660, +0.580] | 0.951 | 0.951 |
| confidence | wasted_pages | 100 | -0.510 | [-1.050, +0.040] | 0.081 | 0.081 |
| confidence | latency_seconds | 100 | +0.232 | [+0.198, +0.269] | 0.000 | 0.000 |
| without_planner | grounded_accuracy | 95 | -0.021 | [-0.074, +0.032] | 0.687 | — |
| without_planner | status_accuracy | 95 | -0.021 | [-0.074, +0.032] | 0.687 | — |
| without_planner | verdict_accuracy | 100 | -0.020 | [-0.070, +0.030] | 0.683 | — |
| without_planner | recall_at_k | 99 | +0.005 | [-0.015, +0.030] | 1.000 | — |
| without_planner | search_calls | 100 | +0.020 | [-0.110, +0.130] | 0.871 | — |
| without_planner | pages_fetched | 100 | +0.040 | [-0.220, +0.260] | 0.871 | — |
| without_planner | wasted_pages | 100 | +0.010 | [-0.170, +0.180] | 1.000 | — |
| without_planner | latency_seconds | 100 | +0.232 | [+0.209, +0.256] | 0.000 | — |
| without_feedback | grounded_accuracy | 95 | -0.011 | [-0.074, +0.063] | 1.000 | — |
| without_feedback | status_accuracy | 95 | -0.011 | [-0.074, +0.063] | 1.000 | — |
| without_feedback | verdict_accuracy | 100 | -0.010 | [-0.080, +0.050] | 1.000 | — |
| without_feedback | recall_at_k | 99 | -0.075 | [-0.129, -0.020] | 0.008 | — |
| without_feedback | search_calls | 100 | -1.810 | [-2.000, -1.610] | 0.000 | — |
| without_feedback | pages_fetched | 100 | -3.580 | [-3.960, -3.180] | 0.000 | — |
| without_feedback | wasted_pages | 100 | -3.220 | [-3.600, -2.820] | 0.000 | — |
| without_feedback | latency_seconds | 100 | -0.023 | [-0.052, +0.008] | 0.125 | — |
| without_dependencies | grounded_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 100 | +0.158 | [+0.140, +0.178] | 0.000 | — |
| without_contradiction | grounded_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.718 | — |
| without_contradiction | status_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.718 | — |
| without_contradiction | verdict_accuracy | 100 | +0.020 | [-0.030, +0.070] | 0.714 | — |
| without_contradiction | recall_at_k | 99 | +0.010 | [+0.000, +0.025] | 0.502 | — |
| without_contradiction | search_calls | 100 | +0.780 | [+0.590, +0.980] | 0.000 | — |
| without_contradiction | pages_fetched | 100 | +1.560 | [+1.180, +1.960] | 0.000 | — |
| without_contradiction | wasted_pages | 100 | +1.020 | [+0.730, +1.330] | 0.000 | — |
| without_contradiction | latency_seconds | 100 | +0.211 | [+0.184, +0.243] | 0.000 | — |
| without_stopping | grounded_accuracy | 95 | +0.000 | [-0.053, +0.053] | 1.000 | — |
| without_stopping | status_accuracy | 95 | +0.000 | [-0.053, +0.053] | 1.000 | — |
| without_stopping | verdict_accuracy | 100 | +0.000 | [-0.050, +0.050] | 1.000 | — |
| without_stopping | recall_at_k | 99 | -0.034 | [-0.069, -0.008] | 0.070 | — |
| without_stopping | search_calls | 100 | -1.290 | [-1.470, -1.120] | 0.000 | — |
| without_stopping | pages_fetched | 100 | -2.560 | [-2.920, -2.220] | 0.000 | — |
| without_stopping | wasted_pages | 100 | -2.290 | [-2.660, -1.920] | 0.000 | — |
| without_stopping | latency_seconds | 100 | -0.640 | [-0.846, -0.440] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 95 | -0.021 | [-0.105, +0.063] | 0.804 | — |
| without_planner_feedback | status_accuracy | 95 | -0.021 | [-0.105, +0.063] | 0.804 | — |
| without_planner_feedback | verdict_accuracy | 100 | -0.030 | [-0.110, +0.050] | 0.628 | — |
| without_planner_feedback | recall_at_k | 99 | -0.012 | [-0.054, +0.034] | 0.670 | — |
| without_planner_feedback | search_calls | 100 | +0.000 | [-0.240, +0.220] | 1.000 | — |
| without_planner_feedback | pages_fetched | 100 | -0.040 | [-0.500, +0.400] | 0.930 | — |
| without_planner_feedback | wasted_pages | 100 | +0.000 | [-0.400, +0.370] | 1.000 | — |
| without_planner_feedback | latency_seconds | 100 | +0.213 | [+0.178, +0.249] | 0.000 | — |
| without_dependencies_contradiction | grounded_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.718 | — |
| without_dependencies_contradiction | status_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.718 | — |
| without_dependencies_contradiction | verdict_accuracy | 100 | +0.020 | [-0.030, +0.070] | 0.714 | — |
| without_dependencies_contradiction | recall_at_k | 99 | +0.010 | [+0.000, +0.025] | 0.502 | — |
| without_dependencies_contradiction | search_calls | 100 | +0.780 | [+0.590, +0.980] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 100 | +1.560 | [+1.180, +1.960] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 100 | +1.020 | [+0.730, +1.330] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 100 | +0.207 | [+0.177, +0.240] | 0.000 | — |
