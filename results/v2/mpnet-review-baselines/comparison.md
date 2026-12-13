# mpnet-review-baselines

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-review.json
- embedder: hf-embed/4b5ba40522d11bb6/mean-no-prefix
- nli: lexical-nli-en/2
- index_seconds: 22.94911460000003
- seconds: 195.26287100000036

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.792 | 0.875 | 0.847 | 0.855 | 0.944 | 0.117 | 0.000 | 0.982 | 0.597 | 3.000 | 6.000 | 0.521 | 0.778 |
| hybrid | 0.558 | 0.625 | 0.754 | 0.754 | 0.984 | 0.121 | 0.000 | 0.988 | 0.428 | 3.000 | 6.000 | 2.146 | 0.124 |
| multiquery | 0.658 | 0.717 | 0.773 | 0.773 | 0.990 | 0.134 | 0.000 | 0.991 | 0.460 | 3.000 | 6.000 | 1.729 | 1.336 |
| storm | 0.585 | 0.633 | 0.772 | 0.772 | 0.985 | 0.105 | 0.000 | 0.988 | 0.458 | 3.000 | 6.000 | 1.792 | 0.553 |
| graphrag | 0.469 | 0.517 | 0.763 | 0.763 | 0.977 | 0.109 | 0.000 | 0.987 | 0.445 | 3.000 | 6.000 | 2.000 | 0.132 |
| confidence | 0.288 | 0.317 | 0.756 | 0.756 | 0.990 | 0.122 | 0.000 | 0.980 | 0.309 | 2.146 | 4.292 | 1.542 | 0.096 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | aspect_coverage | 24 | +0.233 | [+0.142, +0.317] | 0.000 | 0.000 |
| hybrid | perspective_recall_at_k | 24 | +0.250 | [+0.152, +0.346] | 0.000 | 0.000 |
| hybrid | grounded_accuracy | 48 | +0.093 | [+0.036, +0.149] | 0.003 | 0.011 |
| hybrid | status_accuracy | 48 | +0.101 | [+0.044, +0.156] | 0.001 | 0.002 |
| hybrid | citation_precision_soft | 48 | -0.040 | [-0.063, -0.018] | 0.001 | 0.004 |
| hybrid | unsupported_claim_rate | 48 | -0.004 | [-0.054, +0.046] | 0.893 | 1.000 |
| hybrid | false_corroboration_rate | 22 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | cluster_bcubed_f1 | 48 | -0.006 | [-0.021, +0.009] | 0.527 | 1.000 |
| hybrid | recall_at_k | 48 | +0.169 | [+0.139, +0.202] | 0.000 | 0.000 |
| hybrid | search_calls | 48 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | pages_fetched | 48 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | wasted_pages | 48 | -1.625 | [-2.042, -1.250] | 0.000 | 0.000 |
| hybrid | latency_seconds | 48 | +0.653 | [+0.622, +0.686] | 0.000 | 0.000 |
| multiquery | aspect_coverage | 24 | +0.133 | [+0.056, +0.213] | 0.005 | 0.005 |
| multiquery | perspective_recall_at_k | 24 | +0.158 | [+0.083, +0.235] | 0.001 | 0.001 |
| multiquery | grounded_accuracy | 48 | +0.074 | [+0.031, +0.119] | 0.001 | 0.005 |
| multiquery | status_accuracy | 48 | +0.083 | [+0.041, +0.125] | 0.000 | 0.001 |
| multiquery | citation_precision_soft | 48 | -0.045 | [-0.072, -0.021] | 0.001 | 0.004 |
| multiquery | unsupported_claim_rate | 48 | -0.017 | [-0.058, +0.025] | 0.449 | 1.000 |
| multiquery | false_corroboration_rate | 20 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | cluster_bcubed_f1 | 48 | -0.009 | [-0.020, +0.001] | 0.125 | 0.624 |
| multiquery | recall_at_k | 48 | +0.138 | [+0.113, +0.164] | 0.000 | 0.000 |
| multiquery | search_calls | 48 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | pages_fetched | 48 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| multiquery | wasted_pages | 48 | -1.208 | [-1.583, -0.875] | 0.000 | 0.000 |
| multiquery | latency_seconds | 48 | -0.559 | [-0.610, -0.511] | 0.000 | 0.000 |
| storm | aspect_coverage | 24 | +0.206 | [+0.113, +0.304] | 0.000 | 0.000 |
| storm | perspective_recall_at_k | 24 | +0.242 | [+0.152, +0.333] | 0.000 | 0.000 |
| storm | grounded_accuracy | 48 | +0.075 | [+0.029, +0.122] | 0.005 | 0.014 |
| storm | status_accuracy | 48 | +0.084 | [+0.038, +0.129] | 0.001 | 0.002 |
| storm | citation_precision_soft | 48 | -0.041 | [-0.068, -0.017] | 0.002 | 0.004 |
| storm | unsupported_claim_rate | 48 | +0.013 | [-0.033, +0.058] | 0.599 | 1.000 |
| storm | false_corroboration_rate | 25 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | cluster_bcubed_f1 | 48 | -0.006 | [-0.020, +0.008] | 0.516 | 1.000 |
| storm | recall_at_k | 48 | +0.139 | [+0.110, +0.171] | 0.000 | 0.000 |
| storm | search_calls | 48 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | pages_fetched | 48 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| storm | wasted_pages | 48 | -1.271 | [-1.667, -0.875] | 0.000 | 0.000 |
| storm | latency_seconds | 48 | +0.225 | [+0.181, +0.267] | 0.000 | 0.000 |
| graphrag | aspect_coverage | 24 | +0.323 | [+0.229, +0.406] | 0.000 | 0.000 |
| graphrag | perspective_recall_at_k | 24 | +0.358 | [+0.265, +0.440] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 47 | +0.085 | [+0.026, +0.145] | 0.007 | 0.015 |
| graphrag | status_accuracy | 47 | +0.089 | [+0.030, +0.148] | 0.005 | 0.010 |
| graphrag | citation_precision_soft | 47 | -0.028 | [-0.054, -0.005] | 0.025 | 0.025 |
| graphrag | unsupported_claim_rate | 47 | +0.007 | [-0.042, +0.056] | 0.805 | 1.000 |
| graphrag | false_corroboration_rate | 23 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | cluster_bcubed_f1 | 48 | -0.005 | [-0.021, +0.010] | 0.558 | 1.000 |
| graphrag | recall_at_k | 48 | +0.152 | [+0.122, +0.183] | 0.000 | 0.000 |
| graphrag | search_calls | 48 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | pages_fetched | 48 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| graphrag | wasted_pages | 48 | -1.479 | [-1.917, -1.062] | 0.000 | 0.000 |
| graphrag | latency_seconds | 48 | +0.646 | [+0.604, +0.689] | 0.000 | 0.000 |
| confidence | aspect_coverage | 24 | +0.504 | [+0.425, +0.575] | 0.000 | 0.000 |
| confidence | perspective_recall_at_k | 24 | +0.558 | [+0.485, +0.619] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 47 | +0.092 | [+0.023, +0.165] | 0.017 | 0.017 |
| confidence | status_accuracy | 47 | +0.096 | [+0.030, +0.168] | 0.009 | 0.010 |
| confidence | citation_precision_soft | 47 | -0.042 | [-0.073, -0.016] | 0.001 | 0.004 |
| confidence | unsupported_claim_rate | 47 | -0.007 | [-0.078, +0.057] | 0.862 | 1.000 |
| confidence | false_corroboration_rate | 12 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| confidence | cluster_bcubed_f1 | 48 | +0.002 | [-0.018, +0.023] | 0.880 | 1.000 |
| confidence | recall_at_k | 48 | +0.288 | [+0.243, +0.331] | 0.000 | 0.000 |
| confidence | search_calls | 48 | +0.854 | [+0.583, +1.125] | 0.000 | 0.000 |
| confidence | pages_fetched | 48 | +1.708 | [+1.167, +2.250] | 0.000 | 0.000 |
| confidence | wasted_pages | 48 | -1.021 | [-1.479, -0.562] | 0.000 | 0.000 |
| confidence | latency_seconds | 48 | +0.681 | [+0.631, +0.732] | 0.000 | 0.000 |
