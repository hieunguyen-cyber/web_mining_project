# averitec100-open-v4

- tasks: 100
- data: runs\benchmarks\averitec100-open
- config: configs/averitec-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 87.35044320000452
- seconds: 693.9578863999923

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.295 | 0.295 | 0.280 | 0.208 | 0.024 | 2.160 | 4.250 | 2.850 | 0.448 |
| hybrid | 0.274 | 0.274 | 0.260 | 0.190 | 0.027 | 4.000 | 7.800 | 6.030 | 0.384 |
| multiquery | 0.274 | 0.274 | 0.260 | 0.196 | 0.027 | 4.000 | 7.780 | 6.030 | 0.732 |
| storm | 0.274 | 0.274 | 0.260 | 0.187 | 0.022 | 4.000 | 7.790 | 6.070 | 0.528 |
| graphrag | 0.284 | 0.284 | 0.270 | 0.197 | 0.027 | 4.000 | 7.790 | 6.080 | 0.367 |
| confidence | 0.295 | 0.295 | 0.280 | 0.213 | 0.019 | 2.620 | 5.050 | 4.010 | 0.256 |
| without_planner | 0.295 | 0.295 | 0.280 | 0.210 | 0.019 | 2.140 | 4.210 | 2.840 | 0.220 |
| without_feedback | 0.274 | 0.274 | 0.260 | 0.187 | 0.022 | 3.950 | 7.790 | 6.070 | 0.477 |
| without_dependencies | 0.295 | 0.295 | 0.280 | 0.208 | 0.024 | 2.160 | 4.250 | 2.850 | 0.296 |
| without_contradiction | 0.295 | 0.295 | 0.280 | 0.214 | 0.013 | 1.450 | 2.830 | 1.860 | 0.252 |
| without_stopping | 0.274 | 0.274 | 0.270 | 0.206 | 0.024 | 3.480 | 6.870 | 5.260 | 0.985 |
| without_planner_feedback | 0.295 | 0.295 | 0.290 | 0.217 | 0.027 | 1.940 | 3.850 | 2.430 | 0.219 |
| without_dependencies_contradiction | 0.295 | 0.295 | 0.280 | 0.214 | 0.013 | 1.450 | 2.830 | 1.860 | 0.250 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.748 | 1.000 |
| hybrid | status_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.748 | 1.000 |
| hybrid | verdict_accuracy | 100 | +0.020 | [-0.040, +0.080] | 0.757 | 1.000 |
| hybrid | recall_at_k | 99 | -0.003 | [-0.010, +0.000] | 1.000 | 1.000 |
| hybrid | search_calls | 100 | -1.840 | [-2.000, -1.670] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.550 | [-3.880, -3.200] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.180 | [-3.550, -2.800] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.063 | [+0.036, +0.092] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.754 | 1.000 |
| multiquery | status_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.754 | 1.000 |
| multiquery | verdict_accuracy | 100 | +0.020 | [-0.040, +0.080] | 0.750 | 1.000 |
| multiquery | recall_at_k | 99 | -0.003 | [-0.010, +0.000] | 1.000 | 1.000 |
| multiquery | search_calls | 100 | -1.840 | [-2.000, -1.670] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.530 | [-3.870, -3.170] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.180 | [-3.550, -2.820] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.284 | [-0.310, -0.256] | 0.000 | 0.000 |
| storm | grounded_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.766 | 1.000 |
| storm | status_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.766 | 1.000 |
| storm | verdict_accuracy | 100 | +0.020 | [-0.040, +0.080] | 0.746 | 1.000 |
| storm | recall_at_k | 99 | +0.002 | [-0.010, +0.015] | 1.000 | 1.000 |
| storm | search_calls | 100 | -1.840 | [-2.000, -1.670] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.540 | [-3.880, -3.180] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.220 | [-3.590, -2.840] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.081 | [-0.110, -0.052] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 95 | +0.011 | [-0.053, +0.084] | 1.000 | 1.000 |
| graphrag | status_accuracy | 95 | +0.011 | [-0.053, +0.084] | 1.000 | 1.000 |
| graphrag | verdict_accuracy | 100 | +0.010 | [-0.060, +0.080] | 1.000 | 1.000 |
| graphrag | recall_at_k | 99 | -0.003 | [-0.010, +0.000] | 1.000 | 1.000 |
| graphrag | search_calls | 100 | -1.840 | [-2.000, -1.670] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.540 | [-3.880, -3.180] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.230 | [-3.620, -2.840] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.081 | [+0.054, +0.109] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| confidence | status_accuracy | 95 | +0.000 | [-0.063, +0.063] | 1.000 | 1.000 |
| confidence | verdict_accuracy | 100 | +0.000 | [-0.070, +0.060] | 1.000 | 1.000 |
| confidence | recall_at_k | 99 | +0.005 | [+0.000, +0.015] | 1.000 | 1.000 |
| confidence | search_calls | 100 | -0.460 | [-0.800, -0.090] | 0.013 | 0.013 |
| confidence | pages_fetched | 100 | -0.800 | [-1.500, -0.080] | 0.029 | 0.029 |
| confidence | wasted_pages | 100 | -1.160 | [-1.760, -0.550] | 0.000 | 0.000 |
| confidence | latency_seconds | 100 | +0.192 | [+0.155, +0.230] | 0.000 | 0.000 |
| without_planner | grounded_accuracy | 95 | +0.000 | [-0.032, +0.032] | 1.000 | — |
| without_planner | status_accuracy | 95 | +0.000 | [-0.032, +0.032] | 1.000 | — |
| without_planner | verdict_accuracy | 100 | +0.000 | [-0.030, +0.030] | 1.000 | — |
| without_planner | recall_at_k | 99 | +0.005 | [+0.000, +0.015] | 1.000 | — |
| without_planner | search_calls | 100 | +0.020 | [-0.060, +0.100] | 0.820 | — |
| without_planner | pages_fetched | 100 | +0.040 | [-0.120, +0.200] | 0.820 | — |
| without_planner | wasted_pages | 100 | +0.010 | [-0.150, +0.160] | 1.000 | — |
| without_planner | latency_seconds | 100 | +0.228 | [+0.209, +0.247] | 0.000 | — |
| without_feedback | grounded_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.766 | — |
| without_feedback | status_accuracy | 95 | +0.021 | [-0.042, +0.084] | 0.766 | — |
| without_feedback | verdict_accuracy | 100 | +0.020 | [-0.040, +0.080] | 0.746 | — |
| without_feedback | recall_at_k | 99 | +0.002 | [-0.010, +0.015] | 1.000 | — |
| without_feedback | search_calls | 100 | -1.790 | [-1.950, -1.610] | 0.000 | — |
| without_feedback | pages_fetched | 100 | -3.540 | [-3.880, -3.180] | 0.000 | — |
| without_feedback | wasted_pages | 100 | -3.220 | [-3.590, -2.840] | 0.000 | — |
| without_feedback | latency_seconds | 100 | -0.029 | [-0.058, -0.001] | 0.048 | — |
| without_dependencies | grounded_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 95 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 100 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 100 | +0.152 | [+0.134, +0.170] | 0.000 | — |
| without_contradiction | grounded_accuracy | 95 | +0.000 | [-0.042, +0.042] | 1.000 | — |
| without_contradiction | status_accuracy | 95 | +0.000 | [-0.042, +0.042] | 1.000 | — |
| without_contradiction | verdict_accuracy | 100 | +0.000 | [-0.040, +0.040] | 1.000 | — |
| without_contradiction | recall_at_k | 99 | +0.010 | [+0.000, +0.025] | 0.502 | — |
| without_contradiction | search_calls | 100 | +0.710 | [+0.540, +0.900] | 0.000 | — |
| without_contradiction | pages_fetched | 100 | +1.420 | [+1.080, +1.800] | 0.000 | — |
| without_contradiction | wasted_pages | 100 | +0.990 | [+0.710, +1.290] | 0.000 | — |
| without_contradiction | latency_seconds | 100 | +0.196 | [+0.170, +0.224] | 0.000 | — |
| without_stopping | grounded_accuracy | 95 | +0.021 | [-0.021, +0.074] | 0.693 | — |
| without_stopping | status_accuracy | 95 | +0.021 | [-0.021, +0.074] | 0.693 | — |
| without_stopping | verdict_accuracy | 100 | +0.010 | [-0.040, +0.060] | 1.000 | — |
| without_stopping | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | search_calls | 100 | -1.320 | [-1.480, -1.160] | 0.000 | — |
| without_stopping | pages_fetched | 100 | -2.620 | [-2.940, -2.300] | 0.000 | — |
| without_stopping | wasted_pages | 100 | -2.410 | [-2.770, -2.060] | 0.000 | — |
| without_stopping | latency_seconds | 100 | -0.537 | [-0.728, -0.364] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 95 | +0.000 | [-0.063, +0.074] | 1.000 | — |
| without_planner_feedback | status_accuracy | 95 | +0.000 | [-0.063, +0.074] | 1.000 | — |
| without_planner_feedback | verdict_accuracy | 100 | -0.010 | [-0.080, +0.060] | 1.000 | — |
| without_planner_feedback | recall_at_k | 99 | -0.003 | [-0.010, +0.000] | 1.000 | — |
| without_planner_feedback | search_calls | 100 | +0.220 | [-0.010, +0.450] | 0.072 | — |
| without_planner_feedback | pages_fetched | 100 | +0.400 | [-0.060, +0.860] | 0.097 | — |
| without_planner_feedback | wasted_pages | 100 | +0.420 | [+0.010, +0.810] | 0.045 | — |
| without_planner_feedback | latency_seconds | 100 | +0.229 | [+0.195, +0.264] | 0.000 | — |
| without_dependencies_contradiction | grounded_accuracy | 95 | +0.000 | [-0.042, +0.042] | 1.000 | — |
| without_dependencies_contradiction | status_accuracy | 95 | +0.000 | [-0.042, +0.042] | 1.000 | — |
| without_dependencies_contradiction | verdict_accuracy | 100 | +0.000 | [-0.040, +0.040] | 1.000 | — |
| without_dependencies_contradiction | recall_at_k | 99 | +0.010 | [+0.000, +0.025] | 0.502 | — |
| without_dependencies_contradiction | search_calls | 100 | +0.710 | [+0.540, +0.900] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 100 | +1.420 | [+1.080, +1.800] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 100 | +0.990 | [+0.710, +1.290] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 100 | +0.198 | [+0.171, +0.227] | 0.000 | — |
