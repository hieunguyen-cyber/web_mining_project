# offline-study-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-study.json
- embedder: lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 0.6761879000000022
- seconds: 23.27958799999999

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.706 | 0.783 | 0.834 | 0.844 | 0.947 | 0.139 | 0.000 | 0.983 | 0.584 | 3.000 | 6.000 | 0.833 | 0.466 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
