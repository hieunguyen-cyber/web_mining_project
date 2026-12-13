# perspectrum-dev-max-budget12-m2

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- runs: runs/v2/perspectrum-dev-max-budget12
- metrics: m2 (docs/PREREGISTRATION.md, deviation 14)
- original: results/v2/perspectrum-dev-max-budget12/evaluation.json
- config: configs/perspectrum-dev-grid.json#max-budget12
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5

| Variant | aspect_coverage | aspect_coverage_stance | perspective_recall_at_k | grounded_accuracy | grounded_balanced_accuracy | status_accuracy | status_balanced_accuracy | status_macro_f1 | citation_precision | citation_precision_soft | stance_f1 | stance_f1_soft | unsupported_claim_rate | one_sided_rate | abstention_rate | recall_at_k | audit_completeness | search_calls | pages_fetched |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.412 | 0.315 | 0.608 | 0.298 | 0.395 | 0.421 | 0.443 | 0.200 | 0.591 | 0.591 | 0.272 | 0.272 | 0.355 | 0.411 | 0.061 | 0.429 | 1.000 | 4.860 | 9.605 |
| hybrid | 0.478 | 0.346 | 0.760 | 0.325 | 0.294 | 0.491 | 0.403 | 0.203 | 0.569 | 0.569 | 0.298 | 0.298 | 0.385 | 0.358 | 0.044 | 0.597 | 1.000 | 6.000 | 11.763 |
| multiquery | 0.482 | 0.351 | 0.757 | 0.333 | 0.297 | 0.491 | 0.403 | 0.202 | 0.585 | 0.585 | 0.298 | 0.298 | 0.343 | 0.361 | 0.053 | 0.597 | 1.000 | 6.000 | 11.754 |
| storm | 0.470 | 0.350 | 0.760 | 0.342 | 0.379 | 0.518 | 0.491 | 0.234 | 0.576 | 0.576 | 0.291 | 0.291 | 0.368 | 0.340 | 0.070 | 0.590 | 1.000 | 6.000 | 11.693 |
| graphrag | 0.478 | 0.349 | 0.762 | 0.333 | 0.297 | 0.509 | 0.410 | 0.209 | 0.576 | 0.576 | 0.301 | 0.301 | 0.383 | 0.336 | 0.061 | 0.596 | 1.000 | 6.000 | 11.763 |
| confidence | 0.367 | 0.293 | 0.446 | 0.237 | 0.426 | 0.386 | 0.484 | 0.198 | 0.647 | 0.647 | 0.242 | 0.242 | 0.391 | 0.473 | 0.035 | 0.259 | 1.000 | 1.439 | 2.816 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.066 | [-0.097, -0.037] | 0.000 | 0.000 |
| hybrid | aspect_coverage_stance | 114 | -0.031 | [-0.058, -0.006] | 0.015 | 0.030 |
| hybrid | perspective_recall_at_k | 114 | -0.152 | [-0.187, -0.118] | 0.000 | 0.000 |
| hybrid | grounded_accuracy | 114 | -0.026 | [-0.105, +0.061] | 0.674 | 1.000 |
| hybrid | grounded_balanced_accuracy | 114 | +0.101 | [-0.022, +0.256] | 0.119 | 0.595 |
| hybrid | status_accuracy | 114 | -0.070 | [-0.158, +0.018] | 0.162 | 0.485 |
| hybrid | status_balanced_accuracy | 114 | +0.040 | [-0.134, +0.219] | 0.619 | 1.000 |
| hybrid | status_macro_f1 | 114 | -0.002 | [-0.056, +0.052] | 0.962 | 1.000 |
| hybrid | citation_precision | 106 | +0.020 | [-0.016, +0.057] | 0.284 | 0.681 |
| hybrid | citation_precision_soft | 106 | +0.020 | [-0.016, +0.057] | 0.284 | 0.681 |
| hybrid | stance_f1 | 114 | -0.026 | [-0.047, -0.008] | 0.007 | 0.030 |
| hybrid | stance_f1_soft | 114 | -0.026 | [-0.047, -0.008] | 0.007 | 0.030 |
| hybrid | unsupported_claim_rate | 106 | -0.019 | [-0.094, +0.057] | 0.798 | 1.000 |
| hybrid | one_sided_rate | 106 | +0.066 | [-0.019, +0.151] | 0.188 | 0.753 |
| hybrid | abstention_rate | 114 | +0.018 | [-0.018, +0.053] | 0.631 | 1.000 |
| hybrid | recall_at_k | 114 | -0.167 | [-0.201, -0.135] | 0.000 | 0.000 |
| hybrid | audit_completeness | 106 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | search_calls | 114 | -1.140 | [-1.342, -0.947] | 0.000 | 0.000 |
| hybrid | pages_fetched | 114 | -2.158 | [-2.561, -1.772] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.069 | [-0.102, -0.038] | 0.000 | 0.000 |
| multiquery | aspect_coverage_stance | 114 | -0.036 | [-0.064, -0.010] | 0.007 | 0.023 |
| multiquery | perspective_recall_at_k | 114 | -0.149 | [-0.187, -0.113] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 114 | -0.035 | [-0.114, +0.044] | 0.510 | 1.000 |
| multiquery | grounded_balanced_accuracy | 114 | +0.098 | [-0.025, +0.252] | 0.128 | 0.595 |
| multiquery | status_accuracy | 114 | -0.070 | [-0.158, +0.018] | 0.163 | 0.485 |
| multiquery | status_balanced_accuracy | 114 | +0.040 | [-0.132, +0.220] | 0.618 | 1.000 |
| multiquery | status_macro_f1 | 114 | -0.001 | [-0.055, +0.054] | 0.993 | 1.000 |
| multiquery | citation_precision | 106 | +0.013 | [-0.020, +0.048] | 0.483 | 0.681 |
| multiquery | citation_precision_soft | 106 | +0.013 | [-0.020, +0.048] | 0.483 | 0.681 |
| multiquery | stance_f1 | 114 | -0.026 | [-0.047, -0.007] | 0.009 | 0.030 |
| multiquery | stance_f1_soft | 114 | -0.026 | [-0.047, -0.007] | 0.009 | 0.030 |
| multiquery | unsupported_claim_rate | 106 | +0.009 | [-0.066, +0.085] | 1.000 | 1.000 |
| multiquery | one_sided_rate | 106 | +0.057 | [-0.028, +0.142] | 0.282 | 0.845 |
| multiquery | abstention_rate | 114 | +0.009 | [-0.018, +0.035] | 1.000 | 1.000 |
| multiquery | recall_at_k | 114 | -0.168 | [-0.204, -0.132] | 0.000 | 0.000 |
| multiquery | audit_completeness | 106 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | search_calls | 114 | -1.140 | [-1.342, -0.947] | 0.000 | 0.000 |
| multiquery | pages_fetched | 114 | -2.149 | [-2.553, -1.763] | 0.000 | 0.000 |
| storm | aspect_coverage | 114 | -0.057 | [-0.086, -0.029] | 0.000 | 0.000 |
| storm | aspect_coverage_stance | 114 | -0.034 | [-0.055, -0.014] | 0.001 | 0.007 |
| storm | perspective_recall_at_k | 114 | -0.152 | [-0.191, -0.115] | 0.000 | 0.000 |
| storm | grounded_accuracy | 114 | -0.044 | [-0.114, +0.026] | 0.330 | 1.000 |
| storm | grounded_balanced_accuracy | 114 | +0.017 | [-0.150, +0.192] | 0.821 | 1.000 |
| storm | status_accuracy | 114 | -0.096 | [-0.184, -0.009] | 0.052 | 0.259 |
| storm | status_balanced_accuracy | 114 | -0.048 | [-0.233, +0.155] | 0.642 | 1.000 |
| storm | status_macro_f1 | 114 | -0.034 | [-0.097, +0.028] | 0.315 | 1.000 |
| storm | citation_precision | 105 | +0.026 | [-0.005, +0.061] | 0.154 | 0.614 |
| storm | citation_precision_soft | 105 | +0.026 | [-0.005, +0.061] | 0.154 | 0.614 |
| storm | stance_f1 | 114 | -0.019 | [-0.039, -0.000] | 0.042 | 0.062 |
| storm | stance_f1_soft | 114 | -0.019 | [-0.039, -0.000] | 0.042 | 0.062 |
| storm | unsupported_claim_rate | 105 | -0.019 | [-0.105, +0.057] | 0.812 | 1.000 |
| storm | one_sided_rate | 105 | +0.057 | [-0.038, +0.143] | 0.282 | 0.845 |
| storm | abstention_rate | 114 | -0.009 | [-0.044, +0.018] | 1.000 | 1.000 |
| storm | recall_at_k | 114 | -0.161 | [-0.196, -0.126] | 0.000 | 0.000 |
| storm | audit_completeness | 105 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | search_calls | 114 | -1.140 | [-1.342, -0.947] | 0.000 | 0.000 |
| storm | pages_fetched | 114 | -2.088 | [-2.491, -1.702] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 114 | -0.065 | [-0.096, -0.036] | 0.000 | 0.000 |
| graphrag | aspect_coverage_stance | 114 | -0.033 | [-0.057, -0.010] | 0.006 | 0.023 |
| graphrag | perspective_recall_at_k | 114 | -0.154 | [-0.194, -0.116] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 114 | -0.035 | [-0.114, +0.044] | 0.506 | 1.000 |
| graphrag | grounded_balanced_accuracy | 114 | +0.098 | [-0.026, +0.253] | 0.125 | 0.595 |
| graphrag | status_accuracy | 114 | -0.088 | [-0.175, +0.000] | 0.072 | 0.289 |
| graphrag | status_balanced_accuracy | 114 | +0.033 | [-0.142, +0.213] | 0.672 | 1.000 |
| graphrag | status_macro_f1 | 114 | -0.009 | [-0.064, +0.048] | 0.783 | 1.000 |
| graphrag | citation_precision | 105 | +0.023 | [-0.014, +0.063] | 0.227 | 0.681 |
| graphrag | citation_precision_soft | 105 | +0.023 | [-0.014, +0.063] | 0.227 | 0.681 |
| graphrag | stance_f1 | 114 | -0.030 | [-0.050, -0.010] | 0.002 | 0.011 |
| graphrag | stance_f1_soft | 114 | -0.030 | [-0.050, -0.010] | 0.002 | 0.011 |
| graphrag | unsupported_claim_rate | 105 | -0.029 | [-0.105, +0.048] | 0.630 | 1.000 |
| graphrag | one_sided_rate | 105 | +0.076 | [-0.010, +0.152] | 0.111 | 0.555 |
| graphrag | abstention_rate | 114 | +0.000 | [-0.035, +0.035] | 1.000 | 1.000 |
| graphrag | recall_at_k | 114 | -0.167 | [-0.204, -0.131] | 0.000 | 0.000 |
| graphrag | audit_completeness | 105 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | search_calls | 114 | -1.140 | [-1.342, -0.947] | 0.000 | 0.000 |
| graphrag | pages_fetched | 114 | -2.158 | [-2.561, -1.772] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | +0.046 | [+0.013, +0.079] | 0.006 | 0.006 |
| confidence | aspect_coverage_stance | 114 | +0.023 | [-0.006, +0.051] | 0.129 | 0.129 |
| confidence | perspective_recall_at_k | 114 | +0.162 | [+0.117, +0.207] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 114 | +0.061 | [-0.018, +0.140] | 0.208 | 1.000 |
| confidence | grounded_balanced_accuracy | 114 | -0.031 | [-0.181, +0.100] | 0.696 | 1.000 |
| confidence | status_accuracy | 114 | +0.035 | [-0.053, +0.114] | 0.560 | 0.560 |
| confidence | status_balanced_accuracy | 114 | -0.041 | [-0.194, +0.098] | 0.618 | 1.000 |
| confidence | status_macro_f1 | 114 | +0.002 | [-0.051, +0.049] | 0.928 | 1.000 |
| confidence | citation_precision | 107 | -0.060 | [-0.114, -0.005] | 0.042 | 0.209 |
| confidence | citation_precision_soft | 107 | -0.060 | [-0.114, -0.005] | 0.042 | 0.209 |
| confidence | stance_f1 | 114 | +0.029 | [+0.004, +0.055] | 0.031 | 0.062 |
| confidence | stance_f1_soft | 114 | +0.029 | [+0.004, +0.055] | 0.031 | 0.062 |
| confidence | unsupported_claim_rate | 107 | -0.028 | [-0.131, +0.065] | 0.704 | 1.000 |
| confidence | one_sided_rate | 107 | -0.056 | [-0.159, +0.037] | 0.360 | 0.845 |
| confidence | abstention_rate | 114 | +0.026 | [+0.000, +0.061] | 0.257 | 1.000 |
| confidence | recall_at_k | 114 | +0.171 | [+0.129, +0.212] | 0.000 | 0.000 |
| confidence | audit_completeness | 107 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| confidence | search_calls | 114 | +3.421 | [+3.079, +3.746] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +6.789 | [+6.140, +7.421] | 0.000 | 0.000 |

Always answering the most frequent gold status (disputed): status accuracy 0.860, balanced 0.333, macro-F1 0.308.

Original (m1) → revised (m2), for metrics whose definition changed:

| Variant | grounded_accuracy | status_accuracy | citation_precision | citation_precision_soft | stance_f1 | stance_f1_soft | unsupported_claim_rate | audit_completeness |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.298 → 0.298 | 0.421 → 0.421 | 0.004 → 0.591 | 0.591 → 0.591 | 0.003 → 0.272 | 0.272 → 0.272 | 0.682 → 0.355 | 1.000 → 1.000 |
| hybrid | 0.325 → 0.325 | 0.491 → 0.491 | 0.004 → 0.569 | 0.569 → 0.569 | 0.003 → 0.298 | 0.298 → 0.298 | 0.661 → 0.385 | 1.000 → 1.000 |
| multiquery | 0.333 → 0.333 | 0.491 → 0.491 | 0.005 → 0.585 | 0.585 → 0.585 | 0.003 → 0.298 | 0.298 → 0.298 | 0.648 → 0.343 | 1.000 → 1.000 |
| storm | 0.342 → 0.342 | 0.518 → 0.518 | 0.005 → 0.576 | 0.576 → 0.576 | 0.003 → 0.291 | 0.291 → 0.291 | 0.632 → 0.368 | 1.000 → 1.000 |
| graphrag | 0.333 → 0.333 | 0.509 → 0.509 | 0.004 → 0.576 | 0.576 → 0.576 | 0.003 → 0.301 | 0.301 → 0.301 | 0.645 → 0.383 | 1.000 → 1.000 |
| confidence | 0.237 → 0.237 | 0.386 → 0.386 | 0.006 → 0.647 | 0.647 → 0.647 | 0.002 → 0.242 | 0.242 → 0.242 | 0.755 → 0.391 | 1.000 → 1.000 |
