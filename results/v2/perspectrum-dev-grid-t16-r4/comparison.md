# perspectrum-dev-grid-t16-r4

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/grid/t16-r4.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 10.243505899998127
- seconds: 70.64796950000164

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.546 | 0.759 | 0.447 | 0.588 | 0.539 | 0.351 | 0.576 | 5.947 | 11.693 | 7.289 | 0.522 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
