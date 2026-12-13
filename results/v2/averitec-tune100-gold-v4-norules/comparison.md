# averitec-tune100-gold-v4-norules

- tasks: 100
- data: runs\benchmarks\averitec-tune100-gold
- config: configs/averitec.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 108.36068599999999
- seconds: 425.764628200006

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.330 | 0.330 | 0.330 | 0.260 | 0.046 | 1.910 | 3.770 | 2.410 | 0.449 |
| hybrid | 0.423 | 0.423 | 0.410 | 0.330 | 0.087 | 4.000 | 7.800 | 6.140 | 0.428 |
| multiquery | 0.423 | 0.423 | 0.410 | 0.332 | 0.094 | 4.000 | 7.810 | 6.100 | 0.774 |
| storm | 0.423 | 0.423 | 0.410 | 0.330 | 0.091 | 4.000 | 7.840 | 6.210 | 0.611 |
| graphrag | 0.433 | 0.433 | 0.420 | 0.336 | 0.089 | 4.000 | 7.800 | 6.130 | 0.413 |
| confidence | 0.423 | 0.423 | 0.420 | 0.332 | 0.040 | 1.930 | 3.710 | 2.540 | 0.220 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 97 | -0.093 | [-0.186, +0.000] | 0.071 | 0.181 |
| hybrid | status_accuracy | 97 | -0.093 | [-0.186, +0.000] | 0.071 | 0.181 |
| hybrid | verdict_accuracy | 100 | -0.080 | [-0.170, +0.010] | 0.134 | 0.339 |
| hybrid | recall_at_k | 99 | -0.041 | [-0.072, -0.012] | 0.009 | 0.026 |
| hybrid | search_calls | 100 | -2.090 | [-2.250, -1.910] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -4.030 | [-4.390, -3.650] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.730 | [-4.140, -3.300] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.021 | [-0.010, +0.054] | 0.210 | 0.210 |
| multiquery | grounded_accuracy | 97 | -0.093 | [-0.176, +0.000] | 0.060 | 0.181 |
| multiquery | status_accuracy | 97 | -0.093 | [-0.176, +0.000] | 0.060 | 0.181 |
| multiquery | verdict_accuracy | 100 | -0.080 | [-0.160, +0.010] | 0.113 | 0.339 |
| multiquery | recall_at_k | 99 | -0.047 | [-0.082, -0.016] | 0.004 | 0.018 |
| multiquery | search_calls | 100 | -2.090 | [-2.250, -1.910] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -4.040 | [-4.380, -3.680] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.690 | [-4.090, -3.290] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.326 | [-0.358, -0.292] | 0.000 | 0.000 |
| storm | grounded_accuracy | 97 | -0.093 | [-0.175, -0.010] | 0.063 | 0.181 |
| storm | status_accuracy | 97 | -0.093 | [-0.175, -0.010] | 0.063 | 0.181 |
| storm | verdict_accuracy | 100 | -0.080 | [-0.170, +0.010] | 0.120 | 0.339 |
| storm | recall_at_k | 99 | -0.045 | [-0.079, -0.015] | 0.005 | 0.022 |
| storm | search_calls | 100 | -2.090 | [-2.250, -1.910] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -4.070 | [-4.420, -3.710] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.800 | [-4.180, -3.400] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.163 | [-0.196, -0.129] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 97 | -0.103 | [-0.186, -0.010] | 0.036 | 0.144 |
| graphrag | status_accuracy | 97 | -0.103 | [-0.186, -0.010] | 0.036 | 0.144 |
| graphrag | verdict_accuracy | 100 | -0.090 | [-0.170, +0.000] | 0.083 | 0.334 |
| graphrag | recall_at_k | 99 | -0.043 | [-0.077, -0.009] | 0.019 | 0.038 |
| graphrag | search_calls | 100 | -2.090 | [-2.250, -1.910] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -4.030 | [-4.390, -3.650] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.720 | [-4.130, -3.290] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.036 | [+0.007, +0.068] | 0.021 | 0.042 |
| confidence | grounded_accuracy | 97 | -0.093 | [-0.165, -0.031] | 0.010 | 0.050 |
| confidence | status_accuracy | 97 | -0.093 | [-0.165, -0.031] | 0.010 | 0.050 |
| confidence | verdict_accuracy | 100 | -0.090 | [-0.150, -0.030] | 0.014 | 0.072 |
| confidence | recall_at_k | 99 | +0.006 | [-0.013, +0.027] | 0.573 | 0.573 |
| confidence | search_calls | 100 | -0.020 | [-0.330, +0.300] | 0.951 | 0.951 |
| confidence | pages_fetched | 100 | +0.060 | [-0.520, +0.670] | 0.880 | 0.880 |
| confidence | wasted_pages | 100 | -0.130 | [-0.710, +0.460] | 0.695 | 0.695 |
| confidence | latency_seconds | 100 | +0.229 | [+0.191, +0.267] | 0.000 | 0.000 |
