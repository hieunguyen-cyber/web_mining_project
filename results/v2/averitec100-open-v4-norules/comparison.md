# averitec100-open-v4-norules

- tasks: 100
- data: runs\benchmarks\averitec100-open
- config: configs/averitec.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 87.11943489999976
- seconds: 698.2932510000246

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.295 | 0.295 | 0.290 | 0.222 | 0.024 | 2.110 | 4.150 | 2.480 | 0.441 |
| hybrid | 0.316 | 0.316 | 0.310 | 0.240 | 0.027 | 4.000 | 7.800 | 5.690 | 0.383 |
| multiquery | 0.316 | 0.316 | 0.310 | 0.243 | 0.027 | 4.000 | 7.780 | 5.640 | 0.731 |
| storm | 0.316 | 0.316 | 0.310 | 0.241 | 0.022 | 4.000 | 7.790 | 5.690 | 0.529 |
| graphrag | 0.316 | 0.316 | 0.310 | 0.239 | 0.027 | 4.000 | 7.790 | 5.760 | 0.370 |
| confidence | 0.316 | 0.316 | 0.310 | 0.244 | 0.019 | 2.280 | 4.370 | 3.160 | 0.223 |
| without_planner | 0.316 | 0.316 | 0.310 | 0.244 | 0.024 | 2.100 | 4.130 | 2.540 | 0.217 |
| without_feedback | 0.316 | 0.316 | 0.310 | 0.241 | 0.022 | 3.950 | 7.790 | 5.690 | 0.476 |
| without_dependencies | 0.295 | 0.295 | 0.290 | 0.222 | 0.024 | 2.110 | 4.150 | 2.480 | 0.291 |
| without_contradiction | 0.263 | 0.263 | 0.260 | 0.206 | 0.013 | 1.360 | 2.650 | 1.510 | 0.246 |
| without_stopping | 0.305 | 0.305 | 0.300 | 0.234 | 0.024 | 3.430 | 6.770 | 4.810 | 1.069 |
| without_planner_feedback | 0.305 | 0.305 | 0.310 | 0.241 | 0.027 | 2.110 | 4.190 | 2.480 | 0.239 |
| without_dependencies_contradiction | 0.263 | 0.263 | 0.260 | 0.206 | 0.013 | 1.360 | 2.650 | 1.510 | 0.239 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 95 | -0.021 | [-0.095, +0.042] | 0.766 | 1.000 |
| hybrid | status_accuracy | 95 | -0.021 | [-0.095, +0.042] | 0.766 | 1.000 |
| hybrid | verdict_accuracy | 100 | -0.020 | [-0.090, +0.050] | 0.769 | 1.000 |
| hybrid | recall_at_k | 99 | -0.003 | [-0.010, +0.000] | 1.000 | 1.000 |
| hybrid | search_calls | 100 | -1.890 | [-2.070, -1.700] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.650 | [-4.040, -3.250] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.210 | [-3.610, -2.800] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.058 | [+0.029, +0.088] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.782 | 1.000 |
| multiquery | status_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.782 | 1.000 |
| multiquery | verdict_accuracy | 100 | -0.020 | [-0.090, +0.050] | 0.793 | 1.000 |
| multiquery | recall_at_k | 99 | -0.003 | [-0.010, +0.000] | 1.000 | 1.000 |
| multiquery | search_calls | 100 | -1.890 | [-2.070, -1.700] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.630 | [-4.010, -3.230] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.160 | [-3.530, -2.770] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.290 | [-0.319, -0.259] | 0.000 | 0.000 |
| storm | grounded_accuracy | 95 | -0.021 | [-0.084, +0.042] | 0.753 | 1.000 |
| storm | status_accuracy | 95 | -0.021 | [-0.084, +0.042] | 0.753 | 1.000 |
| storm | verdict_accuracy | 100 | -0.020 | [-0.080, +0.040] | 0.752 | 1.000 |
| storm | recall_at_k | 99 | +0.002 | [-0.010, +0.015] | 1.000 | 1.000 |
| storm | search_calls | 100 | -1.890 | [-2.070, -1.700] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.640 | [-4.020, -3.240] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.210 | [-3.580, -2.820] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.088 | [-0.119, -0.056] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.779 | 1.000 |
| graphrag | status_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.779 | 1.000 |
| graphrag | verdict_accuracy | 100 | -0.020 | [-0.090, +0.050] | 0.790 | 1.000 |
| graphrag | recall_at_k | 99 | -0.003 | [-0.010, +0.000] | 1.000 | 1.000 |
| graphrag | search_calls | 100 | -1.890 | [-2.070, -1.700] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.640 | [-4.040, -3.240] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.280 | [-3.680, -2.870] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.071 | [+0.041, +0.102] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.770 | 1.000 |
| confidence | status_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.770 | 1.000 |
| confidence | verdict_accuracy | 100 | -0.020 | [-0.090, +0.040] | 0.767 | 1.000 |
| confidence | recall_at_k | 99 | +0.005 | [+0.000, +0.015] | 1.000 | 1.000 |
| confidence | search_calls | 100 | -0.170 | [-0.480, +0.170] | 0.346 | 0.346 |
| confidence | pages_fetched | 100 | -0.220 | [-0.860, +0.420] | 0.547 | 0.547 |
| confidence | wasted_pages | 100 | -0.680 | [-1.230, -0.120] | 0.018 | 0.018 |
| confidence | latency_seconds | 100 | +0.218 | [+0.183, +0.254] | 0.000 | 0.000 |
| without_planner | grounded_accuracy | 95 | -0.021 | [-0.084, +0.042] | 0.722 | — |
| without_planner | status_accuracy | 95 | -0.021 | [-0.084, +0.042] | 0.722 | — |
| without_planner | verdict_accuracy | 100 | -0.020 | [-0.070, +0.030] | 0.723 | — |
| without_planner | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner | search_calls | 100 | +0.010 | [-0.120, +0.130] | 1.000 | — |
| without_planner | pages_fetched | 100 | +0.020 | [-0.240, +0.260] | 1.000 | — |
| without_planner | wasted_pages | 100 | -0.060 | [-0.260, +0.130] | 0.608 | — |
| without_planner | latency_seconds | 100 | +0.224 | [+0.201, +0.248] | 0.000 | — |
| without_feedback | grounded_accuracy | 95 | -0.021 | [-0.084, +0.042] | 0.753 | — |
| without_feedback | status_accuracy | 95 | -0.021 | [-0.084, +0.042] | 0.753 | — |
| without_feedback | verdict_accuracy | 100 | -0.020 | [-0.080, +0.040] | 0.752 | — |
| without_feedback | recall_at_k | 99 | +0.002 | [-0.010, +0.015] | 1.000 | — |
| without_feedback | search_calls | 100 | -1.840 | [-2.030, -1.650] | 0.000 | — |
| without_feedback | pages_fetched | 100 | -3.640 | [-4.020, -3.240] | 0.000 | — |
| without_feedback | wasted_pages | 100 | -3.210 | [-3.580, -2.820] | 0.000 | — |
| without_feedback | latency_seconds | 100 | -0.035 | [-0.064, -0.005] | 0.019 | — |
| without_dependencies | grounded_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 100 | +0.150 | [+0.133, +0.167] | 0.000 | — |
| without_contradiction | grounded_accuracy | 95 | +0.032 | [-0.021, +0.084] | 0.452 | — |
| without_contradiction | status_accuracy | 95 | +0.032 | [-0.021, +0.084] | 0.452 | — |
| without_contradiction | verdict_accuracy | 100 | +0.030 | [-0.020, +0.080] | 0.449 | — |
| without_contradiction | recall_at_k | 99 | +0.010 | [+0.000, +0.025] | 0.502 | — |
| without_contradiction | search_calls | 100 | +0.750 | [+0.560, +0.940] | 0.000 | — |
| without_contradiction | pages_fetched | 100 | +1.500 | [+1.120, +1.880] | 0.000 | — |
| without_contradiction | wasted_pages | 100 | +0.970 | [+0.690, +1.270] | 0.000 | — |
| without_contradiction | latency_seconds | 100 | +0.195 | [+0.167, +0.225] | 0.000 | — |
| without_stopping | grounded_accuracy | 95 | -0.011 | [-0.063, +0.042] | 1.000 | — |
| without_stopping | status_accuracy | 95 | -0.011 | [-0.063, +0.042] | 1.000 | — |
| without_stopping | verdict_accuracy | 100 | -0.010 | [-0.060, +0.040] | 1.000 | — |
| without_stopping | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | search_calls | 100 | -1.320 | [-1.500, -1.140] | 0.000 | — |
| without_stopping | pages_fetched | 100 | -2.620 | [-2.981, -2.280] | 0.000 | — |
| without_stopping | wasted_pages | 100 | -2.330 | [-2.700, -1.960] | 0.000 | — |
| without_stopping | latency_seconds | 100 | -0.628 | [-0.826, -0.426] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 95 | -0.011 | [-0.095, +0.063] | 1.000 | — |
| without_planner_feedback | status_accuracy | 95 | -0.011 | [-0.095, +0.063] | 1.000 | — |
| without_planner_feedback | verdict_accuracy | 100 | -0.020 | [-0.100, +0.060] | 0.806 | — |
| without_planner_feedback | recall_at_k | 99 | -0.003 | [-0.010, +0.000] | 1.000 | — |
| without_planner_feedback | search_calls | 100 | +0.000 | [-0.220, +0.220] | 1.000 | — |
| without_planner_feedback | pages_fetched | 100 | -0.040 | [-0.500, +0.400] | 0.935 | — |
| without_planner_feedback | wasted_pages | 100 | +0.000 | [-0.390, +0.370] | 1.000 | — |
| without_planner_feedback | latency_seconds | 100 | +0.202 | [+0.169, +0.236] | 0.000 | — |
| without_dependencies_contradiction | grounded_accuracy | 95 | +0.032 | [-0.021, +0.084] | 0.452 | — |
| without_dependencies_contradiction | status_accuracy | 95 | +0.032 | [-0.021, +0.084] | 0.452 | — |
| without_dependencies_contradiction | verdict_accuracy | 100 | +0.030 | [-0.020, +0.080] | 0.449 | — |
| without_dependencies_contradiction | recall_at_k | 99 | +0.010 | [+0.000, +0.025] | 0.502 | — |
| without_dependencies_contradiction | search_calls | 100 | +0.750 | [+0.560, +0.940] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 100 | +1.500 | [+1.120, +1.880] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 100 | +0.970 | [+0.690, +1.270] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 100 | +0.202 | [+0.174, +0.232] | 0.000 | — |
