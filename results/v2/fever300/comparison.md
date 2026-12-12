# fever300

- tasks: 300
- data: runs\benchmarks\fever300
- config: configs/fever.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 18.176900699996622
- seconds: 772.6606686000014

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | fever_score | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.430 | 0.523 | 0.520 | 0.316 | 0.413 | 0.343 | 0.437 | 0.917 | 1.693 | 2.847 | 1.257 | 0.279 |
| hybrid | 0.413 | 0.517 | 0.513 | 0.320 | 0.380 | 0.306 | 0.466 | 0.961 | 4.000 | 5.750 | 3.600 | 0.371 |
| multiquery | 0.399 | 0.493 | 0.490 | 0.301 | 0.357 | 0.306 | 0.461 | 0.968 | 4.000 | 5.790 | 3.617 | 0.525 |
| storm | 0.403 | 0.490 | 0.487 | 0.303 | 0.363 | 0.311 | 0.461 | 0.977 | 4.000 | 5.650 | 3.507 | 0.425 |
| graphrag | 0.413 | 0.507 | 0.503 | 0.313 | 0.380 | 0.305 | 0.461 | 0.962 | 4.000 | 5.707 | 3.553 | 0.368 |
| confidence | 0.470 | 0.557 | 0.553 | 0.338 | 0.457 | 0.384 | 0.384 | 0.925 | 1.793 | 2.713 | 1.290 | 0.190 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 298 | +0.017 | [-0.013, +0.050] | 0.399 | 0.761 |
| hybrid | status_accuracy | 298 | +0.007 | [-0.020, +0.034] | 0.811 | 0.811 |
| hybrid | verdict_accuracy | 300 | +0.007 | [-0.020, +0.033] | 0.814 | 0.814 |
| hybrid | fever_score | 300 | +0.033 | [+0.000, +0.067] | 0.082 | 0.144 |
| hybrid | citation_precision_soft | 177 | +0.028 | [+0.006, +0.050] | 0.008 | 0.025 |
| hybrid | unsupported_claim_rate | 177 | -0.023 | [-0.062, +0.017] | 0.423 | 1.000 |
| hybrid | recall_at_k | 200 | -0.044 | [-0.080, -0.013] | 0.014 | 0.029 |
| hybrid | search_calls | 300 | -2.307 | [-2.400, -2.213] | 0.000 | 0.000 |
| hybrid | pages_fetched | 300 | -2.903 | [-3.183, -2.630] | 0.000 | 0.000 |
| hybrid | wasted_pages | 300 | -2.343 | [-2.590, -2.100] | 0.000 | 0.000 |
| hybrid | latency_seconds | 300 | -0.092 | [-0.105, -0.081] | 0.000 | 0.000 |
| multiquery | grounded_accuracy | 298 | +0.030 | [-0.003, +0.064] | 0.119 | 0.476 |
| multiquery | status_accuracy | 298 | +0.030 | [+0.000, +0.060] | 0.090 | 0.269 |
| multiquery | verdict_accuracy | 300 | +0.030 | [-0.000, +0.060] | 0.095 | 0.284 |
| multiquery | fever_score | 300 | +0.057 | [+0.020, +0.093] | 0.003 | 0.016 |
| multiquery | citation_precision_soft | 177 | +0.028 | [+0.004, +0.053] | 0.021 | 0.043 |
| multiquery | unsupported_claim_rate | 177 | -0.017 | [-0.062, +0.023] | 0.612 | 1.000 |
| multiquery | recall_at_k | 200 | -0.051 | [-0.083, -0.022] | 0.001 | 0.005 |
| multiquery | search_calls | 300 | -2.307 | [-2.400, -2.213] | 0.000 | 0.000 |
| multiquery | pages_fetched | 300 | -2.943 | [-3.217, -2.673] | 0.000 | 0.000 |
| multiquery | wasted_pages | 300 | -2.360 | [-2.597, -2.130] | 0.000 | 0.000 |
| multiquery | latency_seconds | 300 | -0.246 | [-0.259, -0.233] | 0.000 | 0.000 |
| storm | grounded_accuracy | 298 | +0.027 | [-0.007, +0.057] | 0.135 | 0.476 |
| storm | status_accuracy | 298 | +0.034 | [+0.007, +0.064] | 0.039 | 0.157 |
| storm | verdict_accuracy | 300 | +0.033 | [+0.003, +0.063] | 0.044 | 0.178 |
| storm | fever_score | 300 | +0.050 | [+0.017, +0.083] | 0.005 | 0.018 |
| storm | citation_precision_soft | 177 | +0.023 | [-0.003, +0.048] | 0.090 | 0.090 |
| storm | unsupported_claim_rate | 177 | -0.017 | [-0.056, +0.023] | 0.589 | 1.000 |
| storm | recall_at_k | 200 | -0.060 | [-0.094, -0.030] | 0.001 | 0.003 |
| storm | search_calls | 300 | -2.307 | [-2.400, -2.213] | 0.000 | 0.000 |
| storm | pages_fetched | 300 | -2.803 | [-3.080, -2.540] | 0.000 | 0.000 |
| storm | wasted_pages | 300 | -2.250 | [-2.490, -2.023] | 0.000 | 0.000 |
| storm | latency_seconds | 300 | -0.146 | [-0.159, -0.133] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 298 | +0.017 | [-0.013, +0.047] | 0.381 | 0.761 |
| graphrag | status_accuracy | 298 | +0.017 | [-0.010, +0.044] | 0.327 | 0.654 |
| graphrag | verdict_accuracy | 300 | +0.017 | [-0.010, +0.043] | 0.333 | 0.665 |
| graphrag | fever_score | 300 | +0.033 | [+0.000, +0.063] | 0.072 | 0.144 |
| graphrag | citation_precision_soft | 177 | +0.029 | [+0.007, +0.050] | 0.006 | 0.024 |
| graphrag | unsupported_claim_rate | 177 | -0.017 | [-0.056, +0.023] | 0.581 | 1.000 |
| graphrag | recall_at_k | 200 | -0.045 | [-0.079, -0.016] | 0.008 | 0.025 |
| graphrag | search_calls | 300 | -2.307 | [-2.400, -2.213] | 0.000 | 0.000 |
| graphrag | pages_fetched | 300 | -2.860 | [-3.143, -2.587] | 0.000 | 0.000 |
| graphrag | wasted_pages | 300 | -2.297 | [-2.547, -2.057] | 0.000 | 0.000 |
| graphrag | latency_seconds | 300 | -0.089 | [-0.103, -0.075] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 298 | -0.040 | [-0.067, -0.017] | 0.006 | 0.029 |
| confidence | status_accuracy | 298 | -0.034 | [-0.064, -0.010] | 0.025 | 0.124 |
| confidence | verdict_accuracy | 300 | -0.033 | [-0.063, -0.010] | 0.021 | 0.103 |
| confidence | fever_score | 300 | -0.043 | [-0.073, -0.017] | 0.004 | 0.018 |
| confidence | citation_precision_soft | 183 | -0.039 | [-0.065, -0.016] | 0.002 | 0.009 |
| confidence | unsupported_claim_rate | 183 | +0.055 | [+0.022, +0.093] | 0.007 | 0.033 |
| confidence | recall_at_k | 200 | -0.007 | [-0.030, +0.015] | 0.695 | 0.695 |
| confidence | search_calls | 300 | -0.100 | [-0.270, +0.053] | 0.234 | 0.234 |
| confidence | pages_fetched | 300 | +0.133 | [-0.130, +0.383] | 0.310 | 0.310 |
| confidence | wasted_pages | 300 | -0.033 | [-0.250, +0.170] | 0.779 | 0.779 |
| confidence | latency_seconds | 300 | +0.089 | [+0.072, +0.105] | 0.000 | 0.000 |
