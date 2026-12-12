# fever300-v3

- tasks: 300
- data: runs\benchmarks\fever300
- config: configs/fever-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 13.475132099993061
- seconds: 1154.5596682999749

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | fever_score | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.530 | 0.611 | 0.613 | 0.370 | 0.523 | 0.453 | 0.307 | 0.922 | 1.653 | 2.800 | 1.517 | 0.217 |
| hybrid | 0.520 | 0.617 | 0.620 | 0.380 | 0.507 | 0.428 | 0.331 | 0.961 | 4.000 | 5.750 | 4.187 | 0.282 |
| multiquery | 0.530 | 0.621 | 0.623 | 0.383 | 0.510 | 0.428 | 0.326 | 0.968 | 4.000 | 5.790 | 4.207 | 0.395 |
| storm | 0.520 | 0.604 | 0.607 | 0.373 | 0.500 | 0.432 | 0.326 | 0.977 | 4.000 | 5.650 | 4.053 | 0.321 |
| graphrag | 0.527 | 0.617 | 0.620 | 0.381 | 0.513 | 0.430 | 0.322 | 0.962 | 4.000 | 5.707 | 4.153 | 0.275 |
| confidence | 0.557 | 0.641 | 0.643 | 0.389 | 0.550 | 0.481 | 0.286 | 0.925 | 2.000 | 3.057 | 1.867 | 0.162 |
| without_planner | 0.530 | 0.614 | 0.617 | 0.373 | 0.527 | 0.452 | 0.313 | 0.912 | 1.670 | 2.823 | 1.530 | 0.149 |
| without_feedback | 0.520 | 0.604 | 0.607 | 0.373 | 0.500 | 0.433 | 0.326 | 0.977 | 3.620 | 5.617 | 4.023 | 0.292 |
| without_dependencies | 0.530 | 0.611 | 0.613 | 0.370 | 0.523 | 0.453 | 0.307 | 0.922 | 1.653 | 2.800 | 1.517 | 0.178 |
| without_contradiction | 0.534 | 0.617 | 0.620 | 0.371 | 0.527 | 0.476 | 0.300 | 0.902 | 1.193 | 2.100 | 0.950 | 0.152 |
| without_stopping | 0.517 | 0.614 | 0.617 | 0.374 | 0.510 | 0.431 | 0.326 | 0.938 | 2.783 | 4.430 | 3.053 | 0.319 |
| without_planner_feedback | 0.547 | 0.628 | 0.630 | 0.387 | 0.533 | 0.465 | 0.301 | 0.946 | 2.103 | 3.570 | 2.140 | 0.177 |
| without_dependencies_contradiction | 0.534 | 0.617 | 0.620 | 0.371 | 0.527 | 0.476 | 0.300 | 0.902 | 1.193 | 2.100 | 0.950 | 0.151 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 298 | +0.010 | [-0.027, +0.044] | 0.712 | 1.000 |
| hybrid | status_accuracy | 298 | -0.007 | [-0.037, +0.023] | 0.840 | 1.000 |
| hybrid | verdict_accuracy | 300 | -0.007 | [-0.040, +0.023] | 0.828 | 1.000 |
| hybrid | fever_score | 300 | +0.017 | [-0.023, +0.053] | 0.487 | 1.000 |
| hybrid | citation_precision_soft | 173 | +0.009 | [-0.017, +0.033] | 0.471 | 1.000 |
| hybrid | unsupported_claim_rate | 173 | -0.012 | [-0.058, +0.029] | 0.784 | 1.000 |
| hybrid | recall_at_k | 200 | -0.039 | [-0.073, -0.008] | 0.026 | 0.051 |
| hybrid | search_calls | 300 | -2.347 | [-2.427, -2.267] | 0.000 | 0.000 |
| hybrid | pages_fetched | 300 | -2.950 | [-3.213, -2.687] | 0.000 | 0.000 |
| hybrid | wasted_pages | 300 | -2.670 | [-2.920, -2.417] | 0.000 | 0.000 |
| hybrid | latency_seconds | 300 | -0.065 | [-0.073, -0.056] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 298 | +0.000 | [-0.037, +0.037] | 1.000 | 1.000 |
| multiquery | status_accuracy | 298 | -0.010 | [-0.047, +0.023] | 0.703 | 1.000 |
| multiquery | verdict_accuracy | 300 | -0.010 | [-0.047, +0.020] | 0.701 | 1.000 |
| multiquery | fever_score | 300 | +0.013 | [-0.027, +0.050] | 0.619 | 1.000 |
| multiquery | citation_precision_soft | 173 | +0.009 | [-0.017, +0.036] | 0.496 | 1.000 |
| multiquery | unsupported_claim_rate | 173 | -0.006 | [-0.052, +0.035] | 1.000 | 1.000 |
| multiquery | recall_at_k | 200 | -0.046 | [-0.077, -0.020] | 0.002 | 0.010 |
| multiquery | search_calls | 300 | -2.347 | [-2.427, -2.267] | 0.000 | 0.000 |
| multiquery | pages_fetched | 300 | -2.990 | [-3.247, -2.730] | 0.000 | 0.000 |
| multiquery | wasted_pages | 300 | -2.690 | [-2.933, -2.447] | 0.000 | 0.000 |
| multiquery | latency_seconds | 300 | -0.178 | [-0.187, -0.170] | 0.000 | 0.000 |
| storm | grounded_accuracy | 298 | +0.010 | [-0.027, +0.044] | 0.715 | 1.000 |
| storm | status_accuracy | 298 | +0.007 | [-0.024, +0.037] | 0.846 | 1.000 |
| storm | verdict_accuracy | 300 | +0.007 | [-0.027, +0.037] | 0.839 | 1.000 |
| storm | fever_score | 300 | +0.023 | [-0.013, +0.060] | 0.305 | 1.000 |
| storm | citation_precision_soft | 173 | +0.005 | [-0.024, +0.032] | 0.741 | 1.000 |
| storm | unsupported_claim_rate | 173 | -0.006 | [-0.046, +0.035] | 1.000 | 1.000 |
| storm | recall_at_k | 200 | -0.055 | [-0.088, -0.026] | 0.001 | 0.003 |
| storm | search_calls | 300 | -2.347 | [-2.427, -2.267] | 0.000 | 0.000 |
| storm | pages_fetched | 300 | -2.850 | [-3.110, -2.587] | 0.000 | 0.000 |
| storm | wasted_pages | 300 | -2.537 | [-2.783, -2.293] | 0.000 | 0.000 |
| storm | latency_seconds | 300 | -0.104 | [-0.113, -0.096] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 298 | +0.003 | [-0.034, +0.037] | 1.000 | 1.000 |
| graphrag | status_accuracy | 298 | -0.007 | [-0.040, +0.023] | 0.829 | 1.000 |
| graphrag | verdict_accuracy | 300 | -0.007 | [-0.040, +0.023] | 0.829 | 1.000 |
| graphrag | fever_score | 300 | +0.010 | [-0.030, +0.047] | 0.726 | 1.000 |
| graphrag | citation_precision_soft | 172 | +0.010 | [-0.015, +0.032] | 0.431 | 1.000 |
| graphrag | unsupported_claim_rate | 172 | -0.006 | [-0.047, +0.035] | 1.000 | 1.000 |
| graphrag | recall_at_k | 200 | -0.040 | [-0.072, -0.012] | 0.014 | 0.043 |
| graphrag | search_calls | 300 | -2.347 | [-2.427, -2.267] | 0.000 | 0.000 |
| graphrag | pages_fetched | 300 | -2.907 | [-3.173, -2.640] | 0.000 | 0.000 |
| graphrag | wasted_pages | 300 | -2.637 | [-2.897, -2.380] | 0.000 | 0.000 |
| graphrag | latency_seconds | 300 | -0.058 | [-0.067, -0.050] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 298 | -0.027 | [-0.057, +0.000] | 0.095 | 0.475 |
| confidence | status_accuracy | 298 | -0.030 | [-0.057, -0.003] | 0.050 | 0.248 |
| confidence | verdict_accuracy | 300 | -0.030 | [-0.060, -0.003] | 0.043 | 0.217 |
| confidence | fever_score | 300 | -0.027 | [-0.057, +0.003] | 0.112 | 0.559 |
| confidence | citation_precision_soft | 179 | -0.031 | [-0.056, -0.008] | 0.012 | 0.061 |
| confidence | unsupported_claim_rate | 179 | +0.028 | [+0.000, +0.056] | 0.127 | 0.636 |
| confidence | recall_at_k | 200 | -0.003 | [-0.025, +0.018] | 1.000 | 1.000 |
| confidence | search_calls | 300 | -0.347 | [-0.513, -0.190] | 0.000 | 0.000 |
| confidence | pages_fetched | 300 | -0.257 | [-0.527, +0.000] | 0.053 | 0.053 |
| confidence | wasted_pages | 300 | -0.350 | [-0.610, -0.107] | 0.005 | 0.005 |
| confidence | latency_seconds | 300 | +0.055 | [+0.043, +0.066] | 0.000 | 0.000 |
| without_planner | grounded_accuracy | 298 | +0.000 | [-0.013, +0.013] | 1.000 | — |
| without_planner | status_accuracy | 298 | -0.003 | [-0.013, +0.007] | 1.000 | — |
| without_planner | verdict_accuracy | 300 | -0.003 | [-0.017, +0.007] | 1.000 | — |
| without_planner | fever_score | 300 | -0.003 | [-0.017, +0.010] | 1.000 | — |
| without_planner | citation_precision_soft | 178 | +0.000 | [-0.007, +0.006] | 0.907 | — |
| without_planner | unsupported_claim_rate | 178 | -0.006 | [-0.022, +0.011] | 1.000 | — |
| without_planner | recall_at_k | 200 | +0.010 | [+0.000, +0.025] | 0.505 | — |
| without_planner | search_calls | 300 | -0.017 | [-0.040, +0.003] | 0.236 | — |
| without_planner | pages_fetched | 300 | -0.023 | [-0.070, +0.020] | 0.397 | — |
| without_planner | wasted_pages | 300 | -0.013 | [-0.057, +0.030] | 0.671 | — |
| without_planner | latency_seconds | 300 | +0.068 | [+0.062, +0.074] | 0.000 | — |
| without_feedback | grounded_accuracy | 298 | +0.010 | [-0.027, +0.044] | 0.715 | — |
| without_feedback | status_accuracy | 298 | +0.007 | [-0.024, +0.037] | 0.846 | — |
| without_feedback | verdict_accuracy | 300 | +0.007 | [-0.027, +0.037] | 0.839 | — |
| without_feedback | fever_score | 300 | +0.023 | [-0.013, +0.060] | 0.305 | — |
| without_feedback | citation_precision_soft | 173 | +0.004 | [-0.025, +0.031] | 0.792 | — |
| without_feedback | unsupported_claim_rate | 173 | -0.006 | [-0.046, +0.035] | 1.000 | — |
| without_feedback | recall_at_k | 200 | -0.055 | [-0.088, -0.026] | 0.001 | — |
| without_feedback | search_calls | 300 | -1.967 | [-2.080, -1.863] | 0.000 | — |
| without_feedback | pages_fetched | 300 | -2.817 | [-3.083, -2.560] | 0.000 | — |
| without_feedback | wasted_pages | 300 | -2.507 | [-2.757, -2.257] | 0.000 | — |
| without_feedback | latency_seconds | 300 | -0.075 | [-0.084, -0.066] | 0.000 | — |
| without_dependencies | grounded_accuracy | 298 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 298 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | fever_score | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision_soft | 179 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | unsupported_claim_rate | 179 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 200 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 300 | +0.039 | [+0.034, +0.045] | 0.000 | — |
| without_contradiction | grounded_accuracy | 298 | -0.003 | [-0.023, +0.017] | 1.000 | — |
| without_contradiction | status_accuracy | 298 | -0.007 | [-0.027, +0.013] | 0.718 | — |
| without_contradiction | verdict_accuracy | 300 | -0.007 | [-0.027, +0.010] | 0.732 | — |
| without_contradiction | fever_score | 300 | -0.003 | [-0.023, +0.017] | 1.000 | — |
| without_contradiction | citation_precision_soft | 179 | -0.020 | [-0.040, -0.003] | 0.029 | — |
| without_contradiction | unsupported_claim_rate | 179 | +0.006 | [-0.022, +0.034] | 1.000 | — |
| without_contradiction | recall_at_k | 200 | +0.020 | [+0.005, +0.040] | 0.131 | — |
| without_contradiction | search_calls | 300 | +0.460 | [+0.380, +0.537] | 0.000 | — |
| without_contradiction | pages_fetched | 300 | +0.700 | [+0.550, +0.843] | 0.000 | — |
| without_contradiction | wasted_pages | 300 | +0.567 | [+0.440, +0.683] | 0.000 | — |
| without_contradiction | latency_seconds | 300 | +0.065 | [+0.057, +0.073] | 0.000 | — |
| without_stopping | grounded_accuracy | 298 | +0.013 | [-0.017, +0.044] | 0.507 | — |
| without_stopping | status_accuracy | 298 | -0.003 | [-0.034, +0.023] | 1.000 | — |
| without_stopping | verdict_accuracy | 300 | -0.003 | [-0.033, +0.023] | 1.000 | — |
| without_stopping | fever_score | 300 | +0.013 | [-0.017, +0.040] | 0.501 | — |
| without_stopping | citation_precision_soft | 173 | +0.006 | [-0.013, +0.023] | 0.532 | — |
| without_stopping | unsupported_claim_rate | 173 | -0.006 | [-0.035, +0.023] | 1.000 | — |
| without_stopping | recall_at_k | 200 | -0.015 | [-0.035, +0.000] | 0.258 | — |
| without_stopping | search_calls | 300 | -1.130 | [-1.233, -1.033] | 0.000 | — |
| without_stopping | pages_fetched | 300 | -1.630 | [-1.847, -1.417] | 0.000 | — |
| without_stopping | wasted_pages | 300 | -1.537 | [-1.760, -1.327] | 0.000 | — |
| without_stopping | latency_seconds | 300 | -0.102 | [-0.117, -0.087] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 298 | -0.017 | [-0.047, +0.013] | 0.406 | — |
| without_planner_feedback | status_accuracy | 298 | -0.017 | [-0.044, +0.007] | 0.309 | — |
| without_planner_feedback | verdict_accuracy | 300 | -0.017 | [-0.043, +0.007] | 0.301 | — |
| without_planner_feedback | fever_score | 300 | -0.010 | [-0.043, +0.023] | 0.700 | — |
| without_planner_feedback | citation_precision_soft | 173 | -0.005 | [-0.031, +0.017] | 0.703 | — |
| without_planner_feedback | unsupported_claim_rate | 173 | -0.006 | [-0.046, +0.035] | 1.000 | — |
| without_planner_feedback | recall_at_k | 200 | -0.024 | [-0.056, +0.007] | 0.148 | — |
| without_planner_feedback | search_calls | 300 | -0.450 | [-0.560, -0.333] | 0.000 | — |
| without_planner_feedback | pages_fetched | 300 | -0.770 | [-0.973, -0.570] | 0.000 | — |
| without_planner_feedback | wasted_pages | 300 | -0.623 | [-0.800, -0.447] | 0.000 | — |
| without_planner_feedback | latency_seconds | 300 | +0.040 | [+0.030, +0.050] | 0.000 | — |
| without_dependencies_contradiction | grounded_accuracy | 298 | -0.003 | [-0.023, +0.017] | 1.000 | — |
| without_dependencies_contradiction | status_accuracy | 298 | -0.007 | [-0.027, +0.013] | 0.718 | — |
| without_dependencies_contradiction | verdict_accuracy | 300 | -0.007 | [-0.027, +0.010] | 0.732 | — |
| without_dependencies_contradiction | fever_score | 300 | -0.003 | [-0.023, +0.017] | 1.000 | — |
| without_dependencies_contradiction | citation_precision_soft | 179 | -0.020 | [-0.040, -0.003] | 0.029 | — |
| without_dependencies_contradiction | unsupported_claim_rate | 179 | +0.006 | [-0.022, +0.034] | 1.000 | — |
| without_dependencies_contradiction | recall_at_k | 200 | +0.020 | [+0.005, +0.040] | 0.131 | — |
| without_dependencies_contradiction | search_calls | 300 | +0.460 | [+0.380, +0.537] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 300 | +0.700 | [+0.550, +0.843] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 300 | +0.567 | [+0.440, +0.683] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 300 | +0.066 | [+0.058, +0.074] | 0.000 | — |
