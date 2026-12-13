# perspectrum-dev-diag-nobonus

- tasks: 114
- data: runs\benchmarks\perspectrum-dev
- config: C:/Users/LEGION 5/AppData/Local/Temp/claude/s/963920696390/scratchpad/diag/nobonus.json
- embedder: hf-embed/1965a9f8126873bd
- nli: transformer/ad0fa4c28624616f/t1/p0.5
- index_seconds: 12.80023419999634
- seconds: 83.31872369999473

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.473 | 0.766 | 0.342 | 0.500 | 0.579 | 0.376 | 0.577 | 5.930 | 11.667 | 8.518 | 0.611 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
