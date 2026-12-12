# Kế hoạch chỉnh sửa AMP-WM (v0.1 → v0.2)

Trạng thái: **bản nháp chờ duyệt** · Lập ngày 2026-12-12 · Dựa trên review code và thí nghiệm kiểm chứng trên commit `20e0514`.

## 0. Mục tiêu và nguyên tắc

**Mục tiêu.** Đưa nguyên mẫu hiện tại thành một thí nghiệm trả lời được RQ1–RQ4 của proposal bằng bằng chứng đo được trên dữ liệu không do chính hệ thống "biết trước". Kết quả âm vẫn được chấp nhận, miễn là phép đo đủ sức phân biệt.

**Nguyên tắc.**

1. **Sửa thước đo trước, sửa hệ thống sau.** Nếu chưa sửa đánh giá thì mọi cải tiến đều không đo được.
2. **Chỉ controller khác nhau giữa các chính sách.** Retriever, NLI, bộ tổng hợp, ngưỡng liên quan, ngân sách và snapshot phải dùng chung.
3. **Không rò rỉ đáp án.** Hệ thống không được thấy rubric, nhãn nguồn gốc gold hay mô tả góc nhìn của người chấm.
4. **Tách dev và test.** Mọi ngưỡng và hệ số chỉ chỉnh trên dev. Trước khi chạy test phải đăng ký trước (pre-register) bằng một commit cố định.
5. **Mỗi giai đoạn có tiêu chí hoàn thành đo được** và có test hồi quy đi kèm.
6. **Giữ khả năng tái lập offline.** Mô hình được pin theo revision, snapshot có hash, mọi lời gọi API (nếu có) được cache và log.

## 1. Điểm yếu → giai đoạn sửa

| Mã | Điểm yếu (kết quả review) | Nguyên nhân gốc | Sửa ở |
|---|---|---|---|
| W1 | Demo bão hòa: B1/B3/B4 đạt 1,00 ở mọi chỉ số | 6 trang/chủ đề đều là gold; ngân sách 10 trang; trang chỉ là 1 câu chép nguyên claim | GĐ1 |
| W2 | Góc nhìn được đưa sẵn; bỏ đi thì AMP-WM mất lợi thế | `perspectives` trong task = rubric chấm, mô tả chứa cụm từ của trang đích | GĐ1, GĐ6 |
| W3 | Provenance tự chấm | Gold `origins` trùng metadata `origins` đã soạn; câu giống hệt nhau | GĐ1, GĐ4 |
| W4 | Unsupported rate thưởng cho việc từ chối trả lời | `evaluation.py:82` bỏ qua kết luận `insufficient` | GĐ1 |
| W5 | Thống kê yếu | 3 task test; hệ thống tất định; tuning có 3 ứng viên hòa nhau trên 1 task | GĐ1, GĐ8 |
| W6 | Benchmark thật quá nhỏ hoặc bị vô hiệu do cách dựng | FEVER 7 claim cùng 1 bài; AVeriTeC 1 claim và đã loại tài liệu `gold`; DRB không có điểm | GĐ8 |
| W7 | NLI từ vựng đúng 2/15 ca thử; sai với độ tin 0,97 | Ngưỡng trùng từ 0,72; 2 cặp trái nghĩa; số phải bằng nhau; phủ định XOR toàn câu; hedge ở bất kỳ đâu; không kiểm tra chủ thể | GĐ2 |
| W8 | Controller không tính lợi ích biên; không bao giờ dừng sớm; đọc trang lạc đề | Lợi ích là hằng số theo loại hành động; trang đã đọc bị trừ −1,0 và không có ngưỡng liên quan; phạt trùng lặp không tích lũy | GĐ3, GĐ5 |
| W9 | Gộp nguồn sai | Gộp cứng theo tên publisher; gộp câu ngắn giống hệt; bản viết lại câu không bị phát hiện | GĐ4 |
| W10 | Verdict bỏ qua tính độc lập | 1 cạnh refutes bất kỳ → disputed/refuted | GĐ4 |
| W11 | Không có bộ sinh văn bản; claim tự ủng hộ chính nó | Tổng hợp chỉ trích câu; claim của câu hỏi mở là câu chép từ trang | GĐ4, GĐ7 |
| W12 | Truy xuất yếu và không mở rộng được | "Dense" = LSA; truy xuất mức cả trang; token tính cả trang; đồ thị dựng lại từ đầu mỗi lượt, O(n²) | GĐ3, GĐ4 |
| W13 | Lỗi khi chạy trên Windows | `read_text()` không truyền `encoding`; `time.monotonic` thô; phụ thuộc `make` | GĐ0 |

## 2. Quyết định cần chốt trước khi bắt đầu

| Mã | Câu hỏi | Lựa chọn | Đề xuất mặc định |
|---|---|---|---|
| D1 | Backend LLM cho bộ sinh báo cáo (GĐ7) và perspective planner (GĐ6) | (a) Không dùng LLM, chỉ trích xuất · (b) LLM mở chạy cục bộ 3–8B trên RTX 4060 · (c) Claude API (`claude-haiku-5-5` để chạy nhiều, `claude-sonnet-5-5` cho bản cuối) | **(b) làm mặc định để tái lập offline, (c) làm adapter tùy chọn**. Mọi chính sách dùng cùng một backbone |
| D2 | Có dùng search engine API thật cho chế độ live không | (a) Chỉ snapshot đóng · (b) Thêm adapter search API có cache | **(a) cho mọi so sánh chính**; (b) chỉ để demo và tạo snapshot DRB |
| D3 | Ai chấm tay | 2 người chấm độc lập + 1 người phân xử | Cần ít nhất 2 người; nếu không có thì GĐ9 chuyển thành "nice-to-have" |
| D4 | Hạn chót và thời gian có được | — | Plan dưới đây ước lượng cho 1 người làm toàn thời gian. Mục 7 ghi phần nào là bắt buộc nếu thiếu thời gian |
| D5 | Có chạy bộ chấm RACE/FACT của DeepResearch Bench không | Cần dịch vụ judge LLM trả phí | **Không** cho bản chính; chấm nội bộ + chấm tay 5 đề |

## 3. Lộ trình tổng quan

| GĐ | Nội dung | Công (ngày) | Phụ thuộc | Có thể song song với |
|---|---|---:|---|---|
| 0 | Vệ sinh kỹ thuật, Windows, CI | 1 | — | — |
| 1 | Sửa đánh giá: chỉ số, fixture v2, bỏ rò rỉ rubric | 5 | 0 | — |
| 2 | Thay NLI và đánh giá riêng NLI | 4 | 0 | 3 |
| 3 | Nâng cấp truy xuất: passage-level, dense thật, ngưỡng liên quan | 3 | 0 | 2 |
| 4 | Đồ thị, provenance, tổng hợp verdict | 4 | 2 | 6 |
| 5 | Thiết kế lại controller và điều kiện dừng | 4 | 3, 4 | 6, 7 |
| 6 | Perspective planner thật | 3 | 1, 3 | 4, 5 |
| 7 | Bộ sinh báo cáo LLM và kiểm chứng trích dẫn (tùy D1) | 4 | 2 | 5, 6 |
| 8 | Chạy benchmark ở quy mô thật, budget curve, ablation | 5 | 1–6 (7 nếu có) | — |
| 9 | Chấm tay | 5–10 (thời gian trôi) | 8 | 10 (một phần) |
| 10 | Đăng ký trước, viết lại báo cáo, phát hành | 3 | 8, 9 | — |

Tổng: khoảng **36–41 ngày công** cho 1 người, cộng thời gian chờ người chấm. Đăng ký trước (GĐ10a) phải xong **trước** khi chạy test ở GĐ8.

---

## GĐ0 · Vệ sinh kỹ thuật (1 ngày)

**Mục tiêu:** chạy được ở mọi nền tảng, có CI để mọi thay đổi sau đều được kiểm tra.

- [ ] Thêm `encoding="utf-8"` cho mọi `read_text()`/`open()`: `tests/test_evaluation.py:253`, `tests/test_protocol.py:41`, `scripts/run_acceptance_demo.py:76`. Grep toàn repo để không sót.
- [ ] Đo latency bằng `time.perf_counter` trong `ampwm/engine.py:149`. `acquisition.py:96` giữ `monotonic` cho rate limit.
- [ ] Thêm `scripts/tasks.py` (hoặc `noxfile.py`) thay cho `Makefile` với các lệnh test/demo/evaluate/acceptance/check. Giữ `Makefile` để gọi lại script này.
- [ ] Viết thêm hướng dẫn Windows trong README (venv, `PYTHONUTF8`, đường dẫn).
- [ ] Thêm GitHub Actions: ma trận `ubuntu-latest` × `windows-latest` × Python 3.10/3.12; chạy ruff, pytest và acceptance.
- [ ] Tách phụ thuộc: `requirements-tested.txt` (lõi, giữ nguyên) và `requirements-ml.txt` (torch, transformers, sentence-transformers, rank-bm25, datasketch) với phiên bản pin.
- [ ] Thêm `configs/models.json` để pin HF repo + revision cho mọi mô hình. Cho phép đặt `HF_HOME` sang ổ khác vì ổ C chỉ còn khoảng 38 GB.
- [ ] Lưu kết quả cũ vào `results/v1/` để so sánh; nâng version lên `0.2.0.dev0`.

**Xong khi:** CI xanh trên cả Linux và Windows mà không cần `PYTHONUTF8=1`.

---

## GĐ1 · Sửa đánh giá (5 ngày) — ưu tiên cao nhất

### 1a. Bỏ rò rỉ rubric khỏi đầu vào hệ thống

- [ ] Tách file task thành hai phần: `*.tasks.json` (phần hệ thống được thấy: `id`, `question`, `type`, `claims` cho bài kiểm chứng) và `*.rubric.json` (`perspectives` + mô tả, chỉ dùng cho người chấm và bộ chấm).
- [ ] `ampwm/language.py:profile()` không đọc `perspectives` từ task nữa. Thêm cờ `--oracle-perspectives` để chạy ablation "có đáp án" (được báo cáo riêng là cận trên).
- [ ] Baseline B3 `storm` dùng cùng perspective planner với AMP-WM (GĐ6), để khác biệt chỉ còn ở cách lập lịch tĩnh hay thích ứng.
- [ ] Test: `test_system_never_reads_rubric` kiểm tra rằng đổi nội dung rubric không làm thay đổi `run.json`.

### 1b. Sửa chỉ số (`ampwm/evaluation.py`)

- [ ] **Từ chối trả lời:** giữ `unsupported_claim_rate` như cũ nhưng thêm:
  - `abstention_rate`: tỷ lệ `insufficient` trên các claim mà gold có bằng chứng nằm trong pool.
  - `grounded_accuracy`: claim có trạng thái đúng **và** có ít nhất một cạnh gold đúng chiều; mẫu số là mọi claim có nhãn.
  - Hai mục tiêu của proposal tính trên `grounded_accuracy` và `unsupported_claim_rate` cùng lúc, để không thể "thắng" bằng cách từ chối.
- [ ] **Khớp cạnh:** giữ khớp offset chính xác (strict) và thêm khớp mềm: cùng claim, URL và chiều, span IoU ≥ 0,5. Báo cáo cả hai.
- [ ] **Verdict nhiều claim:** chấm độ chính xác trạng thái theo từng claim thay vì gộp một verdict cho cả task. Thêm macro-F1 theo nhãn.
- [ ] **Provenance (RQ3):** thay `cluster_pair_accuracy` bằng pairwise precision/recall/F1 và B-cubed F1 (accuracy dễ bị lệch vì đa số cặp là "khác nhóm"). Thêm chỉ số chính cho RQ3:
  - `false_corroboration_rate`: tỷ lệ claim mà hệ thống đếm ≥ 2 nhóm độc lập cùng chiều trong khi gold chỉ có 1.
- [ ] **Hiệu quả (RQ4):** thêm `wasted_pages` (trang được nhận nhưng không tạo cạnh nào), `useful_edges_per_call`, và diện tích dưới đường chất lượng–ngân sách (AUBC) tính trên `calls ∈ {1, 2, 3, 5, 8}`.
- [ ] **Thống kê:**
  - Bootstrap ghép cặp theo task kèm kiểm định hoán vị (permutation test).
  - Hiệu chỉnh Holm cho 5 phép so sánh với 5 baseline.
  - Báo cáo `n_tasks` cạnh mọi khoảng tin cậy.
  - Với cấu hình tất định, chạy 1 lần và ghi rõ là tất định. Chỉ lặp khi có nguồn ngẫu nhiên (LLM sampling, phá hòa theo seed).
- [ ] Test hồi quy: hệ thống luôn trả `insufficient` phải có `grounded_accuracy` = 0; span lệch 1 ký tự vẫn khớp mềm nhưng không khớp strict; ví dụ dựng tay cho false corroboration.

### 1c. Fixture v2 (`scripts/build_fixture_v2.py`)

Sinh tự động, tất định theo seed. Gold được suy ra từ **quá trình sinh ẩn**, không phải từ metadata mà hệ thống đọc được.

| Thuộc tính | v1 | v2 |
|---|---|---|
| Số chủ đề | 4 (1 dev, 3 test) | **36 (12 dev, 24 test)** |
| Trang liên quan mỗi chủ đề | 6 | 10–16, trải trên 3–5 góc nhìn |
| Độ dài trang | 1 câu = claim | 6–15 câu: câu bằng chứng diễn đạt lại + câu nền + câu gây nhiễu |
| Nhiễu cùng chủ đề | 0 | 10–20 trang cùng thực thể nhưng không mang bằng chứng |
| Bản đăng lại | Chép y nguyên, có `origins` | 2–4 bản/chủ đề, viết lại câu; chỉ ~50% có link nguồn gốc HTML thật |
| Trường hợp khó cho provenance | Không | Cùng publisher nhưng là 2 nghiên cứu độc lập; 2 tổ chức khác nhau có câu ngắn trùng nhau |
| Phản bác độc lập | 1 mẫu cố định | Có ở ~50% chủ đề, xếp hạng thấp với truy vấn gốc |
| Ngân sách | 5 lượt / 10 trang | 4 lượt / 6 trang (nhỏ hơn số trang liên quan) |

- [ ] Ngân hàng diễn đạt lại: mỗi mệnh đề có 4–6 cách viết (đổi động từ, đổi cấu trúc, đổi đơn vị số, thêm hedge đúng chỗ), viết tay một lần và lưu trong `data/fixture_v2/paraphrases.json`.
- [ ] Từ vựng của rubric (`*.rubric.json`) không trùng từ vựng trang đích. Script kiểm tra tự động: Jaccard giữa mô tả rubric và câu bằng chứng < 0,3.
- [ ] Gói `fixture_v2` gồm `snapshot.json`, `tasks.json`, `rubric.json`, `gold.json`, `GENERATION.md` (mô tả quá trình sinh, seed, hash).
- [ ] Kiểm tra độ khó: B1 hybrid ở ngân sách chuẩn phải **dưới** 0,8 ở coverage và grounded accuracy (nếu không thì fixture còn quá dễ). AMP-WM không được tham gia vào bước hiệu chỉnh độ khó này, để tránh thiết kế fixture có lợi cho AMP-WM.
- [ ] Giữ fixture v1 và acceptance cũ làm smoke test, không dùng để báo cáo kết quả.

**Xong GĐ1 khi:** chạy lại chính sách v0.1 trên fixture v2 thì các baseline không còn bão hòa, và bảng kết quả có khoảng tin cậy với n = 24.

---

## GĐ2 · Thay NLI (4 ngày)

**Mục tiêu:** bước suy luận stance không còn là nút thắt chung, để khác biệt giữa các chính sách có thể lộ ra.

- [ ] **Mô hình mặc định:** cross-encoder NLI 3 nhãn, ví dụ `cross-encoder/nli-deberta-v3-base` (huấn luyện trên SNLI/MNLI, không dùng FEVER, nên không rò rỉ khi đánh giá FEVER). Có thể thêm `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` làm biến thể, kèm ghi chú rõ rằng mô hình này đã thấy FEVER train.
- [ ] **Hai tầng** (giảm chi phí O(câu × claim)):
  1. Reranker liên quan claim–câu (ví dụ `BAAI/bge-reranker-base`, hoặc cosine embedding ở GĐ3). Giữ top-m câu cho mỗi claim (m = 8, chỉnh trên dev).
  2. NLI chạy theo batch trên GPU cho top-m câu đó.
  - Bỏ gate Jaccard 0,08 và thay bằng ngưỡng điểm liên quan đã hiệu chỉnh.
- [ ] **Ngữ cảnh:** thêm tiêu đề trang vào trước premise (câu Wikipedia trong FEVER hay dùng đại từ).
- [ ] **Hiệu chỉnh xác suất:** temperature scaling trên dev; báo cáo ECE. Từ đây `confidence` là xác suất đã hiệu chỉnh, và B5 dùng giá trị này.
- [ ] **`LexicalNLI` giữ làm phương án dự phòng, sửa các lỗi đã thấy:**
  - Điều kiện số: tập số của claim chỉ cần nằm trong tập số của đoạn; chuẩn hóa "percent" thành "%".
  - Phạm vi phủ định: chỉ xét phủ định gắn với vị ngữ của mệnh đề khớp claim; bỏ qua "not only".
  - Hedge: chỉ tính khi đứng trong cửa sổ quanh vị ngữ.
  - Kiểm tra chủ thể: thực thể đầu câu của claim phải xuất hiện làm chủ thể trong đoạn.
  - Mở rộng danh sách trái nghĩa (major/minor, safe/dangerous, success/fail…) trong `data/lexicon/antonyms.json`.
- [ ] **Đánh giá riêng NLI** (`scripts/nli_eval.py`): 600 cặp FEVER (200 SUPPORTS, 200 REFUTES, 200 NEI; câu NEI lấy từ câu không phải bằng chứng của trang đúng). Bộ chia dev/test riêng, không chồng claim với GĐ8. Thêm 15 ca thử trong review làm test hồi quy (`tests/test_nli_probes.py`).

**Xong khi:** macro-F1 trên tập NLI test ≥ 0,80; không ca thử nào trong 15 ca bị gán sai với độ tin ≥ 0,9; chạy 7 claim FEVER cũ trong ≤ 3 giây/task trên GPU.

---

## GĐ3 · Nâng cấp truy xuất (3 ngày)

- [ ] **Chỉ mục mức đoạn** (`ampwm/retrieval.py`): cửa sổ 3 câu, bước 2, giữ `page_id` và offset. Tìm theo đoạn rồi gộp về trang để quyết định đọc trang nào.
- [ ] **Hybrid thật:** BM25 (`rank-bm25`) + embedding (`BAAI/bge-small-en-v1.5`), trộn bằng Reciprocal Rank Fusion. Giữ `tfidf-lsa` làm tùy chọn `--retriever lsa` để tái lập v1.
- [ ] **Ngưỡng liên quan dùng chung cho mọi chính sách** (`Budget.min_hit_score`, chỉnh trên dev): hit dưới ngưỡng không được đọc. Lượt đó vẫn tính là một lần gọi. Đây là cách sửa trực tiếp lỗi đọc trang lạc đề.
- [ ] **Tính token theo phần được đọc:** đọc cửa sổ ±N câu quanh các đoạn khớp thay vì cả trang (N cấu hình được), để trang dài không còn bị loại cả trang.
- [ ] Bỏ cơ chế "trừ −1,0 cho trang đã đọc rồi đặt lại offset" ở `engine.py`. Thay bằng lọc trang đã đọc ở tầng index, áp dụng giống nhau cho mọi chính sách.
- [ ] Cache embedding theo hash snapshot trong `runs/cache/`.
- [ ] *(Tùy D2)* `ampwm/search_api.py`: adapter search engine có cache, tôn trọng robots, chỉ dùng để tạo snapshot.

**Xong khi:** trên dev của fixture v2, recall@10 của truy vấn gốc tăng so với LSA, và không trang nào dưới ngưỡng được đọc (có test).

---

## GĐ4 · Đồ thị, provenance và tổng hợp verdict (4 ngày)

### 4a. Gộp nguồn (`Graph.cluster`)

- [ ] **Bỏ gộp cứng theo publisher** (`graph.py:218`). Thay bằng cạnh `same-publisher` dùng làm đặc trưng. Báo cáo hai số đếm: `independent_groups` (nghiêm) và `publisher_groups`.
- [ ] **Near-duplicate mức tài liệu:** MinHash trên shingle 5 từ (`datasketch`), Jaccard ≥ 0,8 (chỉnh trên dev). Thay thế `SequenceMatcher` O(n²).
- [ ] **Bản đăng lại có viết lại câu:** câu bằng chứng của hai trang có cosine embedding ≥ 0,92, cùng chiều với cùng một claim, và trang sau xuất bản muộn hơn → cạnh `derived-from (estimated)` kèm điểm.
- [ ] **Câu giống hệt nhau:** chỉ gộp khi ≥ 12 token, hoặc khi hai tài liệu có độ giống MinHash ≥ 0,5.
- [ ] **Trích nguồn gốc từ văn bản:** nhận các mẫu "according to X", "X reported", "citing X", "via X" rồi nối tới node publisher (khớp tên mờ) → cạnh `depends-on` có `reason = "attribution"`.
- [ ] Metadata `origins` do người soạn fixture ghi tay chỉ còn ở dạng link HTML thật (GĐ1c), không còn trường gán sẵn.

### 4b. Tổng hợp verdict (`Graph.statements`)

- [ ] Với mỗi chiều: `score_stance = Σ theo nhóm độc lập của max(confidence)`. Nhờ đó 10 bản sao không thành 10 xác nhận.
- [ ] Quy tắc trạng thái (các ngưỡng chỉnh trên dev):
  - `disputed`: cả hai chiều đều có ≥ 1 nhóm độc lập với confidence ≥ τ_strong.
  - `supported` / `refuted`: một chiều trội, chiều kia chỉ có bằng chứng yếu. Bằng chứng yếu vẫn được liệt kê là "ý kiến trái chiều yếu" để không che bất đồng.
  - `qualified` / `insufficient` như cũ.
- [ ] Báo cáo Markdown hiện rõ số nhóm độc lập và các nhóm bị gộp, kèm lý do gộp.

### 4c. Claim cho câu hỏi mở và hiệu năng

- [ ] Gom các câu có cùng nội dung từ nhiều trang thành một claim chuẩn (cosine ≥ 0,85). Cạnh từ chính trang sinh ra claim **không** được tính vào số nhóm độc lập ủng hộ.
- [ ] Bỏ danh sách `EMERGENT` viết cứng (`graph.py:13`). Việc nhận góc nhìn chuyển sang GĐ6.
- [ ] Cập nhật đồ thị tăng dần (`Graph.add_pages`) thay vì dựng lại sau mỗi lượt. Cache cặp near-duplicate và kết quả NLI.

**Xong khi:**
- Có test cho 3 ca: hai nghiên cứu độc lập cùng publisher thì không bị gộp; bản đăng lại có viết lại câu thì bị gộp; câu ngắn trùng nhau giữa hai tổ chức thì không bị gộp.
- Trên dev v2, `false_corroboration_rate` giảm so với v0.1 và B-cubed F1 ≥ 0,8.

---

## GĐ5 · Controller và điều kiện dừng (4 ngày)

**Mục tiêu:** điểm hành động phản ánh lợi ích biên kỳ vọng thật, có thể dừng sớm, và không lãng phí ngân sách (W8).

- [ ] **Lợi ích kỳ vọng** trong `engine.actions()`: `E[gain] = value(loại, đích) × p_yield(loại, đích)`.
  - `value`: coverage của góc nhìn còn thiếu, độc lập (claim có < 2 nhóm độc lập), giải quyết mâu thuẫn. Giữ các hệ số như proposal.
  - `p_yield`: phân phối Beta theo loại hành động, cập nhật sau mỗi lượt bằng việc lượt đó có tạo ra cạnh không mơ hồ mới hay không. Prior chỉnh trên dev.
  - **Đánh dấu cạn:** một đích (claim hoặc góc nhìn) mà 2 lượt liên tiếp không tạo cạnh hữu ích sẽ bị đánh dấu cạn và không được đề xuất nữa.
  - **Độ mới của truy vấn:** `1 − max cosine(truy vấn, các đoạn đã đọc)`. Truy vấn gần như trùng nội dung đã đọc bị trừ điểm.
- [ ] **Phạt trùng lặp tích lũy thật:** tính theo số trang đọc mà không tạo cạnh (`wasted_pages`), không chỉ khi lượt đó không thêm được trang nào.
- [ ] **Điều kiện dừng:** dừng khi `max E[gain] < min_gain`, hoặc khi đủ: không còn góc nhìn trống chưa cạn, mọi mâu thuẫn đã được đối chiếu hoặc đích đã cạn, mọi claim có ≥ 2 nhóm độc lập hoặc đích đã cạn.
- [ ] **Tuning thật trên 12 chủ đề dev của v2:** lưới ≥ 50 điểm (hoặc random search); hàm mục tiêu = coverage + grounded accuracy − λ·calls. Lưu toàn bộ trial; nếu nhiều cấu hình hòa thì báo cáo.
- [ ] *(Mở rộng, nếu còn thời gian)* Biến thể `ampwm-bandit` dùng LinUCB trên cùng đặc trưng, huấn luyện trên dev, như proposal để ngỏ.
- [ ] Test:
  - Khi mọi trang liên quan đã đọc, controller dừng với lý do `low_marginal_gain` trước khi hết ngân sách.
  - Không trang nào dưới `min_hit_score` được đọc.
  - Đích đã cạn không được chọn lại.

**Xong khi:**
- Trên dev v2, `wasted_pages` của AMP-WM ≤ của B1.
- Có ít nhất một phần task mà AMP-WM dừng trước khi hết ngân sách.
- Đường chất lượng–ngân sách không đi xuống khi tăng ngân sách.

---

## GĐ6 · Perspective planner thật (3 ngày)

**Mục tiêu:** hệ thống tự tìm góc nhìn chỉ từ câu hỏi (RQ2).

- [ ] Interface `PerspectivePlanner` trong `ampwm/planner.py` với hai bản cài:
  - `TaxonomyPlanner` (mặc định, offline):
    1. Bộ hạt giống chung: stakeholder, methodological, geographic, temporal, economic, environmental, legal/regulatory, equity.
    2. Sau lượt truy xuất đầu, trích cụm danh từ từ các đoạn đọc được, nhúng và phân cụm (HDBSCAN hoặc k-means với k chọn theo silhouette), rồi đặt tên cụm bằng các cụm từ đặc trưng.
    3. Giữ các cụm không trùng hạt giống làm góc nhìn mới phát hiện.
  - `LLMPlanner` (tùy D1): sinh danh sách góc nhìn kiểu STORM, có cache.
- [ ] Nhận diện "đoạn văn thuộc góc nhìn nào" bằng cosine embedding giữa đoạn và mô tả góc nhìn, ngưỡng chỉnh trên dev. Thay thế phép giao từ khóa của `lenses_for`.
- [ ] B3 `storm` dùng cùng planner nhưng lập lịch tĩnh theo thứ tự; AMP-WM lập lịch thích ứng theo khoảng trống trong đồ thị.
- [ ] Coverage vẫn chấm theo rubric ẩn qua các cạnh gold, nên không phụ thuộc vào cách hệ thống đặt tên góc nhìn.

**Xong khi:** trên dev v2 không có rubric, AMP-WM đạt ≥ 80% coverage so với chính nó khi chạy ở chế độ `--oracle-perspectives`.

---

## GĐ7 · Bộ sinh báo cáo LLM và kiểm chứng trích dẫn (4 ngày, tùy D1)

**Mục tiêu:** đo được mức trung thực trích dẫn của văn bản được sinh ra, đúng trọng tâm "citation faithfulness" của proposal.

- [ ] Interface `Synthesizer`: `extractive-v1` (hiện tại) và `llm-v1`.
- [ ] `llm-v1` nhận danh sách claim, cạnh và đoạn trích kèm ID `[E12]`. Prompt yêu cầu mọi câu phải có trích dẫn, phải nêu bất đồng và góc nhìn còn thiếu. Nhiệt độ 0; cache theo hash đầu vào.
- [ ] **Hậu kiểm:** tách báo cáo thành câu, tách mỗi câu thành mệnh đề nguyên tử, rồi chạy NLI (GĐ2) đối chiếu với các đoạn được trích. Đo:
  - `unsupported_sentence_rate`
  - `citation_precision` và `citation_recall` theo kiểu ALCE
  - tỷ lệ câu nêu bất đồng khi gold có bất đồng
- [ ] Mọi chính sách dùng cùng `Synthesizer` và cùng backbone trong một bảng so sánh.
- [ ] Ghi phiên bản mô hình, hash prompt và thời gian chạy vào `run.json`.

**Xong khi:** có bảng so sánh 6 chính sách trên fixture v2 test với chỉ số trích dẫn của văn bản sinh ra, và lần chạy lại từ cache cho kết quả giống hệt.

---

## GĐ8 · Chạy benchmark ở quy mô thật (5 ngày)

**Điều kiện bắt đầu:** đã commit bản đăng ký trước (GĐ10a), và mọi ngưỡng đã đóng băng từ dev.

| Bộ | Quy mô | Cách dựng pool | Chỉ số chính |
|---|---|---|---|
| Fixture v2 test | 24 chủ đề | Sinh ở GĐ1c | Coverage, grounded accuracy, unsupported, false corroboration, AUBC |
| FEVER dev | 300 claim (100 S / 100 R / 100 NEI), ≥ 100 bài | Trang bằng chứng + 20 trang nhiễu BM25 mỗi claim, đọc chọn lọc các shard wiki bằng HTTP range (mở rộng `fever_slice.py`, không tải toàn bộ dump) | Label accuracy, FEVER score (dùng `fever-scorer`), stance F1 |
| AVeriTeC dev | 100 claim | Đọc từng member trong knowledge store bằng range read. **Hai thiết lập:** A = giữ tài liệu `type == gold` (thiết lập chính thức), B = loại bỏ (thiết lập mở) | Gold-in-pool rate, recall@10 URL, verdict macro-F1 (4 nhãn). Ghi rõ không so trực tiếp với leaderboard vì bộ chấm chính thức cần cặp hỏi–đáp |
| DeepResearch Bench | 15 đề tiếng Anh | Snapshot cố định cho mỗi đề (live capture hoặc search API theo D2) | Chỉ số nội bộ: số publisher, số nhóm độc lập, audit; chấm tay 5 đề. RACE/FACT tùy D5 |
| Pilot | 20/60 đề | Rubric duyệt trước khi xem đầu ra | Dùng cho GĐ9 |

- [ ] Mọi bộ chạy 6 chính sách + 7 ablation + `--oracle-perspectives` ở ngân sách chuẩn.
- [ ] Budget curve `calls ∈ {1, 2, 3, 5, 8}` trên fixture v2 và FEVER.
- [ ] Ước lượng thời gian chạy: NLI trên GPU khoảng 1–3 s/claim khi có rerank top-m. FEVER 300 claim × 14 cấu hình ≈ 2–4 giờ.
- [ ] Phân tích lỗi: lấy 50 lỗi ngẫu nhiên mỗi bộ, xếp vào các nhóm lỗi trích dẫn (truy xuất / NLI / gộp nguồn / controller / tổng hợp).
- [ ] Toàn bộ kết quả lưu ở `results/v2/`, kèm hash snapshot, mô hình và commit.

**Xong khi:** có bảng kết quả với khoảng tin cậy cho mọi bộ, kết luận rõ ràng (đạt / không đạt / không xác định) cho từng giả thuyết đã đăng ký, và bảng phân loại lỗi.

---

## GĐ9 · Chấm tay (5–10 ngày thời gian trôi, tùy D3)

- [ ] Duyệt rubric 20 đề pilot **trước** khi xem đầu ra; ghi ngày duyệt và phiên bản.
- [ ] Dùng `ampwm blind` để sinh phiếu chấm mù cho 2 chiều (claim grounding, perspective coverage), phân tầng theo chính sách và trạng thái.
- [ ] 2 người chấm độc lập. Mục tiêu Cohen's κ ≥ 0,6; nếu thấp hơn thì sửa hướng dẫn chấm và chấm lại một mẫu nhỏ.
- [ ] Phân xử các bất đồng bằng `ampwm adjudicate`. Báo cáo tương quan giữa điểm tự động và điểm chấm tay.

---

## GĐ10 · Đăng ký trước, viết báo cáo, phát hành (3 ngày)

- [ ] **10a. Đăng ký trước** (làm **trước** GĐ8): `docs/PREREGISTRATION.md` gồm:
  - Giả thuyết H1–H4 tương ứng RQ1–RQ4.
  - Chỉ số chính và phụ; ngưỡng thành công: +10 điểm phần trăm coverage, −15% unsupported tương đối, **đồng thời** grounded accuracy không giảm; RQ3 tính trên false corroboration; RQ4 tính trên AUBC.
  - Bộ dữ liệu và split; kế hoạch phân tích thống kê.
  - Commit hash được đóng băng.
- [ ] **10b. Viết lại báo cáo:**
  - `docs/REPORT.md` có bảng chính và bảng ablation.
  - Kết quả âm được nêu rõ.
  - Mục "giới hạn" cập nhật theo kết quả mới.
  - So sánh v0.1 và v0.2 trên cùng fixture v1 để cho thấy tác động của từng giai đoạn.
- [ ] **10c. Phát hành:** schema, script đánh giá, config, snapshot được phép phân phối, model manifest; README tái lập có thời gian chạy ước tính.

---

## 4. Test hồi quy cần thêm (tổng hợp)

| File | Test |
|---|---|
| `tests/test_nli_probes.py` | 15 ca thử từ review (diễn đạt lại, trái nghĩa, số, phủ định, hedge, chủ thể) cho cả Lexical và Transformer |
| `tests/test_evaluation.py` | Rubric không ảnh hưởng `run.json`; abstention bị tính; khớp span mềm/strict; false corroboration |
| `tests/test_graph_policy.py` | Publisher không gộp cứng; bản viết lại được gộp; câu ngắn trùng không gộp; verdict theo nhóm độc lập |
| `tests/test_controller.py` (mới) | Dừng sớm khi hết thứ để tìm; ngưỡng liên quan; đích đã cạn; `p_yield` cập nhật đúng |
| `tests/test_fixture_v2.py` (mới) | Sinh tất định theo seed; rubric không trùng từ vựng trang đích; B1 không bão hòa |
| `tests/test_planner.py` (mới) | Planner không đọc rubric; tìm được góc nhìn đã cài sẵn trong corpus tổng hợp |

## 5. Tài nguyên

| Hạng mục | Ước lượng | Ghi chú |
|---|---|---|
| GPU | RTX 4060 Laptop 8 GB | Đủ cho cross-encoder NLI, embedding nhỏ, reranker; LLM 3–8B cần lượng tử hóa 4-bit |
| Ổ đĩa | Mô hình NLI + embedding + reranker vài GB; LLM 4-bit thêm vài GB; dữ liệu FEVER/AVeriTeC đọc chọn lọc dưới 5 GB | Ổ C còn khoảng 38 GB: đặt `HF_HOME` và `runs/` sang ổ khác nếu có |
| API | 0 với mặc định; có chi phí nếu chọn D1(c), D2(b) hoặc D5 | Đặt trần chi phí trong config trước khi chạy, như proposal yêu cầu |
| Người chấm | 2 người, mỗi người khoảng 6–10 giờ | Tùy D3 |

## 6. Rủi ro

| Rủi ro | Dấu hiệu | Ứng phó |
|---|---|---|
| Fixture v2 vô tình thiên vị AMP-WM | AMP-WM thắng lớn trên v2 nhưng không thắng trên FEVER/AVeriTeC | Chỉ hiệu chỉnh độ khó bằng baseline; công bố script sinh; báo cáo cả hai loại dữ liệu |
| NLI mới vẫn là nút thắt | Các chính sách vẫn cho số giống nhau trên FEVER | Phân tích lỗi theo tầng; đánh giá thêm chế độ oracle-NLI (dùng nhãn gold cho cạnh) để cô lập tác động của controller |
| AMP-WM không thắng | Mục tiêu không đạt trên test | Đây là kết quả hợp lệ; báo cáo theo đăng ký trước, phân tích khi nào thích ứng không đáng chi phí (proposal đã cho phép) |
| Hết dung lượng đĩa hoặc VRAM | Lỗi OOM / disk full | Đọc chọn lọc dữ liệu; lượng tử hóa; chạy theo batch nhỏ; đổi `HF_HOME` |
| Thiếu thời gian | Trễ quá 30% so với ước lượng ở GĐ1–5 | Cắt theo mục 7 |

## 7. Nếu thiếu thời gian: phần bắt buộc và phần có thể bỏ

- **Bắt buộc (khoảng 28 ngày công):** GĐ0, GĐ1, GĐ2, GĐ3 (ngưỡng liên quan + passage-level), GĐ4, GĐ5, GĐ8 (fixture v2 + FEVER 300 + AVeriTeC 100), GĐ10.
- **Nên có:** GĐ6 (để trả lời RQ2), GĐ9 (chấm tay).
- **Có thể bỏ:** GĐ7 (LLM generator), `ampwm-bandit`, adapter search API, RACE/FACT, embedding cho near-duplicate (giữ MinHash).

## 8. Định nghĩa "xong" toàn dự án

1. Có ít nhất một bộ dữ liệu mà baseline mạnh nhất **không** bão hòa và có n ≥ 24 task (fixture v2), cùng một bộ dữ liệu thật ≥ 100 claim.
2. Mỗi giả thuyết H1–H4 có kết luận đạt / không đạt / không xác định, kèm khoảng tin cậy, theo đúng bản đăng ký trước.
3. Hệ thống không đọc rubric, nhãn nguồn gốc gold hay metadata do người soạn fixture gán tay.
4. CI xanh trên Linux và Windows; một lệnh tái lập được toàn bộ bảng chính từ cache.
