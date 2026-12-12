# averitec100-gold

- tasks: 100
- data: runs\benchmarks\averitec100-gold
- config: configs/averitec.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 91.76407889998518
- seconds: 393.22786319997977

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.295 | 0.295 | 0.300 | 0.236 | 0.069 | 2.010 | 3.950 | 2.440 | 0.422 |
| hybrid | 0.284 | 0.284 | 0.280 | 0.215 | 0.108 | 4.000 | 7.800 | 5.870 | 0.392 |
| multiquery | 0.337 | 0.337 | 0.330 | 0.251 | 0.128 | 4.000 | 7.780 | 5.860 | 0.738 |
| storm | 0.326 | 0.326 | 0.330 | 0.254 | 0.144 | 4.000 | 7.790 | 5.900 | 0.543 |
| graphrag | 0.295 | 0.295 | 0.290 | 0.223 | 0.113 | 4.000 | 7.790 | 5.880 | 0.377 |
| confidence | 0.284 | 0.284 | 0.280 | 0.217 | 0.093 | 2.610 | 5.030 | 3.720 | 0.258 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | 1.000 |
| hybrid | status_accuracy | 95 | +0.011 | [-0.053, +0.074] | 1.000 | 1.000 |
| hybrid | verdict_accuracy | 100 | +0.020 | [-0.050, +0.090] | 0.773 | 1.000 |
| hybrid | recall_at_k | 99 | -0.039 | [-0.079, +0.002] | 0.063 | 0.127 |
| hybrid | search_calls | 100 | -1.990 | [-2.140, -1.830] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.850 | [-4.180, -3.500] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.430 | [-3.790, -3.070] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.030 | [+0.008, +0.055] | 0.013 | 0.013 |
| multiquery | grounded_accuracy | 95 | -0.042 | [-0.105, +0.021] | 0.362 | 1.000 |
| multiquery | status_accuracy | 95 | -0.042 | [-0.105, +0.021] | 0.362 | 1.000 |
| multiquery | verdict_accuracy | 100 | -0.030 | [-0.100, +0.030] | 0.555 | 1.000 |
| multiquery | recall_at_k | 99 | -0.059 | [-0.104, -0.017] | 0.007 | 0.036 |
| multiquery | search_calls | 100 | -1.990 | [-2.140, -1.830] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.830 | [-4.160, -3.480] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.420 | [-3.760, -3.060] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.316 | [-0.340, -0.291] | 0.000 | 0.000 |
| storm | grounded_accuracy | 95 | -0.032 | [-0.105, +0.042] | 0.583 | 1.000 |
| storm | status_accuracy | 95 | -0.032 | [-0.105, +0.042] | 0.583 | 1.000 |
| storm | verdict_accuracy | 100 | -0.030 | [-0.110, +0.040] | 0.607 | 1.000 |
| storm | recall_at_k | 99 | -0.075 | [-0.128, -0.021] | 0.007 | 0.036 |
| storm | search_calls | 100 | -1.990 | [-2.140, -1.830] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.840 | [-4.170, -3.500] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.460 | [-3.810, -3.090] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.121 | [-0.146, -0.095] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 95 | +0.000 | [-0.074, +0.063] | 1.000 | 1.000 |
| graphrag | status_accuracy | 95 | +0.000 | [-0.074, +0.063] | 1.000 | 1.000 |
| graphrag | verdict_accuracy | 100 | +0.010 | [-0.060, +0.080] | 1.000 | 1.000 |
| graphrag | recall_at_k | 99 | -0.044 | [-0.084, -0.003] | 0.039 | 0.118 |
| graphrag | search_calls | 100 | -1.990 | [-2.140, -1.830] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.840 | [-4.180, -3.480] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.440 | [-3.810, -3.060] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.045 | [+0.023, +0.070] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 95 | +0.011 | [-0.063, +0.074] | 1.000 | 1.000 |
| confidence | status_accuracy | 95 | +0.011 | [-0.063, +0.074] | 1.000 | 1.000 |
| confidence | verdict_accuracy | 100 | +0.020 | [-0.050, +0.090] | 0.778 | 1.000 |
| confidence | recall_at_k | 99 | -0.024 | [-0.069, +0.022] | 0.352 | 0.352 |
| confidence | search_calls | 100 | -0.600 | [-0.910, -0.270] | 0.000 | 0.000 |
| confidence | pages_fetched | 100 | -1.080 | [-1.700, -0.420] | 0.001 | 0.001 |
| confidence | wasted_pages | 100 | -1.280 | [-1.850, -0.680] | 0.000 | 0.000 |
| confidence | latency_seconds | 100 | +0.164 | [+0.131, +0.199] | 0.000 | 0.000 |
