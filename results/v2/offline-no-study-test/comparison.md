# offline-no-study-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-no-study.json
- embedder: lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 0.7011612000000014
- seconds: 23.473271099999977

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.577 | 0.625 | 0.804 | 0.832 | 0.918 | 0.170 | 0.000 | 0.986 | 0.490 | 3.000 | 6.000 | 1.542 | 0.470 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
