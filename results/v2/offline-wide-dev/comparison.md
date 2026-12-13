# offline-wide-dev

- tasks: 24
- data: data\fixture_v2
- config: configs/fixture-study.json
- embedder: lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 0.6759879999999612
- seconds: 12.47321119999998

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.721 | 0.800 | 0.871 | 0.881 | 0.966 | 0.115 | 0.000 | 0.992 | 0.619 | 3.000 | 6.000 | 0.958 | 0.487 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
