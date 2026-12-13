# averitec-tune100-oracle-qa

- tasks: 100
- data: runs\benchmarks\averitec-tune100-oracle-qa
- config: configs/averitec.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 7.549507099989569
- seconds: 47.53257929999381

| Variant | grounded_accuracy | status_accuracy | verdict_accuracy | verdict_macro_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.309 | 0.309 | 0.300 | 0.207 | 0.000 | 1.730 | 2.680 | 1.950 | 0.118 |
| hybrid | 0.340 | 0.340 | 0.330 | 0.241 | 0.000 | 4.000 | 4.640 | 3.810 | 0.099 |
| confidence | 0.340 | 0.340 | 0.330 | 0.240 | 0.000 | 2.820 | 3.580 | 2.830 | 0.074 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
| hybrid | grounded_accuracy | 97 | -0.031 | [-0.082, +0.010] | 0.374 | 0.505 |
| hybrid | status_accuracy | 97 | -0.031 | [-0.082, +0.010] | 0.374 | 0.505 |
| hybrid | verdict_accuracy | 100 | -0.030 | [-0.070, +0.010] | 0.376 | 0.491 |
| hybrid | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| hybrid | search_calls | 100 | -2.270 | [-2.370, -2.170] | 0.000 | 0.000 |
| hybrid | pages_fetched | 100 | -1.960 | [-2.400, -1.550] | 0.000 | 0.000 |
| hybrid | wasted_pages | 100 | -1.860 | [-2.300, -1.440] | 0.000 | 0.000 |
| hybrid | latency_seconds | 100 | +0.019 | [+0.013, +0.025] | 0.000 | 0.000 |
| confidence | grounded_accuracy | 97 | -0.031 | [-0.072, +0.000] | 0.253 | 0.505 |
| confidence | status_accuracy | 97 | -0.031 | [-0.072, +0.000] | 0.253 | 0.505 |
| confidence | verdict_accuracy | 100 | -0.030 | [-0.070, +0.000] | 0.245 | 0.491 |
| confidence | recall_at_k | 99 | +0.000 | [+0.000, +0.000] | 1.000 | 1.000 |
| confidence | search_calls | 100 | -1.090 | [-1.330, -0.840] | 0.000 | 0.000 |
| confidence | pages_fetched | 100 | -0.900 | [-1.270, -0.560] | 0.000 | 0.000 |
| confidence | wasted_pages | 100 | -0.880 | [-1.240, -0.530] | 0.000 | 0.000 |
| confidence | latency_seconds | 100 | +0.044 | [+0.037, +0.050] | 0.000 | 0.000 |
