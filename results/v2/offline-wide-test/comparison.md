# offline-wide-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-wide.json
- embedder: lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 0.7183843999999908
- seconds: 22.81604059999995

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.487 | 0.527 | 0.790 | 0.819 | 0.917 | 0.177 | 0.000 | 0.992 | 0.426 | 2.750 | 5.500 | 1.500 | 0.456 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
