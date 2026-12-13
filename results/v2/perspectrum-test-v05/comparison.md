# perspectrum-test-v05

- tasks: 184
- data: runs\benchmarks\perspectrum-test
- config: configs/perspectrum-v05.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 11.962118499999633
- seconds: 1994.2163605000023

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.644 | 0.779 | 0.418 | 0.620 | 0.455 | 0.464 | 0.607 | 5.951 | 11.745 | 5.299 | 0.775 |
| hybrid | 0.661 | 0.781 | 0.435 | 0.652 | 0.458 | 0.470 | 0.628 | 6.000 | 11.815 | 5.228 | 0.642 |
| multiquery | 0.658 | 0.787 | 0.429 | 0.630 | 0.459 | 0.456 | 0.626 | 6.000 | 11.804 | 5.207 | 0.851 |
| storm | 0.656 | 0.777 | 0.413 | 0.625 | 0.444 | 0.475 | 0.601 | 6.000 | 11.750 | 5.185 | 0.692 |
| graphrag | 0.660 | 0.779 | 0.429 | 0.658 | 0.459 | 0.473 | 0.627 | 6.000 | 11.815 | 5.245 | 0.638 |
| confidence | 0.424 | 0.491 | 0.185 | 0.484 | 0.558 | 0.549 | 0.287 | 1.272 | 2.543 | 0.641 | 0.172 |
| without_planner | 0.647 | 0.781 | 0.429 | 0.614 | 0.464 | 0.470 | 0.616 | 5.098 | 10.114 | 3.821 | 0.575 |
| without_feedback | 0.656 | 0.777 | 0.413 | 0.625 | 0.446 | 0.473 | 0.600 | 5.935 | 11.674 | 5.130 | 0.672 |
| without_dependencies | 0.644 | 0.779 | 0.418 | 0.620 | 0.455 | 0.464 | 0.607 | 5.951 | 11.745 | 5.299 | 0.605 |
| without_contradiction | 0.637 | 0.768 | 0.418 | 0.630 | 0.448 | 0.470 | 0.596 | 5.832 | 11.511 | 5.207 | 0.676 |
| without_stopping | 0.644 | 0.779 | 0.418 | 0.620 | 0.454 | 0.464 | 0.607 | 5.995 | 11.793 | 5.337 | 0.684 |
| without_planner_feedback | 0.592 | 0.694 | 0.386 | 0.598 | 0.505 | 0.483 | 0.497 | 2.826 | 5.636 | 1.245 | 0.368 |
| without_dependencies_contradiction | 0.637 | 0.768 | 0.418 | 0.630 | 0.448 | 0.470 | 0.596 | 5.832 | 11.511 | 5.207 | 0.599 |
| ampwm_oracle | 0.653 | 0.789 | 0.429 | 0.625 | 0.462 | 0.456 | 0.614 | 5.962 | 11.739 | 5.245 | 0.705 |
| storm_oracle | 0.709 | 0.878 | 0.478 | 0.652 | 0.468 | 0.421 | 0.721 | 6.000 | 11.793 | 4.995 | 0.693 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 184 | -0.016 | [-0.030, -0.004] | 0.013 | 0.041 |
| hybrid | perspective_recall_at_k | 184 | -0.002 | [-0.017, +0.014] | 0.850 | 1.000 |
| hybrid | grounded_accuracy | 184 | -0.016 | [-0.049, +0.011] | 0.453 | 1.000 |
| hybrid | status_accuracy | 184 | -0.033 | [-0.071, +0.005] | 0.178 | 0.533 |
| hybrid | citation_precision_soft | 181 | -0.001 | [-0.018, +0.015] | 0.882 | 1.000 |
| hybrid | unsupported_claim_rate | 181 | -0.008 | [-0.044, +0.028] | 0.757 | 1.000 |
| hybrid | recall_at_k | 184 | -0.021 | [-0.038, -0.004] | 0.017 | 0.070 |
| hybrid | search_calls | 184 | -0.049 | [-0.092, -0.011] | 0.032 | 0.130 |
| hybrid | pages_fetched | 184 | -0.071 | [-0.136, -0.016] | 0.033 | 0.130 |
| hybrid | wasted_pages | 184 | +0.071 | [-0.109, +0.239] | 0.462 | 1.000 |
| hybrid | latency_seconds | 184 | +0.134 | [+0.124, +0.145] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 184 | -0.014 | [-0.027, -0.002] | 0.031 | 0.061 |
| multiquery | perspective_recall_at_k | 184 | -0.008 | [-0.027, +0.010] | 0.407 | 1.000 |
| multiquery | grounded_accuracy | 184 | -0.011 | [-0.033, +0.011] | 0.607 | 1.000 |
| multiquery | status_accuracy | 184 | -0.011 | [-0.049, +0.022] | 0.765 | 1.000 |
| multiquery | citation_precision_soft | 181 | +0.001 | [-0.016, +0.020] | 0.925 | 1.000 |
| multiquery | unsupported_claim_rate | 181 | +0.003 | [-0.028, +0.033] | 1.000 | 1.000 |
| multiquery | recall_at_k | 184 | -0.020 | [-0.037, +0.000] | 0.042 | 0.084 |
| multiquery | search_calls | 184 | -0.049 | [-0.092, -0.011] | 0.032 | 0.130 |
| multiquery | pages_fetched | 184 | -0.060 | [-0.125, -0.011] | 0.068 | 0.137 |
| multiquery | wasted_pages | 184 | +0.092 | [-0.092, +0.261] | 0.341 | 1.000 |
| multiquery | latency_seconds | 184 | -0.076 | [-0.087, -0.065] | 0.000 | 0.000 |
| storm | aspect_coverage | 184 | -0.011 | [-0.028, +0.003] | 0.146 | 0.146 |
| storm | perspective_recall_at_k | 184 | +0.002 | [-0.015, +0.019] | 0.834 | 1.000 |
| storm | grounded_accuracy | 184 | +0.005 | [-0.027, +0.038] | 1.000 | 1.000 |
| storm | status_accuracy | 184 | -0.005 | [-0.038, +0.033] | 1.000 | 1.000 |
| storm | citation_precision_soft | 182 | +0.014 | [-0.002, +0.028] | 0.071 | 0.286 |
| storm | unsupported_claim_rate | 182 | -0.014 | [-0.055, +0.025] | 0.581 | 1.000 |
| storm | recall_at_k | 184 | +0.006 | [-0.010, +0.024] | 0.465 | 0.465 |
| storm | search_calls | 184 | -0.049 | [-0.092, -0.011] | 0.032 | 0.130 |
| storm | pages_fetched | 184 | -0.005 | [-0.076, +0.060] | 1.000 | 1.000 |
| storm | wasted_pages | 184 | +0.114 | [-0.049, +0.283] | 0.201 | 0.802 |
| storm | latency_seconds | 184 | +0.084 | [+0.073, +0.094] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 184 | -0.016 | [-0.029, -0.005] | 0.010 | 0.041 |
| graphrag | perspective_recall_at_k | 184 | +0.000 | [-0.016, +0.015] | 0.996 | 1.000 |
| graphrag | grounded_accuracy | 184 | -0.011 | [-0.038, +0.016] | 0.690 | 1.000 |
| graphrag | status_accuracy | 184 | -0.038 | [-0.082, +0.005] | 0.119 | 0.478 |
| graphrag | citation_precision_soft | 181 | +0.002 | [-0.014, +0.019] | 0.846 | 1.000 |
| graphrag | unsupported_claim_rate | 181 | -0.014 | [-0.047, +0.019] | 0.507 | 1.000 |
| graphrag | recall_at_k | 184 | -0.020 | [-0.036, -0.004] | 0.023 | 0.070 |
| graphrag | search_calls | 184 | -0.049 | [-0.092, -0.011] | 0.032 | 0.130 |
| graphrag | pages_fetched | 184 | -0.071 | [-0.136, -0.016] | 0.033 | 0.130 |
| graphrag | wasted_pages | 184 | +0.054 | [-0.114, +0.217] | 0.548 | 1.000 |
| graphrag | latency_seconds | 184 | +0.137 | [+0.127, +0.148] | 0.000 | 0.000 |
| confidence | aspect_coverage | 184 | +0.220 | [+0.186, +0.255] | 0.000 | 0.000 |
| confidence | perspective_recall_at_k | 184 | +0.289 | [+0.255, +0.325] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 184 | +0.234 | [+0.163, +0.310] | 0.000 | 0.000 |
| confidence | status_accuracy | 184 | +0.136 | [+0.060, +0.207] | 0.000 | 0.001 |
| confidence | citation_precision_soft | 182 | -0.101 | [-0.143, -0.060] | 0.000 | 0.000 |
| confidence | unsupported_claim_rate | 182 | -0.088 | [-0.170, +0.000] | 0.074 | 0.372 |
| confidence | recall_at_k | 184 | +0.320 | [+0.288, +0.354] | 0.000 | 0.000 |
| confidence | search_calls | 184 | +4.679 | [+4.538, +4.788] | 0.000 | 0.000 |
| confidence | pages_fetched | 184 | +9.201 | [+8.897, +9.457] | 0.000 | 0.000 |
| confidence | wasted_pages | 184 | +4.658 | [+4.321, +5.000] | 0.000 | 0.000 |
| confidence | latency_seconds | 184 | +0.603 | [+0.583, +0.624] | 0.000 | 0.000 |
| without_planner | aspect_coverage | 184 | -0.003 | [-0.019, +0.011] | 0.736 | — |
| without_planner | perspective_recall_at_k | 184 | -0.001 | [-0.018, +0.015] | 0.891 | — |
| without_planner | grounded_accuracy | 184 | -0.011 | [-0.043, +0.022] | 0.755 | — |
| without_planner | status_accuracy | 184 | +0.005 | [-0.033, +0.049] | 1.000 | — |
| without_planner | citation_precision_soft | 181 | -0.004 | [-0.021, +0.014] | 0.636 | — |
| without_planner | unsupported_claim_rate | 181 | -0.011 | [-0.050, +0.028] | 0.787 | — |
| without_planner | recall_at_k | 184 | -0.009 | [-0.026, +0.007] | 0.294 | — |
| without_planner | search_calls | 184 | +0.853 | [+0.696, +1.005] | 0.000 | — |
| without_planner | pages_fetched | 184 | +1.630 | [+1.315, +1.935] | 0.000 | — |
| without_planner | wasted_pages | 184 | +1.478 | [+1.212, +1.772] | 0.000 | — |
| without_planner | latency_seconds | 184 | +0.200 | [+0.185, +0.216] | 0.000 | — |
| without_feedback | aspect_coverage | 184 | -0.011 | [-0.028, +0.003] | 0.146 | — |
| without_feedback | perspective_recall_at_k | 184 | +0.002 | [-0.015, +0.019] | 0.834 | — |
| without_feedback | grounded_accuracy | 184 | +0.005 | [-0.027, +0.038] | 1.000 | — |
| without_feedback | status_accuracy | 184 | -0.005 | [-0.038, +0.033] | 1.000 | — |
| without_feedback | citation_precision_soft | 181 | +0.014 | [-0.001, +0.029] | 0.065 | — |
| without_feedback | unsupported_claim_rate | 181 | -0.014 | [-0.052, +0.025] | 0.591 | — |
| without_feedback | recall_at_k | 184 | +0.007 | [-0.009, +0.025] | 0.383 | — |
| without_feedback | search_calls | 184 | +0.016 | [-0.033, +0.076] | 0.753 | — |
| without_feedback | pages_fetched | 184 | +0.071 | [-0.033, +0.196] | 0.294 | — |
| without_feedback | wasted_pages | 184 | +0.168 | [-0.005, +0.359] | 0.070 | — |
| without_feedback | latency_seconds | 184 | +0.103 | [+0.093, +0.115] | 0.000 | — |
| without_dependencies | aspect_coverage | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | perspective_recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | grounded_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | status_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | citation_precision_soft | 182 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | unsupported_claim_rate | 182 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | search_calls | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | pages_fetched | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | wasted_pages | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_dependencies | latency_seconds | 184 | +0.170 | [+0.159, +0.181] | 0.000 | — |
| without_contradiction | aspect_coverage | 184 | +0.007 | [-0.001, +0.016] | 0.139 | — |
| without_contradiction | perspective_recall_at_k | 184 | +0.011 | [+0.001, +0.022] | 0.044 | — |
| without_contradiction | grounded_accuracy | 184 | +0.000 | [-0.016, +0.016] | 1.000 | — |
| without_contradiction | status_accuracy | 184 | -0.011 | [-0.033, +0.011] | 0.629 | — |
| without_contradiction | citation_precision_soft | 182 | +0.006 | [-0.001, +0.013] | 0.072 | — |
| without_contradiction | unsupported_claim_rate | 182 | -0.005 | [-0.027, +0.011] | 1.000 | — |
| without_contradiction | recall_at_k | 184 | +0.010 | [+0.003, +0.020] | 0.009 | — |
| without_contradiction | search_calls | 184 | +0.120 | [+0.049, +0.196] | 0.001 | — |
| without_contradiction | pages_fetched | 184 | +0.234 | [+0.098, +0.386] | 0.001 | — |
| without_contradiction | wasted_pages | 184 | +0.092 | [-0.011, +0.207] | 0.125 | — |
| without_contradiction | latency_seconds | 184 | +0.099 | [+0.089, +0.110] | 0.000 | — |
| without_stopping | aspect_coverage | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | perspective_recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | grounded_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | status_accuracy | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | citation_precision_soft | 182 | +0.000 | [+0.000, +0.001] | 0.485 | — |
| without_stopping | unsupported_claim_rate | 182 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | recall_at_k | 184 | +0.000 | [+0.000, +0.000] | 1.000 | — |
| without_stopping | search_calls | 184 | -0.043 | [-0.082, -0.011] | 0.032 | — |
| without_stopping | pages_fetched | 184 | -0.049 | [-0.114, -0.005] | 0.126 | — |
| without_stopping | wasted_pages | 184 | -0.038 | [-0.098, +0.000] | 0.257 | — |
| without_stopping | latency_seconds | 184 | +0.092 | [+0.084, +0.101] | 0.000 | — |
| without_planner_feedback | aspect_coverage | 184 | +0.052 | [+0.028, +0.076] | 0.000 | — |
| without_planner_feedback | perspective_recall_at_k | 184 | +0.086 | [+0.062, +0.110] | 0.000 | — |
| without_planner_feedback | grounded_accuracy | 184 | +0.033 | [-0.011, +0.076] | 0.202 | — |
| without_planner_feedback | status_accuracy | 184 | +0.022 | [-0.022, +0.071] | 0.489 | — |
| without_planner_feedback | citation_precision_soft | 173 | -0.052 | [-0.077, -0.026] | 0.000 | — |
| without_planner_feedback | unsupported_claim_rate | 173 | -0.020 | [-0.072, +0.029] | 0.503 | — |
| without_planner_feedback | recall_at_k | 184 | +0.110 | [+0.087, +0.134] | 0.000 | — |
| without_planner_feedback | search_calls | 184 | +3.125 | [+3.043, +3.217] | 0.000 | — |
| without_planner_feedback | pages_fetched | 184 | +6.109 | [+5.880, +6.337] | 0.000 | — |
| without_planner_feedback | wasted_pages | 184 | +4.054 | [+3.783, +4.348] | 0.000 | — |
| without_planner_feedback | latency_seconds | 184 | +0.407 | [+0.392, +0.423] | 0.000 | — |
| without_dependencies_contradiction | aspect_coverage | 184 | +0.007 | [-0.001, +0.016] | 0.139 | — |
| without_dependencies_contradiction | perspective_recall_at_k | 184 | +0.011 | [+0.001, +0.022] | 0.044 | — |
| without_dependencies_contradiction | grounded_accuracy | 184 | +0.000 | [-0.016, +0.016] | 1.000 | — |
| without_dependencies_contradiction | status_accuracy | 184 | -0.011 | [-0.033, +0.011] | 0.629 | — |
| without_dependencies_contradiction | citation_precision_soft | 182 | +0.006 | [-0.001, +0.013] | 0.072 | — |
| without_dependencies_contradiction | unsupported_claim_rate | 182 | -0.005 | [-0.027, +0.011] | 1.000 | — |
| without_dependencies_contradiction | recall_at_k | 184 | +0.010 | [+0.003, +0.020] | 0.009 | — |
| without_dependencies_contradiction | search_calls | 184 | +0.120 | [+0.049, +0.196] | 0.001 | — |
| without_dependencies_contradiction | pages_fetched | 184 | +0.234 | [+0.098, +0.386] | 0.001 | — |
| without_dependencies_contradiction | wasted_pages | 184 | +0.092 | [-0.011, +0.207] | 0.125 | — |
| without_dependencies_contradiction | latency_seconds | 184 | +0.176 | [+0.163, +0.189] | 0.000 | — |
| ampwm_oracle | aspect_coverage | 184 | -0.009 | [-0.023, +0.005] | 0.198 | — |
| ampwm_oracle | perspective_recall_at_k | 184 | -0.010 | [-0.024, +0.007] | 0.253 | — |
| ampwm_oracle | grounded_accuracy | 184 | -0.011 | [-0.033, +0.011] | 0.640 | — |
| ampwm_oracle | status_accuracy | 184 | -0.005 | [-0.038, +0.027] | 1.000 | — |
| ampwm_oracle | citation_precision_soft | 182 | -0.004 | [-0.018, +0.013] | 0.666 | — |
| ampwm_oracle | unsupported_claim_rate | 182 | +0.005 | [-0.027, +0.038] | 1.000 | — |
| ampwm_oracle | recall_at_k | 184 | -0.008 | [-0.022, +0.010] | 0.381 | — |
| ampwm_oracle | search_calls | 184 | -0.011 | [-0.038, +0.011] | 0.761 | — |
| ampwm_oracle | pages_fetched | 184 | +0.005 | [-0.054, +0.054] | 1.000 | — |
| ampwm_oracle | wasted_pages | 184 | +0.054 | [-0.060, +0.174] | 0.403 | — |
| ampwm_oracle | latency_seconds | 184 | +0.070 | [+0.060, +0.082] | 0.000 | — |
| storm_oracle | aspect_coverage | 184 | -0.065 | [-0.089, -0.042] | 0.000 | — |
| storm_oracle | perspective_recall_at_k | 184 | -0.098 | [-0.126, -0.073] | 0.000 | — |
| storm_oracle | grounded_accuracy | 184 | -0.060 | [-0.098, -0.022] | 0.007 | — |
| storm_oracle | status_accuracy | 184 | -0.033 | [-0.076, +0.005] | 0.182 | — |
| storm_oracle | citation_precision_soft | 182 | -0.010 | [-0.030, +0.009] | 0.296 | — |
| storm_oracle | unsupported_claim_rate | 182 | +0.041 | [-0.005, +0.091] | 0.104 | — |
| storm_oracle | recall_at_k | 184 | -0.115 | [-0.141, -0.089] | 0.000 | — |
| storm_oracle | search_calls | 184 | -0.049 | [-0.092, -0.011] | 0.032 | — |
| storm_oracle | pages_fetched | 184 | -0.049 | [-0.114, +0.005] | 0.169 | — |
| storm_oracle | wasted_pages | 184 | +0.304 | [+0.125, +0.484] | 0.002 | — |
| storm_oracle | latency_seconds | 184 | +0.082 | [+0.071, +0.094] | 0.000 | — |
