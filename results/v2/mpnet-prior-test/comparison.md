# mpnet-prior-test

- tasks: 48
- data: data\fixture_v2
- config: configs/fixture-study.json
- embedder: hf-embed/4b5ba40522d11bb6/mean-no-prefix
- nli: lexical-nli-en/2
- index_seconds: 16.4327459000001
- seconds: 49.47820249999995

| Variant | aspect_coverage | perspective_recall_at_k | grounded_accuracy | status_accuracy | citation_precision_soft | unsupported_claim_rate | false_corroboration_rate | cluster_bcubed_f1 | recall_at_k | search_calls | pages_fetched | wasted_pages | latency_seconds |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ampwm | 0.785 | 0.852 | 0.822 | 0.822 | 0.966 | 0.166 | 0.000 | 0.973 | 0.606 | 3.000 | 6.000 | 0.542 | 0.683 |

Paired differences, AMP-WM minus variant (95% bootstrap CI; Holm-adjusted p):

| Variant | Metric | n | Difference | CI95 | p | p (Holm) |
|---|---|---:|---:|---|---:|---:|
