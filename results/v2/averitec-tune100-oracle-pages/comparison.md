# averitec-tune100-oracle-pages

- tasks: 100
- data: runs\benchmarks\averitec-tune100-oracle-pages
- config: configs/averitec.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 11.49110089999158
- seconds: 92.56955119999475

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.330 | 0.330 | 0.320 | 0.220 | 0.280 | 1.800 | 2.990 | 2.450 | 0.283 |
| hybrid | 0.309 | 0.309 | 0.300 | 0.206 | 0.332 | 4.000 | 5.560 | 5.040 | 0.230 |
| confidence | 0.320 | 0.320 | 0.310 | 0.215 | 0.315 | 3.120 | 4.400 | 3.880 | 0.184 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 97 | +0.021 | [-0.021, +0.062] | 0.613 | 1.000 |
| hybrid | status_accuracy | 97 | +0.021 | [-0.021, +0.062] | 0.613 | 1.000 |
| hybrid | verdict_accuracy | 100 | +0.020 | [-0.010, +0.060] | 0.624 | 1.000 |
| hybrid | recall_at_k | 99 | -0.053 | [-0.087, -0.021] | 0.002 | 0.004 |
| hybrid | search_calls | 100 | -2.200 | [-2.310, -2.100] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -2.570 | [-2.980, -2.180] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -2.590 | [-3.020, -2.190] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.054 | [+0.032, +0.075] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 97 | +0.010 | [-0.021, +0.052] | 1.000 | 1.000 |
| confidence | status_accuracy | 97 | +0.010 | [-0.021, +0.052] | 1.000 | 1.000 |
| confidence | verdict_accuracy | 100 | +0.010 | [-0.020, +0.040] | 1.000 | 1.000 |
| confidence | recall_at_k | 99 | -0.035 | [-0.060, -0.015] | 0.003 | 0.004 |
| confidence | search_calls | 100 | -1.320 | [-1.560, -1.050] | 0.000 | 0.000 |
| confidence | pages_fetched | 100 | -1.410 | [-1.860, -0.970] | 0.000 | 0.000 |
| confidence | wasted_pages | 100 | -1.430 | [-1.900, -0.970] | 0.000 | 0.000 |
| confidence | latency_seconds | 100 | +0.100 | [+0.078, +0.123] | 0.000 | 0.000 |
