# perspectrum-dev-grid-t32-r2

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/grid/t32-r2.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 10.064852299998165
- seconds: 91.92025550000108

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.617 | 0.755 | 0.553 | 0.675 | 0.487 | 0.354 | 0.579 | 5.974 | 11.737 | 5.307 | 0.706 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
