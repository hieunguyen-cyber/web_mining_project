# mpnet-review-dev

- tasks: 24
- data: data\fixture_v2
- config: configs/fixture-review.json
- embedder: hf-embed/4b5ba40522d11bb6/mean-no-prefix
- nli: lexical-nli-en/2
- index_seconds: 15.961638099999846
- seconds: 32.11567560000003

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.750 | 0.829 | 0.911 | 0.911 | 1.000 | 0.066 | 0.000 | 0.987 | 0.645 | 3.000 | 6.000 | 0.750 | 0.668 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
