# perspectrum-test-m2

- tasks: 184
- data: runs\benchmarks\perspectrum-test
- runs: runs/v2/perspectrum-test
- metrics: m2 (docs/PREREGISTRATION.md, deviation 14)
- original: results/v2/perspectrum-test/evaluation.json
- config: configs/perspectrum.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5

| Variant | aspect_coverage | aspect_coverage_stance | perspective_recall_at_k | grounded_accuracy | grounded_balanced_accuracy | status_accuracy | status_balanced_accuracy | status_macro_f1 | citation_precision | citation_precision_soft | stance_f1 | stance_f1_soft | unsupported_claim_rate | one_sided_rate | abstention_rate | recall_at_k | audit_completeness | search_calls | pages_fetched |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.473 | 0.364 | 0.688 | 0.234 | 0.256 | 0.413 | 0.384 | 0.190 | 0.528 | 0.528 | 0.288 | 0.288 | 0.483 | 0.399 | 0.035 | 0.483 | 1.000 | 5.967 | 11.766 |
| hybrid | 0.501 | 0.384 | 0.781 | 0.288 | 0.319 | 0.451 | 0.384 | 0.197 | 0.556 | 0.556 | 0.311 | 0.311 | 0.429 | 0.379 | 0.041 | 0.628 | 1.000 | 6.000 | 11.815 |
| multiquery | 0.505 | 0.386 | 0.787 | 0.288 | 0.319 | 0.429 | 0.375 | 0.191 | 0.551 | 0.551 | 0.310 | 0.310 | 0.424 | 0.390 | 0.041 | 0.626 | 1.000 | 6.000 | 11.804 |
| storm | 0.512 | 0.387 | 0.777 | 0.288 | 0.319 | 0.446 | 0.410 | 0.203 | 0.554 | 0.554 | 0.305 | 0.305 | 0.416 | 0.388 | 0.035 | 0.601 | 1.000 | 6.000 | 11.750 |
| graphrag | 0.499 | 0.382 | 0.779 | 0.277 | 0.301 | 0.446 | 0.397 | 0.200 | 0.559 | 0.559 | 0.309 | 0.309 | 0.438 | 0.369 | 0.046 | 0.627 | 1.000 | 6.000 | 11.815 |
| confidence | 0.399 | 0.317 | 0.508 | 0.160 | 0.310 | 0.378 | 0.453 | 0.191 | 0.574 | 0.574 | 0.241 | 0.241 | 0.494 | 0.475 | 0.030 | 0.313 | 1.000 | 1.620 | 3.212 |
| without_planner | 0.477 | 0.363 | 0.704 | 0.255 | 0.336 | 0.408 | 0.397 | 0.187 | 0.539 | 0.539 | 0.291 | 0.291 | 0.478 | 0.410 | 0.035 | 0.505 | 1.000 | 4.223 | 8.370 |
| without_feedback | 0.514 | 0.387 | 0.777 | 0.288 | 0.319 | 0.446 | 0.410 | 0.204 | 0.557 | 0.557 | 0.306 | 0.306 | 0.412 | 0.384 | 0.041 | 0.598 | 1.000 | 5.913 | 11.630 |
| without_dependencies | 0.473 | 0.364 | 0.688 | 0.234 | 0.256 | 0.413 | 0.384 | 0.190 | 0.528 | 0.528 | 0.288 | 0.288 | 0.483 | 0.399 | 0.035 | 0.483 | 1.000 | 5.967 | 11.766 |
| without_contradiction | 0.471 | 0.367 | 0.688 | 0.228 | 0.254 | 0.413 | 0.384 | 0.189 | 0.533 | 0.533 | 0.289 | 0.289 | 0.489 | 0.399 | 0.035 | 0.481 | 1.000 | 5.924 | 11.679 |
| without_stopping | 0.473 | 0.364 | 0.688 | 0.234 | 0.256 | 0.413 | 0.384 | 0.190 | 0.528 | 0.528 | 0.288 | 0.288 | 0.483 | 0.399 | 0.035 | 0.483 | 1.000 | 6.000 | 11.799 |
| without_planner_feedback | 0.488 | 0.376 | 0.682 | 0.245 | 0.275 | 0.375 | 0.328 | 0.170 | 0.585 | 0.585 | 0.302 | 0.302 | 0.420 | 0.420 | 0.084 | 0.484 | 1.000 | 2.690 | 5.364 |
| without_dependencies_contradiction | 0.471 | 0.367 | 0.688 | 0.228 | 0.254 | 0.413 | 0.384 | 0.189 | 0.533 | 0.533 | 0.289 | 0.289 | 0.489 | 0.399 | 0.035 | 0.481 | 1.000 | 5.924 | 11.679 |
| ampwm_oracle | 0.491 | 0.374 | 0.719 | 0.250 | 0.319 | 0.408 | 0.382 | 0.188 | 0.539 | 0.539 | 0.298 | 0.298 | 0.472 | 0.399 | 0.035 | 0.510 | 1.000 | 5.962 | 11.766 |
| storm_oracle | 0.524 | 0.402 | 0.878 | 0.299 | 0.323 | 0.440 | 0.380 | 0.192 | 0.567 | 0.567 | 0.323 | 0.323 | 0.416 | 0.399 | 0.035 | 0.721 | 1.000 | 6.000 | 11.793 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 184 | -0.028 | [-0.051, -0.006] | 0.009 | 0.019 |
| hybrid | aspect_coverage_stance | 184 | -0.020 | [-0.041, +0.001] | 0.068 | 0.136 |
| hybrid | perspective_recall_at_k | 184 | -0.093 | [-0.122, -0.064] | 0.000 | 0.000 |
| hybrid | grounded_accuracy | 184 | -0.054 | [-0.109, +0.000] | 0.074 | 0.239 |
| hybrid | grounded_balanced_accuracy | 184 | -0.063 | [-0.185, +0.062] | 0.293 | 1.000 |
| hybrid | status_accuracy | 184 | -0.038 | [-0.092, +0.016] | 0.209 | 1.000 |
| hybrid | status_balanced_accuracy | 184 | -0.000 | [-0.075, +0.091] | 0.965 | 1.000 |
| hybrid | status_macro_f1 | 184 | -0.008 | [-0.037, +0.024] | 0.612 | 1.000 |
| hybrid | citation_precision | 175 | -0.022 | [-0.048, +0.003] | 0.078 | 0.312 |
| hybrid | citation_precision_soft | 175 | -0.022 | [-0.048, +0.003] | 0.078 | 0.312 |
| hybrid | stance_f1 | 184 | -0.023 | [-0.038, -0.008] | 0.005 | 0.014 |
| hybrid | stance_f1_soft | 184 | -0.023 | [-0.038, -0.008] | 0.005 | 0.014 |
| hybrid | unsupported_claim_rate | 175 | +0.051 | [-0.006, +0.109] | 0.105 | 0.315 |
| hybrid | one_sided_rate | 175 | +0.017 | [-0.040, +0.074] | 0.705 | 1.000 |
| hybrid | abstention_rate | 184 | -0.005 | [-0.033, +0.016] | 1.000 | 1.000 |
| hybrid | recall_at_k | 184 | -0.145 | [-0.170, -0.120] | 0.000 | 0.000 |
| hybrid | audit_completeness | 175 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | 0.486 |
| hybrid | pages_fetched | 184 | -0.049 | [-0.109, -0.005] | 0.125 | 0.502 |
| multiquery | aspect_coverage | 184 | -0.032 | [-0.053, -0.011] | 0.004 | 0.012 |
| multiquery | aspect_coverage_stance | 184 | -0.022 | [-0.042, -0.002] | 0.035 | 0.124 |
| multiquery | perspective_recall_at_k | 184 | -0.099 | [-0.127, -0.071] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 184 | -0.054 | [-0.109, +0.000] | 0.075 | 0.239 |
| multiquery | grounded_balanced_accuracy | 184 | -0.063 | [-0.185, +0.061] | 0.291 | 1.000 |
| multiquery | status_accuracy | 184 | -0.016 | [-0.071, +0.038] | 0.677 | 1.000 |
| multiquery | status_balanced_accuracy | 184 | +0.009 | [-0.067, +0.099] | 0.850 | 1.000 |
| multiquery | status_macro_f1 | 184 | -0.001 | [-0.031, +0.031] | 0.952 | 1.000 |
| multiquery | citation_precision | 176 | -0.020 | [-0.045, +0.004] | 0.123 | 0.312 |
| multiquery | citation_precision_soft | 176 | -0.020 | [-0.045, +0.004] | 0.123 | 0.312 |
| multiquery | stance_f1 | 184 | -0.022 | [-0.037, -0.008] | 0.003 | 0.014 |
| multiquery | stance_f1_soft | 184 | -0.022 | [-0.037, -0.008] | 0.003 | 0.014 |
| multiquery | unsupported_claim_rate | 176 | +0.057 | [+0.000, +0.114] | 0.072 | 0.289 |
| multiquery | one_sided_rate | 176 | +0.006 | [-0.051, +0.062] | 1.000 | 1.000 |
| multiquery | abstention_rate | 184 | -0.005 | [-0.027, +0.011] | 1.000 | 1.000 |
| multiquery | recall_at_k | 184 | -0.144 | [-0.169, -0.120] | 0.000 | 0.000 |
| multiquery | audit_completeness | 176 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | 0.486 |
| multiquery | pages_fetched | 184 | -0.038 | [-0.098, +0.005] | 0.262 | 0.524 |
| storm | aspect_coverage | 184 | -0.040 | [-0.062, -0.017] | 0.001 | 0.002 |
| storm | aspect_coverage_stance | 184 | -0.023 | [-0.043, -0.003] | 0.031 | 0.124 |
| storm | perspective_recall_at_k | 184 | -0.089 | [-0.119, -0.062] | 0.000 | 0.000 |
| storm | grounded_accuracy | 184 | -0.054 | [-0.109, -0.005] | 0.060 | 0.239 |
| storm | grounded_balanced_accuracy | 184 | -0.063 | [-0.187, +0.059] | 0.298 | 1.000 |
| storm | status_accuracy | 184 | -0.033 | [-0.087, +0.022] | 0.302 | 1.000 |
| storm | status_balanced_accuracy | 184 | -0.026 | [-0.131, +0.076] | 0.592 | 1.000 |
| storm | status_macro_f1 | 184 | -0.013 | [-0.050, +0.022] | 0.443 | 1.000 |
| storm | citation_precision | 177 | -0.020 | [-0.047, +0.006] | 0.143 | 0.312 |
| storm | citation_precision_soft | 177 | -0.020 | [-0.047, +0.006] | 0.143 | 0.312 |
| storm | stance_f1 | 184 | -0.017 | [-0.033, -0.004] | 0.018 | 0.024 |
| storm | stance_f1_soft | 184 | -0.017 | [-0.033, -0.004] | 0.018 | 0.024 |
| storm | unsupported_claim_rate | 177 | +0.062 | [+0.006, +0.113] | 0.035 | 0.176 |
| storm | one_sided_rate | 177 | +0.011 | [-0.040, +0.062] | 0.846 | 1.000 |
| storm | abstention_rate | 184 | +0.000 | [-0.016, +0.016] | 1.000 | 1.000 |
| storm | recall_at_k | 184 | -0.118 | [-0.143, -0.092] | 0.000 | 0.000 |
| storm | audit_completeness | 177 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | 0.486 |
| storm | pages_fetched | 184 | +0.016 | [-0.049, +0.082] | 0.780 | 0.780 |
| graphrag | aspect_coverage | 184 | -0.026 | [-0.049, -0.003] | 0.021 | 0.021 |
| graphrag | aspect_coverage_stance | 184 | -0.017 | [-0.038, +0.004] | 0.109 | 0.136 |
| graphrag | perspective_recall_at_k | 184 | -0.091 | [-0.122, -0.063] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 184 | -0.043 | [-0.098, +0.011] | 0.162 | 0.239 |
| graphrag | grounded_balanced_accuracy | 184 | -0.046 | [-0.169, +0.083] | 0.469 | 1.000 |
| graphrag | status_accuracy | 184 | -0.033 | [-0.087, +0.022] | 0.302 | 1.000 |
| graphrag | status_balanced_accuracy | 184 | -0.013 | [-0.118, +0.098] | 0.824 | 1.000 |
| graphrag | status_macro_f1 | 184 | -0.010 | [-0.047, +0.027] | 0.598 | 1.000 |
| graphrag | citation_precision | 174 | -0.022 | [-0.046, +0.004] | 0.094 | 0.312 |
| graphrag | citation_precision_soft | 174 | -0.022 | [-0.046, +0.004] | 0.094 | 0.312 |
| graphrag | stance_f1 | 184 | -0.020 | [-0.036, -0.005] | 0.012 | 0.024 |
| graphrag | stance_f1_soft | 184 | -0.020 | [-0.036, -0.005] | 0.012 | 0.024 |
| graphrag | unsupported_claim_rate | 174 | +0.040 | [-0.017, +0.092] | 0.229 | 0.458 |
| graphrag | one_sided_rate | 174 | +0.029 | [-0.023, +0.086] | 0.430 | 1.000 |
| graphrag | abstention_rate | 184 | -0.011 | [-0.038, +0.016] | 0.680 | 1.000 |
| graphrag | recall_at_k | 184 | -0.144 | [-0.170, -0.119] | 0.000 | 0.000 |
| graphrag | audit_completeness | 174 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | 0.486 |
| graphrag | pages_fetched | 184 | -0.049 | [-0.109, -0.005] | 0.125 | 0.502 |
| confidence | aspect_coverage | 184 | +0.073 | [+0.046, +0.103] | 0.000 | 0.000 |
| confidence | aspect_coverage_stance | 184 | +0.047 | [+0.022, +0.073] | 0.001 | 0.003 |
| confidence | perspective_recall_at_k | 184 | +0.180 | [+0.143, +0.215] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 184 | +0.073 | [+0.011, +0.136] | 0.026 | 0.130 |
| confidence | grounded_balanced_accuracy | 184 | -0.054 | [-0.156, +0.040] | 0.292 | 1.000 |
| confidence | status_accuracy | 184 | +0.035 | [-0.033, +0.101] | 0.346 | 1.000 |
| confidence | status_balanced_accuracy | 184 | -0.069 | [-0.178, +0.025] | 0.184 | 0.920 |
| confidence | status_macro_f1 | 184 | -0.002 | [-0.038, +0.033] | 0.937 | 1.000 |
| confidence | citation_precision | 177 | -0.049 | [-0.088, -0.009] | 0.017 | 0.085 |
| confidence | citation_precision_soft | 177 | -0.049 | [-0.088, -0.009] | 0.017 | 0.085 |
| confidence | stance_f1 | 184 | +0.047 | [+0.026, +0.069] | 0.000 | 0.000 |
| confidence | stance_f1_soft | 184 | +0.047 | [+0.026, +0.069] | 0.000 | 0.000 |
| confidence | unsupported_claim_rate | 177 | -0.008 | [-0.088, +0.071] | 0.881 | 0.881 |
| confidence | one_sided_rate | 177 | -0.073 | [-0.147, +0.000] | 0.075 | 0.377 |
| confidence | abstention_rate | 184 | +0.005 | [-0.011, +0.027] | 1.000 | 1.000 |
| confidence | recall_at_k | 184 | +0.170 | [+0.139, +0.201] | 0.000 | 0.000 |
| confidence | audit_completeness | 177 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| confidence | search_calls | 184 | +4.348 | [+4.130, +4.549] | 0.000 | 0.000 |
| confidence | pages_fetched | 184 | +8.554 | [+8.082, +8.978] | 0.000 | 0.000 |
| without_planner | aspect_coverage | 184 | -0.005 | [-0.028, +0.018] | 0.665 | — |
| without_planner | aspect_coverage_stance | 184 | +0.001 | [-0.021, +0.023] | 0.888 | — |
| without_planner | perspective_recall_at_k | 184 | -0.016 | [-0.046, +0.010] | 0.252 | — |
| without_planner | grounded_accuracy | 184 | -0.022 | [-0.065, +0.016] | 0.415 | — |
| without_planner | grounded_balanced_accuracy | 184 | -0.080 | [-0.178, +0.012] | 0.088 | — |
| without_planner | status_accuracy | 184 | +0.005 | [-0.038, +0.049] | 1.000 | — |
| without_planner | status_balanced_accuracy | 184 | -0.013 | [-0.089, +0.046] | 0.766 | — |
| without_planner | status_macro_f1 | 184 | +0.002 | [-0.023, +0.027] | 0.870 | — |
| without_planner | citation_precision | 176 | -0.023 | [-0.050, +0.005] | 0.130 | — |
| without_planner | citation_precision_soft | 176 | -0.023 | [-0.050, +0.005] | 0.130 | — |
| without_planner | stance_f1 | 184 | -0.003 | [-0.019, +0.014] | 0.696 | — |
| without_planner | stance_f1_soft | 184 | -0.003 | [-0.019, +0.014] | 0.696 | — |
| without_planner | unsupported_claim_rate | 176 | +0.017 | [-0.028, +0.063] | 0.645 | — |
| without_planner | one_sided_rate | 176 | -0.011 | [-0.062, +0.040] | 0.822 | — |
| without_planner | abstention_rate | 184 | +0.000 | [-0.022, +0.022] | 1.000 | — |
| without_planner | recall_at_k | 184 | -0.022 | [-0.048, +0.002] | 0.079 | — |
| without_planner | audit_completeness | 176 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner | search_calls | 184 | +1.745 | [+1.571, +1.902] | 0.000 | — |
| without_planner | pages_fetched | 184 | +3.397 | [+3.043, +3.717] | 0.000 | — |
| without_feedback | aspect_coverage | 184 | -0.041 | [-0.063, -0.018] | 0.001 | — |
| without_feedback | aspect_coverage_stance | 184 | -0.023 | [-0.043, -0.003] | 0.031 | — |
| without_feedback | perspective_recall_at_k | 184 | -0.089 | [-0.119, -0.062] | 0.000 | — |
| without_feedback | grounded_accuracy | 184 | -0.054 | [-0.109, -0.005] | 0.060 | — |
| without_feedback | grounded_balanced_accuracy | 184 | -0.063 | [-0.187, +0.059] | 0.298 | — |
| without_feedback | status_accuracy | 184 | -0.033 | [-0.087, +0.022] | 0.302 | — |
| without_feedback | status_balanced_accuracy | 184 | -0.026 | [-0.131, +0.076] | 0.592 | — |
| without_feedback | status_macro_f1 | 184 | -0.014 | [-0.051, +0.022] | 0.423 | — |
| without_feedback | citation_precision | 176 | -0.021 | [-0.049, +0.006] | 0.124 | — |
| without_feedback | citation_precision_soft | 176 | -0.021 | [-0.049, +0.006] | 0.124 | — |
| without_feedback | stance_f1 | 184 | -0.017 | [-0.033, -0.004] | 0.017 | — |
| without_feedback | stance_f1_soft | 184 | -0.017 | [-0.033, -0.004] | 0.017 | — |
| without_feedback | unsupported_claim_rate | 176 | +0.062 | [+0.006, +0.114] | 0.030 | — |
| without_feedback | one_sided_rate | 176 | +0.011 | [-0.040, +0.062] | 0.842 | — |
| without_feedback | abstention_rate | 184 | -0.005 | [-0.027, +0.011] | 1.000 | — |
| without_feedback | recall_at_k | 184 | -0.116 | [-0.141, -0.090] | 0.000 | — |
| without_feedback | audit_completeness | 176 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_feedback | search_calls | 184 | +0.054 | [+0.000, +0.130] | 0.150 | — |
| without_feedback | pages_fetched | 184 | +0.136 | [+0.022, +0.288] | 0.034 | — |
| without_dependencies | aspect_coverage | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | aspect_coverage_stance | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | perspective_recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | grounded_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | grounded_balanced_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_balanced_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_macro_f1 | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision_soft | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | stance_f1 | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | stance_f1_soft | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | unsupported_claim_rate | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | one_sided_rate | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | abstention_rate | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | audit_completeness | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_contradiction | aspect_coverage | 184 | +0.001 | [-0.009, +0.012] | 0.814 | — |
| without_contradiction | aspect_coverage_stance | 184 | -0.002 | [-0.011, +0.005] | 0.612 | — |
| without_contradiction | perspective_recall_at_k | 184 | +0.000 | [-0.012, +0.012] | 0.973 | — |
| without_contradiction | grounded_accuracy | 184 | +0.005 | [-0.011, +0.027] | 1.000 | — |
| without_contradiction | grounded_balanced_accuracy | 184 | +0.002 | [-0.005, +0.010] | 0.745 | — |
| without_contradiction | status_accuracy | 184 | +0.000 | [-0.016, +0.016] | 1.000 | — |
| without_contradiction | status_balanced_accuracy | 184 | +0.000 | [-0.006, +0.007] | 1.000 | — |
| without_contradiction | status_macro_f1 | 184 | +0.000 | [-0.004, +0.006] | 0.983 | — |
| without_contradiction | citation_precision | 178 | -0.004 | [-0.013, +0.003] | 0.328 | — |
| without_contradiction | citation_precision_soft | 178 | -0.004 | [-0.013, +0.003] | 0.328 | — |
| without_contradiction | stance_f1 | 184 | -0.001 | [-0.007, +0.005] | 0.789 | — |
| without_contradiction | stance_f1_soft | 184 | -0.001 | [-0.007, +0.005] | 0.789 | — |
| without_contradiction | unsupported_claim_rate | 178 | -0.006 | [-0.028, +0.011] | 1.000 | — |
| without_contradiction | one_sided_rate | 178 | +0.000 | [-0.017, +0.017] | 1.000 | — |
| without_contradiction | abstention_rate | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_contradiction | recall_at_k | 184 | +0.002 | [-0.009, +0.011] | 0.781 | — |
| without_contradiction | audit_completeness | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_contradiction | search_calls | 184 | +0.043 | [+0.005, +0.098] | 0.123 | — |
| without_contradiction | pages_fetched | 184 | +0.087 | [+0.011, +0.196] | 0.123 | — |
| without_stopping | aspect_coverage | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | aspect_coverage_stance | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | perspective_recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | grounded_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | grounded_balanced_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | status_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | status_balanced_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | status_macro_f1 | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | citation_precision | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | citation_precision_soft | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | stance_f1 | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | stance_f1_soft | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | unsupported_claim_rate | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | one_sided_rate | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | abstention_rate | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | audit_completeness | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | — |
| without_stopping | pages_fetched | 184 | -0.033 | [-0.087, +0.000] | 0.505 | — |
| without_planner_feedback | aspect_coverage | 184 | -0.016 | [-0.041, +0.010] | 0.209 | — |
| without_planner_feedback | aspect_coverage_stance | 184 | -0.012 | [-0.034, +0.009] | 0.290 | — |
| without_planner_feedback | perspective_recall_at_k | 184 | +0.007 | [-0.024, +0.036] | 0.676 | — |
| without_planner_feedback | grounded_accuracy | 184 | -0.011 | [-0.054, +0.038] | 0.815 | — |
| without_planner_feedback | grounded_balanced_accuracy | 184 | -0.020 | [-0.125, +0.092] | 0.721 | — |
| without_planner_feedback | status_accuracy | 184 | +0.038 | [-0.016, +0.092] | 0.228 | — |
| without_planner_feedback | status_balanced_accuracy | 184 | +0.056 | [-0.054, +0.172] | 0.343 | — |
| without_planner_feedback | status_macro_f1 | 184 | +0.020 | [-0.014, +0.055] | 0.277 | — |
| without_planner_feedback | citation_precision | 167 | -0.061 | [-0.092, -0.033] | 0.000 | — |
| without_planner_feedback | citation_precision_soft | 167 | -0.061 | [-0.092, -0.033] | 0.000 | — |
| without_planner_feedback | stance_f1 | 184 | -0.014 | [-0.032, +0.005] | 0.138 | — |
| without_planner_feedback | stance_f1_soft | 184 | -0.014 | [-0.032, +0.005] | 0.138 | — |
| without_planner_feedback | unsupported_claim_rate | 167 | +0.066 | [+0.006, +0.126] | 0.043 | — |
| without_planner_feedback | one_sided_rate | 167 | -0.030 | [-0.090, +0.030] | 0.442 | — |
| without_planner_feedback | abstention_rate | 184 | -0.049 | [-0.087, -0.011] | 0.025 | — |
| without_planner_feedback | recall_at_k | 184 | -0.002 | [-0.030, +0.026] | 0.902 | — |
| without_planner_feedback | audit_completeness | 167 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner_feedback | search_calls | 184 | +3.277 | [+3.185, +3.375] | 0.000 | — |
| without_planner_feedback | pages_fetched | 184 | +6.402 | [+6.163, +6.641] | 0.000 | — |
| without_dependencies_contradiction | aspect_coverage | 184 | +0.001 | [-0.009, +0.012] | 0.814 | — |
| without_dependencies_contradiction | aspect_coverage_stance | 184 | -0.002 | [-0.011, +0.005] | 0.612 | — |
| without_dependencies_contradiction | perspective_recall_at_k | 184 | +0.000 | [-0.012, +0.012] | 0.973 | — |
| without_dependencies_contradiction | grounded_accuracy | 184 | +0.005 | [-0.011, +0.027] | 1.000 | — |
| without_dependencies_contradiction | grounded_balanced_accuracy | 184 | +0.002 | [-0.005, +0.010] | 0.745 | — |
| without_dependencies_contradiction | status_accuracy | 184 | +0.000 | [-0.016, +0.016] | 1.000 | — |
| without_dependencies_contradiction | status_balanced_accuracy | 184 | +0.000 | [-0.006, +0.007] | 1.000 | — |
| without_dependencies_contradiction | status_macro_f1 | 184 | +0.000 | [-0.004, +0.006] | 0.983 | — |
| without_dependencies_contradiction | citation_precision | 178 | -0.004 | [-0.013, +0.003] | 0.328 | — |
| without_dependencies_contradiction | citation_precision_soft | 178 | -0.004 | [-0.013, +0.003] | 0.328 | — |
| without_dependencies_contradiction | stance_f1 | 184 | -0.001 | [-0.007, +0.005] | 0.789 | — |
| without_dependencies_contradiction | stance_f1_soft | 184 | -0.001 | [-0.007, +0.005] | 0.789 | — |
| without_dependencies_contradiction | unsupported_claim_rate | 178 | -0.006 | [-0.028, +0.011] | 1.000 | — |
| without_dependencies_contradiction | one_sided_rate | 178 | +0.000 | [-0.017, +0.017] | 1.000 | — |
| without_dependencies_contradiction | abstention_rate | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies_contradiction | recall_at_k | 184 | +0.002 | [-0.009, +0.011] | 0.781 | — |
| without_dependencies_contradiction | audit_completeness | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies_contradiction | search_calls | 184 | +0.043 | [+0.005, +0.098] | 0.123 | — |
| without_dependencies_contradiction | pages_fetched | 184 | +0.087 | [+0.011, +0.196] | 0.123 | — |
| ampwm_oracle | aspect_coverage | 184 | -0.018 | [-0.037, -0.001] | 0.046 | — |
| ampwm_oracle | aspect_coverage_stance | 184 | -0.009 | [-0.026, +0.006] | 0.280 | — |
| ampwm_oracle | perspective_recall_at_k | 184 | -0.031 | [-0.051, -0.013] | 0.002 | — |
| ampwm_oracle | grounded_accuracy | 184 | -0.016 | [-0.054, +0.022] | 0.571 | — |
| ampwm_oracle | grounded_balanced_accuracy | 184 | -0.063 | [-0.161, +0.021] | 0.177 | — |
| ampwm_oracle | status_accuracy | 184 | +0.005 | [-0.038, +0.043] | 1.000 | — |
| ampwm_oracle | status_balanced_accuracy | 184 | +0.002 | [-0.047, +0.049] | 0.948 | — |
| ampwm_oracle | status_macro_f1 | 184 | +0.002 | [-0.020, +0.023] | 0.828 | — |
| ampwm_oracle | citation_precision | 178 | -0.011 | [-0.035, +0.011] | 0.378 | — |
| ampwm_oracle | citation_precision_soft | 178 | -0.011 | [-0.035, +0.011] | 0.378 | — |
| ampwm_oracle | stance_f1 | 184 | -0.010 | [-0.022, +0.003] | 0.143 | — |
| ampwm_oracle | stance_f1_soft | 184 | -0.010 | [-0.022, +0.003] | 0.143 | — |
| ampwm_oracle | unsupported_claim_rate | 178 | +0.011 | [-0.034, +0.056] | 0.806 | — |
| ampwm_oracle | one_sided_rate | 178 | +0.000 | [-0.045, +0.045] | 1.000 | — |
| ampwm_oracle | abstention_rate | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| ampwm_oracle | recall_at_k | 184 | -0.027 | [-0.045, -0.011] | 0.002 | — |
| ampwm_oracle | audit_completeness | 178 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| ampwm_oracle | search_calls | 184 | +0.005 | [+0.000, +0.016] | 1.000 | — |
| ampwm_oracle | pages_fetched | 184 | +0.000 | [-0.022, +0.027] | 1.000 | — |
| storm_oracle | aspect_coverage | 184 | -0.051 | [-0.074, -0.027] | 0.000 | — |
| storm_oracle | aspect_coverage_stance | 184 | -0.037 | [-0.059, -0.015] | 0.001 | — |
| storm_oracle | perspective_recall_at_k | 184 | -0.190 | [-0.224, -0.159] | 0.000 | — |
| storm_oracle | grounded_accuracy | 184 | -0.065 | [-0.120, -0.011] | 0.028 | — |
| storm_oracle | grounded_balanced_accuracy | 184 | -0.067 | [-0.189, +0.057] | 0.266 | — |
| storm_oracle | status_accuracy | 184 | -0.027 | [-0.082, +0.027] | 0.421 | — |
| storm_oracle | status_balanced_accuracy | 184 | +0.004 | [-0.072, +0.096] | 0.945 | — |
| storm_oracle | status_macro_f1 | 184 | -0.002 | [-0.032, +0.030] | 0.853 | — |
| storm_oracle | citation_precision | 176 | -0.034 | [-0.063, -0.007] | 0.019 | — |
| storm_oracle | citation_precision_soft | 176 | -0.034 | [-0.063, -0.007] | 0.019 | — |
| storm_oracle | stance_f1 | 184 | -0.035 | [-0.054, -0.018] | 0.000 | — |
| storm_oracle | stance_f1_soft | 184 | -0.035 | [-0.054, -0.018] | 0.000 | — |
| storm_oracle | unsupported_claim_rate | 176 | +0.062 | [+0.011, +0.125] | 0.050 | — |
| storm_oracle | one_sided_rate | 176 | +0.000 | [-0.062, +0.057] | 1.000 | — |
| storm_oracle | abstention_rate | 184 | +0.000 | [-0.022, +0.022] | 1.000 | — |
| storm_oracle | recall_at_k | 184 | -0.239 | [-0.268, -0.210] | 0.000 | — |
| storm_oracle | audit_completeness | 176 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| storm_oracle | search_calls | 184 | -0.033 | [-0.071, -0.005] | 0.121 | — |
| storm_oracle | pages_fetched | 184 | -0.027 | [-0.087, +0.022] | 0.507 | — |

Always answering the most frequent gold status (disputed): status accuracy 0.826, balanced 0.333, macro-F1 0.302.

Original (m1) → revised (m2), for metrics whose definition changed:

| Variant | grounded_accuracy | status_accuracy | citation_precision | citation_precision_soft | stance_f1 | stance_f1_soft | unsupported_claim_rate | audit_completeness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.236 → 0.234 | 0.418 → 0.413 | 0.004 → 0.528 | 0.520 → 0.528 | 0.001 → 0.288 | 0.283 → 0.288 | 0.758 → 0.483 | 1.000 → 1.000 |
| hybrid | 0.291 → 0.288 | 0.456 → 0.451 | 0.006 → 0.556 | 0.548 → 0.556 | 0.002 → 0.311 | 0.305 → 0.311 | 0.701 → 0.429 | 1.000 → 1.000 |
| multiquery | 0.291 → 0.288 | 0.434 → 0.429 | 0.005 → 0.551 | 0.543 → 0.551 | 0.002 → 0.310 | 0.305 → 0.310 | 0.701 → 0.424 | 1.000 → 1.000 |
| storm | 0.291 → 0.288 | 0.451 → 0.446 | 0.007 → 0.554 | 0.546 → 0.554 | 0.003 → 0.305 | 0.300 → 0.305 | 0.702 → 0.416 | 1.000 → 1.000 |
| graphrag | 0.280 → 0.277 | 0.451 → 0.446 | 0.006 → 0.559 | 0.550 → 0.559 | 0.002 → 0.309 | 0.303 → 0.309 | 0.710 → 0.438 | 1.000 → 1.000 |
| confidence | 0.159 → 0.160 | 0.379 → 0.378 | 0.002 → 0.574 | 0.565 → 0.574 | 0.001 → 0.241 | 0.236 → 0.241 | 0.838 → 0.494 | 1.000 → 1.000 |
| without_planner | 0.258 → 0.255 | 0.412 → 0.408 | 0.005 → 0.539 | 0.531 → 0.539 | 0.002 → 0.291 | 0.286 → 0.291 | 0.736 → 0.478 | 1.000 → 1.000 |
| without_feedback | 0.291 → 0.288 | 0.451 → 0.446 | 0.007 → 0.557 | 0.549 → 0.557 | 0.003 → 0.306 | 0.300 → 0.306 | 0.701 → 0.412 | 1.000 → 1.000 |
| without_dependencies | 0.236 → 0.234 | 0.418 → 0.413 | 0.004 → 0.528 | 0.520 → 0.528 | 0.001 → 0.288 | 0.283 → 0.288 | 0.758 → 0.483 | 1.000 → 1.000 |
| without_contradiction | 0.231 → 0.228 | 0.418 → 0.413 | 0.004 → 0.533 | 0.524 → 0.533 | 0.001 → 0.289 | 0.284 → 0.289 | 0.764 → 0.489 | 1.000 → 1.000 |
| without_stopping | 0.236 → 0.234 | 0.418 → 0.413 | 0.004 → 0.528 | 0.520 → 0.528 | 0.001 → 0.288 | 0.283 → 0.288 | 0.758 → 0.483 | 1.000 → 1.000 |
| without_planner_feedback | 0.247 → 0.245 | 0.379 → 0.375 | 0.005 → 0.585 | 0.576 → 0.585 | 0.002 → 0.302 | 0.297 → 0.302 | 0.734 → 0.420 | 1.000 → 1.000 |
| without_dependencies_contradiction | 0.231 → 0.228 | 0.418 → 0.413 | 0.004 → 0.533 | 0.524 → 0.533 | 0.001 → 0.289 | 0.284 → 0.289 | 0.764 → 0.489 | 1.000 → 1.000 |
| ampwm_oracle | 0.253 → 0.250 | 0.412 → 0.408 | 0.004 → 0.539 | 0.530 → 0.539 | 0.001 → 0.298 | 0.292 → 0.298 | 0.742 → 0.472 | 1.000 → 1.000 |
| storm_oracle | 0.302 → 0.299 | 0.445 → 0.440 | 0.005 → 0.567 | 0.559 → 0.567 | 0.002 → 0.323 | 0.318 → 0.323 | 0.691 → 0.416 | 1.000 → 1.000 |
