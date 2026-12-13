# offline-study-dev

- tasks: 24
- data: data\fixture_v2
- config: configs/fixture-study10.json
- embedder: lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 0.6756153999999697
- seconds: 3.587024100000008

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.583 | 0.679 | 0.850 | 0.860 | 0.974 | 0.121 | 0.000 | 0.991 | 0.533 | 3.000 | 6.000 | 1.833 | 0.117 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
