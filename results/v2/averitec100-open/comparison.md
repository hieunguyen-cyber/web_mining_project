# averitec100-open

- tasks: 100
- data: runs\benchmarks\averitec100-open
- config: configs/averitec.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/f4198e21605d1c5b/t2/p0.5
- index_seconds: 88.97282719999203
- seconds: 393.6289825999993

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.284 | 0.284 | 0.280 | 0.212 | 0.019 | 2.010 | 3.950 | 2.470 | 0.423 |
| hybrid | 0.295 | 0.295 | 0.290 | 0.223 | 0.027 | 4.000 | 7.800 | 5.850 | 0.392 |
| multiquery | 0.337 | 0.337 | 0.330 | 0.251 | 0.027 | 4.000 | 7.780 | 5.900 | 0.752 |
| storm | 0.316 | 0.316 | 0.320 | 0.247 | 0.022 | 4.000 | 7.790 | 5.910 | 0.551 |
| graphrag | 0.295 | 0.295 | 0.290 | 0.223 | 0.027 | 4.000 | 7.790 | 5.890 | 0.381 |
| confidence | 0.284 | 0.284 | 0.280 | 0.213 | 0.022 | 2.640 | 5.090 | 3.790 | 0.262 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 95 | -0.011 | [-0.074, +0.053] | 1.000 | 1.000 |
| hybrid | status_accuracy | 95 | -0.011 | [-0.074, +0.053] | 1.000 | 1.000 |
| hybrid | verdict_accuracy | 100 | -0.010 | [-0.070, +0.050] | 1.000 | 1.000 |
| hybrid | recall_at_k | 99 | -0.008 | [-0.022, +0.000] | 0.490 | 1.000 |
| hybrid | search_calls | 100 | -1.990 | [-2.140, -1.830] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.850 | [-4.190, -3.510] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.380 | [-3.740, -3.010] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.031 | [+0.008, +0.055] | 0.008 | 0.008 |
| multiquery | grounded_accuracy | 95 | -0.053 | [-0.116, +0.000] | 0.195 | 0.973 |
| multiquery | status_accuracy | 95 | -0.053 | [-0.116, +0.000] | 0.195 | 0.973 |
| multiquery | verdict_accuracy | 100 | -0.050 | [-0.110, +0.010] | 0.183 | 0.914 |
| multiquery | recall_at_k | 99 | -0.008 | [-0.022, +0.000] | 0.490 | 1.000 |
| multiquery | search_calls | 100 | -1.990 | [-2.140, -1.830] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.830 | [-4.170, -3.490] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.430 | [-3.790, -3.070] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.329 | [-0.355, -0.302] | 0.000 | 0.000 |
| storm | grounded_accuracy | 95 | -0.032 | [-0.095, +0.032] | 0.552 | 1.000 |
| storm | status_accuracy | 95 | -0.032 | [-0.095, +0.032] | 0.552 | 1.000 |
| storm | verdict_accuracy | 100 | -0.040 | [-0.110, +0.030] | 0.389 | 1.000 |
| storm | recall_at_k | 99 | -0.003 | [-0.019, +0.012] | 1.000 | 1.000 |
| storm | search_calls | 100 | -1.990 | [-2.140, -1.830] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.840 | [-4.180, -3.500] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.440 | [-3.820, -3.060] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.128 | [-0.155, -0.100] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 95 | -0.011 | [-0.074, +0.053] | 1.000 | 1.000 |
| graphrag | status_accuracy | 95 | -0.011 | [-0.074, +0.053] | 1.000 | 1.000 |
| graphrag | verdict_accuracy | 100 | -0.010 | [-0.080, +0.050] | 1.000 | 1.000 |
| graphrag | recall_at_k | 99 | -0.008 | [-0.022, +0.000] | 0.490 | 1.000 |
| graphrag | search_calls | 100 | -1.990 | [-2.140, -1.830] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.840 | [-4.180, -3.500] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.420 | [-3.800, -3.010] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.042 | [+0.018, +0.067] | 0.001 | 0.001 |
| confidence | grounded_accuracy | 95 | +0.000 | [-0.074, +0.074] | 1.000 | 1.000 |
| confidence | status_accuracy | 95 | +0.000 | [-0.074, +0.074] | 1.000 | 1.000 |
| confidence | verdict_accuracy | 100 | +0.000 | [-0.060, +0.060] | 1.000 | 1.000 |
| confidence | recall_at_k | 99 | -0.003 | [-0.019, +0.012] | 1.000 | 1.000 |
| confidence | search_calls | 100 | -0.630 | [-0.950, -0.290] | 0.000 | 0.000 |
| confidence | pages_fetched | 100 | -1.140 | [-1.780, -0.500] | 0.001 | 0.001 |
| confidence | wasted_pages | 100 | -1.320 | [-1.940, -0.690] | 0.000 | 0.000 |
| confidence | latency_seconds | 100 | +0.161 | [+0.127, +0.195] | 0.000 | 0.000 |
