# offline-v3-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-v3.json
- embedder: lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 0.6618081999999958
- seconds: 5.807401200000015

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.383 | 0.402 | 0.825 | 0.825 | 0.963 | 0.139 | 0.000 | 0.992 | 0.365 | 2.542 | 5.083 | 1.625 | 0.103 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
