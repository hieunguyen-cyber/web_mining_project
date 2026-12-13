# AMP-WM · Adaptive Multi-Perspective Web Mining

AMP-WM trả lời câu hỏi bằng cách tìm tài liệu, gắn từng nhận định với đoạn nguồn, rồi dùng phần còn thiếu hoặc mâu thuẫn trong đồ thị để chọn lượt tìm tiếp theo. Đầu ra gồm báo cáo Markdown để đọc và JSON để lần ngược từ kết luận về văn bản đã thu thập.

Trong ví dụ xe buýt đêm Linden, ba bài đăng cùng dẫn một nghiên cứu về thời gian chờ. Hệ thống tính một nhóm nguồn ủng hộ và một nhóm phản bác từ cuộc khảo sát độc lập, rồi đánh dấu nhận định là *disputed*. Linden và toàn bộ nội dung trong snapshot demo là dữ liệu hư cấu do dự án biên soạn.

**Phiên bản 0.2.** Kết quả đã tiền đăng ký nằm trong [báo cáo nghiên cứu](docs/REPORT.md) và [kế hoạch phân tích](docs/PREREGISTRATION.md). Kết quả của bản 0.1 được giữ nguyên trong `results/v1/` để đối chiếu; chúng không còn là kết quả chính.

## Chạy từ bản clone

Các lệnh chạy tại thư mục gốc. Bộ test và demo dùng CPU, không cần mạng hay API key.

### Windows (PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-tested.txt
.\.venv\Scripts\python -m pip install --no-build-isolation --no-deps -e .
.\.venv\Scripts\python scripts\tasks.py check
```

`scripts/tasks.py` thay cho `make` và có các lệnh `test`, `demo`, `evaluate`, `tune`, `acceptance`, `fixture`, `check`. Script tự bật `PYTHONUTF8=1` để tiếng Việt trong dữ liệu không lỗi mã hóa trên console Windows.

### Linux, macOS

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements-tested.txt
python -m pip install --no-build-isolation --no-deps -e .
python scripts/tasks.py check        # hoặc: make check PYTHON=python
```

`check` chạy `pip check`, biên dịch bytecode, pytest (101 test, 1 bỏ qua khi không có checkpoint NLI, 3 xfail là giới hạn đã biết của bộ luật lexical), ruff và kịch bản acceptance.

### Mô hình thần kinh (tùy chọn, dùng cho kết quả chính)

```bash
python -m pip install -r requirements-ml.txt
python scripts/fetch_models.py --out ../models
```

Hai checkpoint được ghim theo commit trong [configs/models.json](configs/models.json): `cross-encoder/nli-deberta-v3-base` (NLI, huấn luyện trên SNLI và MultiNLI, không có FEVER) và `BAAI/bge-small-en-v1.5` (embedding). Vòng thăm dò v0.4 dùng thêm `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` (huấn luyện thêm trên FEVER-NLI và ANLI; tải bằng `python scripts/fetch_models.py --out <thư mục> --roles nli_fever`, chạy với `--nli-temperature 1.0`). Mô hình nạp từ thư mục cục bộ, chỉ đọc `safetensors`, không chạy code từ xa. Trên Windows, thư mục cục bộ tránh được quyền symlink mà cache Hugging Face cần. Máy tham chiếu: RTX 4060 Laptop 8 GB; CPU cũng chạy được nhưng chậm hơn.

## Đặt câu hỏi

```bash
python -m ampwm run --snapshot data/demo.snapshot.json \
  --question 'What effects were reported for Linden night buses?' --out runs/question

python -m ampwm run --task data/demo.tasks.json --id transit \
  --snapshot data/demo.snapshot.json --system ampwm --out runs/transit \
  --nli-model ../models/cross-encoder__nli-deberta-v3-base --nli-temperature 2.0 \
  --embedder ../models/BAAI__bge-small-en-v1.5

python -m ampwm run --live configs/python-docs.json \
  --question 'What does Python guarantee about sorting stability?' --out runs/live
```

Task JSON nhận `question`, `type` (`research` hoặc `verification`), `claims`, `perspectives` (tên → mô tả) và `granularity`. Chính sách **không** đọc `perspectives` trừ khi bật `--oracle-perspectives`; mặc định bộ lập kế hoạch tự chọn góc nhìn từ các lens chung và cụm câu trong tài liệu đã đọc. Với câu hỏi mở không có `claims`, chương trình tự trích mệnh đề từ câu báo cáo kết quả.

## Thành phần

| Thành phần | Trách nhiệm | Mã nguồn |
|---|---|---|
| Truy xuất | BM25 theo đoạn (cửa sổ 3 câu) kết hợp embedding dày; đoạn chỉ gồm tiêu đề/menu bị giảm trọng số; cổng chủ đề chung cho mọi chính sách | [retrieval.py](ampwm/retrieval.py), [backends.py](ampwm/backends.py) |
| Ngôn ngữ và stance | Thực thể câu hỏi, tách mệnh đề, rào đón, câu báo cáo kết quả; NLI Transformer hoặc bộ luật lexical; quy tắc hậu xử lý dùng chung | [language.py](ampwm/language.py) |
| Lập kế hoạch góc nhìn | Lens chung theo từ khóa, gán bằng embedding, phát hiện cụm mới; chế độ oracle tách riêng | [planner.py](ampwm/planner.py) |
| Đồ thị và nguồn gốc | Mệnh đề, đoạn, nguồn, cạnh stance; nhóm phụ thuộc từ liên kết gốc, câu "according to", MinHash, văn bản trùng, số liệu chung | [graph.py](ampwm/graph.py), [similarity.py](ampwm/similarity.py) |
| Bộ điều khiển | Giá trị × xác suất có kết quả (Beta), bỏ mục tiêu đã cạn, hành động gộp cho nhiều mệnh đề, dừng khi lợi ích biên thấp | [engine.py](ampwm/engine.py) |
| Tổng hợp và kiểm chứng trích dẫn | Báo cáo trích xuất, LLM cục bộ hoặc báo cáo lưu sẵn theo hash prompt (Claude Haiku); kiểm tra kiểu ALCE theo câu và theo mệnh đề | [synthesis.py](ampwm/synthesis.py) |
| Thí nghiệm | Biến thể, chỉ số mềm theo span, B-cubed, kiểm định hoán vị, Holm, đường cong ngân sách, phiếu chấm mù | [evaluation.py](ampwm/evaluation.py), [scripts/](scripts) |

`run.json` chứa hồ sơ, ngân sách, hash snapshot, phiên bản mô hình, lịch sử quyết định, tài liệu theo thứ tự truy xuất, nút/cạnh, kết luận và chi phí. Offset là chỉ số ký tự Unicode trong `Page.text`; mỗi trích dẫn kiểm tra được bằng `page.text[start:end] == quote`.

## Thực nghiệm

| Dữ liệu | Lệnh | Kết quả |
|---|---|---|
| Fixture v2 (36 chủ đề tổng hợp, 24 dev / 48 test task) | `python scripts/build_fixture_v2.py --out data/fixture_v2 --seed 2026` | `data/fixture_v2/GENERATION.md` |
| Tuning trên dev | `python scripts/tune_v2.py --embedder … --nli-model …` | [results/v2/tuning.json](results/v2/tuning.json) |
| So sánh tiền đăng ký trên test | `python -I scripts/run_benchmarks.py --data data/fixture_v2 --name fixture-v2-test --config configs/fixture-v2-tuned.json --split test --embedder … --nli-model … --nli-temperature 2.0` | [results/v2/fixture-v2-test/](results/v2/fixture-v2-test/comparison.md) |
| Đường cong ngân sách | thêm `--curve 1,2,3,5,8` | `results/v2/fixture-v2-test/budget_curve.md` |
| Đánh giá NLI độc lập | `python scripts/nli_eval.py --nli-model …` | [results/v2/nli_eval.json](results/v2/nli_eval.json) |
| Kiểm chứng trích dẫn của báo cáo | `python -I scripts/synthesis_eval.py --runs runs/v2/fixture-v2-test --nli-model …` | `results/v2/fixture-v2-test-synthesis-*/` |
| Báo cáo do Claude Haiku viết | `python scripts/llm_batches.py export`, giao từng `runs/v2/llm/batch-NN.txt` cho một agent Haiku, rồi `python scripts/llm_batches.py collect` và `synthesis_eval.py --cache results/v2/llm/haiku-reports.json --name haiku` | `results/v2/fixture-v2-test-synthesis-haiku/` |
| FEVER (300 claim) | `python -I scripts/fetch_benchmarks.py fever --data <thư mục riêng> --out runs/benchmarks/fever300`, rồi `run_benchmarks.py --data runs/benchmarks/fever300 --config configs/fever.json …` | `results/v2/fever300/` |
| AVeriTeC (100 claim, gold và open) | `python -I scripts/fetch_benchmarks.py averitec --data <thư mục riêng> --out runs/benchmarks/averitec100`, rồi `run_benchmarks.py --data runs/benchmarks/averitec100-gold --config configs/averitec.json …` (tương tự cho `-open`) | `results/v2/averitec100-{gold,open}/` |
| Tập tune FEVER (150 claim, không trùng 300 claim đánh giá) | `python -I scripts/fetch_benchmarks.py fever --data <thư mục FEVER> --out runs/benchmarks/fever-tune150 --seed 23 --per-label 50 --reuse runs/benchmarks/fever300/manifest.json` (không tải lại shard) | `results/v2/fever-tune150-{v02,rules,fnli,fnli-rules}/` |
| Vòng v0.3 (luật stance mới, thăm dò) | như các dòng FEVER, AVeriTeC và fixture ở trên nhưng với `configs/fever-v3.json`, `configs/averitec-v3.json`, `configs/fixture-v3.json` | `results/v2/{fever300,averitec100-gold,averitec100-open}-v3/`, `results/v2/fixture-v3-test/` |
| Vòng v0.4 (mô hình stance có FEVER-NLI, thăm dò) | `nli_eval.py --nli-model ../models/MoritzLaurer__DeBERTa-v3-base-mnli-fever-anli --out results/v2/nli_eval_fever.json`; rồi như dòng v0.3 với `--nli-model` đó và `--nli-temperature 1.0`; ablation không luật dùng `configs/fever.json`, `configs/averitec.json` | [results/v2/nli_eval_fever.json](results/v2/nli_eval_fever.json), `results/v2/{fever300,averitec100-gold,averitec100-open}-v4{,-norules}/`, `results/v2/fixture-v4-test/`, [results/v2/stats_v4.json](results/v2/stats_v4.json) |
| Tập tune AVeriTeC (100 claim từ split train) và chẩn đoán | `python -I scripts/fetch_benchmarks.py averitec --split train --seed 29 --data <thư mục riêng> --out runs/benchmarks/averitec-tune100`; rồi `run_benchmarks.py --data runs/benchmarks/averitec-tune100-gold …` và `python -I scripts/averitec_diagnosis.py {ranks,oracles,qa-nli,concat} …` | `results/v2/averitec-tune100-*/`, [results/v2/averitec-tune-diagnosis/](results/v2/averitec-tune-diagnosis/) |
| Perspectrum (claim tranh luận, dev 114 / test 184; CC BY-SA 4.0) | `python -I scripts/fetch_benchmarks.py perspectrum --data <thư mục riêng> --out runs/benchmarks/perspectrum`; rồi `run_benchmarks.py --data runs/benchmarks/perspectrum-test --name perspectrum-test --config configs/perspectrum.json …` | [results/v2/perspectrum-test/](results/v2/perspectrum-test/comparison.md), `results/v2/perspectrum-dev-*/`, [perspectrum-tuning.json](results/v2/perspectrum-tuning.json) |
| Chấm lại bằng metric m2 (không chạy lại chính sách) | `python -I scripts/rescore.py --data runs/benchmarks/perspectrum-test --runs perspectrum-test` (tương tự `--data data/fixture_v2 --runs fixture-v2-test`, `--data runs/benchmarks/fever300 --runs fever300-v4`) | `results/v2/{perspectrum-test,fixture-v2-test,fever300-v4}-m2/`, [ablation-m2.json](results/v2/ablation-m2.json), [mục trong báo cáo](docs/REPORT.md#sửa-metric-m2-và-ablation) |
| Perspectrum v0.5 (thăm dò): `relevance_weight` và `top_m` chọn trên dev | `python -I scripts/run_benchmarks.py --data runs/benchmarks/perspectrum-test --name perspectrum-test-v05 --config configs/perspectrum-v05.json --embedder … --nli-model … --nli-temperature 1.0` | [results/v2/perspectrum-test-v05/](results/v2/perspectrum-test-v05/comparison.md), [ablation-v05.json](results/v2/ablation-v05.json), [mục trong báo cáo](docs/REPORT.md#perspectrum-v05-sửa-bước-chọn-trang-và-độ-sâu-nli-thăm-dò) |
| Phiếu chấm mù | `python scripts/make_review_packets.py` | [results/v2/review/](results/v2/review/GUIDE.md) |

`fetch_benchmarks.py` chỉ đọc phần cần thiết của kho lưu trữ bằng HTTP range (FEVER: 6 shard Wikipedia, khoảng 100 MB thay vì 1,7 GB; AVeriTeC: 100 thành phần, 2,6 GB thay vì 11,5 GB, chỉ giữ 31 MB đã rút gọn). Dữ liệu tải về là dữ liệu: hãy đặt trong thư mục riêng và chạy Python với `-I`.

[Quy trình chi tiết](docs/EXPERIMENTS.md) · [Kế hoạch cải tiến](docs/IMPROVEMENT_PLAN.md)

### Thử nghiệm offline ưu tiên nguồn nghiên cứu

Dùng LSA và LexicalNLI trên fixture v2 tổng hợp. Chọn cấu hình trên 24 tác vụ dev theo độ bao phủ. Trên 48 tác vụ test (24 chủ đề), các cấu hình đều giới hạn 4 lượt tìm, 6 trang và 4.000 token. Cột SERP là số kết quả xem trước mỗi lượt.

| Cấu hình | SERP | Bao phủ | Grounded accuracy | Stance F1 mềm | Recall@k | Precision trích dẫn mềm | Trang đọc TB |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Gốc](results/v2/offline-v3-test/evaluation.json) | 10 | 38,33% | 82,46% | 48,64% | 36,51% | 96,30% | 5,08 |
| [Chỉ mở rộng tìm kiếm](results/v2/offline-wide-test/evaluation.json) | 25 | 48,75% | 78,99% | 53,55% | 42,60% | 91,66% | 5,50 |
| [Điều chỉnh trọng số và ngưỡng dừng](results/v2/offline-no-study-test/evaluation.json) | 25 | 57,71% | 80,38% | 59,10% | 48,98% | 91,78% | 6,00 |
| [Thêm ưu tiên nghiên cứu](results/v2/offline-study-test/evaluation.json) | 25 | 70,63% | 83,40% | 68,85% | 58,37% | 94,73% | 6,00 |

Cấu hình cuối cộng 0,4 điểm cho tiêu đề gợi ý nghiên cứu và 0,4 điểm cho đoạn xem trước có dấu hiệu mô tả phương pháp. Điểm này chỉ dùng để chọn trang. Mặc định study_bonus bằng 0 để giữ hành vi cũ. Tỷ lệ nhận định thiếu căn cứ tăng nhẹ từ 13,86% lên 13,92%. Dữ liệu mô phỏng có tiêu đề theo mẫu nên cần đánh giá riêng trên nguồn thực trước khi áp dụng rộng rãi.

Chạy lại trong PowerShell từ thư mục gốc với các thư viện Python đã cài. Thay test bằng dev ở cả tên và tham số split để kiểm tra tập phát triển.

```powershell
$env:OPENBLAS_NUM_THREADS = "1"
$env:OMP_NUM_THREADS = "1"
$env:PYTHONUTF8 = "1"
foreach ($variant in "v3", "wide", "no-study", "study") {
    python scripts/run_benchmarks.py --data data/fixture_v2 --name "offline-$variant-test" --config "configs/fixture-$variant.json" --split test --variants ampwm
}
```

### So sánh embedding trên cùng cấu hình fixture-study

Giữ BM25, LexicalNLI và chính sách chọn trang. Trên 24 tác vụ dev, độ bao phủ đạt 72,1% với LSA, 66,2% với all-MiniLM-L6-v2 và 75,0% với all-mpnet-base-v2. Chọn MPNet để so với LSA trên test. Hai checkpoint Sentence Transformers dùng trung bình vector token có mặt nạ bỏ padding, không thêm tiền tố truy vấn BGE.

| Test | Độ bao phủ | Recall@k | Stance F1 mềm | Grounded accuracy | Nhận định thiếu căn cứ |
|---|---:|---:|---:|---:|---:|
| [LSA](results/v2/offline-study-test/evaluation.json) | 70,63% | 58,37% | 68,85% | 83,40% | 13,92% |
| [MPNet](results/v2/mpnet-study-test/evaluation.json) | 76,46% | 59,95% | 69,02% | 82,95% | 14,79% |

[Bootstrap theo 24 chủ đề](results/v2/mpnet-study-test/paired.txt) lấy mẫu lại 10.000 lần với seed 42. Độ bao phủ chỉ áp dụng cho 24 câu nghiên cứu. Chênh lệch MPNet trừ LSA có khoảng 95% từ −1,04 đến +13,13 điểm phần trăm cho độ bao phủ và từ +0,23 đến +3,19 cho Recall@k. Đây là phân tích thăm dò trên tập test đã dùng ở vòng trước.

[Kiểm tra truy xuất tài liệu](results/v2/docs-retrieval.json) dùng 12 câu tự soạn trên 531 đoạn từ 4 trang Kubernetes và Python. Một đoạn được tính đúng khi chứa cụm đáp án đã chọn. LSA, MiniLM và MPNet lần lượt đạt 5/12, 2/12 và 2/12 ở top 1, cùng 7/12, 7/12 và 9/12 ở top 5. Phép đo này không chấm kết luận hay trích dẫn của toàn hệ thống.

Chạy trong PowerShell với hai checkpoint đã tải ở cache Hugging Face và các biến môi trường ở phần trên. Lệnh bootstrap cần kết quả offline-study-test từ phần trước.

```powershell
$mini = (Get-Item ~/.cache/huggingface/hub/models--sentence-transformers--all-MiniLM-L6-v2/snapshots/c9745ed1d9f207416be6d2e6f8de32d1f16199bf).FullName
$mpnet = (Get-Item ~/.cache/huggingface/hub/models--sentence-transformers--all-mpnet-base-v2/snapshots/e8c3b32edf5434bc2275fc9bab85f82640a19130).FullName
python scripts/run_benchmarks.py --data data/fixture_v2 --config configs/fixture-study.json --variants ampwm --embedder $mini --split dev --name mini-study-dev
foreach ($split in "dev", "test") {
    python scripts/run_benchmarks.py --data data/fixture_v2 --config configs/fixture-study.json --variants ampwm --embedder $mpnet --split $split --name "mpnet-study-$split"
}
python scripts/fixture_paired.py offline-study-test mpnet-study-test
python scripts/docs_retrieval.py --mini $mini --mpnet $mpnet
```

### Kết hợp MPNet và LSA

Tùy chọn `--blend-lsa` ghép hai vector đã chuẩn hóa rồi chuẩn hóa lại. Khi cả hai thành phần đều khác 0, độ tương đồng cosine bằng trung bình của hai độ tương đồng. BM25 vẫn tham gia xếp hạng như trước. Tùy chọn này áp dụng cho snapshot và cần checkpoint cục bộ truyền qua `--embedder`.

Trên 24 tác vụ dev, độ bao phủ đạt 78,75% so với 75,00% của MPNet. Trên [12 câu hỏi tài liệu](results/v2/docs-blend.json), kết hợp hai model đưa đoạn chứa đáp án lên vị trí đầu ở 5 câu và vào top 5 ở 8 câu. MPNet đạt lần lượt 2 và 9 câu. MRR tăng từ 0,377 lên 0,527. Đây là bộ câu hỏi nhỏ đã dùng để phân tích lỗi.

Dùng lại biến PowerShell `$mpnet` từ phần trước. Lệnh cuối cần kết quả của cả hai lượt test trên cùng máy.

```powershell
foreach ($split in "dev", "test") {
    python scripts/run_benchmarks.py --data data/fixture_v2 --config configs/fixture-study.json --variants ampwm --embedder $mpnet --blend-lsa --split $split --name "blend-study-$split"
}
python scripts/docs_retrieval.py --mpnet $mpnet --blend-only
python scripts/fixture_paired.py mpnet-study-test blend-study-test
```

Trên [48 tác vụ test](results/v2/blend-study-test/evaluation.json), bản kết hợp đạt độ bao phủ 75,63% trên 24 câu nghiên cứu, grounded accuracy 81,53% và stance F1 mềm 68,39%. Cả ba đều thấp hơn MPNet. [Khoảng bootstrap 95%](results/v2/blend-study-test/paired.txt) cho từng chênh lệch đều chứa 0. Khuyến nghị giữ MPNet với fixture-study cho mục tiêu bao phủ.

### Học cách ưu tiên trang có bằng chứng trên Fixture v2

Tùy chọn `--evidence-prior configs/fixture-prior.json` cộng xác suất dự đoán trang có bằng chứng vào điểm chọn trang của AMP-WM. Hồi quy logistic dùng sự hiện diện của từ trong tiêu đề và đoạn xem trước. URL chỉ phục vụ ghép nhãn khi huấn luyện. LSA tạo đoạn xem trước cho 301 trang của 12 chủ đề dev, trong đó 112 trang có bằng chứng. Điểm average precision khi lần lượt giữ lại một chủ đề là 0,9921. Tiêu đề tổng hợp lặp lại theo mẫu nên kết quả này chưa cho biết hiệu quả trên web thực.

Cùng giới hạn 6 trang và 25 kết quả mỗi lượt, đo trên 48 tác vụ test đã dùng ở các vòng trước. Độ bao phủ chỉ tính trên 24 câu nghiên cứu.

| Cấu hình | Bao phủ | Recall@k | Precision trích dẫn mềm | Grounded accuracy | Nhận định thiếu căn cứ |
|---|---:|---:|---:|---:|---:|
| LSA | 70,63% | 58,37% | 94,73% | 83,40% | 13,92% |
| [LSA có ưu tiên](results/v2/offline-prior-test/evaluation.json) | 69,58% | 60,85% | 95,67% | 81,46% | 16,91% |
| MPNet | 76,46% | 59,95% | 94,70% | 82,95% | 14,79% |
| [MPNet có ưu tiên](results/v2/mpnet-prior-test/evaluation.json) | 78,54% | 60,57% | 96,64% | 82,15% | 16,60% |

[Bootstrap theo chủ đề cho MPNet](results/v2/mpnet-prior-test/paired.txt) cho khoảng 95% của chênh lệch độ bao phủ từ −3,12 đến +7,71 điểm phần trăm. Đây là kết quả thăm dò. Nên giữ MPNet gốc nếu cần hạn chế nhận định thiếu căn cứ. Lệnh dưới dùng lại biến PowerShell `$mpnet` ở trên và các lượt chạy đối chứng đã lưu.

```powershell
python scripts/train_evidence_prior.py
python scripts/run_benchmarks.py --data data/fixture_v2 --config configs/fixture-study.json --variants ampwm --evidence-prior configs/fixture-prior.json --split test --name offline-prior-test
python scripts/run_benchmarks.py --data data/fixture_v2 --config configs/fixture-study.json --variants ampwm --evidence-prior configs/fixture-prior.json --split test --name mpnet-prior-test --embedder $mpnet
python scripts/fixture_paired.py offline-study-test offline-prior-test
python scripts/fixture_paired.py mpnet-study-test mpnet-prior-test
```

### Ưu tiên tài liệu kiểm chứng và đối chiếu đúng đối tượng

Cấu hình `configs/fixture-review.json` giữ ngân sách của fixture-study và bật hai thay đổi.

- `review_bonus` cộng 1,2 điểm cho tiêu đề chứa dấu hiệu kiểm chứng như audit, review hoặc replication. Trên dev, áp dụng cả cho đoạn xem trước gây nhiễu vì các thông báo dự kiến rà soát cũng được chọn.
- `effect_matching` chuẩn hóa một số câu phủ định trực tiếp thành giả thuyết để kiểm tra ở câu hỏi mở. Ví dụ, với câu “The library did not increase attendance”, hệ thống kiểm tra “The library increased attendance” và giữ nguyên câu trích làm bằng chứng phản bác. Khi LexicalNLI dự đoán phản bác cho một nhận định về thay đổi, hệ thống còn kiểm tra từ chỉ đối tượng để tránh nhầm hai kết quả khác nhau. Quy tắc so khớp từ có thể bỏ sót cách diễn đạt đồng nghĩa.

Trên 24 tác vụ dev, so với MPNet dùng fixture-study, độ bao phủ giữ ở mức 75%, Stance F1 mềm tăng 2,53 điểm phần trăm và tỷ lệ nhận định thiếu căn cứ giảm 4,31 điểm. [Bảng kết quả test theo loại câu hỏi](results/v2/review-comparison.md) dùng tập test đã xem ở các vòng trước. Đây là phân tích thăm dò trên dữ liệu tổng hợp.

Chạy lại với biến PowerShell `$mpnet` và hai đối chứng mpnet-study-test, mpnet-prior-test từ các phần trước.

```powershell
python scripts/run_benchmarks.py --data data/fixture_v2 --config configs/fixture-review.json --variants ampwm --embedder $mpnet --split test --name mpnet-review-test
python scripts/run_benchmarks.py --data data/fixture_v2 --config configs/fixture-review.json --variants ampwm --embedder $mpnet --split test --name mpnet-review-prior-test --evidence-prior configs/fixture-prior.json
python scripts/review_comparison.py
python scripts/fixture_paired.py mpnet-study-test mpnet-review-test
python scripts/fixture_paired.py mpnet-prior-test mpnet-review-prior-test
```
