# blend-study-dev

- tasks: 24
- data: data\fixture_v2
- config: configs/fixture-study.json
- embedder: blend50/hf-embed/4b5ba40522d11bb6/mean-no-prefix+lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 23.259831400000166
- seconds: 43.5368062

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.787 | 0.887 | 0.872 | 0.879 | 0.972 | 0.115 | 0.000 | 0.989 | 0.624 | 3.000 | 6.000 | 0.875 | 0.839 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
