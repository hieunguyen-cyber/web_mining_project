# mpnet-study-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-study.json
- embedder: hf-embed/4b5ba40522d11bb6/mean-no-prefix
- nli: lexical-nli-en/2
- index_seconds: 19.146049100000027
- seconds: 54.01163930000007

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.765 | 0.831 | 0.830 | 0.834 | 0.947 | 0.148 | 0.000 | 0.971 | 0.600 | 3.000 | 6.000 | 0.521 | 0.721 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
