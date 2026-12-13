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
| Phiếu chấm mù | `python scripts/make_review_packets.py` | [results/v2/review/](results/v2/review/GUIDE.md) |

`fetch_benchmarks.py` chỉ đọc phần cần thiết của kho lưu trữ bằng HTTP range (FEVER: 6 shard Wikipedia, khoảng 100 MB thay vì 1,7 GB; AVeriTeC: 100 thành phần, 2,6 GB thay vì 11,5 GB, chỉ giữ 31 MB đã rút gọn). Dữ liệu tải về là dữ liệu: hãy đặt trong thư mục riêng và chạy Python với `-I`.

[Quy trình chi tiết](docs/EXPERIMENTS.md) · [Kế hoạch cải tiến](docs/IMPROVEMENT_PLAN.md)
