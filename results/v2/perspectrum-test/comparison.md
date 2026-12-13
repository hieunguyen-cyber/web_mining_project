# perspectrum-test

- tasks: 184
- data: runs\benchmarks\perspectrum-test
- config: configs/perspectrum.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 18.053932499999064
- seconds: 2584.890146900001

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.473 | 0.688 | 0.236 | 0.418 | 0.520 | 0.758 | 0.483 | 5.967 | 11.766 | 8.793 | 1.167 |
| hybrid | 0.501 | 0.781 | 0.291 | 0.456 | 0.548 | 0.701 | 0.628 | 6.000 | 11.815 | 8.663 | 0.818 |
| multiquery | 0.505 | 0.787 | 0.291 | 0.434 | 0.543 | 0.701 | 0.626 | 6.000 | 11.804 | 8.620 | 1.326 |
| storm | 0.512 | 0.777 | 0.291 | 0.451 | 0.546 | 0.702 | 0.601 | 6.000 | 11.750 | 8.647 | 0.974 |
| graphrag | 0.499 | 0.779 | 0.280 | 0.451 | 0.550 | 0.710 | 0.627 | 6.000 | 11.815 | 8.701 | 0.790 |
| confidence | 0.399 | 0.508 | 0.159 | 0.379 | 0.565 | 0.838 | 0.313 | 1.620 | 3.212 | 1.451 | 0.255 |
| without_planner | 0.477 | 0.704 | 0.258 | 0.412 | 0.531 | 0.736 | 0.505 | 4.223 | 8.370 | 5.522 | 0.591 |
| without_feedback | 0.514 | 0.777 | 0.291 | 0.451 | 0.549 | 0.701 | 0.598 | 5.913 | 11.630 | 8.538 | 0.867 |
| without_dependencies | 0.473 | 0.688 | 0.236 | 0.418 | 0.520 | 0.758 | 0.483 | 5.967 | 11.766 | 8.793 | 0.821 |
| without_contradiction | 0.471 | 0.688 | 0.231 | 0.418 | 0.524 | 0.764 | 0.481 | 5.924 | 11.679 | 8.750 | 0.912 |
| without_stopping | 0.473 | 0.688 | 0.236 | 0.418 | 0.520 | 0.758 | 0.483 | 6.000 | 11.799 | 8.826 | 0.910 |
| without_planner_feedback | 0.488 | 0.682 | 0.247 | 0.379 | 0.576 | 0.734 | 0.484 | 2.690 | 5.364 | 2.636 | 0.405 |
| without_dependencies_contradiction | 0.471 | 0.688 | 0.231 | 0.418 | 0.524 | 0.764 | 0.481 | 5.924 | 11.679 | 8.750 | 0.817 |
| ampwm_oracle | 0.491 | 0.719 | 0.253 | 0.412 | 0.530 | 0.742 | 0.510 | 5.962 | 11.766 | 8.761 | 0.961 |
| storm_oracle | 0.524 | 0.878 | 0.302 | 0.445 | 0.559 | 0.691 | 0.721 | 6.000 | 11.793 | 8.609 | 0.947 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 184 | -0.028 | [-0.051, -0.006] | 0.009 | 0.019 |
| hybrid | perspective_recall_at_k | 184 | -0.093 | [-0.122, -0.064] | 0.000 | 0.000 |
| hybrid | grounded_accuracy | 182 | -0.055 | [-0.110, +0.000] | 0.070 | 0.231 |
| hybrid | status_accuracy | 182 | -0.038 | [-0.088, +0.016] | 0.215 | 1.000 |
| hybrid | citation_precision_soft | 175 | -0.022 | [-0.048, +0.003] | 0.078 | 0.312 |
| hybrid | unsupported_claim_rate | 175 | +0.057 | [+0.006, +0.114] | 0.073 | 0.248 |
| hybrid | recall_at_k | 184 | -0.145 | [-0.170, -0.120] | 0.000 | 0.000 |
| hybrid | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | 0.486 |
| hybrid | pages_fetched | 184 | -0.049 | [-0.109, -0.005] | 0.125 | 0.502 |
| hybrid | wasted_pages | 184 | +0.130 | [-0.011, +0.255] | 0.064 | 0.156 |
| hybrid | latency_seconds | 184 | +0.349 | [+0.324, +0.375] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 184 | -0.032 | [-0.053, -0.011] | 0.004 | 0.012 |
| multiquery | perspective_recall_at_k | 184 | -0.099 | [-0.127, -0.071] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 182 | -0.055 | [-0.110, +0.000] | 0.072 | 0.231 |
| multiquery | status_accuracy | 182 | -0.016 | [-0.071, +0.038] | 0.678 | 1.000 |
| multiquery | citation_precision_soft | 176 | -0.020 | [-0.045, +0.004] | 0.123 | 0.312 |
| multiquery | unsupported_claim_rate | 176 | +0.057 | [+0.000, +0.114] | 0.075 | 0.248 |
| multiquery | recall_at_k | 184 | -0.144 | [-0.169, -0.120] | 0.000 | 0.000 |
| multiquery | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | 0.486 |
| multiquery | pages_fetched | 184 | -0.038 | [-0.098, +0.005] | 0.262 | 0.524 |
| multiquery | wasted_pages | 184 | +0.174 | [+0.038, +0.310] | 0.016 | 0.066 |
| multiquery | latency_seconds | 184 | -0.159 | [-0.186, -0.132] | 0.000 | 0.000 |
| storm | aspect_coverage | 184 | -0.040 | [-0.062, -0.017] | 0.001 | 0.002 |
| storm | perspective_recall_at_k | 184 | -0.089 | [-0.119, -0.062] | 0.000 | 0.000 |
| storm | grounded_accuracy | 182 | -0.055 | [-0.110, -0.005] | 0.058 | 0.231 |
| storm | status_accuracy | 182 | -0.033 | [-0.088, +0.016] | 0.309 | 1.000 |
| storm | citation_precision_soft | 177 | -0.020 | [-0.047, +0.006] | 0.143 | 0.312 |
| storm | unsupported_claim_rate | 177 | +0.056 | [+0.006, +0.113] | 0.062 | 0.248 |
| storm | recall_at_k | 184 | -0.118 | [-0.143, -0.092] | 0.000 | 0.000 |
| storm | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | 0.486 |
| storm | pages_fetched | 184 | +0.016 | [-0.049, +0.082] | 0.780 | 0.780 |
| storm | wasted_pages | 184 | +0.147 | [+0.005, +0.288] | 0.052 | 0.156 |
| storm | latency_seconds | 184 | +0.193 | [+0.169, +0.217] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 184 | -0.026 | [-0.049, -0.003] | 0.021 | 0.021 |
| graphrag | perspective_recall_at_k | 184 | -0.091 | [-0.122, -0.063] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 182 | -0.044 | [-0.099, +0.011] | 0.162 | 0.231 |
| graphrag | status_accuracy | 182 | -0.033 | [-0.088, +0.016] | 0.312 | 1.000 |
| graphrag | citation_precision_soft | 174 | -0.022 | [-0.046, +0.004] | 0.094 | 0.312 |
| graphrag | unsupported_claim_rate | 174 | +0.046 | [-0.011, +0.098] | 0.171 | 0.248 |
| graphrag | recall_at_k | 184 | -0.144 | [-0.170, -0.119] | 0.000 | 0.000 |
| graphrag | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | 0.486 |
| graphrag | pages_fetched | 184 | -0.049 | [-0.109, -0.005] | 0.125 | 0.502 |
| graphrag | wasted_pages | 184 | +0.092 | [-0.049, +0.228] | 0.206 | 0.206 |
| graphrag | latency_seconds | 184 | +0.376 | [+0.349, +0.404] | 0.000 | 0.000 |
| confidence | aspect_coverage | 184 | +0.073 | [+0.046, +0.103] | 0.000 | 0.000 |
| confidence | perspective_recall_at_k | 184 | +0.180 | [+0.143, +0.215] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 182 | +0.077 | [+0.016, +0.143] | 0.024 | 0.121 |
| confidence | status_accuracy | 182 | +0.038 | [-0.027, +0.104] | 0.325 | 1.000 |
| confidence | citation_precision_soft | 177 | -0.049 | [-0.088, -0.009] | 0.017 | 0.086 |
| confidence | unsupported_claim_rate | 177 | -0.079 | [-0.147, -0.011] | 0.025 | 0.124 |
| confidence | recall_at_k | 184 | +0.170 | [+0.139, +0.201] | 0.000 | 0.000 |
| confidence | search_calls | 184 | +4.348 | [+4.130, +4.549] | 0.000 | 0.000 |
| confidence | pages_fetched | 184 | +8.554 | [+8.082, +8.978] | 0.000 | 0.000 |
| confidence | wasted_pages | 184 | +7.342 | [+6.918, +7.728] | 0.000 | 0.000 |
| confidence | latency_seconds | 184 | +0.911 | [+0.872, +0.952] | 0.000 | 0.000 |
| without_planner | aspect_coverage | 184 | -0.005 | [-0.028, +0.018] | 0.665 | — |
| without_planner | perspective_recall_at_k | 184 | -0.016 | [-0.046, +0.010] | 0.252 | — |
| without_planner | grounded_accuracy | 182 | -0.022 | [-0.066, +0.016] | 0.435 | — |
| without_planner | status_accuracy | 182 | +0.005 | [-0.038, +0.049] | 1.000 | — |
| without_planner | citation_precision_soft | 176 | -0.023 | [-0.050, +0.005] | 0.130 | — |
| without_planner | unsupported_claim_rate | 176 | +0.023 | [-0.017, +0.068] | 0.423 | — |
| without_planner | recall_at_k | 184 | -0.022 | [-0.048, +0.002] | 0.079 | — |
| without_planner | search_calls | 184 | +1.745 | [+1.571, +1.902] | 0.000 | — |
| without_planner | pages_fetched | 184 | +3.397 | [+3.043, +3.717] | 0.000 | — |
| without_planner | wasted_pages | 184 | +3.272 | [+2.918, +3.571] | 0.000 | — |
| without_planner | latency_seconds | 184 | +0.576 | [+0.544, +0.607] | 0.000 | — |
| without_feedback | aspect_coverage | 184 | -0.041 | [-0.063, -0.018] | 0.001 | — |
| without_feedback | perspective_recall_at_k | 184 | -0.089 | [-0.119, -0.062] | 0.000 | — |
| without_feedback | grounded_accuracy | 182 | -0.055 | [-0.110, -0.005] | 0.058 | — |
| without_feedback | status_accuracy | 182 | -0.033 | [-0.088, +0.016] | 0.309 | — |
| without_feedback | citation_precision_soft | 176 | -0.021 | [-0.049, +0.006] | 0.124 | — |
| without_feedback | unsupported_claim_rate | 176 | +0.057 | [+0.006, +0.114] | 0.063 | — |
| without_feedback | recall_at_k | 184 | -0.116 | [-0.141, -0.090] | 0.000 | — |
| without_feedback | search_calls | 184 | +0.054 | [+0.000, +0.130] | 0.150 | — |
| without_feedback | pages_fetched | 184 | +0.136 | [+0.022, +0.288] | 0.034 | — |
| without_feedback | wasted_pages | 184 | +0.255 | [+0.103, +0.424] | 0.002 | — |
| without_feedback | latency_seconds | 184 | +0.300 | [+0.273, +0.329] | 0.000 | — |
| without_dependencies | aspect_coverage | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | perspective_recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | grounded_accuracy | 182 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 182 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision_soft | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | unsupported_claim_rate | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 184 | +0.346 | [+0.322, +0.374] | 0.000 | — |
| without_contradiction | aspect_coverage | 184 | +0.001 | [-0.009, +0.012] | 0.814 | — |
| without_contradiction | perspective_recall_at_k | 184 | +0.000 | [-0.012, +0.012] | 0.973 | — |
| without_contradiction | grounded_accuracy | 182 | +0.005 | [-0.011, +0.027] | 1.000 | — |
| without_contradiction | status_accuracy | 182 | +0.000 | [-0.016, +0.016] | 1.000 | — |
| without_contradiction | citation_precision_soft | 178 | -0.004 | [-0.013, +0.003] | 0.328 | — |
| without_contradiction | unsupported_claim_rate | 178 | -0.006 | [-0.022, +0.011] | 1.000 | — |
| without_contradiction | recall_at_k | 184 | +0.002 | [-0.009, +0.011] | 0.781 | — |
| without_contradiction | search_calls | 184 | +0.043 | [+0.005, +0.098] | 0.123 | — |
| without_contradiction | pages_fetched | 184 | +0.087 | [+0.011, +0.196] | 0.123 | — |
| without_contradiction | wasted_pages | 184 | +0.043 | [-0.049, +0.147] | 0.453 | — |
| without_contradiction | latency_seconds | 184 | +0.255 | [+0.230, +0.281] | 0.000 | — |
| without_stopping | aspect_coverage | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | perspective_recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | grounded_accuracy | 182 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | status_accuracy | 182 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | citation_precision_soft | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | unsupported_claim_rate | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | — |
| without_stopping | pages_fetched | 184 | -0.033 | [-0.087, +0.000] | 0.505 | — |
| without_stopping | wasted_pages | 184 | -0.033 | [-0.087, +0.000] | 0.505 | — |
| without_stopping | latency_seconds | 184 | +0.257 | [+0.229, +0.284] | 0.000 | — |
| without_planner_feedback | aspect_coverage | 184 | -0.016 | [-0.041, +0.010] | 0.209 | — |
| without_planner_feedback | perspective_recall_at_k | 184 | +0.007 | [-0.024, +0.036] | 0.676 | — |
| without_planner_feedback | grounded_accuracy | 182 | -0.011 | [-0.055, +0.033] | 0.813 | — |
| without_planner_feedback | status_accuracy | 182 | +0.038 | [-0.016, +0.093] | 0.232 | — |
| without_planner_feedback | citation_precision_soft | 167 | -0.061 | [-0.092, -0.033] | 0.000 | — |
| without_planner_feedback | unsupported_claim_rate | 167 | +0.018 | [-0.030, +0.066] | 0.628 | — |
| without_planner_feedback | recall_at_k | 184 | -0.002 | [-0.030, +0.026] | 0.902 | — |
| without_planner_feedback | search_calls | 184 | +3.277 | [+3.185, +3.375] | 0.000 | — |
| without_planner_feedback | pages_fetched | 184 | +6.402 | [+6.163, +6.641] | 0.000 | — |
| without_planner_feedback | wasted_pages | 184 | +6.158 | [+5.913, +6.397] | 0.000 | — |
| without_planner_feedback | latency_seconds | 184 | +0.762 | [+0.731, +0.794] | 0.000 | — |
| without_dependencies_contradiction | aspect_coverage | 184 | +0.001 | [-0.009, +0.012] | 0.814 | — |
| without_dependencies_contradiction | perspective_recall_at_k | 184 | +0.000 | [-0.012, +0.012] | 0.973 | — |
| without_dependencies_contradiction | grounded_accuracy | 182 | +0.005 | [-0.011, +0.027] | 1.000 | — |
| without_dependencies_contradiction | status_accuracy | 182 | +0.000 | [-0.016, +0.016] | 1.000 | — |
| without_dependencies_contradiction | citation_precision_soft | 178 | -0.004 | [-0.013, +0.003] | 0.328 | — |
| without_dependencies_contradiction | unsupported_claim_rate | 178 | -0.006 | [-0.022, +0.011] | 1.000 | — |
| without_dependencies_contradiction | recall_at_k | 184 | +0.002 | [-0.009, +0.011] | 0.781 | — |
| without_dependencies_contradiction | search_calls | 184 | +0.043 | [+0.005, +0.098] | 0.123 | — |
| without_dependencies_contradiction | pages_fetched | 184 | +0.087 | [+0.011, +0.196] | 0.123 | — |
| without_dependencies_contradiction | wasted_pages | 184 | +0.043 | [-0.049, +0.147] | 0.453 | — |
| without_dependencies_contradiction | latency_seconds | 184 | +0.350 | [+0.325, +0.377] | 0.000 | — |
| ampwm_oracle | aspect_coverage | 184 | -0.018 | [-0.037, -0.001] | 0.046 | — |
| ampwm_oracle | perspective_recall_at_k | 184 | -0.031 | [-0.051, -0.013] | 0.002 | — |
| ampwm_oracle | grounded_accuracy | 182 | -0.016 | [-0.055, +0.022] | 0.590 | — |
| ampwm_oracle | status_accuracy | 182 | +0.005 | [-0.033, +0.049] | 1.000 | — |
| ampwm_oracle | citation_precision_soft | 178 | -0.011 | [-0.035, +0.011] | 0.378 | — |
| ampwm_oracle | unsupported_claim_rate | 178 | +0.017 | [-0.022, +0.056] | 0.586 | — |
| ampwm_oracle | recall_at_k | 184 | -0.027 | [-0.045, -0.011] | 0.002 | — |
| ampwm_oracle | search_calls | 184 | +0.005 | [+0.000, +0.016] | 1.000 | — |
| ampwm_oracle | pages_fetched | 184 | +0.000 | [-0.022, +0.027] | 1.000 | — |
| ampwm_oracle | wasted_pages | 184 | +0.033 | [-0.076, +0.152] | 0.656 | — |
| ampwm_oracle | latency_seconds | 184 | +0.205 | [+0.178, +0.233] | 0.000 | — |
| storm_oracle | aspect_coverage | 184 | -0.051 | [-0.074, -0.027] | 0.000 | — |
| storm_oracle | perspective_recall_at_k | 184 | -0.190 | [-0.224, -0.159] | 0.000 | — |
| storm_oracle | grounded_accuracy | 182 | -0.066 | [-0.121, -0.011] | 0.025 | — |
| storm_oracle | status_accuracy | 182 | -0.027 | [-0.077, +0.027] | 0.433 | — |
| storm_oracle | citation_precision_soft | 176 | -0.034 | [-0.063, -0.007] | 0.019 | — |
| storm_oracle | unsupported_claim_rate | 176 | +0.068 | [+0.011, +0.125] | 0.029 | — |
| storm_oracle | recall_at_k | 184 | -0.239 | [-0.268, -0.210] | 0.000 | — |
| storm_oracle | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | — |
| storm_oracle | pages_fetched | 184 | -0.027 | [-0.087, +0.022] | 0.507 | — |
| storm_oracle | wasted_pages | 184 | +0.185 | [+0.033, +0.332] | 0.017 | — |
| storm_oracle | latency_seconds | 184 | +0.220 | [+0.193, +0.248] | 0.000 | — |
