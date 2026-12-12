# fixture-v2-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-v2-tuned.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 9.19055479997769
- seconds: 270.68849439997575

| Variant | aspect_coverage | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.560 | 0.828 | 0.835 | 0.899 | 0.128 | 0.000 | 0.984 | 0.465 | 2.833 | 5.667 | 1.521 | 0.322 |
| hybrid | 0.456 | 0.734 | 0.745 | 0.932 | 0.169 | 0.000 | 0.991 | 0.393 | 3.000 | 6.000 | 2.542 | 0.228 |
| multiquery | 0.579 | 0.790 | 0.804 | 0.942 | 0.123 | 0.000 | 0.991 | 0.453 | 3.000 | 6.000 | 2.083 | 0.323 |
| storm | 0.506 | 0.827 | 0.843 | 0.927 | 0.096 | 0.000 | 0.985 | 0.452 | 3.000 | 6.000 | 1.917 | 0.261 |
| graphrag | 0.425 | 0.766 | 0.780 | 0.927 | 0.128 | 0.000 | 0.982 | 0.416 | 3.000 | 6.000 | 2.312 | 0.210 |
| confidence | 0.317 | 0.768 | 0.784 | 0.949 | 0.155 | 0.000 | 0.983 | 0.344 | 2.521 | 5.042 | 2.021 | 0.177 |
| without_planner | 0.500 | 0.826 | 0.833 | 0.909 | 0.128 | 0.000 | 0.977 | 0.468 | 2.812 | 5.625 | 1.438 | 0.219 |
| without_feedback | 0.496 | 0.823 | 0.839 | 0.925 | 0.098 | 0.000 | 0.985 | 0.448 | 2.958 | 5.917 | 1.854 | 0.239 |
| without_dependencies | 0.560 | 0.828 | 0.835 | 0.899 | 0.128 | 0.295 | 0.937 | 0.465 | 2.833 | 5.667 | 1.521 | 0.240 |
| without_contradiction | 0.423 | 0.808 | 0.819 | 0.902 | 0.168 | 0.000 | 0.991 | 0.378 | 2.229 | 4.458 | 0.979 | 0.208 |
| without_stopping | 0.577 | 0.842 | 0.849 | 0.919 | 0.113 | 0.000 | 0.985 | 0.491 | 3.000 | 6.000 | 1.708 | 0.257 |
| without_planner_feedback | 0.308 | 0.744 | 0.756 | 0.940 | 0.141 | 0.000 | 0.989 | 0.350 | 2.500 | 5.000 | 2.000 | 0.182 |
| without_dependencies_contradiction | 0.423 | 0.808 | 0.819 | 0.902 | 0.168 | 0.560 | 0.937 | 0.378 | 2.229 | 4.458 | 0.979 | 0.204 |
| ampwm_oracle | 0.644 | 0.780 | 0.802 | 0.908 | 0.176 | 0.000 | 0.989 | 0.499 | 2.958 | 5.917 | 1.521 | 0.269 |
| storm_oracle | 0.527 | 0.780 | 0.790 | 0.926 | 0.144 | 0.000 | 0.987 | 0.448 | 3.000 | 6.000 | 2.021 | 0.249 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 24 | +0.104 | [+0.033, +0.179] | 0.018 | 0.072 |
| hybrid | grounded_accuracy | 47 | +0.099 | [+0.037, +0.163] | 0.005 | 0.023 |
| hybrid | status_accuracy | 47 | +0.096 | [+0.035, +0.160] | 0.006 | 0.028 |
| hybrid | citation_precision_soft | 47 | -0.032 | [-0.092, +0.019] | 0.294 | 0.883 |
| hybrid | unsupported_claim_rate | 47 | -0.045 | [-0.112, +0.021] | 0.201 | 1.000 |
| hybrid | false_corroboration_rate | 15 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | cluster_bcubed_f1 | 48 | -0.007 | [-0.022, +0.008] | 0.420 | 1.000 |
| hybrid | recall_at_k | 48 | +0.072 | [+0.038, +0.108] | 0.000 | 0.001 |
| hybrid | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | 0.133 |
| hybrid | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | 0.133 |
| hybrid | wasted_pages | 48 | -1.021 | [-1.354, -0.667] | 0.000 | 0.000 |
| hybrid | latency_seconds | 48 | +0.094 | [+0.079, +0.108] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 24 | -0.019 | [-0.119, +0.081] | 0.749 | 0.749 |
| multiquery | grounded_accuracy | 47 | +0.043 | [-0.009, +0.097] | 0.144 | 0.287 |
| multiquery | status_accuracy | 47 | +0.035 | [-0.015, +0.088] | 0.204 | 0.408 |
| multiquery | citation_precision_soft | 47 | -0.041 | [-0.102, +0.010] | 0.165 | 0.659 |
| multiquery | unsupported_claim_rate | 47 | +0.002 | [-0.059, +0.064] | 0.965 | 1.000 |
| multiquery | false_corroboration_rate | 15 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | cluster_bcubed_f1 | 48 | -0.007 | [-0.016, +0.002] | 0.196 | 0.981 |
| multiquery | recall_at_k | 48 | +0.012 | [-0.029, +0.051] | 0.563 | 0.917 |
| multiquery | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | 0.133 |
| multiquery | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | 0.133 |
| multiquery | wasted_pages | 48 | -0.562 | [-0.875, -0.250] | 0.001 | 0.002 |
| multiquery | latency_seconds | 48 | -0.001 | [-0.022, +0.024] | 0.948 | 0.948 |
| storm | aspect_coverage | 24 | +0.054 | [-0.025, +0.135] | 0.236 | 0.472 |
| storm | grounded_accuracy | 47 | +0.005 | [-0.052, +0.061] | 0.885 | 0.885 |
| storm | status_accuracy | 47 | -0.004 | [-0.062, +0.053] | 0.910 | 0.910 |
| storm | citation_precision_soft | 47 | -0.026 | [-0.084, +0.024] | 0.379 | 0.883 |
| storm | unsupported_claim_rate | 47 | +0.029 | [-0.020, +0.086] | 0.323 | 1.000 |
| storm | false_corroboration_rate | 16 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | cluster_bcubed_f1 | 48 | -0.001 | [-0.015, +0.014] | 0.953 | 1.000 |
| storm | recall_at_k | 48 | +0.013 | [-0.021, +0.046] | 0.459 | 0.917 |
| storm | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | 0.133 |
| storm | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | 0.133 |
| storm | wasted_pages | 48 | -0.396 | [-0.771, -0.042] | 0.055 | 0.074 |
| storm | latency_seconds | 48 | +0.061 | [+0.042, +0.082] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 24 | +0.135 | [+0.029, +0.235] | 0.027 | 0.082 |
| graphrag | grounded_accuracy | 46 | +0.063 | [+0.003, +0.121] | 0.051 | 0.204 |
| graphrag | status_accuracy | 46 | +0.056 | [-0.001, +0.112] | 0.072 | 0.288 |
| graphrag | citation_precision_soft | 46 | -0.028 | [-0.090, +0.022] | 0.341 | 0.883 |
| graphrag | unsupported_claim_rate | 46 | -0.001 | [-0.054, +0.059] | 0.991 | 1.000 |
| graphrag | false_corroboration_rate | 17 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | cluster_bcubed_f1 | 48 | +0.002 | [-0.008, +0.013] | 0.697 | 1.000 |
| graphrag | recall_at_k | 48 | +0.049 | [+0.007, +0.091] | 0.026 | 0.077 |
| graphrag | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | 0.133 |
| graphrag | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | 0.133 |
| graphrag | wasted_pages | 48 | -0.792 | [-1.188, -0.375] | 0.000 | 0.001 |
| graphrag | latency_seconds | 48 | +0.112 | [+0.094, +0.134] | 0.000 | 0.000 |
| confidence | aspect_coverage | 24 | +0.244 | [+0.171, +0.319] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 46 | +0.061 | [-0.007, +0.129] | 0.082 | 0.246 |
| confidence | status_accuracy | 46 | +0.053 | [-0.010, +0.115] | 0.113 | 0.340 |
| confidence | citation_precision_soft | 46 | -0.051 | [-0.109, +0.002] | 0.078 | 0.391 |
| confidence | unsupported_claim_rate | 46 | -0.028 | [-0.104, +0.049] | 0.492 | 1.000 |
| confidence | false_corroboration_rate | 11 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| confidence | cluster_bcubed_f1 | 48 | +0.001 | [-0.016, +0.017] | 0.970 | 1.000 |
| confidence | recall_at_k | 48 | +0.121 | [+0.077, +0.164] | 0.000 | 0.000 |
| confidence | search_calls | 48 | +0.312 | [+0.083, +0.562] | 0.027 | 0.133 |
| confidence | pages_fetched | 48 | +0.625 | [+0.167, +1.125] | 0.027 | 0.133 |
| confidence | wasted_pages | 48 | -0.500 | [-0.917, -0.062] | 0.037 | 0.074 |
| confidence | latency_seconds | 48 | +0.145 | [+0.123, +0.174] | 0.000 | 0.000 |
| without_planner | aspect_coverage | 24 | +0.060 | [+0.008, +0.119] | 0.076 | — |
| without_planner | grounded_accuracy | 46 | -0.002 | [-0.036, +0.029] | 0.958 | — |
| without_planner | status_accuracy | 46 | -0.002 | [-0.036, +0.029] | 0.958 | — |
| without_planner | citation_precision_soft | 46 | -0.012 | [-0.063, +0.027] | 0.663 | — |
| without_planner | unsupported_claim_rate | 46 | +0.003 | [-0.033, +0.047] | 0.955 | — |
| without_planner | false_corroboration_rate | 22 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner | cluster_bcubed_f1 | 48 | +0.007 | [-0.003, +0.016] | 0.202 | — |
| without_planner | recall_at_k | 48 | -0.003 | [-0.027, +0.023] | 0.839 | — |
| without_planner | search_calls | 48 | +0.021 | [-0.104, +0.125] | 1.000 | — |
| without_planner | pages_fetched | 48 | +0.042 | [-0.208, +0.250] | 1.000 | — |
| without_planner | wasted_pages | 48 | +0.083 | [-0.208, +0.375] | 0.677 | — |
| without_planner | latency_seconds | 48 | +0.103 | [+0.087, +0.123] | 0.000 | — |
| without_feedback | aspect_coverage | 24 | +0.065 | [-0.021, +0.156] | 0.191 | — |
| without_feedback | grounded_accuracy | 46 | +0.016 | [-0.039, +0.070] | 0.579 | — |
| without_feedback | status_accuracy | 46 | +0.007 | [-0.046, +0.064] | 0.841 | — |
| without_feedback | citation_precision_soft | 46 | -0.016 | [-0.069, +0.031] | 0.581 | — |
| without_feedback | unsupported_claim_rate | 46 | +0.019 | [-0.030, +0.075] | 0.508 | — |
| without_feedback | false_corroboration_rate | 16 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_feedback | cluster_bcubed_f1 | 48 | -0.001 | [-0.015, +0.014] | 0.953 | — |
| without_feedback | recall_at_k | 48 | +0.017 | [-0.017, +0.051] | 0.344 | — |
| without_feedback | search_calls | 48 | -0.125 | [-0.271, +0.000] | 0.156 | — |
| without_feedback | pages_fetched | 48 | -0.250 | [-0.542, +0.000] | 0.156 | — |
| without_feedback | wasted_pages | 48 | -0.333 | [-0.688, +0.000] | 0.090 | — |
| without_feedback | latency_seconds | 48 | +0.083 | [+0.065, +0.103] | 0.000 | — |
| without_dependencies | aspect_coverage | 24 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | grounded_accuracy | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision_soft | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | unsupported_claim_rate | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | false_corroboration_rate | 26 | -0.295 | [-0.462, -0.141] | 0.001 | — |
| without_dependencies | cluster_bcubed_f1 | 48 | +0.047 | [+0.025, +0.071] | 0.000 | — |
| without_dependencies | recall_at_k | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 48 | +0.082 | [+0.071, +0.099] | 0.000 | — |
| without_contradiction | aspect_coverage | 24 | +0.137 | [+0.062, +0.210] | 0.004 | — |
| without_contradiction | grounded_accuracy | 47 | +0.020 | [-0.031, +0.076] | 0.501 | — |
| without_contradiction | status_accuracy | 47 | +0.016 | [-0.033, +0.071] | 0.593 | — |
| without_contradiction | citation_precision_soft | 47 | -0.003 | [-0.052, +0.044] | 0.900 | — |
| without_contradiction | unsupported_claim_rate | 47 | -0.041 | [-0.097, +0.012] | 0.182 | — |
| without_contradiction | false_corroboration_rate | 14 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_contradiction | cluster_bcubed_f1 | 48 | -0.007 | [-0.017, +0.000] | 0.252 | — |
| without_contradiction | recall_at_k | 48 | +0.087 | [+0.052, +0.125] | 0.000 | — |
| without_contradiction | search_calls | 48 | +0.604 | [+0.396, +0.833] | 0.000 | — |
| without_contradiction | pages_fetched | 48 | +1.208 | [+0.792, +1.667] | 0.000 | — |
| without_contradiction | wasted_pages | 48 | +0.542 | [+0.312, +0.812] | 0.000 | — |
| without_contradiction | latency_seconds | 48 | +0.114 | [+0.092, +0.140] | 0.000 | — |
| without_stopping | aspect_coverage | 24 | -0.017 | [-0.042, +0.000] | 0.491 | — |
| without_stopping | grounded_accuracy | 47 | -0.011 | [-0.032, +0.000] | 1.000 | — |
| without_stopping | status_accuracy | 47 | -0.011 | [-0.032, +0.000] | 1.000 | — |
| without_stopping | citation_precision_soft | 47 | -0.018 | [-0.053, +0.000] | 1.000 | — |
| without_stopping | unsupported_claim_rate | 47 | +0.012 | [+0.000, +0.037] | 1.000 | — |
| without_stopping | false_corroboration_rate | 26 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | cluster_bcubed_f1 | 48 | -0.001 | [-0.003, +0.000] | 1.000 | — |
| without_stopping | recall_at_k | 48 | -0.026 | [-0.050, -0.007] | 0.062 | — |
| without_stopping | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | — |
| without_stopping | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | — |
| without_stopping | wasted_pages | 48 | -0.188 | [-0.354, -0.062] | 0.032 | — |
| without_stopping | latency_seconds | 48 | +0.065 | [+0.047, +0.086] | 0.000 | — |
| without_planner_feedback | aspect_coverage | 24 | +0.252 | [+0.156, +0.354] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 42 | +0.079 | [+0.004, +0.148] | 0.036 | — |
| without_planner_feedback | status_accuracy | 42 | +0.075 | [+0.004, +0.142] | 0.043 | — |
| without_planner_feedback | citation_precision_soft | 42 | -0.043 | [-0.108, +0.010] | 0.193 | — |
| without_planner_feedback | unsupported_claim_rate | 42 | -0.014 | [-0.081, +0.061] | 0.709 | — |
| without_planner_feedback | false_corroboration_rate | 12 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner_feedback | cluster_bcubed_f1 | 48 | -0.005 | [-0.021, +0.010] | 0.525 | — |
| without_planner_feedback | recall_at_k | 48 | +0.115 | [+0.070, +0.160] | 0.000 | — |
| without_planner_feedback | search_calls | 48 | +0.333 | [+0.104, +0.542] | 0.007 | — |
| without_planner_feedback | pages_fetched | 48 | +0.667 | [+0.208, +1.083] | 0.007 | — |
| without_planner_feedback | wasted_pages | 48 | -0.479 | [-0.812, -0.166] | 0.010 | — |
| without_planner_feedback | latency_seconds | 48 | +0.140 | [+0.119, +0.163] | 0.000 | — |
| without_dependencies_contradiction | aspect_coverage | 24 | +0.137 | [+0.062, +0.210] | 0.004 | — |
| without_dependencies_contradiction | grounded_accuracy | 47 | +0.020 | [-0.031, +0.076] | 0.501 | — |
| without_dependencies_contradiction | status_accuracy | 47 | +0.016 | [-0.033, +0.071] | 0.593 | — |
| without_dependencies_contradiction | citation_precision_soft | 47 | -0.003 | [-0.052, +0.044] | 0.900 | — |
| without_dependencies_contradiction | unsupported_claim_rate | 47 | -0.041 | [-0.097, +0.012] | 0.182 | — |
| without_dependencies_contradiction | false_corroboration_rate | 14 | -0.560 | [-0.786, -0.310] | 0.004 | — |
| without_dependencies_contradiction | cluster_bcubed_f1 | 48 | +0.047 | [+0.024, +0.071] | 0.000 | — |
| without_dependencies_contradiction | recall_at_k | 48 | +0.087 | [+0.052, +0.125] | 0.000 | — |
| without_dependencies_contradiction | search_calls | 48 | +0.604 | [+0.396, +0.833] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 48 | +1.208 | [+0.792, +1.667] | 0.000 | — |
| without_dependencies_contradiction | wasted_pages | 48 | +0.542 | [+0.312, +0.812] | 0.000 | — |
| without_dependencies_contradiction | latency_seconds | 48 | +0.119 | [+0.098, +0.144] | 0.000 | — |
| ampwm_oracle | aspect_coverage | 24 | -0.083 | [-0.152, -0.015] | 0.037 | — |
| ampwm_oracle | grounded_accuracy | 47 | +0.045 | [-0.002, +0.095] | 0.075 | — |
| ampwm_oracle | status_accuracy | 47 | +0.030 | [-0.011, +0.071] | 0.165 | — |
| ampwm_oracle | citation_precision_soft | 47 | -0.011 | [-0.058, +0.032] | 0.654 | — |
| ampwm_oracle | unsupported_claim_rate | 47 | -0.045 | [-0.095, +0.002] | 0.075 | — |
| ampwm_oracle | false_corroboration_rate | 22 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| ampwm_oracle | cluster_bcubed_f1 | 48 | -0.005 | [-0.018, +0.006] | 0.505 | — |
| ampwm_oracle | recall_at_k | 48 | -0.034 | [-0.058, -0.013] | 0.007 | — |
| ampwm_oracle | search_calls | 48 | -0.125 | [-0.250, -0.021] | 0.060 | — |
| ampwm_oracle | pages_fetched | 48 | -0.250 | [-0.500, -0.042] | 0.060 | — |
| ampwm_oracle | wasted_pages | 48 | +0.000 | [-0.271, +0.250] | 1.000 | — |
| ampwm_oracle | latency_seconds | 48 | +0.054 | [+0.036, +0.074] | 0.000 | — |
| storm_oracle | aspect_coverage | 24 | +0.033 | [-0.065, +0.131] | 0.518 | — |
| storm_oracle | grounded_accuracy | 47 | +0.043 | [-0.016, +0.098] | 0.167 | — |
| storm_oracle | status_accuracy | 47 | +0.039 | [-0.019, +0.095] | 0.205 | — |
| storm_oracle | citation_precision_soft | 47 | -0.032 | [-0.091, +0.019] | 0.279 | — |
| storm_oracle | unsupported_claim_rate | 47 | -0.009 | [-0.063, +0.050] | 0.798 | — |
| storm_oracle | false_corroboration_rate | 16 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| storm_oracle | cluster_bcubed_f1 | 48 | -0.003 | [-0.017, +0.010] | 0.696 | — |
| storm_oracle | recall_at_k | 48 | +0.018 | [-0.024, +0.058] | 0.416 | — |
| storm_oracle | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | — |
| storm_oracle | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | — |
| storm_oracle | wasted_pages | 48 | -0.500 | [-0.854, -0.146] | 0.011 | — |
| storm_oracle | latency_seconds | 48 | +0.074 | [+0.054, +0.097] | 0.000 | — |
