# fixture-v2-test-m2

- tasks: 48
- data: data\fixture_v2
- runs: runs/v2/fixture-v2-test
- metrics: m2 (docs/PREREGISTRATION.md, deviation 14)
- original: results/v2/fixture-v2-test/evaluation.json
- config: configs/fixture-v2-tuned.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5

| Variant | aspect_coverage | aspect_coverage_stance | perspective_recall_at_k | grounded_accuracy | grounded_balanced_accuracy | status_accuracy | status_balanced_accuracy | status_macro_f1 | citation_precision | citation_precision_soft | stance_f1 | stance_f1_soft | unsupported_claim_rate | one_sided_rate | abstention_rate | false_corroboration_rate | recall_at_k | audit_completeness | search_calls | pages_fetched |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.560 | 0.515 | 0.615 | 0.772 | 0.695 | 0.779 | 0.712 | 0.671 | 0.899 | 0.899 | 0.553 | 0.553 | 0.089 | 0.087 | 0.130 | 0.000 | 0.465 | 1.000 | 2.833 | 5.667 |
| hybrid | 0.456 | 0.427 | 0.562 | 0.652 | 0.606 | 0.662 | 0.633 | 0.592 | 0.932 | 0.932 | 0.495 | 0.495 | 0.085 | 0.105 | 0.254 | 0.000 | 0.393 | 1.000 | 3.000 | 6.000 |
| multiquery | 0.579 | 0.544 | 0.721 | 0.695 | 0.658 | 0.708 | 0.676 | 0.650 | 0.938 | 0.938 | 0.542 | 0.542 | 0.054 | 0.080 | 0.233 | 0.000 | 0.453 | 1.000 | 3.000 | 6.000 |
| storm | 0.506 | 0.498 | 0.590 | 0.752 | 0.691 | 0.767 | 0.718 | 0.697 | 0.927 | 0.927 | 0.541 | 0.541 | 0.056 | 0.062 | 0.192 | 0.000 | 0.452 | 1.000 | 3.000 | 6.000 |
| graphrag | 0.425 | 0.417 | 0.498 | 0.673 | 0.597 | 0.687 | 0.631 | 0.591 | 0.927 | 0.927 | 0.491 | 0.491 | 0.058 | 0.091 | 0.262 | 0.000 | 0.416 | 1.000 | 3.000 | 6.000 |
| confidence | 0.317 | 0.317 | 0.377 | 0.710 | 0.614 | 0.725 | 0.650 | 0.608 | 0.945 | 0.945 | 0.435 | 0.435 | 0.061 | 0.106 | 0.200 | 0.000 | 0.344 | 1.000 | 2.521 | 5.042 |
| without_planner | 0.500 | 0.465 | 0.546 | 0.749 | 0.701 | 0.756 | 0.717 | 0.676 | 0.902 | 0.902 | 0.542 | 0.542 | 0.086 | 0.089 | 0.151 | 0.000 | 0.468 | 1.000 | 2.812 | 5.625 |
| without_feedback | 0.496 | 0.487 | 0.569 | 0.757 | 0.694 | 0.773 | 0.722 | 0.701 | 0.925 | 0.925 | 0.536 | 0.536 | 0.057 | 0.063 | 0.185 | 0.000 | 0.448 | 1.000 | 2.958 | 5.917 |
| without_dependencies | 0.560 | 0.515 | 0.615 | 0.772 | 0.695 | 0.779 | 0.712 | 0.671 | 0.899 | 0.899 | 0.553 | 0.553 | 0.089 | 0.087 | 0.130 | 0.295 | 0.465 | 1.000 | 2.833 | 5.667 |
| without_contradiction | 0.423 | 0.398 | 0.458 | 0.761 | 0.683 | 0.773 | 0.704 | 0.667 | 0.902 | 0.902 | 0.477 | 0.477 | 0.095 | 0.106 | 0.094 | 0.000 | 0.378 | 1.000 | 2.229 | 4.458 |
| without_stopping | 0.577 | 0.531 | 0.667 | 0.766 | 0.699 | 0.773 | 0.716 | 0.676 | 0.919 | 0.919 | 0.577 | 0.577 | 0.069 | 0.080 | 0.154 | 0.000 | 0.491 | 1.000 | 3.000 | 6.000 |
| without_planner_feedback | 0.308 | 0.308 | 0.433 | 0.603 | 0.599 | 0.613 | 0.627 | 0.594 | 0.940 | 0.940 | 0.427 | 0.427 | 0.057 | 0.104 | 0.326 | 0.000 | 0.350 | 1.000 | 2.500 | 5.000 |
| without_dependencies_contradiction | 0.423 | 0.398 | 0.458 | 0.761 | 0.683 | 0.773 | 0.704 | 0.667 | 0.902 | 0.902 | 0.477 | 0.477 | 0.095 | 0.106 | 0.094 | 0.560 | 0.378 | 1.000 | 2.229 | 4.458 |
| ampwm_oracle | 0.644 | 0.619 | 0.735 | 0.720 | 0.677 | 0.737 | 0.708 | 0.663 | 0.902 | 0.902 | 0.588 | 0.588 | 0.095 | 0.106 | 0.150 | 0.000 | 0.499 | 1.000 | 2.958 | 5.917 |
| storm_oracle | 0.527 | 0.508 | 0.637 | 0.706 | 0.654 | 0.716 | 0.672 | 0.641 | 0.922 | 0.922 | 0.532 | 0.532 | 0.074 | 0.107 | 0.195 | 0.000 | 0.448 | 1.000 | 3.000 | 6.000 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 24 | +0.104 | [+0.033, +0.179] | 0.018 | 0.072 |
| hybrid | aspect_coverage_stance | 24 | +0.087 | [+0.010, +0.169] | 0.065 | 0.261 |
| hybrid | perspective_recall_at_k | 24 | +0.052 | [-0.013, +0.123] | 0.222 | 0.445 |
| hybrid | grounded_accuracy | 47 | +0.127 | [+0.067, +0.188] | 0.000 | 0.000 |
| hybrid | grounded_balanced_accuracy | 48 | +0.089 | [+0.025, +0.150] | 0.011 | 0.033 |
| hybrid | status_accuracy | 47 | +0.123 | [+0.066, +0.182] | 0.000 | 0.000 |
| hybrid | status_balanced_accuracy | 48 | +0.079 | [+0.016, +0.140] | 0.013 | 0.065 |
| hybrid | status_macro_f1 | 48 | +0.079 | [+0.010, +0.155] | 0.024 | 0.120 |
| hybrid | citation_precision | 47 | -0.032 | [-0.092, +0.019] | 0.294 | 0.886 |
| hybrid | citation_precision_soft | 47 | -0.032 | [-0.092, +0.019] | 0.294 | 0.886 |
| hybrid | stance_f1 | 48 | +0.058 | [+0.008, +0.106] | 0.026 | 0.104 |
| hybrid | stance_f1_soft | 48 | +0.058 | [+0.008, +0.106] | 0.026 | 0.104 |
| hybrid | unsupported_claim_rate | 47 | +0.002 | [-0.067, +0.074] | 0.965 | 1.000 |
| hybrid | one_sided_rate | 47 | -0.020 | [-0.070, +0.029] | 0.448 | 1.000 |
| hybrid | abstention_rate | 47 | -0.130 | [-0.186, -0.077] | 0.000 | 0.000 |
| hybrid | false_corroboration_rate | 15 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | recall_at_k | 48 | +0.072 | [+0.038, +0.108] | 0.000 | 0.001 |
| hybrid | audit_completeness | 47 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | 0.133 |
| hybrid | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | 0.133 |
| multiquery | aspect_coverage | 24 | -0.019 | [-0.119, +0.081] | 0.749 | 0.749 |
| multiquery | aspect_coverage_stance | 24 | -0.029 | [-0.140, +0.081] | 0.618 | 1.000 |
| multiquery | perspective_recall_at_k | 24 | -0.106 | [-0.204, -0.008] | 0.045 | 0.166 |
| multiquery | grounded_accuracy | 47 | +0.076 | [+0.021, +0.130] | 0.010 | 0.029 |
| multiquery | grounded_balanced_accuracy | 48 | +0.037 | [-0.023, +0.098] | 0.225 | 0.450 |
| multiquery | status_accuracy | 47 | +0.070 | [+0.018, +0.123] | 0.012 | 0.035 |
| multiquery | status_balanced_accuracy | 48 | +0.035 | [-0.026, +0.095] | 0.243 | 0.486 |
| multiquery | status_macro_f1 | 48 | +0.021 | [-0.043, +0.088] | 0.473 | 0.940 |
| multiquery | citation_precision | 47 | -0.037 | [-0.099, +0.016] | 0.221 | 0.886 |
| multiquery | citation_precision_soft | 47 | -0.037 | [-0.099, +0.016] | 0.221 | 0.886 |
| multiquery | stance_f1 | 48 | +0.011 | [-0.042, +0.065] | 0.706 | 1.000 |
| multiquery | stance_f1_soft | 48 | +0.011 | [-0.042, +0.065] | 0.706 | 1.000 |
| multiquery | unsupported_claim_rate | 47 | +0.034 | [-0.022, +0.094] | 0.276 | 1.000 |
| multiquery | one_sided_rate | 47 | +0.006 | [-0.046, +0.056] | 0.850 | 1.000 |
| multiquery | abstention_rate | 47 | -0.101 | [-0.151, -0.052] | 0.000 | 0.001 |
| multiquery | false_corroboration_rate | 15 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | recall_at_k | 48 | +0.012 | [-0.029, +0.051] | 0.563 | 0.917 |
| multiquery | audit_completeness | 47 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | 0.133 |
| multiquery | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | 0.133 |
| storm | aspect_coverage | 24 | +0.054 | [-0.025, +0.135] | 0.236 | 0.472 |
| storm | aspect_coverage_stance | 24 | +0.017 | [-0.056, +0.096] | 0.752 | 1.000 |
| storm | perspective_recall_at_k | 24 | +0.025 | [-0.044, +0.092] | 0.569 | 0.569 |
| storm | grounded_accuracy | 47 | +0.025 | [-0.030, +0.079] | 0.391 | 0.391 |
| storm | grounded_balanced_accuracy | 48 | +0.004 | [-0.054, +0.062] | 0.885 | 0.885 |
| storm | status_accuracy | 47 | +0.016 | [-0.037, +0.071] | 0.588 | 0.588 |
| storm | status_balanced_accuracy | 48 | -0.007 | [-0.069, +0.053] | 0.832 | 0.832 |
| storm | status_macro_f1 | 48 | -0.026 | [-0.094, +0.041] | 0.470 | 0.940 |
| storm | citation_precision | 47 | -0.026 | [-0.084, +0.024] | 0.379 | 0.886 |
| storm | citation_precision_soft | 47 | -0.026 | [-0.084, +0.024] | 0.379 | 0.886 |
| storm | stance_f1 | 48 | +0.012 | [-0.033, +0.056] | 0.617 | 1.000 |
| storm | stance_f1_soft | 48 | +0.012 | [-0.033, +0.056] | 0.617 | 1.000 |
| storm | unsupported_claim_rate | 47 | +0.032 | [-0.017, +0.087] | 0.262 | 1.000 |
| storm | one_sided_rate | 47 | +0.024 | [-0.015, +0.067] | 0.254 | 1.000 |
| storm | abstention_rate | 47 | -0.066 | [-0.125, -0.010] | 0.040 | 0.057 |
| storm | false_corroboration_rate | 16 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | recall_at_k | 48 | +0.013 | [-0.021, +0.046] | 0.459 | 0.917 |
| storm | audit_completeness | 47 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | 0.133 |
| storm | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | 0.133 |
| graphrag | aspect_coverage | 24 | +0.135 | [+0.029, +0.235] | 0.027 | 0.082 |
| graphrag | aspect_coverage_stance | 24 | +0.098 | [-0.004, +0.200] | 0.090 | 0.271 |
| graphrag | perspective_recall_at_k | 24 | +0.117 | [+0.019, +0.212] | 0.042 | 0.166 |
| graphrag | grounded_accuracy | 47 | +0.105 | [+0.039, +0.168] | 0.005 | 0.018 |
| graphrag | grounded_balanced_accuracy | 48 | +0.098 | [+0.031, +0.164] | 0.004 | 0.020 |
| graphrag | status_accuracy | 47 | +0.098 | [+0.032, +0.161] | 0.006 | 0.025 |
| graphrag | status_balanced_accuracy | 48 | +0.081 | [+0.016, +0.145] | 0.017 | 0.068 |
| graphrag | status_macro_f1 | 48 | +0.080 | [+0.008, +0.159] | 0.030 | 0.120 |
| graphrag | citation_precision | 46 | -0.028 | [-0.090, +0.022] | 0.341 | 0.886 |
| graphrag | citation_precision_soft | 46 | -0.028 | [-0.090, +0.022] | 0.341 | 0.886 |
| graphrag | stance_f1 | 48 | +0.062 | [+0.005, +0.117] | 0.035 | 0.104 |
| graphrag | stance_f1_soft | 48 | +0.062 | [+0.005, +0.117] | 0.035 | 0.104 |
| graphrag | unsupported_claim_rate | 46 | +0.032 | [-0.021, +0.092] | 0.307 | 1.000 |
| graphrag | one_sided_rate | 46 | -0.004 | [-0.057, +0.050] | 0.904 | 1.000 |
| graphrag | abstention_rate | 47 | -0.138 | [-0.197, -0.077] | 0.000 | 0.000 |
| graphrag | false_corroboration_rate | 17 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | recall_at_k | 48 | +0.049 | [+0.007, +0.091] | 0.026 | 0.077 |
| graphrag | audit_completeness | 46 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | 0.133 |
| graphrag | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | 0.133 |
| confidence | aspect_coverage | 24 | +0.244 | [+0.171, +0.319] | 0.000 | 0.000 |
| confidence | aspect_coverage_stance | 24 | +0.198 | [+0.112, +0.283] | 0.000 | 0.000 |
| confidence | perspective_recall_at_k | 24 | +0.237 | [+0.146, +0.329] | 0.000 | 0.002 |
| confidence | grounded_accuracy | 47 | +0.068 | [-0.001, +0.136] | 0.057 | 0.114 |
| confidence | grounded_balanced_accuracy | 48 | +0.081 | [+0.020, +0.143] | 0.007 | 0.028 |
| confidence | status_accuracy | 47 | +0.060 | [-0.008, +0.127] | 0.087 | 0.175 |
| confidence | status_balanced_accuracy | 48 | +0.061 | [-0.007, +0.127] | 0.079 | 0.237 |
| confidence | status_macro_f1 | 48 | +0.063 | [-0.017, +0.146] | 0.135 | 0.405 |
| confidence | citation_precision | 46 | -0.047 | [-0.106, +0.010] | 0.118 | 0.591 |
| confidence | citation_precision_soft | 46 | -0.047 | [-0.106, +0.010] | 0.118 | 0.591 |
| confidence | stance_f1 | 48 | +0.118 | [+0.067, +0.167] | 0.000 | 0.001 |
| confidence | stance_f1_soft | 48 | +0.118 | [+0.067, +0.167] | 0.000 | 0.001 |
| confidence | unsupported_claim_rate | 46 | +0.028 | [-0.025, +0.088] | 0.365 | 1.000 |
| confidence | one_sided_rate | 46 | -0.019 | [-0.077, +0.034] | 0.519 | 1.000 |
| confidence | abstention_rate | 47 | -0.074 | [-0.138, -0.010] | 0.029 | 0.057 |
| confidence | false_corroboration_rate | 11 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| confidence | recall_at_k | 48 | +0.121 | [+0.077, +0.164] | 0.000 | 0.000 |
| confidence | audit_completeness | 46 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| confidence | search_calls | 48 | +0.312 | [+0.083, +0.562] | 0.027 | 0.133 |
| confidence | pages_fetched | 48 | +0.625 | [+0.167, +1.125] | 0.027 | 0.133 |
| without_planner | aspect_coverage | 24 | +0.060 | [+0.008, +0.119] | 0.076 | — |
| without_planner | aspect_coverage_stance | 24 | +0.050 | [-0.008, +0.113] | 0.182 | — |
| without_planner | perspective_recall_at_k | 24 | +0.069 | [+0.019, +0.121] | 0.030 | — |
| without_planner | grounded_accuracy | 47 | +0.023 | [-0.020, +0.069] | 0.346 | — |
| without_planner | grounded_balanced_accuracy | 48 | -0.006 | [-0.050, +0.041] | 0.802 | — |
| without_planner | status_accuracy | 47 | +0.023 | [-0.020, +0.069] | 0.346 | — |
| without_planner | status_balanced_accuracy | 48 | -0.006 | [-0.050, +0.041] | 0.802 | — |
| without_planner | status_macro_f1 | 48 | -0.004 | [-0.055, +0.049] | 0.882 | — |
| without_planner | citation_precision | 46 | -0.005 | [-0.057, +0.039] | 0.887 | — |
| without_planner | citation_precision_soft | 46 | -0.005 | [-0.057, +0.039] | 0.887 | — |
| without_planner | stance_f1 | 48 | +0.011 | [-0.027, +0.049] | 0.559 | — |
| without_planner | stance_f1_soft | 48 | +0.011 | [-0.027, +0.049] | 0.559 | — |
| without_planner | unsupported_claim_rate | 46 | +0.005 | [-0.031, +0.051] | 0.896 | — |
| without_planner | one_sided_rate | 46 | -0.000 | [-0.042, +0.039] | 1.000 | — |
| without_planner | abstention_rate | 47 | -0.022 | [-0.068, +0.022] | 0.397 | — |
| without_planner | false_corroboration_rate | 22 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner | recall_at_k | 48 | -0.003 | [-0.027, +0.023] | 0.839 | — |
| without_planner | audit_completeness | 46 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner | search_calls | 48 | +0.021 | [-0.104, +0.125] | 1.000 | — |
| without_planner | pages_fetched | 48 | +0.042 | [-0.208, +0.250] | 1.000 | — |
| without_feedback | aspect_coverage | 24 | +0.065 | [-0.021, +0.156] | 0.191 | — |
| without_feedback | aspect_coverage_stance | 24 | +0.027 | [-0.048, +0.108] | 0.565 | — |
| without_feedback | perspective_recall_at_k | 24 | +0.046 | [-0.031, +0.129] | 0.332 | — |
| without_feedback | grounded_accuracy | 46 | +0.026 | [-0.032, +0.082] | 0.398 | — |
| without_feedback | grounded_balanced_accuracy | 48 | +0.001 | [-0.057, +0.059] | 0.987 | — |
| without_feedback | status_accuracy | 46 | +0.017 | [-0.041, +0.073] | 0.580 | — |
| without_feedback | status_balanced_accuracy | 48 | -0.010 | [-0.074, +0.051] | 0.745 | — |
| without_feedback | status_macro_f1 | 48 | -0.030 | [-0.101, +0.038] | 0.404 | — |
| without_feedback | citation_precision | 46 | -0.016 | [-0.069, +0.031] | 0.581 | — |
| without_feedback | citation_precision_soft | 46 | -0.016 | [-0.069, +0.031] | 0.581 | — |
| without_feedback | stance_f1 | 48 | +0.017 | [-0.030, +0.062] | 0.496 | — |
| without_feedback | stance_f1_soft | 48 | +0.017 | [-0.030, +0.062] | 0.496 | — |
| without_feedback | unsupported_claim_rate | 46 | +0.022 | [-0.024, +0.078] | 0.435 | — |
| without_feedback | one_sided_rate | 46 | +0.024 | [-0.015, +0.066] | 0.258 | — |
| without_feedback | abstention_rate | 46 | -0.057 | [-0.115, +0.000] | 0.069 | — |
| without_feedback | false_corroboration_rate | 16 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_feedback | recall_at_k | 48 | +0.017 | [-0.017, +0.051] | 0.344 | — |
| without_feedback | audit_completeness | 46 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_feedback | search_calls | 48 | -0.125 | [-0.271, +0.000] | 0.156 | — |
| without_feedback | pages_fetched | 48 | -0.250 | [-0.542, +0.000] | 0.156 | — |
| without_dependencies | aspect_coverage | 24 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | aspect_coverage_stance | 24 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | perspective_recall_at_k | 24 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | grounded_accuracy | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | grounded_balanced_accuracy | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_balanced_accuracy | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_macro_f1 | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision_soft | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | stance_f1 | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | stance_f1_soft | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | unsupported_claim_rate | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | one_sided_rate | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | abstention_rate | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | false_corroboration_rate | 26 | -0.295 | [-0.462, -0.141] | 0.001 | — |
| without_dependencies | recall_at_k | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | audit_completeness | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 48 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_contradiction | aspect_coverage | 24 | +0.137 | [+0.062, +0.210] | 0.004 | — |
| without_contradiction | aspect_coverage_stance | 24 | +0.117 | [+0.058, +0.181] | 0.003 | — |
| without_contradiction | perspective_recall_at_k | 24 | +0.156 | [+0.077, +0.235] | 0.002 | — |
| without_contradiction | grounded_accuracy | 47 | +0.010 | [-0.045, +0.072] | 0.753 | — |
| without_contradiction | grounded_balanced_accuracy | 48 | +0.013 | [-0.035, +0.056] | 0.552 | — |
| without_contradiction | status_accuracy | 47 | +0.006 | [-0.049, +0.066] | 0.847 | — |
| without_contradiction | status_balanced_accuracy | 48 | +0.008 | [-0.037, +0.055] | 0.720 | — |
| without_contradiction | status_macro_f1 | 48 | +0.004 | [-0.046, +0.052] | 0.842 | — |
| without_contradiction | citation_precision | 47 | -0.003 | [-0.052, +0.044] | 0.900 | — |
| without_contradiction | citation_precision_soft | 47 | -0.003 | [-0.052, +0.044] | 0.900 | — |
| without_contradiction | stance_f1 | 48 | +0.076 | [+0.044, +0.108] | 0.000 | — |
| without_contradiction | stance_f1_soft | 48 | +0.076 | [+0.044, +0.108] | 0.000 | — |
| without_contradiction | unsupported_claim_rate | 47 | -0.006 | [-0.054, +0.041] | 0.820 | — |
| without_contradiction | one_sided_rate | 47 | -0.019 | [-0.067, +0.020] | 0.425 | — |
| without_contradiction | abstention_rate | 47 | +0.036 | [+0.005, +0.071] | 0.040 | — |
| without_contradiction | false_corroboration_rate | 14 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_contradiction | recall_at_k | 48 | +0.087 | [+0.052, +0.125] | 0.000 | — |
| without_contradiction | audit_completeness | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_contradiction | search_calls | 48 | +0.604 | [+0.396, +0.833] | 0.000 | — |
| without_contradiction | pages_fetched | 48 | +1.208 | [+0.792, +1.667] | 0.000 | — |
| without_stopping | aspect_coverage | 24 | -0.017 | [-0.042, +0.000] | 0.491 | — |
| without_stopping | aspect_coverage_stance | 24 | -0.017 | [-0.042, +0.000] | 0.491 | — |
| without_stopping | perspective_recall_at_k | 24 | -0.052 | [-0.104, -0.008] | 0.122 | — |
| without_stopping | grounded_accuracy | 47 | +0.004 | [-0.025, +0.028] | 1.000 | — |
| without_stopping | grounded_balanced_accuracy | 48 | -0.004 | [-0.039, +0.021] | 0.896 | — |
| without_stopping | status_accuracy | 47 | +0.004 | [-0.025, +0.028] | 1.000 | — |
| without_stopping | status_balanced_accuracy | 48 | -0.004 | [-0.039, +0.021] | 0.896 | — |
| without_stopping | status_macro_f1 | 48 | -0.005 | [-0.047, +0.027] | 0.909 | — |
| without_stopping | citation_precision | 47 | -0.018 | [-0.053, +0.000] | 1.000 | — |
| without_stopping | citation_precision_soft | 47 | -0.018 | [-0.053, +0.000] | 1.000 | — |
| without_stopping | stance_f1 | 48 | -0.024 | [-0.054, -0.002] | 0.126 | — |
| without_stopping | stance_f1_soft | 48 | -0.024 | [-0.054, -0.002] | 0.126 | — |
| without_stopping | unsupported_claim_rate | 47 | +0.018 | [+0.000, +0.053] | 1.000 | — |
| without_stopping | one_sided_rate | 47 | +0.005 | [+0.000, +0.016] | 1.000 | — |
| without_stopping | abstention_rate | 47 | -0.020 | [-0.041, -0.004] | 0.121 | — |
| without_stopping | false_corroboration_rate | 26 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | recall_at_k | 48 | -0.026 | [-0.050, -0.007] | 0.062 | — |
| without_stopping | audit_completeness | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | — |
| without_stopping | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | — |
| without_planner_feedback | aspect_coverage | 24 | +0.252 | [+0.156, +0.354] | 0.000 | — |
| without_planner_feedback | aspect_coverage_stance | 24 | +0.206 | [+0.112, +0.306] | 0.000 | — |
| without_planner_feedback | perspective_recall_at_k | 24 | +0.181 | [+0.096, +0.273] | 0.001 | — |
| without_planner_feedback | grounded_accuracy | 46 | +0.164 | [+0.087, +0.240] | 0.000 | — |
| without_planner_feedback | grounded_balanced_accuracy | 48 | +0.096 | [+0.027, +0.163] | 0.007 | — |
| without_planner_feedback | status_accuracy | 46 | +0.161 | [+0.085, +0.235] | 0.000 | — |
| without_planner_feedback | status_balanced_accuracy | 48 | +0.084 | [+0.016, +0.151] | 0.019 | — |
| without_planner_feedback | status_macro_f1 | 48 | +0.077 | [+0.001, +0.162] | 0.047 | — |
| without_planner_feedback | citation_precision | 42 | -0.043 | [-0.108, +0.010] | 0.193 | — |
| without_planner_feedback | citation_precision_soft | 42 | -0.043 | [-0.108, +0.010] | 0.193 | — |
| without_planner_feedback | stance_f1 | 48 | +0.126 | [+0.069, +0.188] | 0.000 | — |
| without_planner_feedback | stance_f1_soft | 48 | +0.126 | [+0.069, +0.188] | 0.000 | — |
| without_planner_feedback | unsupported_claim_rate | 42 | +0.026 | [-0.031, +0.094] | 0.457 | — |
| without_planner_feedback | one_sided_rate | 42 | -0.014 | [-0.072, +0.038] | 0.661 | — |
| without_planner_feedback | abstention_rate | 46 | -0.193 | [-0.267, -0.120] | 0.000 | — |
| without_planner_feedback | false_corroboration_rate | 12 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner_feedback | recall_at_k | 48 | +0.115 | [+0.070, +0.160] | 0.000 | — |
| without_planner_feedback | audit_completeness | 42 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_planner_feedback | search_calls | 48 | +0.333 | [+0.104, +0.542] | 0.007 | — |
| without_planner_feedback | pages_fetched | 48 | +0.667 | [+0.208, +1.083] | 0.007 | — |
| without_dependencies_contradiction | aspect_coverage | 24 | +0.137 | [+0.062, +0.210] | 0.004 | — |
| without_dependencies_contradiction | aspect_coverage_stance | 24 | +0.117 | [+0.058, +0.181] | 0.003 | — |
| without_dependencies_contradiction | perspective_recall_at_k | 24 | +0.156 | [+0.077, +0.235] | 0.002 | — |
| without_dependencies_contradiction | grounded_accuracy | 47 | +0.010 | [-0.045, +0.072] | 0.753 | — |
| without_dependencies_contradiction | grounded_balanced_accuracy | 48 | +0.013 | [-0.035, +0.056] | 0.552 | — |
| without_dependencies_contradiction | status_accuracy | 47 | +0.006 | [-0.049, +0.066] | 0.847 | — |
| without_dependencies_contradiction | status_balanced_accuracy | 48 | +0.008 | [-0.037, +0.055] | 0.720 | — |
| without_dependencies_contradiction | status_macro_f1 | 48 | +0.004 | [-0.046, +0.052] | 0.842 | — |
| without_dependencies_contradiction | citation_precision | 47 | -0.003 | [-0.052, +0.044] | 0.900 | — |
| without_dependencies_contradiction | citation_precision_soft | 47 | -0.003 | [-0.052, +0.044] | 0.900 | — |
| without_dependencies_contradiction | stance_f1 | 48 | +0.076 | [+0.044, +0.108] | 0.000 | — |
| without_dependencies_contradiction | stance_f1_soft | 48 | +0.076 | [+0.044, +0.108] | 0.000 | — |
| without_dependencies_contradiction | unsupported_claim_rate | 47 | -0.006 | [-0.054, +0.041] | 0.820 | — |
| without_dependencies_contradiction | one_sided_rate | 47 | -0.019 | [-0.067, +0.020] | 0.425 | — |
| without_dependencies_contradiction | abstention_rate | 47 | +0.036 | [+0.005, +0.071] | 0.040 | — |
| without_dependencies_contradiction | false_corroboration_rate | 14 | -0.560 | [-0.786, -0.310] | 0.004 | — |
| without_dependencies_contradiction | recall_at_k | 48 | +0.087 | [+0.052, +0.125] | 0.000 | — |
| without_dependencies_contradiction | audit_completeness | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies_contradiction | search_calls | 48 | +0.604 | [+0.396, +0.833] | 0.000 | — |
| without_dependencies_contradiction | pages_fetched | 48 | +1.208 | [+0.792, +1.667] | 0.000 | — |
| ampwm_oracle | aspect_coverage | 24 | -0.083 | [-0.152, -0.015] | 0.037 | — |
| ampwm_oracle | aspect_coverage_stance | 24 | -0.104 | [-0.169, -0.038] | 0.004 | — |
| ampwm_oracle | perspective_recall_at_k | 24 | -0.121 | [-0.190, -0.052] | 0.003 | — |
| ampwm_oracle | grounded_accuracy | 47 | +0.051 | [+0.018, +0.087] | 0.007 | — |
| ampwm_oracle | grounded_balanced_accuracy | 48 | +0.019 | [-0.004, +0.043] | 0.120 | — |
| ampwm_oracle | status_accuracy | 47 | +0.040 | [+0.008, +0.078] | 0.031 | — |
| ampwm_oracle | status_balanced_accuracy | 48 | +0.004 | [-0.033, +0.039] | 0.843 | — |
| ampwm_oracle | status_macro_f1 | 48 | +0.008 | [-0.037, +0.051] | 0.713 | — |
| ampwm_oracle | citation_precision | 47 | -0.004 | [-0.053, +0.043] | 0.871 | — |
| ampwm_oracle | citation_precision_soft | 47 | -0.004 | [-0.053, +0.043] | 0.871 | — |
| ampwm_oracle | stance_f1 | 48 | -0.035 | [-0.074, +0.000] | 0.080 | — |
| ampwm_oracle | stance_f1_soft | 48 | -0.035 | [-0.074, +0.000] | 0.080 | — |
| ampwm_oracle | unsupported_claim_rate | 47 | -0.001 | [-0.048, +0.043] | 1.000 | — |
| ampwm_oracle | one_sided_rate | 47 | -0.021 | [-0.048, -0.001] | 0.127 | — |
| ampwm_oracle | abstention_rate | 47 | -0.024 | [-0.056, +0.004] | 0.165 | — |
| ampwm_oracle | false_corroboration_rate | 22 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| ampwm_oracle | recall_at_k | 48 | -0.034 | [-0.058, -0.013] | 0.007 | — |
| ampwm_oracle | audit_completeness | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| ampwm_oracle | search_calls | 48 | -0.125 | [-0.250, -0.021] | 0.060 | — |
| ampwm_oracle | pages_fetched | 48 | -0.250 | [-0.500, -0.042] | 0.060 | — |
| storm_oracle | aspect_coverage | 24 | +0.033 | [-0.065, +0.131] | 0.518 | — |
| storm_oracle | aspect_coverage_stance | 24 | +0.006 | [-0.098, +0.110] | 0.924 | — |
| storm_oracle | perspective_recall_at_k | 24 | -0.023 | [-0.121, +0.077] | 0.712 | — |
| storm_oracle | grounded_accuracy | 47 | +0.061 | [-0.002, +0.124] | 0.072 | — |
| storm_oracle | grounded_balanced_accuracy | 48 | +0.041 | [-0.019, +0.104] | 0.205 | — |
| storm_oracle | status_accuracy | 47 | +0.058 | [-0.005, +0.121] | 0.087 | — |
| storm_oracle | status_balanced_accuracy | 48 | +0.039 | [-0.021, +0.103] | 0.211 | — |
| storm_oracle | status_macro_f1 | 48 | +0.031 | [-0.041, +0.100] | 0.395 | — |
| storm_oracle | citation_precision | 47 | -0.029 | [-0.087, +0.021] | 0.334 | — |
| storm_oracle | citation_precision_soft | 47 | -0.029 | [-0.087, +0.021] | 0.334 | — |
| storm_oracle | stance_f1 | 48 | +0.020 | [-0.031, +0.072] | 0.448 | — |
| storm_oracle | stance_f1_soft | 48 | +0.020 | [-0.031, +0.072] | 0.448 | — |
| storm_oracle | unsupported_claim_rate | 47 | +0.024 | [-0.022, +0.076] | 0.402 | — |
| storm_oracle | one_sided_rate | 47 | -0.022 | [-0.065, +0.020] | 0.338 | — |
| storm_oracle | abstention_rate | 47 | -0.069 | [-0.126, -0.012] | 0.030 | — |
| storm_oracle | false_corroboration_rate | 16 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| storm_oracle | recall_at_k | 48 | +0.018 | [-0.024, +0.058] | 0.416 | — |
| storm_oracle | audit_completeness | 47 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| storm_oracle | search_calls | 48 | -0.167 | [-0.312, -0.042] | 0.032 | — |
| storm_oracle | pages_fetched | 48 | -0.333 | [-0.625, -0.083] | 0.032 | — |

Always answering the most frequent gold status (supported): status accuracy 0.500, balanced 0.200, macro-F1 0.133.

Original (m1) → revised (m2), for metrics whose definition changed:

| Variant | grounded_accuracy | status_accuracy | citation_precision | citation_precision_soft | stance_f1 | stance_f1_soft | unsupported_claim_rate | audit_completeness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.828 → 0.772 | 0.835 → 0.779 | 0.460 → 0.899 | 0.899 → 0.899 | 0.297 → 0.553 | 0.553 → 0.553 | 0.128 → 0.089 | 1.000 → 1.000 |
| hybrid | 0.734 → 0.652 | 0.745 → 0.662 | 0.456 → 0.932 | 0.932 → 0.932 | 0.276 → 0.495 | 0.495 → 0.495 | 0.169 → 0.085 | 1.000 → 1.000 |
| multiquery | 0.790 → 0.695 | 0.804 → 0.708 | 0.467 → 0.938 | 0.942 → 0.938 | 0.286 → 0.542 | 0.543 → 0.542 | 0.123 → 0.054 | 1.000 → 1.000 |
| storm | 0.827 → 0.752 | 0.843 → 0.767 | 0.460 → 0.927 | 0.927 → 0.927 | 0.282 → 0.541 | 0.541 → 0.541 | 0.096 → 0.056 | 1.000 → 1.000 |
| graphrag | 0.766 → 0.673 | 0.780 → 0.687 | 0.459 → 0.927 | 0.927 → 0.927 | 0.275 → 0.491 | 0.491 → 0.491 | 0.128 → 0.058 | 1.000 → 1.000 |
| confidence | 0.768 → 0.710 | 0.784 → 0.725 | 0.472 → 0.945 | 0.949 → 0.945 | 0.283 → 0.435 | 0.437 → 0.435 | 0.155 → 0.061 | 1.000 → 1.000 |
| without_planner | 0.826 → 0.749 | 0.833 → 0.756 | 0.482 → 0.902 | 0.909 → 0.902 | 0.319 → 0.542 | 0.545 → 0.542 | 0.128 → 0.086 | 1.000 → 1.000 |
| without_feedback | 0.823 → 0.757 | 0.839 → 0.773 | 0.470 → 0.925 | 0.925 → 0.925 | 0.282 → 0.536 | 0.536 → 0.536 | 0.098 → 0.057 | 1.000 → 1.000 |
| without_dependencies | 0.828 → 0.772 | 0.835 → 0.779 | 0.460 → 0.899 | 0.899 → 0.899 | 0.297 → 0.553 | 0.553 → 0.553 | 0.128 → 0.089 | 1.000 → 1.000 |
| without_contradiction | 0.808 → 0.761 | 0.819 → 0.773 | 0.439 → 0.902 | 0.902 → 0.902 | 0.284 → 0.477 | 0.477 → 0.477 | 0.168 → 0.095 | 1.000 → 1.000 |
| without_stopping | 0.842 → 0.766 | 0.849 → 0.773 | 0.468 → 0.919 | 0.919 → 0.919 | 0.306 → 0.577 | 0.577 → 0.577 | 0.113 → 0.069 | 1.000 → 1.000 |
| without_planner_feedback | 0.744 → 0.603 | 0.756 → 0.613 | 0.515 → 0.940 | 0.940 → 0.940 | 0.269 → 0.427 | 0.427 → 0.427 | 0.141 → 0.057 | 1.000 → 1.000 |
| without_dependencies_contradiction | 0.808 → 0.761 | 0.819 → 0.773 | 0.439 → 0.902 | 0.902 → 0.902 | 0.284 → 0.477 | 0.477 → 0.477 | 0.168 → 0.095 | 1.000 → 1.000 |
| ampwm_oracle | 0.780 → 0.720 | 0.802 → 0.737 | 0.450 → 0.902 | 0.908 → 0.902 | 0.297 → 0.588 | 0.590 → 0.588 | 0.176 → 0.095 | 1.000 → 1.000 |
| storm_oracle | 0.780 → 0.706 | 0.790 → 0.716 | 0.460 → 0.922 | 0.926 → 0.922 | 0.282 → 0.532 | 0.533 → 0.532 | 0.144 → 0.074 | 1.000 → 1.000 |
