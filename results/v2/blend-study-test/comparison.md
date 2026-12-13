# blend-study-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-study.json
- embedder: blend50/hf-embed/4b5ba40522d11bb6/mean-no-prefix+lsa-tfidf/2
- nli: lexical-nli-en/2
- index_seconds: 15.971628600000031
- seconds: 51.12291619999996

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.756 | 0.825 | 0.815 | 0.826 | 0.941 | 0.170 | 0.000 | 0.975 | 0.598 | 3.000 | 6.000 | 0.625 | 0.727 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
