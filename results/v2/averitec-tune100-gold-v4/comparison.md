# averitec-tune100-gold-v4

- tasks: 100
- data: runs\benchmarks\averitec-tune100-gold
- config: configs/averitec-v3.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 108.57725560001563
- seconds: 434.6751246000058

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.340 | 0.340 | 0.340 | 0.272 | 0.046 | 2.000 | 3.950 | 2.800 | 0.467 |
| hybrid | 0.330 | 0.330 | 0.320 | 0.253 | 0.087 | 4.000 | 7.800 | 6.430 | 0.431 |
| multiquery | 0.361 | 0.361 | 0.350 | 0.283 | 0.094 | 4.000 | 7.810 | 6.460 | 0.783 |
| storm | 0.351 | 0.351 | 0.340 | 0.265 | 0.091 | 4.000 | 7.840 | 6.510 | 0.613 |
| graphrag | 0.351 | 0.351 | 0.340 | 0.269 | 0.089 | 4.000 | 7.800 | 6.440 | 0.423 |
| confidence | 0.361 | 0.361 | 0.370 | 0.304 | 0.055 | 2.400 | 4.650 | 3.640 | 0.267 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 97 | +0.010 | [-0.062, +0.082] | 1.000 | 1.000 |
| hybrid | status_accuracy | 97 | +0.010 | [-0.062, +0.082] | 1.000 | 1.000 |
| hybrid | verdict_accuracy | 100 | +0.020 | [-0.050, +0.090] | 0.792 | 1.000 |
| hybrid | recall_at_k | 99 | -0.041 | [-0.072, -0.012] | 0.009 | 0.026 |
| hybrid | search_calls | 100 | -2.000 | [-2.150, -1.850] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.850 | [-4.170, -3.530] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.630 | [-3.990, -3.250] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.036 | [+0.007, +0.067] | 0.019 | 0.019 |
| multiquery | grounded_accuracy | 97 | -0.021 | [-0.082, +0.041] | 0.745 | 1.000 |
| multiquery | status_accuracy | 97 | -0.021 | [-0.082, +0.041] | 0.745 | 1.000 |
| multiquery | verdict_accuracy | 100 | -0.010 | [-0.070, +0.050] | 1.000 | 1.000 |
| multiquery | recall_at_k | 99 | -0.047 | [-0.082, -0.016] | 0.004 | 0.018 |
| multiquery | search_calls | 100 | -2.000 | [-2.150, -1.850] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.860 | [-4.160, -3.550] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.660 | [-4.000, -3.320] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.316 | [-0.347, -0.283] | 0.000 | 0.000 |
| storm | grounded_accuracy | 97 | -0.010 | [-0.072, +0.062] | 1.000 | 1.000 |
| storm | status_accuracy | 97 | -0.010 | [-0.072, +0.062] | 1.000 | 1.000 |
| storm | verdict_accuracy | 100 | +0.000 | [-0.070, +0.070] | 1.000 | 1.000 |
| storm | recall_at_k | 99 | -0.045 | [-0.079, -0.015] | 0.005 | 0.022 |
| storm | search_calls | 100 | -2.000 | [-2.150, -1.850] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.890 | [-4.190, -3.580] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.710 | [-4.050, -3.380] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.147 | [-0.178, -0.114] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 97 | -0.010 | [-0.082, +0.062] | 1.000 | 1.000 |
| graphrag | status_accuracy | 97 | -0.010 | [-0.082, +0.062] | 1.000 | 1.000 |
| graphrag | verdict_accuracy | 100 | +0.000 | [-0.070, +0.070] | 1.000 | 1.000 |
| graphrag | recall_at_k | 99 | -0.043 | [-0.077, -0.009] | 0.019 | 0.038 |
| graphrag | search_calls | 100 | -2.000 | [-2.150, -1.850] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.850 | [-4.170, -3.540] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.640 | [-4.000, -3.280] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.044 | [+0.014, +0.077] | 0.007 | 0.013 |
| confidence | grounded_accuracy | 97 | -0.021 | [-0.082, +0.031] | 0.723 | 1.000 |
| confidence | status_accuracy | 97 | -0.021 | [-0.082, +0.031] | 0.723 | 1.000 |
| confidence | verdict_accuracy | 100 | -0.030 | [-0.090, +0.030] | 0.508 | 1.000 |
| confidence | recall_at_k | 99 | -0.009 | [-0.039, +0.020] | 0.616 | 0.616 |
| confidence | search_calls | 100 | -0.400 | [-0.730, -0.050] | 0.025 | 0.025 |
| confidence | pages_fetched | 100 | -0.700 | [-1.360, -0.040] | 0.040 | 0.040 |
| confidence | wasted_pages | 100 | -0.840 | [-1.480, -0.220] | 0.010 | 0.010 |
| confidence | latency_seconds | 100 | +0.200 | [+0.161, +0.240] | 0.000 | 0.000 |
