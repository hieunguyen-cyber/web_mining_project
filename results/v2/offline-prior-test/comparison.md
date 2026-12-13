# offline-prior-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-study.json
- embedder: lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 0.7969614999999521
- seconds: 27.79464729999995

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.696 | 0.790 | 0.815 | 0.815 | 0.957 | 0.169 | 0.000 | 0.983 | 0.608 | 3.000 | 6.000 | 0.708 | 0.557 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
