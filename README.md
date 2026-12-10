# AMP-WM · Adaptive Multi-Perspective Web Mining

AMP-WM trả lời câu hỏi bằng cách tìm tài liệu, gắn từng nhận định với đoạn nguồn, rồi dùng phần còn thiếu hoặc mâu thuẫn trong đồ thị để chọn lượt tìm tiếp theo. Đầu ra gồm báo cáo Markdown để đọc và JSON để lần ngược từ kết luận về văn bản đã thu thập.

Trong ví dụ xe buýt đêm Linden, ba bài đăng cùng dẫn một nghiên cứu về thời gian chờ. Hệ thống tính một nhóm nguồn ủng hộ và một nhóm phản bác từ cuộc khảo sát độc lập, rồi đánh dấu nhận định là *disputed*. Linden và toàn bộ nội dung trong snapshot demo là dữ liệu hư cấu do dự án biên soạn.

## Chạy từ bản clone

Các lệnh dưới đây chạy tại thư mục gốc. Môi trường tham chiếu dùng CPython 3.12, CPU và không cần API key cho demo hoặc benchmark offline.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-tested.txt
python -m pip install --no-build-isolation --no-deps -e .
make test PYTHON=python
make demo PYTHON=python
make evaluate PYTHON=python
make acceptance PYTHON=python
```

Mở [báo cáo demo](results/demo-report.md), [bảng so sánh đã chạy](results/demo-comparison.md) hoặc [báo cáo nghiên cứu](docs/REPORT.md). Khi chạy lại, kết quả mới nằm tại `runs/demo/{report.md,run.json}` và `runs/experiment/{comparison.md,evaluation.json,runs/}`. Bộ test mặc định chạy offline.

`make check PYTHON=python` chạy kiểm tra phụ thuộc, biên dịch bytecode, pytest, lint, format và acceptance demo. Lần chạy hiện tại đạt 53 test.

`make acceptance PYTHON=python` dựng fixture tổng hợp và chạy đủ sáu hệ thống (AMP-WM cùng năm baseline) và bảy ablation, ba lần trên mỗi task. Kết quả có trace, kiểm tra offset trích dẫn, báo cáo tuning/review, replay snapshot live offline, NLI smoke và audit split benchmark trong [gói acceptance](results/acceptance/README.md). Mức tăng coverage và giảm claim thiếu căn cứ trong fixture này là kiểm thử hành vi có chủ đích; chúng không thay cho kết quả benchmark thật hoặc chấm người độc lập.

## Đặt câu hỏi

```bash
python -m ampwm run --snapshot data/demo.snapshot.json \
  --question 'What effects were reported for Linden night buses?' --out runs/question

python -m ampwm run --task data/demo.tasks.json --id transit \
  --snapshot data/demo.snapshot.json --system ampwm --out runs/transit

python -m ampwm run --live configs/python-docs.json \
  --question 'What does Python guarantee about sorting stability?' --out runs/live

python -m ampwm capture --manifest configs/python-docs.json --out runs/python-snapshot
```

Với `--live`, danh mục có URL, mô tả, quyền truy cập và giấy phép. Mỗi hành động xếp hạng các mục rồi tải trang được chọn. Adapter MediaWiki hỗ trợ khám phá URL mới tại endpoint cho phép truy cập. Nếu robots hoặc HTTP từ chối, xem nhật ký thu thập. `capture` lưu toàn bộ danh mục một lần để nhiều hệ thống cùng tra cứu trên phiên bản cố định. `--refresh` tạo bản chụp mới. Thư mục `snapshots/` giữ các phiên bản theo dấu vân tay.

Task JSON nhận `question`, `type` (`research` hoặc `verification`), `claims`, `perspectives` (tên → mô tả), `aspects` và `granularity`. Với câu hỏi mở, chương trình xếp hạng câu liên quan và tách mệnh đề. Với bài kiểm chứng, nó kiểm tra các mệnh đề đích, kể cả khi không tìm thấy bằng chứng.

## Đổi bộ suy luận

Mặc định là `lexical-nli-en/1`, bộ luật tiếng Anh xử lý phủ định, chiều thay đổi, số liệu, điều kiện và mức độ chắc chắn. Bộ luật có thể bỏ sót diễn đạt lại hoặc liên hệ sai hai câu có nhiều từ giống nhau. Có thể chạy mô hình NLI Transformer thực trên CPU từ checkpoint địa phương có ba nhãn entailment, contradiction và neutral.

```bash
python -m pip install '.[nli]'
python -m ampwm run --snapshot data/demo.snapshot.json --task data/demo.tasks.json \
  --id transit --nli-model /path/to/local/mnli-checkpoint --out runs/neural
```

Checkpoint được nạp cục bộ, ghi hash vào kết quả. Báo cáo dùng cùng một bộ tổng hợp trích xuất cho mọi chính sách. Kết quả chạy thật với BART-large-MNLI nằm trong [báo cáo thực nghiệm](docs/REPORT.md).

Adapter NLI cũng yêu cầu Jaccard token giữa claim và passage đạt tối thiểu 0,08 trước khi tạo cạnh khẳng định hoặc phản bác. Ngưỡng này chặn kết quả sai tự tin trên đoạn ngoài chủ đề trong lần kiểm tra FEVER. Hãy hiệu chỉnh ngưỡng trên dữ liệu phát triển của miền và ngôn ngữ đích.

## Thành phần và dữ liệu đầu ra

| Thành phần | Trách nhiệm | Mã nguồn |
|---|---|---|
| Hồ sơ tác vụ và góc nhìn | Thực thể, mốc thời gian, mệnh đề, câu hỏi con, góc nhìn ban đầu và góc nhìn phát hiện thêm | [language.py](ampwm/language.py), [graph.py](ampwm/graph.py) |
| Thu nhận và phiên bản | Quyền theo host, robots, giới hạn tốc độ và dung lượng, redirect, HTML, metadata, trích dẫn nguồn gốc và cache | [acquisition.py](ampwm/acquisition.py), [live.py](ampwm/live.py), [data.py](ampwm/data.py) |
| Truy xuất | TF-IDF unigram/bigram kết hợp biểu diễn dày LSA, tùy chọn MMR | [retrieval.py](ampwm/retrieval.py) |
| Đồ thị và tổng hợp | Mệnh đề, đoạn văn, nguồn, thời điểm, cạnh ủng hộ/phản bác/hạn định, nhóm phụ thuộc, kiểm tra offset | [graph.py](ampwm/graph.py), [schema](docs/graph-schema.json) |
| Bộ điều khiển | Chấm điểm ứng viên, ghi query/hit/điểm, tìm góc thiếu, đối chiếu mâu thuẫn, ưu tiên nguồn gốc và dừng | [engine.py](ampwm/engine.py) |
| Thí nghiệm | Split chính thức, gold độc lập, baseline, ablation, thống kê ghép cặp, chấm mù và phân xử | [benchmarks.py](ampwm/benchmarks.py), [evaluation.py](ampwm/evaluation.py) |

`run.json` chứa hồ sơ, ngân sách, hash snapshot, phiên bản inference, lịch sử quyết định, danh sách tài liệu theo thứ tự truy xuất, bảng nút/cạnh, các kết luận và chi phí. Offset là chỉ số ký tự Unicode trong `Page.text` của snapshot sau khi tách HTML. Mỗi trích dẫn có thể kiểm tra bằng `page.text[start:end] == quote`. URL được yêu cầu, URL chuẩn hóa và chuỗi chuyển hướng được lưu riêng.

## Thiết kế thực nghiệm

[Quy trình và lệnh tái lập](docs/EXPERIMENTS.md) mô tả 5 baseline, 7 cấu hình ablation, cách dùng AVeriTeC, FEVER, DeepResearch Bench, định nghĩa chỉ số và lựa chọn dữ liệu mẫu. [Bộ pilot](data/pilot.tasks.json) có 60 chủ đề, mỗi chủ đề có tiêu chí đánh giá và góc nhìn định trước. Phần xác nhận tiêu chí và phân xử nhãn cần người chấm độc lập.
