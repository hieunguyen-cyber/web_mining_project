# mini-study-dev

- tasks: 24
- data: data\fixture_v2
- config: configs/fixture-study.json
- embedder: hf-embed/82eee3a371814a97/mean-no-prefix
- nli: lexical-nli-en/2
- index_seconds: 19.065498700000035
- seconds: 36.79488560000004

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.662 | 0.775 | 0.865 | 0.882 | 0.951 | 0.116 | 0.000 | 0.996 | 0.610 | 3.000 | 6.000 | 1.125 | 0.733 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
