# averitec100-gold-v4

- tasks: 100
- data: runs\benchmarks\averitec100-gold
- config: configs/averitec-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 90.22368930000812
- seconds: 708.5700882000092

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.295 | 0.295 | 0.280 | 0.208 | 0.079 | 2.210 | 4.350 | 2.930 | 0.469 |
| hybrid | 0.284 | 0.284 | 0.270 | 0.199 | 0.108 | 4.000 | 7.800 | 6.020 | 0.396 |
| multiquery | 0.295 | 0.295 | 0.280 | 0.212 | 0.128 | 4.000 | 7.780 | 5.990 | 0.742 |
| storm | 0.284 | 0.284 | 0.270 | 0.197 | 0.144 | 4.000 | 7.790 | 6.040 | 0.538 |
| graphrag | 0.284 | 0.284 | 0.270 | 0.197 | 0.113 | 4.000 | 7.790 | 6.050 | 0.378 |
| confidence | 0.316 | 0.316 | 0.300 | 0.228 | 0.091 | 2.540 | 4.890 | 3.820 | 0.253 |
| without_planner | 0.305 | 0.305 | 0.290 | 0.218 | 0.069 | 2.160 | 4.250 | 2.840 | 0.228 |
| without_feedback | 0.284 | 0.284 | 0.270 | 0.197 | 0.144 | 3.950 | 7.790 | 6.040 | 0.485 |
| without_dependencies | 0.295 | 0.295 | 0.280 | 0.208 | 0.079 | 2.210 | 4.350 | 2.930 | 0.303 |
| without_contradiction | 0.305 | 0.305 | 0.290 | 0.220 | 0.069 | 1.460 | 2.850 | 1.860 | 0.257 |
| without_stopping | 0.274 | 0.274 | 0.270 | 0.206 | 0.103 | 3.470 | 6.850 | 5.210 | 0.996 |
| without_planner_feedback | 0.295 | 0.295 | 0.290 | 0.217 | 0.071 | 1.930 | 3.830 | 2.380 | 0.222 |
| without_dependencies_contradiction | 0.305 | 0.305 | 0.290 | 0.220 | 0.069 | 1.460 | 2.850 | 1.860 | 0.255 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 95 | +0.011 | [-0.053, +0.084] | 1.000 | 1.000 |
| hybrid | status_accuracy | 95 | +0.011 | [-0.053, +0.084] | 1.000 | 1.000 |
| hybrid | verdict_accuracy | 100 | +0.010 | [-0.050, +0.080] | 1.000 | 1.000 |
| hybrid | recall_at_k | 99 | -0.029 | [-0.066, +0.008] | 0.128 | 0.256 |
| hybrid | search_calls | 100 | -1.790 | [-1.950, -1.620] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.450 | [-3.790, -3.090] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.090 | [-3.460, -2.720] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.073 | [+0.046, +0.101] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| multiquery | status_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| multiquery | verdict_accuracy | 100 | +0.000 | [-0.060, +0.060] | 1.000 | 1.000 |
| multiquery | recall_at_k | 99 | -0.049 | [-0.089, -0.008] | 0.017 | 0.070 |
| multiquery | search_calls | 100 | -1.790 | [-1.950, -1.620] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.430 | [-3.770, -3.070] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.060 | [-3.430, -2.700] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.273 | [-0.300, -0.246] | 0.000 | 0.000 |
| storm | grounded_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | 1.000 |
| storm | status_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | 1.000 |
| storm | verdict_accuracy | 100 | +0.010 | [-0.050, +0.070] | 1.000 | 1.000 |
| storm | recall_at_k | 99 | -0.065 | [-0.115, -0.013] | 0.014 | 0.070 |
| storm | search_calls | 100 | -1.790 | [-1.950, -1.620] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.440 | [-3.780, -3.080] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.110 | [-3.480, -2.740] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.070 | [-0.097, -0.042] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 95 | +0.011 | [-0.053, +0.084] | 1.000 | 1.000 |
| graphrag | status_accuracy | 95 | +0.011 | [-0.053, +0.084] | 1.000 | 1.000 |
| graphrag | verdict_accuracy | 100 | +0.010 | [-0.060, +0.080] | 1.000 | 1.000 |
| graphrag | recall_at_k | 99 | -0.034 | [-0.071, +0.003] | 0.080 | 0.240 |
| graphrag | search_calls | 100 | -1.790 | [-1.950, -1.620] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.440 | [-3.780, -3.080] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.120 | [-3.500, -2.740] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.091 | [+0.064, +0.118] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.771 | 1.000 |
| confidence | status_accuracy | 95 | -0.021 | [-0.095, +0.053] | 0.771 | 1.000 |
| confidence | verdict_accuracy | 100 | -0.020 | [-0.090, +0.040] | 0.771 | 1.000 |
| confidence | recall_at_k | 99 | -0.012 | [-0.045, +0.025] | 0.590 | 0.590 |
| confidence | search_calls | 100 | -0.330 | [-0.660, +0.010] | 0.065 | 0.065 |
| confidence | pages_fetched | 100 | -0.540 | [-1.180, +0.120] | 0.129 | 0.129 |
| confidence | wasted_pages | 100 | -0.890 | [-1.460, -0.290] | 0.004 | 0.004 |
| confidence | latency_seconds | 100 | +0.216 | [+0.181, +0.252] | 0.000 | 0.000 |
| without_planner | grounded_accuracy | 95 | -0.011 | [-0.042, +0.021] | 1.000 | — |
| without_planner | status_accuracy | 95 | -0.011 | [-0.042, +0.021] | 1.000 | — |
| without_planner | verdict_accuracy | 100 | -0.010 | [-0.050, +0.020] | 1.000 | — |
| without_planner | recall_at_k | 99 | +0.010 | [-0.010, +0.035] | 0.756 | — |
| without_planner | search_calls | 100 | +0.050 | [-0.040, +0.130] | 0.359 | — |
| without_planner | pages_fetched | 100 | +0.100 | [-0.080, +0.260] | 0.359 | — |
| without_planner | wasted_pages | 100 | +0.090 | [-0.060, +0.230] | 0.286 | — |
| without_planner | latency_seconds | 100 | +0.241 | [+0.221, +0.261] | 0.000 | — |
| without_feedback | grounded_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | — |
| without_feedback | status_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | — |
| without_feedback | verdict_accuracy | 100 | +0.010 | [-0.050, +0.070] | 1.000 | — |
| without_feedback | recall_at_k | 99 | -0.065 | [-0.115, -0.013] | 0.014 | — |
| without_feedback | search_calls | 100 | -1.740 | [-1.910, -1.560] | 0.000 | — |
| without_feedback | pages_fetched | 100 | -3.440 | [-3.780, -3.080] | 0.000 | — |
| without_feedback | wasted_pages | 100 | -3.110 | [-3.480, -2.740] | 0.000 | — |
| without_feedback | latency_seconds | 100 | -0.017 | [-0.043, +0.009] | 0.241 | — |
| without_dependencies | grounded_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 100 | +0.166 | [+0.149, +0.184] | 0.000 | — |
| without_contradiction | grounded_accuracy | 95 | -0.011 | [-0.063, +0.032] | 1.000 | — |
| without_contradiction | status_accuracy | 95 | -0.011 | [-0.063, +0.032] | 1.000 | — |
| without_contradiction | verdict_accuracy | 100 | -0.010 | [-0.060, +0.030] | 1.000 | — |
| without_contradiction | recall_at_k | 99 | +0.010 | [+0.000, +0.025] | 0.502 | — |
| without_contradiction | search_calls | 100 | +0.750 | [+0.570, +0.940] | 0.000 | — |
| without_contradiction | pages_fetched | 100 | +1.500 | [+1.140, +1.880] | 0.000 | — |
| without_contradiction | wasted_pages | 100 | +1.070 | [+0.780, +1.400] | 0.000 | — |
| without_contradiction | latency_seconds | 100 | +0.212 | [+0.186, +0.239] | 0.000 | — |
| without_stopping | grounded_accuracy | 95 | +0.021 | [-0.021, +0.074] | 0.693 | — |
| without_stopping | status_accuracy | 95 | +0.021 | [-0.021, +0.074] | 0.693 | — |
| without_stopping | verdict_accuracy | 100 | +0.010 | [-0.040, +0.060] | 1.000 | — |
| without_stopping | recall_at_k | 99 | -0.024 | [-0.051, -0.003] | 0.136 | — |
| without_stopping | search_calls | 100 | -1.260 | [-1.410, -1.110] | 0.000 | — |
| without_stopping | pages_fetched | 100 | -2.500 | [-2.800, -2.200] | 0.000 | — |
| without_stopping | wasted_pages | 100 | -2.280 | [-2.610, -1.940] | 0.000 | — |
| without_stopping | latency_seconds | 100 | -0.527 | [-0.711, -0.357] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 95 | +0.000 | [-0.063, +0.074] | 1.000 | — |
| without_planner_feedback | status_accuracy | 95 | +0.000 | [-0.063, +0.074] | 1.000 | — |
| without_planner_feedback | verdict_accuracy | 100 | -0.010 | [-0.080, +0.060] | 1.000 | — |
| without_planner_feedback | recall_at_k | 99 | +0.008 | [-0.034, +0.054] | 0.742 | — |
| without_planner_feedback | search_calls | 100 | +0.280 | [+0.050, +0.500] | 0.021 | — |
| without_planner_feedback | pages_fetched | 100 | +0.520 | [+0.060, +0.980] | 0.032 | — |
| without_planner_feedback | wasted_pages | 100 | +0.550 | [+0.150, +0.920] | 0.007 | — |
| without_planner_feedback | latency_seconds | 100 | +0.247 | [+0.212, +0.282] | 0.000 | — |
| without_dependencies_contradiction | grounded_accuracy | 95 | -0.011 | [-0.063, +0.032] | 1.000 | — |
| without_dependencies_contradiction | status_accuracy | 95 | -0.011 | [-0.063, +0.032] | 1.000 | — |
| without_dependencies_contradiction | verdict_accuracy | 100 | -0.010 | [-0.060, +0.030] | 1.000 | — |
| without_dependencies_contradiction | recall_at_k | 99 | +0.010 | [+0.000, +0.025] | 0.502 | — |
| without_dependencies_contradiction | search_calls | 100 | +0.750 | [+0.570, +0.940] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 100 | +1.500 | [+1.140, +1.880] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 100 | +1.070 | [+0.780, +1.400] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 100 | +0.214 | [+0.187, +0.242] | 0.000 | — |
