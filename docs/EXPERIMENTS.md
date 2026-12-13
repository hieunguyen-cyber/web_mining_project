# Quy trình thực nghiệm

> **Phiên bản.** Tài liệu này mô tả quy trình của bản 0.1 và tái lập các kết quả trong
> `results/v1/`. Quy trình của bản 0.2 (fixture v2, tiền đăng ký, mô hình thần kinh,
> FEVER bằng range read, kiểm chứng trích dẫn, phiếu chấm mù) nằm trong bảng
> *Thực nghiệm* của [README](../README.md) và trong [PREREGISTRATION.md](PREREGISTRATION.md).
> Các định nghĩa ngân sách và điều kiện so sánh dưới đây vẫn áp dụng cho bản 0.2, trừ
> `repeats`: cấu hình tất định chạy một lần.

## Ngân sách và điều kiện so sánh

Cấu hình chuẩn trong `configs/default.json` cho mỗi tác vụ tối đa 5 lượt tìm, 10 tài liệu, 2 kết quả mỗi lượt, 12.000 token ước lượng bằng tách khoảng trắng và 90 giây. Giá tìm và giá trang mặc định bằng 0 cho tra cứu snapshot cục bộ. Các phép đo tiền tệ là số ước lượng từ đơn giá cấu hình. Latency đo từ lúc bắt đầu vòng lặp đến lúc tổng hợp kết luận, gồm thời gian truy xuất và suy luận. Việc nạp checkpoint, xây chỉ mục dùng chung và ghi tệp được thực hiện bên ngoài đồng hồ này. Bộ điều khiển kiểm tra deadline giữa các thao tác. Một lần suy luận đang chạy có thể kết thúc sau deadline.

Mỗi so sánh dùng cùng task, snapshot, chỉ mục, bộ suy luận, bộ tổng hợp và trần ngân sách. Số lượt thực dùng được báo riêng cho từng chính sách. Việc tìm từ snapshot vẫn được tính là một lượt gọi; số trang là số tài liệu riêng biệt đã đọc, gồm trang bị loại do quá dài. Thời gian thu thập snapshot chạy độc lập với thời gian nghiên cứu. Chạy live đếm thêm HTTP request thật trong `acquisition.json`.

| Chính sách | Cách triển khai trong dự án |
|---|---|
| AMP-WM | Tối đa hóa tổng có trọng số của độ phủ, bằng chứng độc lập và giải quyết mâu thuẫn, trừ chi phí và truy vấn lặp vô ích. Đồ thị được cập nhật sau mỗi batch. |
| B1 hybrid | Truy vấn cố định, phân trang trong bảng xếp hạng TF-IDF + các vector LSA. |
| B2 multiquery | Lịch query định trước cho bằng chứng, so sánh và hạn chế, xếp lại theo MMR. |
| B3 storm | Lập trước câu hỏi tương ứng với góc nhìn, lần lượt tìm theo kế hoạch. Đây là bản tương đương chức năng với bước lập kế hoạch của STORM. |
| B4 graphrag | Mở rộng truy vấn bằng nút claim có nhiều cạnh, tăng điểm tài liệu trong lân cận trích dẫn. Đây là graph-indexed retrieval ở mức cục bộ. |
| B5 confidence | Chọn lại claim có độ tin cậy thấp nhất, dừng khi độ tin cậy đã đủ. |

B1–B5 và AMP-WM cùng dùng backend kiểm chứng và xuất báo cáo để cô lập tác động của chính sách. Bỏ lần lượt planner, feedback, dependency grouping, contradiction search hoặc early stopping; hai tổ hợp bổ sung là planner + feedback và dependencies + contradiction. Cờ `--without` có thể kết hợp các thành phần trên. Khi bỏ dependency, hệ thống vẫn giữ URL gốc phục vụ kiểm toán nhưng đếm riêng mỗi tài liệu.

## Chạy và đọc phép đo

```bash
make tune
make evaluate
PYTHONPATH=. python scripts/budget_curve.py --snapshot data/demo.snapshot.json \
  --tasks data/demo.tasks.json --gold data/demo.gold.json --config configs/default.json \
  --calls 1 3 5 --out runs/budget-curve.json
```

Tuning chấp nhận riêng các task `split=dev`, dùng coverage của rubric. Trong ba ứng viên trên fixture dev, cả ba đồng điểm và cấu hình đầu tiên được chọn theo thứ tự đăng ký. Ba task fixture đánh giá nằm trong tệp riêng. Các trọng số này có giá trị kiểm tra kỹ thuật trong phạm vi fixture.

Mỗi cấu hình chạy ba lần. Số lần lặp được gộp trong từng tác vụ trước khi tính trung bình và bootstrap. Khoảng 95% dùng 2.000 lần lấy mẫu lại các hiệu ghép cặp theo task, seed 17. Với một task, khoảng suy biến; với các claim cùng nói về một bài nguồn, tính độc lập giữa các task bị hạn chế. Các kết quả này thích hợp cho kiểm tra pipeline.

| Chỉ số | Cách tính |
|---|---|
| Recall@k | Phần tham chiếu gold xuất hiện trong k tài liệu đầu. Tham chiếu có offset đòi hỏi span tương ứng trong đồ thị; với AVeriTeC chỉ có URL, tính ở cấp trang. |
| Independent recall | Tỷ lệ nhóm nguồn gold có bằng chứng được tìm thấy. |
| Evidence utility/search | Số tham chiếu gold phân biệt tìm thấy trong top-k chia cho số lượt tìm. |
| Aspect coverage / per-perspective recall | Tỷ lệ góc nhìn có ít nhất một cạnh đúng theo rubric / tỷ lệ cạnh gold khớp theo từng góc nhìn. |
| Citation precision / edge F1 | So khớp mệnh đề, URL chuẩn, offset và stance. F1 chỉ dùng cạnh ủng hộ và phản bác. |
| Unsupported claim rate | Trong các kết luận có khẳng định, tỷ lệ thiếu cạnh đúng với tình trạng báo cáo. Kết luận disputed cần cả hai chiều. |
| Provenance | Độ chính xác cùng/khác nhóm nguồn trên các cặp đã truy xuất có nhãn; tỷ lệ trích dẫn đủ metadata và khớp nút đoạn nguồn. |
| Nguồn và chi phí | Số nhà xuất bản và nhóm nguồn đã trích, lượt tìm, trang đọc, trang được nhận, token, latency và ước lượng tiền. |

Thiếu nhãn hoặc mẫu số bằng 0 sinh `null`, hiển thị “—”. `evaluation.json` có điểm mỗi task, lỗi cấp cạnh, CI và hai mục tiêu riêng so với baseline mạnh nhất cho từng chỉ số. Tỷ lệ giảm tương đối không xác định nếu baseline có 0 nhận định thiếu căn cứ. Các nhãn mở của benchmark có thể thiếu bằng chứng đúng, nên precision theo gold cần đối chiếu thủ công.

### Acceptance demo có mục tiêu định lượng

`make acceptance` dựng hai task hư cấu độc lập với fixture đánh giá chính. Task Aster yêu cầu bao phủ ba góc nhìn khi giới hạn ở ba lượt tìm; task Meridian có ba bài đăng cùng một nguồn gốc và một kiểm toán độc lập phản bác. Lệnh chạy AMP-WM, năm baseline và bảy ablation ba lần trên cùng snapshot và ngân sách, lưu từng trace dưới `runs/acceptance/traces/`, rồi kiểm tra text/offset của từng trích dẫn. Nó cũng chạy tuning chỉ trên `split=dev`, xuất packet review và kiểm tra API phân xử bằng nhãn mô phỏng, replay bản chụp Python Docs đã lưu, xác nhận NLI smoke có gate 0,08 và ghi audit hash/count cho các split nhập trước đó.

Acceptance fixture hiện đạt +0,167 aspect coverage so với baseline mạnh nhất `storm` và giảm unsupported 100% so với baseline được chọn là `hybrid`, trên hai task hư cấu. Các con số này xác nhận logic mong muốn có thể biểu hiện trong demo, không được dùng làm kết quả benchmark. Reviewer labels được mô phỏng; chấm người thật vẫn cần thực hiện. Báo cáo và tệp kiểm tra được lưu ở `results/acceptance/`.

Với task có gold cạnh, một kết luận `supported` cũng bị tính thiếu căn cứ nếu gold có cạnh `refutes` cho cùng claim; tương tự, `refuted` cần được đối chiếu với cạnh `supports`. Quy tắc này kiểm tra việc bỏ sót bất đồng đã biết, nhưng không thể phát hiện mâu thuẫn chưa có trong gold.

## Dữ liệu chính thức

Dùng đúng split do nhà phát hành cung cấp. `--split` ghi nhận xuất xứ của tệp; trình nhập không chia ngẫu nhiên hoặc suy đoán split. Các tệp gold và task luôn tách riêng. Bản test mù chỉ có thể đánh giá chất lượng sau khi có nhãn. Timestamp `--captured` là lúc tiếp nhận bản chụp, tách biệt với ngày xuất bản và ngày của claim.

```bash
python -m ampwm import fever --input shared_task_dev.jsonl --split dev \
  --wiki wiki-pages/wiki-025.jsonl --captured 2026-12-05T18:06:54Z --out runs/fever
python -m ampwm import averitec --input dev.json --split dev \
  --store knowledge-store/133.json --captured 2026-12-05T18:13:04Z --out runs/averitec
python -m ampwm import deepresearch --input query.jsonl --split test --out runs/drb-input
python -m ampwm capture --manifest configs/kubernetes.json --out runs/drb-snapshot
```

- FEVER giữ nguyên tập bằng chứng thay thế và số dòng Wikipedia. Cạnh stance gold ở cấp câu chỉ được gán cho tập đơn có offset thật. Đo accuracy verdict trong dự án chưa phải FEVER Score chính thức. [FEVER](https://fever.ai/dataset/fever.html)
- AVeriTeC giữ URL nguồn, URL archive, QA và verdict ở tệp gold. Snapshot từ knowledge store dùng văn bản trang, loại truy vấn và cờ gold khỏi chỉ mục. Bộ chỉ số nội bộ khác bộ chấm AVeriTeC chính thức. [AVeriTeC](https://github.com/MichSchli/AVeriTeC) · [Knowledge store](https://huggingface.co/chenxwh/AVeriTeC/tree/main/data_store/knowledge_store)
- DeepResearch Bench nhận `id/prompt/language/topic`. Lệnh evaluate xuất `deepresearch/{policy}.jsonl` với `id/prompt/article` để chuyển sang công cụ chấm của tác giả. RACE/FACT cần môi trường và dịch vụ judge riêng. [DeepResearch Bench](https://github.com/Ayanami0730/deep_research_bench)

### Tái tạo hai mẫu benchmark có giới hạn dung lượng

Chạy trong môi trường đã cài ở README. Các lệnh tải tệp công khai vào `runs/downloads`. Khoảng byte dưới đây thuộc bản phát hành đã dùng; xem hash trong `results/public-inputs.json` khi tái lập. FEVER lấy tối đa 12 claim có tất cả bằng chứng nằm trong phần đọc được, cộng 400 trang đầu làm distractor. Mẫu thực tế có 7 claim cùng một chủ đề. AVeriTeC lấy các bản ghi JSONL đầy đủ đầu tiên của member 133, bỏ bản ghi do nhà phát hành đánh dấu `gold`.

```bash
mkdir -p runs/downloads
curl -fLsS https://fever.ai/download/fever/shared_task_dev.jsonl -o runs/downloads/fever-dev.jsonl
curl -fLsS -r 364606027-366703178 --max-filesize 2097152 \
  'https://fever.ai/download/fever/wiki-pages.zip?ampwm=wiki025' -o runs/downloads/wiki-prefix.zip
PYTHONPATH=. python scripts/fever_slice.py runs/downloads/wiki-prefix.zip runs/downloads/fever-dev.jsonl \
  --captured 2026-12-05T18:06:54.312462+00:00 --out runs/fever-slice
curl -fLsS https://raw.githubusercontent.com/MichSchli/AVeriTeC/main/data/dev.json -o runs/downloads/averitec-dev.json
curl -fLsS -r 0-1048575 --max-filesize 1048576 \
  https://huggingface.co/chenxwh/AVeriTeC/resolve/main/data_store/knowledge_store/dev_knowledge_store.zip \
  -o runs/downloads/averitec-prefix.zip
PYTHONPATH=. python scripts/averitec_slice.py runs/downloads/averitec-prefix.zip runs/downloads/averitec-dev.json \
  --captured 2026-12-05T18:13:03.953284+00:00 --out runs/averitec-slice
python -m ampwm evaluate --snapshot runs/fever-slice/snapshot.json --tasks runs/fever-slice/tasks.json \
  --gold runs/fever-slice/gold.json --variants ampwm hybrid multiquery storm graphrag confidence --out runs/fever-experiment
```

Với AVeriTeC thay `fever-slice` bằng `averitec-slice` ở ba đường dẫn đầu vào. Với DeepResearch Bench, tải `data/prompt_data/query.jsonl` từ repo tác giả, dùng trình nhập và chọn task `deepresearch/test/68` để tái lập lần thử về autoscaling. Snapshot công khai của lần thử được phân phối kèm ghi nhận nguồn trong `data/public/`.

## Chấm độc lập

60 đề trong `data/pilot.tasks.json` có đối tượng, outcome và tiêu chí cho mệnh đề. Người nghiên cứu cần duyệt trước rubric, ghi ngày/phiên bản, đánh dấu bằng chứng độc lập và xác định các khoảng trống trước khi xem kết quả hệ thống. Mỗi tham chiếu gold có dạng như `data/demo.gold.json`, gồm claim, URL, start, end và stance. Nhãn mẫu của demo do tác giả fixture đặt trước từ văn bản hư cấu.

```bash
python -m ampwm blind runs/experiment/runs/*/*/0/run.json \
  --rubric-tasks data/demo.tasks.json --per-stratum 5 --out runs/review
python -m ampwm adjudicate --first reviewer-A.json --second reviewer-B.json \
  --resolutions disputed-labels.json --out runs/adjudication
```

Hai người tự điền trường `label` trong hai bản sao của `reviewer.json` bằng `adequate`, `inadequate` hoặc `uncertain`. Với claim, kiểm tra các đoạn trích có đủ căn cứ cho cả chiều và mức chắc chắn của kết luận. Với góc nhìn, dùng tiêu chí chung đã đăng ký cho mọi hệ thống. Giữ riêng `private-key.json` đến khi khóa nhãn. `disputed-labels.json` ánh xạ đúng các ID bất đồng tới nhãn đã phân xử, hoặc `{}` khi đồng thuận hoàn toàn. Đầu ra gồm tỷ lệ đồng thuận quan sát, Cohen’s κ, các bất đồng và nhãn cuối. Chưa có điểm do người chấm thật trong gói bàn giao.
