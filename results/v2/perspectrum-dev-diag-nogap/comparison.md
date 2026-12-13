# perspectrum-dev-diag-nogap

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/diag/nogap.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 12.008641499996884
- seconds: 82.16466899999796

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.442 | 0.662 | 0.298 | 0.430 | 0.584 | 0.340 | 0.473 | 5.947 | 11.728 | 8.763 | 0.608 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
