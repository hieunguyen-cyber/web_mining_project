# offline-base-dev

- tasks: 24
- data: data\fixture_v2
- config: configs/fixture-v3.json
- embedder: lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 0.7117441999999983
- seconds: 3.488261699999981

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.471 | 0.550 | 0.858 | 0.872 | 0.961 | 0.093 | 0.000 | 0.996 | 0.429 | 2.792 | 5.583 | 1.958 | 0.112 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
