# mpnet-review-prior-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-review.json
- embedder: hf-embed/4b5ba40522d11bb6/mean-no-prefix
- nli: lexical-nli-en/2
- index_seconds: 13.935336400000324
- seconds: 46.59552940000003

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.756 | 0.831 | 0.832 | 0.837 | 0.949 | 0.128 | 0.000 | 0.983 | 0.605 | 3.000 | 6.000 | 0.521 | 0.675 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
