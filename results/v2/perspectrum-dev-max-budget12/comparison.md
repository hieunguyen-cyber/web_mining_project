# perspectrum-dev-max-budget12

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: configs/perspectrum-dev-grid.json#max-budget12
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 10.011151999999129
- seconds: 592.0581764999988

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.412 | 0.608 | 0.298 | 0.421 | 0.591 | 0.682 | 0.429 | 4.860 | 9.605 | 6.833 | 0.847 |
| hybrid | 0.478 | 0.760 | 0.325 | 0.491 | 0.569 | 0.661 | 0.597 | 6.000 | 11.763 | 8.544 | 0.657 |
| multiquery | 0.482 | 0.757 | 0.333 | 0.491 | 0.585 | 0.648 | 0.597 | 6.000 | 11.754 | 8.535 | 1.115 |
| storm | 0.470 | 0.760 | 0.342 | 0.518 | 0.576 | 0.632 | 0.590 | 6.000 | 11.693 | 8.570 | 0.797 |
| graphrag | 0.478 | 0.762 | 0.333 | 0.509 | 0.576 | 0.645 | 0.596 | 6.000 | 11.763 | 8.518 | 0.630 |
| confidence | 0.367 | 0.446 | 0.237 | 0.386 | 0.647 | 0.755 | 0.259 | 1.439 | 2.816 | 1.053 | 0.194 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 114 | -0.066 | [-0.097, -0.037] | 0.000 | 0.000 |
| hybrid | perspective_recall_at_k | 114 | -0.152 | [-0.187, -0.118] | 0.000 | 0.000 |
| hybrid | grounded_accuracy | 114 | -0.026 | [-0.105, +0.061] | 0.674 | 1.000 |
| hybrid | status_accuracy | 114 | -0.070 | [-0.158, +0.018] | 0.162 | 0.485 |
| hybrid | citation_precision_soft | 106 | +0.020 | [-0.016, +0.057] | 0.284 | 0.681 |
| hybrid | unsupported_claim_rate | 106 | +0.028 | [-0.057, +0.113] | 0.669 | 1.000 |
| hybrid | recall_at_k | 114 | -0.167 | [-0.201, -0.135] | 0.000 | 0.000 |
| hybrid | search_calls | 114 | -1.140 | [-1.342, -0.947] | 0.000 | 0.000 |
| hybrid | pages_fetched | 114 | -2.158 | [-2.561, -1.772] | 0.000 | 0.000 |
| hybrid | wasted_pages | 114 | -1.711 | [-2.123, -1.316] | 0.000 | 0.000 |
| hybrid | latency_seconds | 114 | +0.190 | [+0.156, +0.225] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 114 | -0.069 | [-0.102, -0.038] | 0.000 | 0.000 |
| multiquery | perspective_recall_at_k | 114 | -0.149 | [-0.187, -0.113] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 114 | -0.035 | [-0.114, +0.044] | 0.510 | 1.000 |
| multiquery | status_accuracy | 114 | -0.070 | [-0.158, +0.018] | 0.163 | 0.485 |
| multiquery | citation_precision_soft | 106 | +0.013 | [-0.020, +0.048] | 0.483 | 0.681 |
| multiquery | unsupported_claim_rate | 106 | +0.038 | [-0.047, +0.123] | 0.506 | 1.000 |
| multiquery | recall_at_k | 114 | -0.168 | [-0.204, -0.132] | 0.000 | 0.000 |
| multiquery | search_calls | 114 | -1.140 | [-1.342, -0.947] | 0.000 | 0.000 |
| multiquery | pages_fetched | 114 | -2.149 | [-2.553, -1.763] | 0.000 | 0.000 |
| multiquery | wasted_pages | 114 | -1.702 | [-2.114, -1.316] | 0.000 | 0.000 |
| multiquery | latency_seconds | 114 | -0.268 | [-0.308, -0.229] | 0.000 | 0.000 |
| storm | aspect_coverage | 114 | -0.057 | [-0.086, -0.029] | 0.000 | 0.000 |
| storm | perspective_recall_at_k | 114 | -0.152 | [-0.191, -0.115] | 0.000 | 0.000 |
| storm | grounded_accuracy | 114 | -0.044 | [-0.114, +0.026] | 0.330 | 1.000 |
| storm | status_accuracy | 114 | -0.096 | [-0.184, -0.009] | 0.052 | 0.259 |
| storm | citation_precision_soft | 105 | +0.026 | [-0.005, +0.061] | 0.154 | 0.614 |
| storm | unsupported_claim_rate | 105 | +0.048 | [-0.029, +0.114] | 0.338 | 1.000 |
| storm | recall_at_k | 114 | -0.161 | [-0.196, -0.126] | 0.000 | 0.000 |
| storm | search_calls | 114 | -1.140 | [-1.342, -0.947] | 0.000 | 0.000 |
| storm | pages_fetched | 114 | -2.088 | [-2.491, -1.702] | 0.000 | 0.000 |
| storm | wasted_pages | 114 | -1.737 | [-2.140, -1.359] | 0.000 | 0.000 |
| storm | latency_seconds | 114 | +0.050 | [+0.016, +0.084] | 0.008 | 0.008 |
| graphrag | aspect_coverage | 114 | -0.065 | [-0.096, -0.036] | 0.000 | 0.000 |
| graphrag | perspective_recall_at_k | 114 | -0.154 | [-0.194, -0.116] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 114 | -0.035 | [-0.114, +0.044] | 0.506 | 1.000 |
| graphrag | status_accuracy | 114 | -0.088 | [-0.175, +0.000] | 0.072 | 0.289 |
| graphrag | citation_precision_soft | 105 | +0.023 | [-0.014, +0.063] | 0.227 | 0.681 |
| graphrag | unsupported_claim_rate | 105 | +0.038 | [-0.038, +0.124] | 0.508 | 1.000 |
| graphrag | recall_at_k | 114 | -0.167 | [-0.204, -0.131] | 0.000 | 0.000 |
| graphrag | search_calls | 114 | -1.140 | [-1.342, -0.947] | 0.000 | 0.000 |
| graphrag | pages_fetched | 114 | -2.158 | [-2.561, -1.772] | 0.000 | 0.000 |
| graphrag | wasted_pages | 114 | -1.684 | [-2.088, -1.289] | 0.000 | 0.000 |
| graphrag | latency_seconds | 114 | +0.217 | [+0.181, +0.253] | 0.000 | 0.000 |
| confidence | aspect_coverage | 114 | +0.046 | [+0.013, +0.079] | 0.006 | 0.006 |
| confidence | perspective_recall_at_k | 114 | +0.162 | [+0.117, +0.207] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 114 | +0.061 | [-0.018, +0.140] | 0.208 | 1.000 |
| confidence | status_accuracy | 114 | +0.035 | [-0.053, +0.114] | 0.560 | 0.560 |
| confidence | citation_precision_soft | 107 | -0.060 | [-0.114, -0.005] | 0.042 | 0.209 |
| confidence | unsupported_claim_rate | 107 | -0.065 | [-0.150, +0.019] | 0.206 | 1.000 |
| confidence | recall_at_k | 114 | +0.171 | [+0.129, +0.212] | 0.000 | 0.000 |
| confidence | search_calls | 114 | +3.421 | [+3.079, +3.746] | 0.000 | 0.000 |
| confidence | pages_fetched | 114 | +6.789 | [+6.140, +7.421] | 0.000 | 0.000 |
| confidence | wasted_pages | 114 | +5.781 | [+5.193, +6.342] | 0.000 | 0.000 |
| confidence | latency_seconds | 114 | +0.653 | [+0.606, +0.702] | 0.000 | 0.000 |
