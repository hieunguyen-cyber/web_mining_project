# fever300-v4-m2

- tasks: 300
- data: runs\benchmarks\fever300
- runs: runs/v2/fever300-v4
- metrics: m2 (docs/PREREGISTRATION.md, deviation 14)
- original: results/v2/fever300-v4/evaluation.json
- config: configs/fever-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5

| Variant | grounded_accuracy | grounded_balanced_accuracy | status_accuracy | status_balanced_accuracy | status_macro_f1 | verdict_accuracy | fever_score | citation_precision | citation_precision_soft | stance_f1 | stance_f1_soft | unsupported_claim_rate | one_sided_rate | abstention_rate | recall_at_k | audit_completeness | search_calls | pages_fetched |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.685 | 0.684 | 0.738 | 0.737 | 0.445 | 0.740 | 0.670 | 0.509 | 0.509 | 0.514 | 0.514 | 0.178 | 0.052 | 0.110 | 0.940 | 1.000 | 1.757 | 2.943 |
| hybrid | 0.661 | 0.661 | 0.728 | 0.727 | 0.443 | 0.727 | 0.637 | 0.473 | 0.473 | 0.468 | 0.468 | 0.219 | 0.053 | 0.135 | 0.961 | 1.000 | 4.000 | 5.750 |
| multiquery | 0.664 | 0.664 | 0.721 | 0.721 | 0.440 | 0.720 | 0.640 | 0.475 | 0.475 | 0.470 | 0.470 | 0.207 | 0.053 | 0.135 | 0.968 | 1.000 | 4.000 | 5.790 |
| storm | 0.668 | 0.667 | 0.721 | 0.721 | 0.441 | 0.720 | 0.643 | 0.477 | 0.477 | 0.473 | 0.473 | 0.207 | 0.053 | 0.135 | 0.977 | 1.000 | 4.000 | 5.650 |
| graphrag | 0.658 | 0.657 | 0.718 | 0.717 | 0.439 | 0.717 | 0.640 | 0.478 | 0.478 | 0.470 | 0.470 | 0.208 | 0.048 | 0.140 | 0.962 | 1.000 | 4.000 | 5.707 |
| confidence | 0.681 | 0.681 | 0.735 | 0.734 | 0.445 | 0.737 | 0.663 | 0.519 | 0.519 | 0.521 | 0.521 | 0.184 | 0.052 | 0.110 | 0.930 | 1.000 | 2.203 | 3.307 |
| without_planner | 0.674 | 0.674 | 0.732 | 0.731 | 0.444 | 0.733 | 0.657 | 0.512 | 0.512 | 0.513 | 0.513 | 0.191 | 0.046 | 0.115 | 0.930 | 1.000 | 1.777 | 2.973 |
| without_feedback | 0.668 | 0.667 | 0.721 | 0.721 | 0.441 | 0.720 | 0.643 | 0.477 | 0.477 | 0.473 | 0.473 | 0.207 | 0.053 | 0.135 | 0.977 | 1.000 | 3.620 | 5.617 |
| without_dependencies | 0.685 | 0.684 | 0.738 | 0.737 | 0.445 | 0.740 | 0.670 | 0.509 | 0.509 | 0.514 | 0.514 | 0.178 | 0.052 | 0.110 | 0.940 | 1.000 | 1.757 | 2.943 |
| without_contradiction | 0.668 | 0.667 | 0.728 | 0.727 | 0.440 | 0.730 | 0.657 | 0.518 | 0.518 | 0.527 | 0.527 | 0.199 | 0.051 | 0.100 | 0.910 | 1.000 | 1.293 | 2.243 |
| without_stopping | 0.661 | 0.661 | 0.725 | 0.724 | 0.440 | 0.723 | 0.640 | 0.472 | 0.472 | 0.467 | 0.467 | 0.208 | 0.054 | 0.140 | 0.950 | 1.000 | 2.873 | 4.557 |
| without_planner_feedback | 0.671 | 0.671 | 0.718 | 0.718 | 0.437 | 0.717 | 0.653 | 0.491 | 0.491 | 0.471 | 0.471 | 0.178 | 0.043 | 0.170 | 0.941 | 1.000 | 1.937 | 3.303 |
| without_dependencies_contradiction | 0.668 | 0.667 | 0.728 | 0.727 | 0.440 | 0.730 | 0.657 | 0.518 | 0.518 | 0.527 | 0.527 | 0.199 | 0.051 | 0.100 | 0.910 | 1.000 | 1.293 | 2.243 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 298 | +0.023 | [-0.010, +0.057] | 0.243 | 0.973 |
| hybrid | grounded_balanced_accuracy | 300 | +0.023 | [-0.011, +0.057] | 0.201 | 0.804 |
| hybrid | status_accuracy | 298 | +0.010 | [-0.017, +0.037] | 0.635 | 1.000 |
| hybrid | status_balanced_accuracy | 300 | +0.010 | [-0.019, +0.036] | 0.535 | 1.000 |
| hybrid | status_macro_f1 | 300 | +0.002 | [-0.015, +0.125] | 0.654 | 1.000 |
| hybrid | verdict_accuracy | 300 | +0.013 | [-0.017, +0.040] | 0.474 | 1.000 |
| hybrid | fever_score | 300 | +0.033 | [+0.000, +0.070] | 0.083 | 0.416 |
| hybrid | citation_precision | 168 | +0.015 | [-0.007, +0.040] | 0.212 | 1.000 |
| hybrid | citation_precision_soft | 168 | +0.015 | [-0.007, +0.040] | 0.212 | 1.000 |
| hybrid | stance_f1 | 196 | +0.046 | [+0.014, +0.079] | 0.005 | 0.026 |
| hybrid | stance_f1_soft | 196 | +0.046 | [+0.014, +0.079] | 0.005 | 0.026 |
| hybrid | unsupported_claim_rate | 168 | -0.030 | [-0.071, +0.012] | 0.266 | 1.000 |
| hybrid | one_sided_rate | 168 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | abstention_rate | 200 | -0.025 | [-0.050, +0.000] | 0.126 | 0.502 |
| hybrid | recall_at_k | 200 | -0.021 | [-0.051, +0.004] | 0.186 | 0.394 |
| hybrid | audit_completeness | 209 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | search_calls | 300 | -2.243 | [-2.310, -2.173] | 0.000 | 0.000 |
| hybrid | pages_fetched | 300 | -2.807 | [-3.057, -2.560] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 298 | +0.020 | [-0.013, +0.057] | 0.341 | 1.000 |
| multiquery | grounded_balanced_accuracy | 300 | +0.020 | [-0.016, +0.053] | 0.292 | 0.876 |
| multiquery | status_accuracy | 298 | +0.017 | [-0.013, +0.047] | 0.380 | 1.000 |
| multiquery | status_balanced_accuracy | 300 | +0.017 | [-0.015, +0.046] | 0.321 | 1.000 |
| multiquery | status_macro_f1 | 300 | +0.005 | [-0.013, +0.129] | 0.453 | 1.000 |
| multiquery | verdict_accuracy | 300 | +0.020 | [-0.010, +0.050] | 0.289 | 1.000 |
| multiquery | fever_score | 300 | +0.030 | [-0.007, +0.063] | 0.138 | 0.503 |
| multiquery | citation_precision | 167 | +0.014 | [-0.009, +0.037] | 0.265 | 1.000 |
| multiquery | citation_precision_soft | 167 | +0.014 | [-0.009, +0.037] | 0.265 | 1.000 |
| multiquery | stance_f1 | 196 | +0.043 | [+0.010, +0.079] | 0.015 | 0.045 |
| multiquery | stance_f1_soft | 196 | +0.043 | [+0.010, +0.079] | 0.015 | 0.045 |
| multiquery | unsupported_claim_rate | 167 | -0.018 | [-0.060, +0.024] | 0.548 | 1.000 |
| multiquery | one_sided_rate | 167 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | abstention_rate | 200 | -0.025 | [-0.055, +0.000] | 0.191 | 0.572 |
| multiquery | recall_at_k | 200 | -0.028 | [-0.055, -0.010] | 0.035 | 0.138 |
| multiquery | audit_completeness | 208 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | search_calls | 300 | -2.243 | [-2.310, -2.173] | 0.000 | 0.000 |
| multiquery | pages_fetched | 300 | -2.847 | [-3.087, -2.603] | 0.000 | 0.000 |
| storm | grounded_accuracy | 298 | +0.017 | [-0.017, +0.050] | 0.421 | 1.000 |
| storm | grounded_balanced_accuracy | 300 | +0.016 | [-0.018, +0.048] | 0.357 | 0.876 |
| storm | status_accuracy | 298 | +0.017 | [-0.013, +0.047] | 0.378 | 1.000 |
| storm | status_balanced_accuracy | 300 | +0.016 | [-0.015, +0.045] | 0.312 | 1.000 |
| storm | status_macro_f1 | 300 | +0.004 | [-0.013, +0.132] | 0.449 | 1.000 |
| storm | verdict_accuracy | 300 | +0.020 | [-0.010, +0.050] | 0.287 | 1.000 |
| storm | fever_score | 300 | +0.027 | [-0.007, +0.060] | 0.178 | 0.503 |
| storm | citation_precision | 167 | +0.012 | [-0.013, +0.038] | 0.378 | 1.000 |
| storm | citation_precision_soft | 167 | +0.012 | [-0.013, +0.038] | 0.378 | 1.000 |
| storm | stance_f1 | 196 | +0.041 | [+0.006, +0.077] | 0.025 | 0.049 |
| storm | stance_f1_soft | 196 | +0.041 | [+0.006, +0.077] | 0.025 | 0.049 |
| storm | unsupported_claim_rate | 167 | -0.018 | [-0.054, +0.018] | 0.509 | 1.000 |
| storm | one_sided_rate | 167 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | abstention_rate | 200 | -0.025 | [-0.055, +0.000] | 0.191 | 0.572 |
| storm | recall_at_k | 200 | -0.037 | [-0.066, -0.014] | 0.009 | 0.043 |
| storm | audit_completeness | 208 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | search_calls | 300 | -2.243 | [-2.310, -2.173] | 0.000 | 0.000 |
| storm | pages_fetched | 300 | -2.707 | [-2.953, -2.460] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 298 | +0.027 | [-0.007, +0.060] | 0.183 | 0.914 |
| graphrag | grounded_balanced_accuracy | 300 | +0.027 | [-0.009, +0.060] | 0.150 | 0.750 |
| graphrag | status_accuracy | 298 | +0.020 | [-0.010, +0.047] | 0.260 | 1.000 |
| graphrag | status_balanced_accuracy | 300 | +0.020 | [-0.011, +0.048] | 0.207 | 1.000 |
| graphrag | status_macro_f1 | 300 | +0.006 | [-0.011, +0.132] | 0.333 | 1.000 |
| graphrag | verdict_accuracy | 300 | +0.023 | [-0.007, +0.053] | 0.182 | 0.909 |
| graphrag | fever_score | 300 | +0.030 | [-0.007, +0.063] | 0.126 | 0.503 |
| graphrag | citation_precision | 167 | +0.013 | [-0.009, +0.036] | 0.282 | 1.000 |
| graphrag | citation_precision_soft | 167 | +0.013 | [-0.009, +0.036] | 0.282 | 1.000 |
| graphrag | stance_f1 | 196 | +0.043 | [+0.013, +0.076] | 0.008 | 0.034 |
| graphrag | stance_f1_soft | 196 | +0.043 | [+0.013, +0.076] | 0.008 | 0.034 |
| graphrag | unsupported_claim_rate | 167 | -0.024 | [-0.066, +0.012] | 0.387 | 1.000 |
| graphrag | one_sided_rate | 167 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | abstention_rate | 200 | -0.030 | [-0.060, -0.005] | 0.071 | 0.353 |
| graphrag | recall_at_k | 200 | -0.022 | [-0.048, +0.000] | 0.131 | 0.394 |
| graphrag | audit_completeness | 208 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | search_calls | 300 | -2.243 | [-2.310, -2.173] | 0.000 | 0.000 |
| graphrag | pages_fetched | 300 | -2.763 | [-3.013, -2.520] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 298 | +0.003 | [-0.023, +0.030] | 1.000 | 1.000 |
| confidence | grounded_balanced_accuracy | 300 | +0.003 | [-0.024, +0.030] | 0.817 | 0.876 |
| confidence | status_accuracy | 298 | +0.003 | [-0.023, +0.027] | 1.000 | 1.000 |
| confidence | status_balanced_accuracy | 300 | +0.003 | [-0.023, +0.029] | 0.824 | 1.000 |
| confidence | status_macro_f1 | 300 | -0.000 | [-0.014, +0.125] | 0.702 | 1.000 |
| confidence | verdict_accuracy | 300 | +0.003 | [-0.023, +0.030] | 1.000 | 1.000 |
| confidence | fever_score | 300 | +0.007 | [-0.020, +0.033] | 0.797 | 0.797 |
| confidence | citation_precision | 171 | -0.016 | [-0.044, +0.009] | 0.236 | 1.000 |
| confidence | citation_precision_soft | 171 | -0.016 | [-0.044, +0.009] | 0.236 | 1.000 |
| confidence | stance_f1 | 196 | -0.008 | [-0.037, +0.023] | 0.645 | 0.645 |
| confidence | stance_f1_soft | 196 | -0.008 | [-0.037, +0.023] | 0.645 | 0.645 |
| confidence | unsupported_claim_rate | 171 | +0.000 | [-0.029, +0.029] | 1.000 | 1.000 |
| confidence | one_sided_rate | 171 | +0.000 | [-0.018, +0.018] | 1.000 | 1.000 |
| confidence | abstention_rate | 200 | +0.000 | [-0.025, +0.025] | 1.000 | 1.000 |
| confidence | recall_at_k | 200 | +0.010 | [-0.015, +0.035] | 0.687 | 0.687 |
| confidence | audit_completeness | 215 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| confidence | search_calls | 300 | -0.447 | [-0.617, -0.277] | 0.000 | 0.000 |
| confidence | pages_fetched | 300 | -0.363 | [-0.637, -0.093] | 0.011 | 0.011 |
| without_planner | grounded_accuracy | 298 | +0.010 | [+0.000, +0.023] | 0.263 | — |
| without_planner | grounded_balanced_accuracy | 300 | +0.010 | [+0.000, +0.022] | 0.117 | — |
| without_planner | status_accuracy | 298 | +0.007 | [+0.000, +0.017] | 0.504 | — |
| without_planner | status_balanced_accuracy | 300 | +0.007 | [+0.000, +0.017] | 0.313 | — |
| without_planner | status_macro_f1 | 300 | +0.002 | [-0.002, +0.118] | 0.317 | — |
| without_planner | verdict_accuracy | 300 | +0.007 | [+0.000, +0.017] | 0.509 | — |
| without_planner | fever_score | 300 | +0.013 | [+0.003, +0.027] | 0.129 | — |
| without_planner | citation_precision | 173 | -0.000 | [-0.005, +0.004] | 1.000 | — |
| without_planner | citation_precision_soft | 173 | -0.000 | [-0.005, +0.004] | 1.000 | — |
| without_planner | stance_f1 | 196 | +0.001 | [-0.004, +0.006] | 0.810 | — |
| without_planner | stance_f1_soft | 196 | +0.001 | [-0.004, +0.006] | 0.810 | — |
| without_planner | unsupported_claim_rate | 173 | -0.017 | [-0.040, +0.000] | 0.271 | — |
| without_planner | one_sided_rate | 173 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner | abstention_rate | 200 | -0.005 | [-0.015, +0.000] | 1.000 | — |
| without_planner | recall_at_k | 200 | +0.010 | [+0.000, +0.025] | 0.505 | — |
| without_planner | audit_completeness | 219 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner | search_calls | 300 | -0.020 | [-0.040, -0.003] | 0.064 | — |
| without_planner | pages_fetched | 300 | -0.030 | [-0.070, +0.007] | 0.196 | — |
| without_feedback | grounded_accuracy | 298 | +0.017 | [-0.017, +0.050] | 0.421 | — |
| without_feedback | grounded_balanced_accuracy | 300 | +0.016 | [-0.018, +0.048] | 0.357 | — |
| without_feedback | status_accuracy | 298 | +0.017 | [-0.013, +0.047] | 0.378 | — |
| without_feedback | status_balanced_accuracy | 300 | +0.016 | [-0.015, +0.045] | 0.312 | — |
| without_feedback | status_macro_f1 | 300 | +0.004 | [-0.013, +0.132] | 0.449 | — |
| without_feedback | verdict_accuracy | 300 | +0.020 | [-0.010, +0.050] | 0.287 | — |
| without_feedback | fever_score | 300 | +0.027 | [-0.007, +0.060] | 0.178 | — |
| without_feedback | citation_precision | 167 | +0.012 | [-0.013, +0.038] | 0.378 | — |
| without_feedback | citation_precision_soft | 167 | +0.012 | [-0.013, +0.038] | 0.378 | — |
| without_feedback | stance_f1 | 196 | +0.041 | [+0.006, +0.077] | 0.025 | — |
| without_feedback | stance_f1_soft | 196 | +0.041 | [+0.006, +0.077] | 0.025 | — |
| without_feedback | unsupported_claim_rate | 167 | -0.018 | [-0.054, +0.018] | 0.509 | — |
| without_feedback | one_sided_rate | 167 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_feedback | abstention_rate | 200 | -0.025 | [-0.055, +0.000] | 0.191 | — |
| without_feedback | recall_at_k | 200 | -0.037 | [-0.066, -0.014] | 0.009 | — |
| without_feedback | audit_completeness | 208 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_feedback | search_calls | 300 | -1.863 | [-1.970, -1.757] | 0.000 | — |
| without_feedback | pages_fetched | 300 | -2.673 | [-2.923, -2.430] | 0.000 | — |
| without_dependencies | grounded_accuracy | 298 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | grounded_balanced_accuracy | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 298 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_balanced_accuracy | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_macro_f1 | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | verdict_accuracy | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | fever_score | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision | 174 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision_soft | 174 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | stance_f1 | 196 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | stance_f1_soft | 196 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | unsupported_claim_rate | 174 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | one_sided_rate | 174 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | abstention_rate | 200 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 200 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | audit_completeness | 220 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 300 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_contradiction | grounded_accuracy | 298 | +0.017 | [-0.007, +0.040] | 0.267 | — |
| without_contradiction | grounded_balanced_accuracy | 300 | +0.017 | [-0.006, +0.040] | 0.138 | — |
| without_contradiction | status_accuracy | 298 | +0.010 | [-0.010, +0.030] | 0.507 | — |
| without_contradiction | status_balanced_accuracy | 300 | +0.010 | [-0.009, +0.030] | 0.299 | — |
| without_contradiction | status_macro_f1 | 300 | +0.005 | [-0.005, +0.126] | 0.251 | — |
| without_contradiction | verdict_accuracy | 300 | +0.010 | [-0.010, +0.030] | 0.511 | — |
| without_contradiction | fever_score | 300 | +0.013 | [-0.010, +0.037] | 0.377 | — |
| without_contradiction | citation_precision | 174 | -0.003 | [-0.024, +0.017] | 0.771 | — |
| without_contradiction | citation_precision_soft | 174 | -0.003 | [-0.024, +0.017] | 0.771 | — |
| without_contradiction | stance_f1 | 196 | -0.014 | [-0.036, +0.009] | 0.255 | — |
| without_contradiction | stance_f1_soft | 196 | -0.014 | [-0.036, +0.009] | 0.255 | — |
| without_contradiction | unsupported_claim_rate | 174 | -0.023 | [-0.057, +0.006] | 0.293 | — |
| without_contradiction | one_sided_rate | 174 | +0.000 | [-0.017, +0.017] | 1.000 | — |
| without_contradiction | abstention_rate | 200 | +0.010 | [+0.000, +0.025] | 0.497 | — |
| without_contradiction | recall_at_k | 200 | +0.030 | [+0.010, +0.055] | 0.034 | — |
| without_contradiction | audit_completeness | 220 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_contradiction | search_calls | 300 | +0.463 | [+0.397, +0.530] | 0.000 | — |
| without_contradiction | pages_fetched | 300 | +0.700 | [+0.563, +0.833] | 0.000 | — |
| without_stopping | grounded_accuracy | 298 | +0.023 | [-0.003, +0.050] | 0.166 | — |
| without_stopping | grounded_balanced_accuracy | 300 | +0.023 | [-0.007, +0.051] | 0.130 | — |
| without_stopping | status_accuracy | 298 | +0.013 | [-0.010, +0.037] | 0.427 | — |
| without_stopping | status_balanced_accuracy | 300 | +0.013 | [-0.012, +0.037] | 0.333 | — |
| without_stopping | status_macro_f1 | 300 | +0.005 | [-0.010, +0.127] | 0.422 | — |
| without_stopping | verdict_accuracy | 300 | +0.017 | [-0.010, +0.040] | 0.301 | — |
| without_stopping | fever_score | 300 | +0.030 | [+0.000, +0.060] | 0.073 | — |
| without_stopping | citation_precision | 168 | +0.019 | [+0.002, +0.040] | 0.040 | — |
| without_stopping | citation_precision_soft | 168 | +0.019 | [+0.002, +0.040] | 0.040 | — |
| without_stopping | stance_f1 | 196 | +0.047 | [+0.019, +0.078] | 0.001 | — |
| without_stopping | stance_f1_soft | 196 | +0.047 | [+0.019, +0.078] | 0.001 | — |
| without_stopping | unsupported_claim_rate | 168 | -0.024 | [-0.054, +0.000] | 0.219 | — |
| without_stopping | one_sided_rate | 168 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | abstention_rate | 200 | -0.030 | [-0.055, -0.010] | 0.034 | — |
| without_stopping | recall_at_k | 200 | -0.010 | [-0.025, +0.000] | 0.508 | — |
| without_stopping | audit_completeness | 210 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | search_calls | 300 | -1.117 | [-1.207, -1.027] | 0.000 | — |
| without_stopping | pages_fetched | 300 | -1.613 | [-1.810, -1.423] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 298 | +0.013 | [-0.017, +0.044] | 0.539 | — |
| without_planner_feedback | grounded_balanced_accuracy | 300 | +0.013 | [-0.019, +0.045] | 0.459 | — |
| without_planner_feedback | status_accuracy | 298 | +0.020 | [-0.007, +0.050] | 0.235 | — |
| without_planner_feedback | status_balanced_accuracy | 300 | +0.020 | [-0.007, +0.046] | 0.160 | — |
| without_planner_feedback | status_macro_f1 | 300 | +0.008 | [-0.008, +0.132] | 0.303 | — |
| without_planner_feedback | verdict_accuracy | 300 | +0.023 | [-0.003, +0.050] | 0.171 | — |
| without_planner_feedback | fever_score | 300 | +0.017 | [-0.017, +0.050] | 0.422 | — |
| without_planner_feedback | citation_precision | 163 | +0.009 | [-0.017, +0.033] | 0.505 | — |
| without_planner_feedback | citation_precision_soft | 163 | +0.009 | [-0.017, +0.033] | 0.505 | — |
| without_planner_feedback | stance_f1 | 196 | +0.043 | [+0.011, +0.078] | 0.011 | — |
| without_planner_feedback | stance_f1_soft | 196 | +0.043 | [+0.011, +0.078] | 0.011 | — |
| without_planner_feedback | unsupported_claim_rate | 163 | -0.012 | [-0.049, +0.025] | 0.755 | — |
| without_planner_feedback | one_sided_rate | 163 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner_feedback | abstention_rate | 200 | -0.060 | [-0.090, -0.030] | 0.000 | — |
| without_planner_feedback | recall_at_k | 200 | -0.001 | [-0.030, +0.025] | 1.000 | — |
| without_planner_feedback | audit_completeness | 202 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner_feedback | search_calls | 300 | -0.180 | [-0.297, -0.063] | 0.003 | — |
| without_planner_feedback | pages_fetched | 300 | -0.360 | [-0.570, -0.153] | 0.001 | — |
| without_dependencies_contradiction | grounded_accuracy | 298 | +0.017 | [-0.007, +0.040] | 0.267 | — |
| without_dependencies_contradiction | grounded_balanced_accuracy | 300 | +0.017 | [-0.006, +0.040] | 0.138 | — |
| without_dependencies_contradiction | status_accuracy | 298 | +0.010 | [-0.010, +0.030] | 0.507 | — |
| without_dependencies_contradiction | status_balanced_accuracy | 300 | +0.010 | [-0.009, +0.030] | 0.299 | — |
| without_dependencies_contradiction | status_macro_f1 | 300 | +0.005 | [-0.005, +0.126] | 0.251 | — |
| without_dependencies_contradiction | verdict_accuracy | 300 | +0.010 | [-0.010, +0.030] | 0.511 | — |
| without_dependencies_contradiction | fever_score | 300 | +0.013 | [-0.010, +0.037] | 0.377 | — |
| without_dependencies_contradiction | citation_precision | 174 | -0.003 | [-0.024, +0.017] | 0.771 | — |
| without_dependencies_contradiction | citation_precision_soft | 174 | -0.003 | [-0.024, +0.017] | 0.771 | — |
| without_dependencies_contradiction | stance_f1 | 196 | -0.014 | [-0.036, +0.009] | 0.255 | — |
| without_dependencies_contradiction | stance_f1_soft | 196 | -0.014 | [-0.036, +0.009] | 0.255 | — |
| without_dependencies_contradiction | unsupported_claim_rate | 174 | -0.023 | [-0.057, +0.006] | 0.293 | — |
| without_dependencies_contradiction | one_sided_rate | 174 | +0.000 | [-0.017, +0.017] | 1.000 | — |
| without_dependencies_contradiction | abstention_rate | 200 | +0.010 | [+0.000, +0.025] | 0.497 | — |
| without_dependencies_contradiction | recall_at_k | 200 | +0.030 | [+0.010, +0.055] | 0.034 | — |
| without_dependencies_contradiction | audit_completeness | 220 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies_contradiction | search_calls | 300 | +0.463 | [+0.397, +0.530] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 300 | +0.700 | [+0.563, +0.833] | 0.000 | — |

Original (m1) → revised (m2), for metrics whose definition changed:

| Variant | grounded_accuracy | status_accuracy | citation_precision | citation_precision_soft | stance_f1 | stance_f1_soft | unsupported_claim_rate | audit_completeness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.685 → 0.685 | 0.738 → 0.738 | 0.400 → 0.509 | 0.509 → 0.509 | 0.406 → 0.514 | 0.514 → 0.514 | 0.178 → 0.178 | 1.000 → 1.000 |
| hybrid | 0.661 → 0.661 | 0.728 → 0.728 | 0.387 → 0.473 | 0.473 → 0.473 | 0.385 → 0.468 | 0.468 → 0.468 | 0.219 → 0.219 | 1.000 → 1.000 |
| multiquery | 0.664 → 0.664 | 0.721 → 0.721 | 0.380 → 0.475 | 0.475 → 0.475 | 0.379 → 0.470 | 0.470 → 0.470 | 0.207 → 0.207 | 1.000 → 1.000 |
| storm | 0.668 → 0.668 | 0.721 → 0.721 | 0.386 → 0.477 | 0.477 → 0.477 | 0.385 → 0.473 | 0.473 → 0.473 | 0.207 → 0.207 | 1.000 → 1.000 |
| graphrag | 0.658 → 0.658 | 0.718 → 0.718 | 0.391 → 0.478 | 0.478 → 0.478 | 0.387 → 0.470 | 0.470 → 0.470 | 0.208 → 0.208 | 1.000 → 1.000 |
| confidence | 0.681 → 0.681 | 0.735 → 0.735 | 0.414 → 0.519 | 0.519 → 0.519 | 0.416 → 0.521 | 0.521 → 0.521 | 0.184 → 0.184 | 1.000 → 1.000 |
| without_planner | 0.674 → 0.674 | 0.732 → 0.732 | 0.401 → 0.512 | 0.512 → 0.512 | 0.404 → 0.513 | 0.513 → 0.513 | 0.191 → 0.191 | 1.000 → 1.000 |
| without_feedback | 0.668 → 0.668 | 0.721 → 0.721 | 0.386 → 0.477 | 0.477 → 0.477 | 0.385 → 0.473 | 0.473 → 0.473 | 0.207 → 0.207 | 1.000 → 1.000 |
| without_dependencies | 0.685 → 0.685 | 0.738 → 0.738 | 0.400 → 0.509 | 0.509 → 0.509 | 0.406 → 0.514 | 0.514 → 0.514 | 0.178 → 0.178 | 1.000 → 1.000 |
| without_contradiction | 0.668 → 0.668 | 0.728 → 0.728 | 0.413 → 0.518 | 0.518 → 0.518 | 0.421 → 0.527 | 0.527 → 0.527 | 0.199 → 0.199 | 1.000 → 1.000 |
| without_stopping | 0.661 → 0.661 | 0.725 → 0.725 | 0.386 → 0.472 | 0.472 → 0.472 | 0.383 → 0.467 | 0.467 → 0.467 | 0.208 → 0.208 | 1.000 → 1.000 |
| without_planner_feedback | 0.671 → 0.671 | 0.718 → 0.718 | 0.405 → 0.491 | 0.491 → 0.491 | 0.389 → 0.471 | 0.471 → 0.471 | 0.178 → 0.178 | 1.000 → 1.000 |
| without_dependencies_contradiction | 0.668 → 0.668 | 0.728 → 0.728 | 0.413 → 0.518 | 0.518 → 0.518 | 0.421 → 0.527 | 0.527 → 0.527 | 0.199 → 0.199 | 1.000 → 1.000 |
