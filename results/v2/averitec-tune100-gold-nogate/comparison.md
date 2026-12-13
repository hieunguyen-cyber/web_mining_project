# averitec-tune100-gold-nogate

- tasks: 100
- data: runs\benchmarks\averitec-tune100-gold
- config: configs/averitec-nogate.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 108.42772639999748
- seconds: 429.85686699999496

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.340 | 0.340 | 0.330 | 0.263 | 0.048 | 2.010 | 4.020 | 2.890 | 0.458 |
| hybrid | 0.330 | 0.330 | 0.320 | 0.252 | 0.091 | 4.000 | 8.000 | 6.640 | 0.431 |
| multiquery | 0.371 | 0.371 | 0.360 | 0.290 | 0.093 | 4.000 | 8.000 | 6.660 | 0.772 |
| storm | 0.320 | 0.320 | 0.320 | 0.254 | 0.093 | 4.000 | 8.000 | 6.640 | 0.600 |
| graphrag | 0.340 | 0.340 | 0.330 | 0.260 | 0.088 | 4.000 | 8.000 | 6.660 | 0.416 |
| confidence | 0.351 | 0.351 | 0.360 | 0.295 | 0.054 | 2.350 | 4.700 | 3.700 | 0.257 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 97 | +0.010 | [-0.062, +0.093] | 1.000 | 1.000 |
| hybrid | status_accuracy | 97 | +0.010 | [-0.062, +0.093] | 1.000 | 1.000 |
| hybrid | verdict_accuracy | 100 | +0.010 | [-0.060, +0.080] | 1.000 | 1.000 |
| hybrid | recall_at_k | 99 | -0.043 | [-0.074, -0.013] | 0.007 | 0.023 |
| hybrid | search_calls | 100 | -1.990 | [-2.140, -1.840] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -3.980 | [-4.280, -3.680] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -3.750 | [-4.100, -3.400] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.026 | [+0.000, +0.054] | 0.065 | 0.065 |
| multiquery | grounded_accuracy | 97 | -0.031 | [-0.103, +0.041] | 0.579 | 1.000 |
| multiquery | status_accuracy | 97 | -0.031 | [-0.103, +0.041] | 0.579 | 1.000 |
| multiquery | verdict_accuracy | 100 | -0.030 | [-0.100, +0.040] | 0.588 | 1.000 |
| multiquery | recall_at_k | 99 | -0.045 | [-0.079, -0.015] | 0.005 | 0.023 |
| multiquery | search_calls | 100 | -1.990 | [-2.140, -1.840] | 0.000 | 0.000 |
| multiquery | pages_fetched | 100 | -3.980 | [-4.280, -3.680] | 0.000 | 0.000 |
| multiquery | wasted_pages | 100 | -3.770 | [-4.110, -3.430] | 0.000 | 0.000 |
| multiquery | latency_seconds | 100 | -0.315 | [-0.341, -0.287] | 0.000 | 0.000 |
| storm | grounded_accuracy | 97 | +0.021 | [-0.052, +0.093] | 0.766 | 1.000 |
| storm | status_accuracy | 97 | +0.021 | [-0.052, +0.093] | 0.766 | 1.000 |
| storm | verdict_accuracy | 100 | +0.010 | [-0.060, +0.080] | 1.000 | 1.000 |
| storm | recall_at_k | 99 | -0.045 | [-0.078, -0.014] | 0.005 | 0.023 |
| storm | search_calls | 100 | -1.990 | [-2.140, -1.840] | 0.000 | 0.000 |
| storm | pages_fetched | 100 | -3.980 | [-4.280, -3.680] | 0.000 | 0.000 |
| storm | wasted_pages | 100 | -3.750 | [-4.100, -3.390] | 0.000 | 0.000 |
| storm | latency_seconds | 100 | -0.142 | [-0.169, -0.114] | 0.000 | 0.000 |
| graphrag | grounded_accuracy | 97 | +0.000 | [-0.072, +0.072] | 1.000 | 1.000 |
| graphrag | status_accuracy | 97 | +0.000 | [-0.072, +0.072] | 1.000 | 1.000 |
| graphrag | verdict_accuracy | 100 | +0.000 | [-0.070, +0.070] | 1.000 | 1.000 |
| graphrag | recall_at_k | 99 | -0.040 | [-0.075, -0.007] | 0.023 | 0.047 |
| graphrag | search_calls | 100 | -1.990 | [-2.140, -1.840] | 0.000 | 0.000 |
| graphrag | pages_fetched | 100 | -3.980 | [-4.280, -3.680] | 0.000 | 0.000 |
| graphrag | wasted_pages | 100 | -3.770 | [-4.120, -3.410] | 0.000 | 0.000 |
| graphrag | latency_seconds | 100 | +0.042 | [+0.016, +0.070] | 0.003 | 0.006 |
| confidence | grounded_accuracy | 97 | -0.010 | [-0.072, +0.052] | 1.000 | 1.000 |
| confidence | status_accuracy | 97 | -0.010 | [-0.072, +0.052] | 1.000 | 1.000 |
| confidence | verdict_accuracy | 100 | -0.030 | [-0.100, +0.030] | 0.549 | 1.000 |
| confidence | recall_at_k | 99 | -0.006 | [-0.034, +0.021] | 0.736 | 0.736 |
| confidence | search_calls | 100 | -0.340 | [-0.670, +0.000] | 0.052 | 0.052 |
| confidence | pages_fetched | 100 | -0.680 | [-1.340, +0.000] | 0.052 | 0.052 |
| confidence | wasted_pages | 100 | -0.810 | [-1.460, -0.150] | 0.016 | 0.016 |
| confidence | latency_seconds | 100 | +0.201 | [+0.163, +0.238] | 0.000 | 0.000 |
