# AMP-WM v0.2 · Báo cáo thực nghiệm

Báo cáo này trình bày kết quả của bản 0.2 theo [kế hoạch phân tích đã tiền đăng ký](PREREGISTRATION.md). Kết quả bản 0.1 nằm trong `results/v1/`; trên bộ demo cũ mọi chính sách đều đạt điểm tối đa nên các số đó không phân biệt được chính sách nào tốt hơn.

## Tóm tắt

Trên tập test của fixture v2 (24 chủ đề chưa từng dùng khi phát triển, 48 task), với cùng chỉ mục, cùng mô hình stance và cùng ngân sách cho mọi chính sách:

| Giả thuyết | Kết quả | Kết luận |
|---|---|---|
| H1 · độ phủ góc nhìn ≥ +0,10 so với baseline mạnh nhất | AMP-WM 0,560; multiquery 0,579 (−0,019, CI95 [−0,119; +0,081]) | **Không đạt** |
| H2 · giảm ≥ 15% tương đối tỷ lệ kết luận thiếu căn cứ | AMP-WM 0,128; STORM 0,096 (+0,029, CI95 [−0,020; +0,086]) | **Không đạt** |
| H3 · mô hình phụ thuộc nguồn tránh đếm bản sao là xác nhận độc lập | False corroboration 0,000 so với 0,295 khi bỏ mô hình (p = 0,001); B-cubed F1 +0,047 (p < 0,001) | **Đạt** |
| H4 · ít trang thừa hơn và AUBC độ phủ không thấp hơn hybrid | Trang thừa 1,52 so với 2,54 (−1,02, p Holm < 0,001); AUBC 0,603 so với 0,534 | **Đạt** (nhưng AUBC thấp hơn multiquery 0,626 và STORM 0,611) |

Hai vòng cải thiện thăm dò sửa bộ stance dùng chung cho mọi chính sách. Các vòng này không thay đổi kết quả tiền đăng ký ở bảng trên.

- **v0.3** ([mục riêng](#vòng-cải-thiện-v03-thăm-dò)) thêm hai luật stance. FEVER score của AMP-WM tăng từ 0,413 lên 0,523; AVeriTeC giảm nhẹ; fixture không đổi.
- **v0.4** ([mục riêng](#vòng-cải-thiện-v04-thăm-dò)) thay mô hình NLI bằng checkpoint huấn luyện thêm trên FEVER-NLI và giữ hai luật v0.3. FEVER score của AMP-WM tăng lên 0,670, verdict đúng lên 0,740. AVeriTeC vẫn gần mức ngẫu nhiên. Trên cả hai benchmark, AMP-WM không khác có ý nghĩa so với baseline nào.
- **Perspectrum v0.5** ([mục riêng](#perspectrum-v05-sửa-bước-chọn-trang-và-độ-sâu-nli-thăm-dò)) sửa hai nguyên nhân gốc của điểm thấp: bước chọn trang của AMP-WM bỏ qua độ liên quan, và chỉ 8 câu mỗi claim được đưa sang NLI. Trên test, độ phủ của AMP-WM tăng từ 0,473 lên 0,644 và grounded accuracy từ 0,234 lên 0,418, ngang baseline nhưng chưa hơn.
- **Chẩn đoán AVeriTeC** ([mục riêng](#chẩn-đoán-averitec-trên-tập-tune-thăm-dò)), làm trên một tập tune từ split train. Ngay cả với bằng chứng gold hoàn hảo, NLI chỉ đạt 0,30–0,40 verdict đúng, nên nút thắt là bước kết luận chứ không phải truy xuất. Luật v0.3 bị tắt cho AVeriTeC.

AMP-WM có độ chính xác có căn cứ (grounded accuracy) cao nhất trong sáu chính sách (0,828), nhưng chênh lệch so với STORM (0,827) gần bằng 0. Ưu thế rõ nhất nằm ở task kiểm chứng (0,767 so với 0,743 của multiquery và 0,717 của STORM). Ở task nghiên cứu mở, multiquery phủ nhiều góc nhìn hơn và STORM có kết luận có căn cứ hơn.

## Thiết lập

**Dữ liệu.** Fixture v2 do [scripts/build_fixture_v2.py](../scripts/build_fixture_v2.py) sinh với seed 2026: 36 chủ đề thuộc 12 loại chương trình, 874 trang. Mỗi chủ đề có 5 góc nhìn, mỗi góc nhìn có các nghiên cứu độc lập, bản đăng lại, bài diễn giải, trang gần chủ đề và trang nhiễu. Rubric mô tả góc nhìn bằng từ vựng khác với tài liệu (Jaccard < 0,3), trang không mang nhãn "primary", và chính sách không đọc được rubric. Mười hai chủ đề thuộc 4 loại chương trình dùng làm dev; 24 chủ đề thuộc 8 loại chương trình còn lại làm test. Độ khó được hiệu chỉnh chỉ bằng baseline, AMP-WM không tham gia ([GENERATION.md](../data/fixture_v2/GENERATION.md)).

**Mô hình.** NLI `cross-encoder/nli-deberta-v3-base` (nhiệt độ 2,0 chọn bằng NLL trên cặp dev), embedding `BAAI/bge-small-en-v1.5`, cả hai ghim theo commit. Truy xuất là BM25 theo đoạn ba câu trộn với cosine dày.

**Chính sách.** AMP-WM và năm baseline (hybrid, multiquery, STORM, GraphRAG-style, confidence-gated), bảy ablation, hai biến thể oracle được đọc rubric. Mọi chính sách dùng chung cổng chủ đề, quy tắc stance, mô hình nguồn gốc và bộ tổng hợp; khác biệt chỉ đến từ truy vấn và cách chọn trang. Ngân sách: 4 lượt tìm, 6 trang, 2 trang mỗi lượt, 400 token đọc mỗi trang. Hệ số bộ điều khiển chọn trên dev bằng lưới 12 điểm ([tuning.json](../results/v2/tuning.json)).

**Thống kê.** Đơn vị là task; cấu hình tất định nên mỗi task chạy một lần. Khác biệt ghép cặp có CI95 bootstrap, p từ kiểm định hoán vị dấu và hiệu chỉnh Holm qua năm baseline.

## Kết quả chính (fixture v2, test)

| Chính sách | Độ phủ góc nhìn | Grounded | Trạng thái đúng | Thiếu căn cứ | False corroboration | B-cubed F1 | Recall@10 | Lượt tìm | Trang thừa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **AMP-WM** | 0,560 | **0,828** | 0,835 | 0,128 | 0,000 | 0,984 | **0,465** | 2,83 | **1,52** |
| Hybrid (B1) | 0,456 | 0,734 | 0,745 | 0,169 | 0,000 | 0,991 | 0,393 | 3,00 | 2,54 |
| Multiquery (B2) | **0,579** | 0,790 | 0,804 | 0,123 | 0,000 | 0,991 | 0,453 | 3,00 | 2,08 |
| STORM (B3) | 0,506 | 0,827 | **0,843** | **0,096** | 0,000 | 0,985 | 0,452 | 3,00 | 1,92 |
| GraphRAG-style (B4) | 0,425 | 0,766 | 0,780 | 0,128 | 0,000 | 0,982 | 0,416 | 3,00 | 2,31 |
| Confidence (B5) | 0,317 | 0,768 | 0,784 | 0,155 | 0,000 | 0,983 | 0,344 | 2,52 | 2,02 |

Bảng đầy đủ cùng CI và p: [comparison.md](../results/v2/fixture-v2-test/comparison.md). So với hybrid, AMP-WM tăng độ phủ +0,104 (CI95 [+0,033; +0,179], p = 0,018, p Holm = 0,072) và grounded accuracy +0,099 (p Holm = 0,023). So với multiquery và STORM, không có khác biệt nào về chất lượng có ý nghĩa thống kê.

Tách theo loại task (thăm dò, không tiền đăng ký):

| Chính sách | Nghiên cứu: phủ | Nghiên cứu: grounded | Kiểm chứng: grounded | Kiểm chứng: trạng thái đúng |
|---|---:|---:|---:|---:|
| AMP-WM | 0,560 | 0,892 | **0,767** | **0,781** |
| Multiquery | **0,579** | 0,837 | 0,743 | 0,757 |
| STORM | 0,506 | **0,938** | 0,717 | 0,738 |
| Hybrid | 0,456 | 0,823 | 0,646 | 0,667 |

### Ablation

| Biến thể | Độ phủ | Grounded | Thiếu căn cứ | False corroboration | Trang thừa |
|---|---:|---:|---:|---:|---:|
| AMP-WM | 0,560 | 0,828 | 0,128 | 0,000 | 1,52 |
| Bỏ planner | 0,500 | 0,826 | 0,128 | 0,000 | 1,44 |
| Bỏ phản hồi | 0,496 | 0,823 | 0,098 | 0,000 | 1,85 |
| Bỏ mô hình phụ thuộc | 0,560 | 0,828 | 0,128 | 0,295 | 1,52 |
| Bỏ tìm phản chứng | 0,423 | 0,808 | 0,168 | 0,000 | 0,98 |
| Bỏ luật dừng | 0,577 | 0,842 | 0,113 | 0,000 | 1,71 |
| Bỏ planner và phản hồi | 0,308 | 0,744 | 0,141 | 0,000 | 2,00 |

Planner và phản hồi bổ trợ nhau: bỏ riêng từng thành phần làm mất khoảng 0,06 độ phủ, bỏ cả hai mất 0,25. Trong các thành phần đơn lẻ, tìm phản chứng đóng góp nhiều nhất cho độ phủ (−0,137 khi bỏ). Luật dừng tiết kiệm lượt tìm nhưng dừng quá sớm: chạy hết ngân sách cho độ phủ, grounded và tỷ lệ thiếu căn cứ đều tốt hơn. Kết quả này cho thấy ngưỡng `min_gain` chọn trên dev chưa phù hợp với test; theo tiền đăng ký, cấu hình không được chỉnh lại trên test.

### Góc nhìn oracle

Khi được đọc rubric, AMP-WM đạt độ phủ 0,644 (+0,084 so với tự lập kế hoạch) và STORM đạt 0,527 (+0,021). Khoảng cách 0,084 là phần độ phủ còn mất do bộ lập kế hoạch không biết trước góc nhìn của rubric. Biến thể oracle có grounded thấp hơn (0,780 so với 0,828); nguyên nhân chưa được phân tích.

### Đường cong ngân sách

Cùng cấu hình, chỉ thay trần lượt tìm (số trang = 2 × số lượt); điểm `calls = 3` trùng với bảng chính ([budget_curve.md](../results/v2/fixture-v2-test/budget_curve.md)). AUBC là diện tích dưới đường cong chia cho độ dài trục, tính một lần trên toàn bộ task nên không có khoảng tin cậy.

| Chính sách | Phủ @1 | @2 | @3 | @5 | @8 | AUBC phủ | AUBC grounded |
|---|---:|---:|---:|---:|---:|---:|---:|
| AMP-WM | **0,312** | **0,442** | 0,560 | 0,690 | 0,706 | 0,603 | **0,821** |
| Hybrid | 0,215 | 0,338 | 0,456 | 0,583 | 0,769 | 0,534 | 0,790 |
| Multiquery | 0,215 | 0,408 | **0,579** | **0,717** | 0,806 | **0,626** | 0,809 |
| STORM | 0,215 | 0,383 | 0,506 | 0,715 | **0,825** | 0,611 | **0,821** |
| GraphRAG-style | 0,215 | 0,308 | 0,425 | 0,562 | 0,733 | 0,508 | 0,798 |
| Confidence | 0,215 | 0,288 | 0,317 | 0,433 | 0,521 | 0,391 | 0,778 |

AUBC độ phủ của AMP-WM (0,603) cao hơn hybrid (0,534), nên phần AUBC của H4 đạt theo tiêu chí đã đăng ký. Tuy vậy AMP-WM chỉ dẫn đầu ở ngân sách rất thấp (1–2 lượt). Từ 5 lượt trở lên đường cong gần như phẳng (0,690 → 0,706) trong khi multiquery và STORM vẫn tăng; ở 8 lượt AMP-WM xếp sau cả hybrid. Điều này khớp với ablation luật dừng: AMP-WM dừng trước khi dùng hết ngân sách, nên ngân sách lớn không được tận dụng.

## Sửa metric (m2) và ablation

Một lượt kiểm tra code đánh giá tìm ra các lỗi không phụ thuộc chính sách nào thắng. Định nghĩa sửa được ghi trước khi chấm lại ([sai lệch 14](PREREGISTRATION.md#deviations-after-freezing)). Chỉ cách chấm thay đổi: các lượt chạy đã lưu được chấm lại nguyên vẹn bằng [scripts/rescore.py](../scripts/rescore.py), không chạy lại chính sách nào, và mọi chính sách được chấm như nhau. Kết quả gốc trong `results/v2/<tên>/` giữ nguyên; kết quả mới nằm trong `results/v2/<tên>-m2/`.

| Lỗi | Sửa |
|---|---|
| Câu trả lời của task nghiên cứu được gán vào claim gold mà chính các trích dẫn của nó trúng nhiều nhất, tức dùng thứ đang chấm để chọn đáp án | Gán theo nội dung câu: trùng văn bản, nếu không thì claim gold có Jaccard từ nội dung cao nhất |
| Bản nghiêm của precision trích dẫn và stance F1 đòi trùng offset tuyệt đối, nên trên Perspectrum (gold là cả đoạn, trích dẫn là câu) gần như bằng 0 | Khớp nghiêm khi đoạn trích nằm trong span gold cùng claim, URL và stance |
| Tỷ lệ thiếu căn cứ tính cả lỗi "chỉ nêu một phía" (kết luận *supported* khi gold có cả phản bác), nên trên Perspectrum nó gần như là tỷ lệ sai nhãn | Tách thành `one_sided_rate` riêng |
| 82,6% claim Perspectrum test có nhãn *disputed*: luôn trả lời *disputed* đạt status accuracy 0,826 | Thêm độ chính xác cân bằng lớp, macro-F1 và dòng tham chiếu nhãn đa số |
| Độ phủ không xét stance | Thêm `aspect_coverage_stance` |
| `audit_completeness` so trích dẫn với chính nút nó được chép từ, nên luôn bằng 1 | So với văn bản snapshot |

**Kết quả m2, ba chỉ số chính** (AMP-WM trừ baseline mạnh nhất; CI95 bootstrap ghép cặp):

| Bộ dữ liệu | Độ phủ góc nhìn | Grounded accuracy | Tỷ lệ thiếu căn cứ |
|---|---|---|---|
| Perspectrum test (184) | 0,473; STORM 0,512 (−0,040 [−0,062; −0,017]) | 0,234; hybrid 0,288 (−0,054 [−0,109; 0,000]) | 0,483; STORM 0,416 (+0,062 [+0,006; +0,113]) |
| Fixture v2 test (48) | 0,560; multiquery 0,579 (−0,019 [−0,119; +0,081]) | **0,772**; STORM 0,752 (+0,025 [−0,030; +0,079]); multiquery 0,695 (+0,076, p Holm = 0,029) | 0,089; multiquery 0,054 (+0,034 [−0,022; +0,094]) |
| FEVER v4 (300) | — | 0,685; confidence 0,681 (+0,003) | 0,178; confidence 0,184 |

- Trên Perspectrum, sau khi sửa, các metric từng hỏng có giá trị đọc được (precision trích dẫn 0,004 → 0,528; stance F1 0,001 → 0,288), nhưng thứ hạng không đổi: AMP-WM xếp sau STORM, hybrid, multiquery và GraphRAG-style ở độ phủ và grounded accuracy. Status accuracy cân bằng lớp của mọi chính sách (0,38–0,45) chỉ nhỉnh hơn mức 0,333 của nhãn đa số.
- Trên fixture, cách gán claim mới làm grounded accuracy của mọi chính sách giảm (AMP-WM 0,828 → 0,772, multiquery 0,790 → 0,695, STORM 0,827 → 0,752). AMP-WM giảm ít nhất nên cao nhất, và hơn multiquery, hybrid, GraphRAG-style có ý nghĩa sau Holm; chênh lệch với STORM không có ý nghĩa.
- Không giả thuyết H1, H2 nào đạt ở cả hai bộ.

**Ablation m2** (biến thể trừ AMP-WM đầy đủ; ** p Holm < 0,05 trên 7 ablation, * p < 0,05 chưa hiệu chỉnh; [bảng đầy đủ](../results/v2/ablation-m2.json)):

| Bỏ thành phần | Perspectrum: độ phủ / độ phủ có stance / recall góc nhìn | Fixture: độ phủ / grounded / false corroboration | FEVER: FEVER score / trang đọc |
|---|---|---|---|
| Planner | +0,005 / −0,001 / +0,016 | −0,060 / −0,023 / 0 | −0,013 / +0,03 |
| Phản hồi từ đồ thị | **+0,041\*\*** / +0,023\* / **+0,089\*\*** | −0,065 / −0,026 / 0 | −0,027 / **+2,67\*\*** |
| Phụ thuộc nguồn | 0 / 0 / 0 | 0 / 0 / **+0,295\*\*** | 0 / 0 |
| Tìm phản chứng | −0,001 / +0,002 / 0 | **−0,137\*\*** / −0,010 / 0 | −0,013 / **−0,70\*\*** |
| Luật dừng | 0 / 0 / 0 | +0,017 / −0,004 / 0 | −0,030 / **+1,61\*\*** |
| Planner + phản hồi | +0,016 / +0,012 / −0,007 | **−0,252\*\*** / **−0,164\*\*** / 0 | −0,017 / **+0,36\*\*** |
| Phụ thuộc nguồn + phản chứng | −0,001 / +0,002 / 0 | **−0,137\*\*** / −0,010 / **+0,560\*\*** | −0,013 / **−0,70\*\*** |

- **Phụ thuộc nguồn** là đóng góp rõ nhất và ổn định nhất: bỏ nó làm false corroboration trên fixture tăng từ 0 lên 0,295 (0,560 khi bỏ cùng tìm phản chứng). Trên Perspectrum và FEVER, nó không có tác dụng vì kho không có bản sao hay nguồn dẫn lại.
- **Tìm phản chứng** đóng góp lớn nhất cho độ phủ trên fixture (−0,137 khi bỏ).
- **Planner và phản hồi** bổ trợ nhau trên fixture: bỏ riêng từng cái mất khoảng 0,06 độ phủ (không có ý nghĩa sau Holm), bỏ cả hai mất 0,252 độ phủ và 0,164 grounded.
- **Phản hồi từ đồ thị gây hại trên Perspectrum**: bỏ nó làm độ phủ tăng 0,041 và recall góc nhìn tăng 0,089, đưa AMP-WM lên ngang STORM. Đây là nguyên nhân chính khiến AMP-WM thua baseline trên benchmark này.
- **Luật dừng** chủ yếu tiết kiệm chi phí: trên FEVER, bỏ nó tăng 1,6 trang đọc mỗi claim mà không cải thiện chất lượng. Trên Perspectrum, luật này không bao giờ kích hoạt.

## Perspectrum v0.5: sửa bước chọn trang và độ sâu NLI (thăm dò)

Tập test Perspectrum đã được xem ở [sai lệch 13](PREREGISTRATION.md#deviations-after-freezing), nên mọi số trong mục này là **thăm dò**. Lưới tham số và quy tắc chọn được ghi trước khi chạy test ([sai lệch 15](PREREGISTRATION.md#deviations-after-freezing)).

**Hai nguyên nhân gốc** (chẩn đoán trên dev, trong `results/v2/perspectrum-dev-diag-*`):

1. **Bước chọn trang của AMP-WM bỏ qua độ liên quan.** `select()` cộng các khoản thưởng và phạt 0,1–0,3 vào điểm truy xuất thô. Điểm này chỉ chênh khoảng 0,05 trong một danh sách kết quả, nên các khoản thưởng tự quyết định thứ tự. Truy vấn của AMP-WM tìm ra nhiều trang bằng chứng hơn baseline (59% trong top-k), nhưng trang nó thực sự đọc chỉ 36% là bằng chứng (STORM 43%). *Sửa:* hệ số `relevance_weight`. Khi lớn hơn 0, điểm truy xuất được chuẩn hoá min-max trong danh sách rồi nhân với hệ số, nên cùng thang 0–1 với các khoản thưởng. Mặc định là 0, nên các lượt chạy cũ phát lại y nguyên. Baseline không gọi `select()`.
2. **Chỉ 8 câu mỗi claim được đưa sang NLI** (`top_m`, dùng chung cho mọi chính sách). Trang đã đọc phủ khoảng 80% góc nhìn gold, nhưng trang được trích dẫn chỉ phủ khoảng 50%. *Sửa:* tăng `top_m`; giá trị mới áp cho mọi chính sách.

**Chọn trên dev** (chỉ AMP-WM; mục tiêu = trung bình độ phủ và grounded accuracy − 0,1 × lượt tìm / ngân sách):

| `top_m` | `relevance_weight` 1 | 2 | 4 | Status accuracy cân bằng (rw = 1) |
|---|---:|---:|---:|---:|
| 8 (cũ, rw = 0) | 0,277 | | | 0,402 |
| 16 | 0,402 | 0,399 | 0,398 | 0,399 |
| 24 | 0,456 | 0,455 | 0,463 | 0,322 |
| 32 | **0,497** | 0,488 | 0,485 | 0,296 |

Cấu hình chọn là `top_m` 32, `relevance_weight` 1 ([configs/perspectrum-v05.json](../configs/perspectrum-v05.json)). Giá trị này nằm ở biên lưới. Mục tiêu vẫn tăng theo `top_m`, nhưng status accuracy cân bằng giảm xuống dưới mức nhãn đa số (0,333). Lý do: càng nhiều câu ứng viên thì càng nhiều claim có cả hai stance, nên càng nhiều kết luận *disputed*, vốn là nhãn gold đa số. Vì vậy một phần mức tăng grounded accuracy là trôi về nhãn đa số.

**Kết quả test** (184 task, chạy một lần với mọi biến thể; [comparison.md](../results/v2/perspectrum-test-v05/comparison.md)):

| Chính sách | Độ phủ | Độ phủ có stance | Recall góc nhìn | Grounded | Grounded cân bằng | Thiếu căn cứ |
|---|---:|---:|---:|---:|---:|---:|
| AMP-WM m2 (cũ) | 0,473 | 0,364 | 0,688 | 0,234 | 0,256 | 0,483 |
| **AMP-WM v0.5** | **0,644** | **0,518** | **0,779** | **0,418** | 0,235 | 0,464 |
| Hybrid | 0,661 | 0,531 | 0,781 | 0,435 | 0,213 | 0,470 |
| Multiquery | 0,658 | 0,527 | 0,787 | 0,429 | 0,239 | 0,456 |
| STORM | 0,656 | 0,522 | 0,777 | 0,413 | 0,217 | 0,475 |
| GraphRAG-style | 0,660 | 0,531 | 0,779 | 0,429 | 0,211 | 0,473 |
| Confidence | 0,424 | 0,341 | 0,491 | 0,185 | 0,293 | 0,549 |

- **Điểm tuyệt đối tăng mạnh:**
  - Độ phủ của AMP-WM tăng từ 0,473 lên 0,644 (+0,17).
  - Độ phủ có stance tăng từ 0,364 lên 0,518.
  - Grounded accuracy tăng từ 0,234 lên 0,418.
  - Recall góc nhìn tăng từ 0,688 lên 0,779, ngang baseline. Điều này cho thấy bước chọn trang đã hết bỏ sót trang liên quan.
- **So sánh tương đối:** AMP-WM ngang baseline, không hơn.
  - Độ phủ thấp hơn hybrid và GraphRAG-style 0,016 (CI95 [−0,030; −0,004], p Holm = 0,041).
  - Độ phủ thấp hơn multiquery 0,014 (p Holm = 0,061) và STORM 0,011 (không có ý nghĩa).
  - Grounded accuracy và tỷ lệ thiếu căn cứ: không khác biệt nào có ý nghĩa (grounded so với STORM +0,005).
  - H1 (+0,10 độ phủ) và H2 (−15% thiếu căn cứ) không đạt.
- **Grounded accuracy cân bằng lớp của mọi chính sách giảm** (AMP-WM 0,256 → 0,235). Mức tăng grounded nằm chủ yếu ở nhãn *disputed*. Muốn kết luận đúng các nhãn thiểu số cần sửa luật status, chưa làm ở đây.

**Ablation v0.5** (biến thể trừ AMP-WM đầy đủ; ** p Holm < 0,05, * p < 0,05 chưa hiệu chỉnh; [ablation-v05.json](../results/v2/ablation-v05.json)):

| Bỏ thành phần | Độ phủ | Độ phủ có stance | Recall góc nhìn | Grounded | Lượt tìm | Trang đọc |
|---|---:|---:|---:|---:|---:|---:|
| Planner | +0,003 | +0,006 | +0,001 | +0,011 | **−0,85\*\*** | **−1,63\*\*** |
| Phản hồi từ đồ thị | +0,011 | +0,004 | −0,002 | −0,005 | −0,02 | −0,07 |
| Phụ thuộc nguồn | 0 | 0 | 0 | 0 | 0 | 0 |
| Tìm phản chứng | −0,007 | −0,007 | −0,011\* | 0 | **−0,12\*\*** | **−0,23\*\*** |
| Luật dừng | 0 | 0 | 0 | 0 | +0,04\* | +0,05 |
| Planner + phản hồi | **−0,052\*\*** | **−0,034\*\*** | **−0,086\*\*** | −0,033 | **−3,13\*\*** | **−6,11\*\*** |
| Phụ thuộc nguồn + phản chứng | −0,007 | −0,007 | −0,011\* | 0 | **−0,12\*\*** | **−0,23\*\*** |

- **Phản hồi từ đồ thị không còn gây hại.** Trước khi sửa, bỏ nó làm độ phủ tăng 0,041 và recall góc nhìn tăng 0,089. Giờ chênh lệch còn +0,011 và −0,002, đều không có ý nghĩa. Điều này xác nhận lỗi nằm ở thang điểm của `select()`, chứ không phải ở ý tưởng dùng phản hồi.
- **Planner không cải thiện chất lượng nhưng tốn thêm** 0,85 lượt tìm và 1,6 trang mỗi claim. Lens của planner chung chung (kinh tế, địa lý, an toàn) và không khớp với cụm luận điểm tranh luận.
- **Bỏ cả planner và phản hồi** làm mất 0,052 độ phủ và 0,086 recall góc nhìn. Tuy nhiên biến thể này chỉ dùng một nửa ngân sách (5,6 so với 11,7 trang), nên đây là so sánh không cùng chi phí.
- **Phụ thuộc nguồn và luật dừng không có tác dụng trên Perspectrum**, như ở m2: kho không có bản sao, và ngân sách hết trước khi luật dừng kích hoạt.

**Fixture v2 không đổi cấu hình.** Trên dev của fixture (24 task, chỉ AMP-WM):
- `relevance_weight` 1 làm mục tiêu giảm từ 0,620 xuống 0,520.
- `top_m` 32 làm mục tiêu giảm xuống 0,578.

Các khoản thưởng trong `select()` được tinh chỉnh trên fixture. Ở đó chúng khớp với mẫu câu của bộ sinh dữ liệu, nhưng không chuyển được sang văn bản tranh luận thật. Fixture và FEVER giữ cấu hình cũ, và kết quả m2 của chúng ở mục trên không đổi. Cấu hình tốt nhất khác nhau theo bộ dữ liệu, nên mỗi bộ cần tham số riêng chọn trên dev.

## Bộ stance

Đánh giá độc lập trên 611 cặp (mệnh đề, câu) của tập test fixture v2, gồm cặp lấy từ gold và cặp âm lấy từ câu gần chủ đề và mệnh đề khác ([nli_eval.json](../results/v2/nli_eval.json)):

| Bộ suy luận | Accuracy | Macro-F1 | F1 phản bác | ECE | Lỗi tự tin ≥ 0,9 |
|---|---:|---:|---:|---:|---:|
| DeBERTa-v3, T = 1 | 0,951 | 0,941 | 0,829 | 0,039 | 26 |
| DeBERTa-v3, T = 2 (chọn trên dev) | 0,951 | 0,941 | 0,829 | 0,035 | 12 |
| Bộ luật lexical v2 | 0,989 | 0,984 | 0,959 | 0,269 | 0 |

Lỗi chính của DeBERTa là gán *phản bác* cho câu cùng chủ đề nhưng nói về kết quả khác (24/330 cặp trung lập). Hiệu chỉnh nhiệt độ không đổi nhãn nào (ma trận nhầm lẫn giống hệt) nhưng giảm một nửa số lỗi tự tin. Bộ luật lexical đạt điểm cao hơn trên fixture vì câu trong fixture được sinh từ mẫu có cấu trúc đều đặn; trên 15 probe ngoài fixture, nó sai 3 trường hợp cần diễn đạt lại hoặc suy luận (đánh dấu xfail trong [test_nli_probes.py](../tests/test_nli_probes.py)), trong khi DeBERTa không sai probe nào với độ tự tin ≥ 0,9. Vì vậy kết quả chính dùng DeBERTa, và mọi điểm trên fixture cần được đọc là cận trên so với văn bản thật.

## Trích dẫn trong báo cáo sinh ra

Mỗi kết quả của sáu chính sách được chuyển thành báo cáo bằng hai bộ tổng hợp dùng chung, rồi kiểm tra trích dẫn bằng DeBERTa.

- `extractive-v1`: ghép mệnh đề và câu trích nguyên văn, tất định.
- **Claude Haiku 5.5**, chạy qua 6 agent Claude Code song song. Mỗi agent nhận khoảng 45 prompt chỉ gồm câu hỏi, các đánh giá và bằng chứng có mã `[E#]`. Prompt không mang tên chính sách và được xáo trộn giữa các chính sách. Prompt giống hệt nhau chỉ gửi một lần (268 prompt cho 288 lần chạy). Báo cáo được lưu theo hash prompt trong [haiku-reports.json](../results/v2/llm/haiku-reports.json), nên bước kiểm tra chạy lại được y hệt dù bản thân Haiku không tất định ([scripts/llm_batches.py](../scripts/llm_batches.py)).

Hai thước đo:

- **Nghiêm (ALCE):** một câu có căn cứ khi các đoạn nó trích, ghép lại, hàm ý cả câu.
- **Theo mệnh đề:** tách câu thành mệnh đề. Mệnh đề nói về chính bằng chứng hay nhãn đánh giá ("so that claim is refuted", "two items say so") được tách riêng và đếm, không chấm. Mỗi mệnh đề sự kiện phải được hàm ý bởi các đoạn trích ghép lại, bởi một đoạn trích, hoặc bởi đoạn trích kèm tên nhà xuất bản ("According to X, …"), vì người viết được thấy tên nhà xuất bản.

| Chính sách | Haiku: câu/báo cáo | Haiku: recall nghiêm | Haiku: recall mệnh đề | Haiku: precision mệnh đề | Haiku: tỷ lệ mệnh đề không chấm | Trích xuất: recall nghiêm | Trích xuất: recall mệnh đề |
|---|---:|---:|---:|---:|---:|---:|---:|
| AMP-WM | 4,13 | 0,179 | 0,838 | 0,882 | 0,40 | 0,946 | 0,993 |
| Hybrid | 3,67 | 0,124 | 0,776 | 0,772 | 0,48 | 0,924 | 0,979 |
| Multiquery | 3,94 | 0,156 | 0,842 | 0,857 | 0,45 | 0,948 | 0,993 |
| STORM | 3,75 | 0,146 | 0,776 | 0,789 | 0,41 | 0,930 | 0,979 |
| GraphRAG-style | 3,73 | 0,122 | 0,802 | 0,833 | 0,47 | 0,918 | 1,000 |
| Confidence | 3,56 | 0,069 | 0,840 | 0,907 | 0,49 | 0,928 | 1,000 |

Nguồn: [Haiku](../results/v2/fixture-v2-test-synthesis-haiku/summary.md) · [trích xuất](../results/v2/fixture-v2-test-synthesis-extractive-v1/summary.md).

Đọc kết quả:

- **Thước đo nghiêm không dùng được cho văn bản sinh ra.** Recall 0,07–0,18 chủ yếu do ba nguyên nhân cơ học:
  - câu gán nguồn ("…, according to the Evening Courier") trong khi đoạn trích không chứa tên nguồn;
  - câu kết thúc bằng nhận xét về nhãn;
  - hai đoạn có số liệu khác nhau bị ghép lại và đọc thành mâu thuẫn.
- **Thước đo theo mệnh đề vẫn bảo thủ.** Tác giả kiểm tra tay 18 mệnh đề sự kiện bị loại, lấy từ 32 báo cáo. Chỉ 1 là lỗi thật của Haiku (một sự kiện không có trích dẫn). 17 là lỗi của bộ kiểm tra, chủ yếu khi một số liệu được gán cho hai nguồn cùng lúc. Đây là kiểm tra của chính tác giả, chưa phải chấm độc lập.
- **Không có khác biệt giữa các chính sách.** Recall mệnh đề của AMP-WM trừ từng baseline nằm trong khoảng −0,008 đến +0,062, và mọi CI95 bootstrap ghép cặp đều chứa 0.
- **Văn bản sinh ra có nhiều phần không kiểm chứng được hơn.** Khoảng 40–49% mệnh đề của Haiku là nhận xét về bằng chứng hoặc nhãn, gần như không có ở bộ trích xuất. Đây là phần không kiểm chứng được bằng đoạn nguồn, nên cần người chấm.
- **Người viết thấy được lỗi của hệ thống.** Agent viết một lô tự ghi nhận vài trường hợp nhãn đánh giá không khớp với chính bằng chứng được cung cấp (ví dụ mệnh đề bị đánh *refuted* nhưng không có đoạn nào phản bác). Chưa kiểm tra những trường hợp này có trùng với lỗi mệnh đề phủ định trong mục *Kiểm toán lỗi* hay không.

## FEVER

Lát dev 300 claim (100 SUPPORTS, 100 REFUTES, 100 NOT ENOUGH INFO) có trang bằng chứng nằm trong 6 shard Wikipedia chọn theo seed, cộng 20 trang nhiễu BM25 mỗi claim: 3.769 trang ([manifest](../results/v2/fever300/manifest.json)). Claim NEI được chọn khi có trang trùng tên chủ đề, nên hệ thống luôn tìm thấy tài liệu liên quan nhưng không đủ để kết luận. Ngân sách 4 lượt, 8 trang ([configs/fever.json](../configs/fever.json)). Đây là phân tích thứ cấp, không có giả thuyết ([comparison.md](../results/v2/fever300/comparison.md)).

| Chính sách | Verdict đúng | Macro-F1 | FEVER score | Recall@10 | Lượt tìm | Trang thừa |
|---|---:|---:|---:|---:|---:|---:|
| AMP-WM | 0,520 | 0,316 | 0,413 | 0,917 | 1,69 | **1,26** |
| Hybrid | 0,513 | 0,320 | 0,380 | 0,961 | 4,00 | 3,60 |
| Multiquery | 0,490 | 0,301 | 0,357 | 0,968 | 4,00 | 3,62 |
| STORM | 0,487 | 0,303 | 0,363 | **0,977** | 4,00 | 3,51 |
| GraphRAG-style | 0,503 | 0,313 | 0,380 | 0,962 | 4,00 | 3,55 |
| Confidence | **0,553** | **0,338** | **0,457** | 0,925 | 1,79 | 1,29 |

Macro-F1 tính trên nhãn trạng thái (năm lớp) nên thấp hơn accuracy ba lớp. AMP-WM có FEVER score cao hơn multiquery (+0,057, p Holm = 0,016) và STORM (+0,050, p Holm = 0,018), nhưng thấp hơn confidence-gated (−0,043, p Holm = 0,018). Trên mọi chính sách, đọc nhiều trang hơn làm kết quả xấu đi: recall@10 tăng nhưng verdict giảm.

Nguyên nhân nằm ở bộ stance, không ở truy xuất. Ma trận nhầm lẫn của AMP-WM:

| Gold \ dự đoán | supported | refuted | disputed | qualified | insufficient |
|---|---:|---:|---:|---:|---:|
| SUPPORTS | 48 | 12 | 31 | 3 | 6 |
| REFUTES | 4 | 85 | 3 | 1 | 7 |
| NOT ENOUGH INFO | 10 | 65 | 2 | 0 | 23 |

65/100 claim NEI bị kết luận *refuted* và 31/100 claim đúng bị kết luận *disputed*: DeBERTa gán *mâu thuẫn* cho câu Wikipedia cùng tên hoặc cùng chủ đề nhưng nói về sự việc khác. Ví dụ, claim "George Harrison's first marriage started in 1966" có câu ủng hộ đúng (độ tin 0,93), nhưng bị câu về một cầu thủ cricket cùng tên thế kỷ 18 "phản bác" với độ tin 0,89, nên thành *disputed*. Hybrid cho kết quả gần như giống hệt, nên đây là giới hạn chung của cấu hình stance hiện tại. Cách sửa được chọn trên một tập tune riêng và báo cáo ở mục [Vòng cải thiện v0.3](#vòng-cải-thiện-v03-thăm-dò).

## AVeriTeC

Lát dev 100 claim, mỗi nhãn 25 (Supported, Refuted, Not Enough Evidence, Conflicting Evidence/Cherrypicking). Mỗi claim giữ 30 trang xếp đầu theo BM25 trong kho tri thức chính thức của nó; trang của mọi claim gộp thành một kho chung. Hai thiết lập:
- **gold:** giữ các trang kho đánh dấu *gold*; 2.931 trang, 76% claim có URL bằng chứng gold trong kho.
- **open:** bỏ các trang *gold*; 2.845 trang, còn 10%.

Đã đọc 2,57 GB bằng range read từ kho 11,5 GB ([manifest gold](../results/v2/averitec100-gold/manifest.json) · [manifest open](../results/v2/averitec100-open/manifest.json)). Ngân sách giống FEVER. Phân tích thứ cấp, không có giả thuyết.

| Chính sách | Gold: verdict đúng | Gold: macro-F1 | Gold: recall@10 | Open: verdict đúng | Open: recall@10 | Trang đọc | Trang thừa |
|---|---:|---:|---:|---:|---:|---:|---:|
| AMP-WM | 0,300 | 0,236 | 0,069 | 0,280 | 0,019 | **3,95** | **2,44** |
| Hybrid | 0,280 | 0,215 | 0,108 | 0,290 | 0,027 | 7,80 | 5,87 |
| Multiquery | **0,330** | 0,251 | 0,128 | **0,330** | 0,027 | 7,78 | 5,86 |
| STORM | **0,330** | **0,254** | **0,144** | 0,320 | 0,022 | 7,79 | 5,90 |
| GraphRAG-style | 0,290 | 0,223 | 0,113 | 0,290 | 0,027 | 7,79 | 5,88 |
| Confidence | 0,280 | 0,217 | 0,093 | 0,280 | 0,022 | 5,03 | 3,72 |

Nguồn: [gold](../results/v2/averitec100-gold/comparison.md) · [open](../results/v2/averitec100-open/comparison.md).

Đọc kết quả:

- **Mọi chính sách gần mức ngẫu nhiên.** Với bốn nhãn cân bằng, đoán ngẫu nhiên đạt 0,25; các chính sách đạt 0,28–0,33. Không có khác biệt verdict nào có ý nghĩa sau hiệu chỉnh Holm.
- **AMP-WM đọc ít hơn và tìm thấy ít bằng chứng gold hơn.** AMP-WM đọc một nửa số trang so với các baseline 4 lượt. Recall@10 trong thiết lập gold thấp hơn multiquery (−0,059, p Holm = 0,036) và STORM (−0,075, p Holm = 0,036).
- **Bỏ trang gold gần như không đổi verdict.** Ma trận nhầm lẫn của AMP-WM giữa hai thiết lập chỉ khác ở 3 claim *Conflicting*. 76% claim có trang gold trong kho, nhưng các chính sách hiếm khi đưa trang đó vào 10 kết quả đầu. Ban đầu điều này được đọc là nút thắt nằm ở truy xuất. [Chẩn đoán trên tập tune](#chẩn-đoán-averitec-trên-tập-tune-thăm-dò) bác bỏ cách đọc đó: ngay cả khi có bằng chứng gold, verdict cũng không tăng.
- **Lỗi lặp lại mẫu của FEVER.** Claim *Not Enough Evidence* và *Conflicting* thường bị kết luận *supported* hoặc *refuted*, còn *refuted* thường bị kết luận *insufficient* (11/25 với AMP-WM).
- **Chưa so được với kết quả công bố.** Điểm chính thức của AVeriTeC yêu cầu sinh cặp câu hỏi–trả lời làm bằng chứng. Ở đây chỉ chấm nhãn.

## Vòng cải thiện v0.3 (thăm dò)

Vòng này tìm nguyên nhân điểm thấp trên benchmark thật và sửa các thành phần dùng chung cho mọi chính sách. Đây là phân tích thăm dò sau khi đã có toàn bộ kết quả v0.2 ([sai lệch 10](PREREGISTRATION.md#deviations-after-freezing)); kết quả tiền đăng ký ở trên giữ nguyên.

**Tập tune riêng.** 150 claim FEVER dev (50 mỗi nhãn, seed 23), dựng từ cùng 6 shard đã tải, không trùng claim nào với 300 claim đánh giá (`fetch_benchmarks.py fever --reuse runs/benchmarks/fever300/manifest.json`; [manifest](../results/v2/fever-tune150-rules/manifest.json)). Mọi quyết định trong vòng này chỉ dựa trên tập này và tập dev của fixture.

**Phân rã lỗi của AMP-WM trên tập tune (v0.2, verdict đúng 0,527).**
- Truy xuất gần như không phải vấn đề: chỉ 5/100 claim có nhãn không lấy được trang gold.
- 24/50 claim *SUPPORTS* bị kết luận *disputed*, dù 18 trong số đó đã có câu gold được gán đúng *supports*. Câu "phản bác" đến từ trang về thực thể khác: Kate Walsh (presenter) phản bác vai diễn của Kate Walsh (actress); "He was nominated for an Emmy" trên trang Gary Kordan phản bác claim về Vincent D'Onofrio.
- 27/50 claim *NOT ENOUGH INFO* bị kết luận *refuted*, phần lớn từ câu cùng chủ thể mà DeBERTa (chỉ huấn luyện trên MNLI) coi là mâu thuẫn.

**Hai luật mới** (trong `ampwm/graph.py`, mặc định tắt, bật trong `configs/*-v3.json` cho mọi chính sách):
- *Subject gate:* câu phản bác chỉ được tính khi tiêu đề trang của nó được claim nhắc tới, hoặc câu cùng tiêu đề chứa đủ mọi từ trong tên mà claim mở đầu (`language.subject`). Nếu không, câu bị hạ thành *ambiguous*.
- *Namesake rule:* bỏ phản bác từ trang trùng tên với một trang ủng hộ mạnh claim, ví dụ Kate Walsh (presenter) so với Kate Walsh (actress). Entailment chọn đúng nghĩa của tên; mâu thuẫn giữa hai nghĩa khác nhau là nhiễu.

Không ngưỡng nào được chỉnh. Thử chuẩn hóa ký hiệu Penn-Treebank (`-LRB-`) cho đầu vào NLI: không cải thiện, đã bỏ. Bản đầu của gate làm đổi 3 claim fixture mở đầu bằng mệnh đề ("After the Kingsmere libraries began, …"); sau khi coi các claim đó là không có chủ thể, kết quả fixture dev giống hệt khi không có luật.

**Kết quả đánh giá với cấu hình khóa.** Paired bootstrap trên cùng claim, v0.3 trừ v0.2:

| Chính sách | FEVER: verdict v0.2 → v0.3 | FEVER score v0.2 → v0.3 | AVeriTeC gold: verdict | AVeriTeC open: verdict | Fixture test: grounded |
|---|---:|---:|---:|---:|---:|
| AMP-WM | 0,520 → **0,613** | 0,413 → **0,523** | 0,300 → 0,270 | 0,280 → 0,250 | 0,828 → 0,828 |
| Hybrid | 0,513 → 0,620 | 0,380 → 0,507 | 0,280 → 0,250 | 0,290 → 0,250 | 0,734 → 0,734 |
| Multiquery | 0,490 → 0,623 | 0,357 → 0,510 | 0,330 → 0,270 | 0,330 → 0,260 | 0,790 → 0,790 |
| STORM | 0,487 → 0,607 | 0,363 → 0,500 | 0,330 → 0,270 | 0,320 → 0,260 | 0,827 → 0,827 |
| GraphRAG-style | 0,503 → 0,620 | 0,380 → 0,513 | 0,290 → 0,250 | 0,290 → 0,250 | 0,766 → 0,766 |
| Confidence | 0,553 → **0,643** | 0,457 → **0,550** | 0,280 → 0,280 | 0,280 → 0,250 | 0,768 → 0,772 |

Nguồn: [FEVER v0.3](../results/v2/fever300-v3/comparison.md) · [AVeriTeC gold v0.3](../results/v2/averitec100-gold-v3/comparison.md) · [AVeriTeC open v0.3](../results/v2/averitec100-open-v3/comparison.md) · [fixture test v0.3](../results/v2/fixture-v3-test/comparison.md).

- **FEVER tăng có ý nghĩa ở mọi chính sách:** verdict +0,09 đến +0,13 và FEVER score +0,09 đến +0,15. Mọi CI95 đều trên 0, p < 0,001.
- **Ma trận nhầm lẫn của AMP-WM thay đổi đúng chỗ đã chẩn đoán.**
  - *SUPPORTS* đúng tăng từ 48 lên 68, *disputed* giảm từ 31 xuống 11.
  - *NEI* bị *refuted* giảm từ 65 xuống 56, *insufficient* đúng tăng từ 23 lên 34.
  - *REFUTES* đúng giảm nhẹ từ 85 xuống 82.
- **So sánh giữa các chính sách trên FEVER v0.3:**
  - AMP-WM không còn hơn multiquery và STORM (chênh lệch FEVER score +0,013 và +0,023, không có ý nghĩa).
  - AMP-WM vẫn kém confidence-gated (verdict −0,030, p Holm = 0,22).
  - Ưu thế ở v0.2 đến từ việc đọc ít trang nên ít gặp câu phản bác nhiễu. Khi luật dùng chung đã lọc nhiễu, ưu thế đó biến mất.
- **AVeriTeC giảm nhẹ ở 5/6 chính sách** (−0,03 đến −0,07). Chỉ multiquery ở thiết lập open có p < 0,05 (−0,07, p = 0,038, chưa hiệu chỉnh). Ma trận nhầm lẫn cho thấy:
  - claim *Refuted* được kết luận đúng giảm từ 10 xuống 5;
  - kết luận *refuted* sai cũng giảm từ 16 xuống 9.

  Nguyên nhân là tên chủ thể trên claim thật khó trích:
  - Claim mở đầu bằng từ thường hoặc mô tả: "Rock musician Jon Bon Jovi…" cho chủ thể "Rock"; "Due to…"; "Masks…".
  - Bài viết chỉ gọi họ: claim nói "President Trump", câu nói "Trump has…".

  Luật được thiết kế và chọn trên Wikipedia nên không chuyển tốt sang trang web thật.
- **Fixture không đổi:** câu trong fixture hầu như không phản bác từ trang về thực thể khác.

**Phân tích hậu kiểm (không dùng để kết luận).** Mô phỏng lại verdict trên các cạnh stance đã lưu của AMP-WM v0.2:
- Biến thể nới lỏng "chỉ cần từ cuối của tên chủ thể xuất hiện" giữ được AVeriTeC ở mức v0.2: gold 0,300, open 0,270.
- Đổi lại, nó mất 0,02 trên tập tune FEVER (0,647 so với 0,667).

Biến thể này được chọn sau khi đã thấy AVeriTeC, nên không được báo cáo như kết quả đánh giá.

**Còn lại sau v0.3.** 56/100 claim NEI của FEVER vẫn bị kết luận *refuted*. Đó là giới hạn của mô hình NLI chỉ huấn luyện trên MNLI. Bước tiếp theo hợp lý:
- thay mô hình stance bằng checkpoint huấn luyện thêm trên FEVER-NLI (dựng từ tập train của FEVER, nên chấm trên dev vẫn hợp lệ). Bước này đã làm ở [vòng v0.4](#vòng-cải-thiện-v04-thăm-dò);
- để chỉnh luật cho web, dựng một tập tune AVeriTeC từ split train.

## Vòng cải thiện v0.4 (thăm dò)

Vòng này thay mô hình NLI dùng chung, giữ nguyên mọi thứ khác ([sai lệch 11](PREREGISTRATION.md#deviations-after-freezing)).

**Mô hình.** `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli`, ghim theo commit trong [configs/models.json](../configs/models.json). Mô hình được huấn luyện trên MultiNLI, FEVER-NLI và ANLI. FEVER-NLI dựng từ split train của FEVER, còn ở đây chỉ chấm claim dev, nên không có rò rỉ nhãn trực tiếp. Mô hình có cùng kiến trúc và kích thước với checkpoint cũ (DeBERTa-v3-base). Thứ tự nhãn được đọc từ cấu hình của mô hình, không giả định.

**Đánh giá NLI độc lập** trên 611 cặp test của fixture ([nli_eval_fever.json](../results/v2/nli_eval_fever.json)). Nhiệt độ chọn bằng NLL trên cặp dev là T = 1,0.

| Bộ suy luận | Accuracy | Macro-F1 | F1 phản bác | ECE | Lỗi tự tin ≥ 0,9 | Cặp trung lập bị gán *phản bác* |
|---|---:|---:|---:|---:|---:|---:|
| DeBERTa-v3 MNLI, T = 2 (v0.2, v0.3) | 0,951 | 0,941 | 0,829 | 0,035 | 12 | 24/330 |
| DeBERTa-v3 MNLI+FEVER+ANLI, T = 1 (v0.4) | **0,975** | **0,964** | **0,921** | **0,013** | **7** | **10/330** |

**Chọn cấu hình trên tập tune FEVER** (150 claim, không dùng tập đánh giá). Kết quả của AMP-WM:

| Cấu hình | Verdict đúng | FEVER score |
|---|---:|---:|
| MNLI, không luật (v0.2) | 0,527 | 0,413 |
| MNLI + luật (v0.3) | 0,653 | 0,540 |
| FEVER-NLI, không luật | 0,753 | 0,667 |
| FEVER-NLI + luật (v0.4) | **0,787** | **0,707** |

Hai thay đổi cộng dồn được, nên cấu hình khóa là mô hình mới cộng hai luật v0.3. Chạy không luật được báo cáo như ablation.

**Kết quả đánh giá với cấu hình khóa.**

FEVER, 300 claim dev:

| Chính sách | Verdict đúng v0.2 → v0.3 → v0.4 | FEVER score v0.2 → v0.3 → v0.4 | Trang đọc v0.4 | Trang thừa v0.4 |
|---|---:|---:|---:|---:|
| AMP-WM | 0,520 → 0,613 → **0,740** | 0,413 → 0,523 → **0,670** | **2,94** | **1,79** |
| Hybrid | 0,513 → 0,620 → 0,727 | 0,380 → 0,507 → 0,637 | 5,75 | 4,38 |
| Multiquery | 0,490 → 0,623 → 0,720 | 0,357 → 0,510 → 0,640 | 5,79 | 4,40 |
| STORM | 0,487 → 0,607 → 0,720 | 0,363 → 0,500 → 0,643 | 5,65 | 4,27 |
| GraphRAG-style | 0,503 → 0,620 → 0,717 | 0,380 → 0,513 → 0,640 | 5,71 | 4,35 |
| Confidence | 0,553 → 0,643 → 0,737 | 0,457 → 0,550 → 0,663 | 3,31 | 2,29 |

AVeriTeC (100 claim dev) và fixture test:

| Chính sách | AVeriTeC gold: verdict v0.2 → v0.3 → v0.4 | AVeriTeC open: verdict v0.2 → v0.3 → v0.4 | Fixture: độ phủ góc nhìn v0.3 → v0.4 | Fixture: grounded v0.3 → v0.4 |
|---|---:|---:|---:|---:|
| AMP-WM | 0,300 → 0,270 → 0,280 | 0,280 → 0,250 → 0,280 | 0,560 → 0,623 | 0,828 → 0,804 |
| Hybrid | 0,280 → 0,250 → 0,270 | 0,290 → 0,250 → 0,260 | 0,456 → 0,508 | 0,734 → 0,755 |
| Multiquery | 0,330 → 0,270 → 0,280 | 0,330 → 0,260 → 0,260 | 0,579 → 0,631 | 0,790 → 0,784 |
| STORM | 0,330 → 0,270 → 0,270 | 0,320 → 0,260 → 0,260 | 0,506 → 0,552 | 0,827 → 0,803 |
| GraphRAG-style | 0,290 → 0,250 → 0,270 | 0,290 → 0,250 → 0,270 | 0,425 → 0,450 | 0,766 → 0,753 |
| Confidence | 0,280 → 0,280 → 0,300 | 0,280 → 0,250 → 0,280 | 0,317 → 0,325 | 0,772 → 0,782 |

Ablation 2 × 2 của AMP-WM trên tập đánh giá:

| Cấu hình (AMP-WM) | FEVER: verdict đúng | FEVER score | AVeriTeC gold | AVeriTeC open |
|---|---:|---:|---:|---:|
| MNLI, không luật (v0.2) | 0,520 | 0,413 | **0,300** | 0,280 |
| MNLI + luật (v0.3) | 0,613 | 0,523 | 0,270 | 0,250 |
| FEVER-NLI, không luật | 0,670 | 0,587 | 0,290 | **0,290** |
| FEVER-NLI + luật (v0.4) | **0,740** | **0,670** | 0,280 | 0,280 |

Nguồn: [FEVER v0.4](../results/v2/fever300-v4/comparison.md) · [FEVER không luật](../results/v2/fever300-v4-norules/comparison.md) · [AVeriTeC gold v0.4](../results/v2/averitec100-gold-v4/comparison.md) · [AVeriTeC open v0.4](../results/v2/averitec100-open-v4/comparison.md) · [AVeriTeC không luật: gold](../results/v2/averitec100-gold-v4-norules/comparison.md), [open](../results/v2/averitec100-open-v4-norules/comparison.md) · [fixture test v0.4](../results/v2/fixture-v4-test/comparison.md) · [kiểm định ghép cặp](../results/v2/stats_v4.json).

- **FEVER tăng có ý nghĩa ở mọi chính sách.**
  - So với v0.3: verdict +0,09 đến +0,13, FEVER score +0,11 đến +0,15.
  - So với v0.2: verdict +0,18 đến +0,23, FEVER score +0,21 đến +0,28.
  - Mọi CI95 đều trên 0, p < 0,001.
- **Mô hình mới và luật v0.3 bổ sung cho nhau.** Khi đã dùng mô hình mới, bật luật vẫn tăng verdict +0,06 đến +0,08 trên FEVER ở cả sáu chính sách (p < 0,001). Hai thay đổi sửa hai nguồn lỗi khác nhau:
  - mô hình mới bớt coi câu cùng chủ đề là mâu thuẫn;
  - luật bỏ câu phản bác từ trang về thực thể khác.
- **Ma trận nhầm lẫn FEVER của AMP-WM** (gold × dự đoán, theo thứ tự supported / refuted / disputed / qualified / insufficient):

  | Gold | v0.2 | v0.3 | v0.4 |
  |---|---|---|---|
  | SUPPORTS | 48 / 12 / 31 / 3 / 6 | 68 / 10 / 11 / 3 / 8 | **85** / 3 / 0 / 4 / 8 |
  | REFUTES | 4 / **85** / 3 / 1 / 7 | 6 / 82 / 2 / 1 / 9 | 7 / 77 / 1 / 1 / 14 |
  | NOT ENOUGH INFO | 10 / 65 / 2 / 0 / 23 | 10 / 56 / 0 / 0 / 34 | 12 / 28 / 0 / 0 / **60** |

  Claim NEI bị kết luận *refuted* giảm từ 65 xuống 28, và *disputed* giả biến mất. Đổi lại, claim *REFUTES* được kết luận đúng giảm từ 85 xuống 77, và số claim *REFUTES* bị kết luận *insufficient* tăng từ 7 lên 14: mô hình mới thận trọng hơn với mâu thuẫn.
- **So sánh giữa các chính sách trên FEVER v0.4.**
  - AMP-WM có điểm cao nhất (verdict 0,740, FEVER score 0,670), nhưng không khác biệt nào có ý nghĩa.
  - So với từng baseline, verdict cao hơn +0,003 đến +0,023 (p Holm ≥ 0,94) và FEVER score cao hơn +0,007 đến +0,033 (p Holm ≥ 0,42).
  - Confidence-gated gần như bằng AMP-WM (0,737 / 0,663).
  - Ưu thế đo được của AMP-WM là chi phí: đọc 2,94 trang so với 5,65–5,79 của các baseline 4 lượt, và trang thừa 1,79 so với 4,27–4,40.
- **AVeriTeC không cải thiện.**
  - Mọi chính sách vẫn ở 0,26–0,30, gần mức ngẫu nhiên 0,25.
  - So với v0.2, thay đổi từ −0,07 đến +0,02; không thay đổi nào có ý nghĩa.
  - Với mô hình mới, bật luật làm verdict giảm 0,01–0,05 (không có ý nghĩa, p nhỏ nhất 0,125). Luật v0.3 vẫn không chuyển được sang trang web thật, như đã thấy ở v0.3.
  - Nút thắt vẫn là truy xuất (recall@10 0,08–0,14 ở thiết lập gold) chứ không phải stance. Đổi mô hình NLI không giải quyết được điều đó.
- **Fixture test thay đổi lẫn lộn, không có ý nghĩa với AMP-WM.**
  - Độ phủ góc nhìn: +0,062 (CI95 [+0,017; +0,121], p = 0,063).
  - Grounded accuracy: −0,024 (p = 0,46).
  - Tỷ lệ kết luận thiếu căn cứ: +0,026 (p = 0,44).

  Với mô hình mới, H1 và H2 vẫn không đạt. Độ phủ của AMP-WM thấp hơn multiquery 0,008. Tỷ lệ thiếu căn cứ là 0,154, so với 0,130 của STORM. Grounded accuracy của AMP-WM vẫn cao nhất nhưng ngang STORM (0,804 so với 0,803). Kết quả tiền đăng ký vẫn là kết quả với mô hình v0.2.
- **Không so được với bảng xếp hạng FEVER.** Kho ở đây có 3.769 trang, không phải toàn bộ Wikipedia. Claim NEI được chọn sao cho luôn có trang cùng tên, nên điểm này không đặt cạnh kết quả công bố được.

**Còn lại sau v0.4.**
- Trên FEVER, 28/100 claim NEI vẫn bị kết luận *refuted* và 14/100 claim *REFUTES* bị kết luận *insufficient*. Muốn sửa tiếp cần chỉnh ngưỡng stance, và việc chỉnh đó phải làm trên tập tune.
- Trên AVeriTeC, giả thuyết ban đầu là truy xuất. [Chẩn đoán trên tập tune](#chẩn-đoán-averitec-trên-tập-tune-thăm-dò) cho thấy giả thuyết này sai.

## Chẩn đoán AVeriTeC trên tập tune (thăm dò)

Câu hỏi của vòng này: verdict AVeriTeC thấp là do không tìm được bằng chứng, hay do bước kết luận từ bằng chứng? Mọi phân tích chỉ chạy trên một tập tune; 100 claim dev chưa được chạy lại với bất kỳ thay đổi nào ([sai lệch 12](PREREGISTRATION.md#deviations-after-freezing)).

**Tập tune.**
- 100 claim từ split train (25 mỗi nhãn, seed 29), dựng theo đúng công thức của lát dev (`fetch_benchmarks.py averitec --split train`).
- Đọc 2,41 GB bằng range read từ `train_0_999.zip`, giữ lại 43 MB.
- Thiết lập gold có 3.028 trang, 63% claim có URL bằng chứng gold trong kho (dev: 76%). Thiết lập open có 2.947 trang.
- Manifest: [gold](../results/v2/averitec-tune100-gold/manifest.json) · [open](../results/v2/averitec-tune100-open/manifest.json). Script: [averitec_diagnosis.py](../scripts/averitec_diagnosis.py). Kết quả: [results/v2/averitec-tune-diagnosis/](../results/v2/averitec-tune-diagnosis/).

**Truy xuất trang gold** (63 claim có trang gold trong kho; xếp hạng trang gold tốt nhất khi truy vấn bằng chính claim trên toàn kho):

| Xếp hạng | Top 1 | Top 2 | Top 5 | Top 10 | Top 30 | Top 100 |
|---|---:|---:|---:|---:|---:|---:|
| BM25 + dense (như hệ thống) | 4 | 5 | 11 | 25 | 42 | 50 |
| Chỉ BM25 | 3 | 6 | 11 | 20 | 42 | 49 |
| Chỉ dense | 2 | 4 | 9 | 25 | 39 | 49 |

- Trang gold thường xếp thấp. Ở 13/63 claim, nó nằm ngoài top 100.
- Cổng thực thể dùng chung loại mọi trang gold ở 12/63 claim. Nguyên nhân là trích tên sai ("In Nigeria", "No Covid-19", "Central") hoặc trang gold không nhắc tên trong claim: claim về Peter Navarro có bằng chứng là trang về hydroxychloroquine. Cổng chủ đề loại thêm 3 claim.
- Chỉ 8/120 trang gold là trang lỗi (Perma.cc, Wayback, thông báo cookie), theo một mẫu chuỗi đơn giản.

**Verdict đúng trên tập tune** (thiết lập gold, mô hình v0.4):

| Cấu hình | AMP-WM | Hybrid | Multiquery | STORM | GraphRAG-style | Confidence |
|---|---:|---:|---:|---:|---:|---:|
| Có luật v0.3 (cấu hình v0.4) | 0,340 | 0,320 | 0,350 | 0,340 | 0,340 | 0,370 |
| Có luật, bỏ cổng thực thể, ngưỡng chủ đề 0,3 | 0,330 | 0,320 | 0,360 | 0,320 | 0,330 | 0,360 |
| **Không luật** | 0,330 | **0,410** | **0,410** | **0,410** | **0,420** | **0,420** |
| Không luật, kho chỉ gồm trang gold (oracle) | 0,320 | 0,300 | — | — | — | 0,310 |
| Không luật, kho chỉ gồm cặp hỏi–đáp gold (oracle) | 0,300 | 0,330 | — | — | — | 0,330 |

Nguồn: [có luật](../results/v2/averitec-tune100-gold-v4/comparison.md) · [bỏ cổng](../results/v2/averitec-tune100-gold-nogate/comparison.md) · [không luật](../results/v2/averitec-tune100-gold-v4-norules/comparison.md) · [oracle trang](../results/v2/averitec-tune100-oracle-pages/comparison.md) · [oracle hỏi–đáp](../results/v2/averitec-tune100-oracle-qa/comparison.md).

Đọc kết quả:

- **Bỏ cổng thực thể không cải thiện verdict.** Đọc được trang gold cũng không giúp nhiều: trong các claim mà chính sách đã đọc trang gold, verdict đúng chỉ đạt 0,35–0,45.
- **Bằng chứng hoàn hảo cũng không nâng verdict.** Khi kho chỉ gồm trang gold, hoặc chỉ gồm các cặp hỏi–đáp do người chú thích viết, verdict vẫn chỉ đạt 0,30–0,33.
- **Trần của NLI trên bằng chứng gold.** Cho mô hình đọc thẳng các cặp hỏi–đáp gold, không qua truy xuất:
  - ghép mọi cặp của một claim thành một premise: verdict đúng 0,40, và không bao giờ ra *Conflicting*;
  - xét từng cặp rồi lấy max: 0,35.

  13/25 claim *Supported* vẫn bị xem là trung lập. Mỗi câu trả lời chỉ chứa một mảnh của lập luận, ví dụ "November 2016", nên không câu nào tự hàm ý cả claim. Nhãn *Conflicting/Cherrypicking* đòi hỏi đánh giá claim có gây hiểu lầm hay không, điều mà NLI theo cặp không mô hình hóa ([qa_nli.json](../results/v2/averitec-tune-diagnosis/qa_nli.json)).
- **Ghép các đoạn hệ thống đã đọc thành một premise cũng không giúp.** Verdict đạt 0,29–0,40, không cao hơn verdict của chính các chính sách ([concat.json](../results/v2/averitec-tune-diagnosis/concat.json)).

**Kết luận.** Trên AVeriTeC, nút thắt là bước kết luận chứ không phải truy xuất. Bộ stance so claim với từng câu nên không ghép được bằng chứng nhiều bước. Vì vậy không thay đổi truy xuất nào được chạy trên dev.

**Một lựa chọn cấu hình.** Trên tập tune, luật v0.3 làm giảm verdict ở 5/6 chính sách:
- trung bình −0,057;
- hybrid −0,09 (p = 0,004), GraphRAG-style −0,08 (p = 0,007), STORM −0,07 (p = 0,036);
- AMP-WM +0,01 (không có ý nghĩa).

Cấu hình AVeriTeC vì thế bỏ luật (`configs/averitec.json` với mô hình v0.4). Kết quả dev của cấu hình này là ablation không luật ở mục v0.4: 0,29–0,31 ở cả gold và open. Số dev đó đã được xem trước khi chọn, nên không phải đánh giá mù.

**Bước tiếp theo, nếu muốn nâng AVeriTeC.** Cần một bộ kết luận đọc được nhiều mẩu bằng chứng cùng lúc. Có hai hướng:
- bộ phân loại veracity huấn luyện trên split train, như baseline chính thức;
- LLM chấm nhãn từ bằng chứng đã truy xuất.

Cả hai đều nằm ngoài thiết kế hiện tại, vốn chỉ dùng NLI cục bộ.

## Kiểm toán lỗi

- **Mệnh đề phủ định bị tách riêng.** Câu như "The audit found no increase in X that could be attributed to Y" được trích thành một mệnh đề mới thay vì thành cạnh phản bác của "Y increased X". Kết quả là mệnh đề gold *disputed* bị báo thành *qualified* hoặc *refuted*. Dạng này chiếm 12/16 lỗi mệnh đề của AMP-WM trong task nghiên cứu (8 lỗi thiếu căn cứ và 8 lỗi trạng thái), nên nhiều khả năng là phần lớn khoảng cách với STORM ở H2.
- **Mệnh đề trùng lặp.** Cùng một kết quả diễn đạt khác nhau ("decrease in child hunger" và "child hunger fell") không đạt ngưỡng gộp cosine 0,9 nên xuất hiện hai lần trong báo cáo.
- **Dừng quá sớm.** AMP-WM dùng trung bình 2,83/4 lượt; ablation bỏ luật dừng tốt hơn trên mọi chỉ số chất lượng.
- **Phản bác giả của NLI.** Trên FEVER, câu Wikipedia về thực thể cùng tên hoặc cùng chủ đề nhưng nói về sự việc khác bị gán *phản bác*, khiến mệnh đề đúng chuyển thành *disputed* (31/100) và claim NEI thành *refuted* (65/100). Cùng hiện tượng xuất hiện trong đánh giá NLI ở trên (24/330 cặp trung lập). Luật v0.3 và mô hình v0.4 giảm lỗi này xuống còn 0/100 *disputed* và 28/100 *refuted*.
- **Trang điều hướng.** Bản chạy lại snapshot Python Docs đọc mục lục của trang thay vì nội dung. Đã sửa bằng cách giảm trọng số đoạn chỉ gồm dòng tiêu đề (sai lệch 3 trong [PREREGISTRATION.md](PREREGISTRATION.md#deviations-after-freezing); không ảnh hưởng fixture).

## Giới hạn

- Fixture v2 là dữ liệu tổng hợp có cấu trúc câu đều đặn. Nó phân biệt được các chính sách (hybrid chỉ đạt 0,456 độ phủ) nhưng không thay cho benchmark thật.
- Trên hai benchmark thật (FEVER, AVeriTeC), mọi chính sách bị giới hạn bởi bộ stance và truy xuất dùng chung; khác biệt giữa chính sách nhỏ hơn nhiều so với khoảng cách tới kết quả tốt. Luật v0.3 tăng FEVER nhưng được chọn trên Wikipedia và làm AVeriTeC giảm, nên đã tắt cho AVeriTeC. AVeriTeC chỉ chấm nhãn, không chấm bằng chứng hỏi–đáp như thang chính thức.
- Trên AVeriTeC, NLI theo cặp câu đặt trần khoảng 0,40 verdict đúng ngay cả với bằng chứng gold. Benchmark này vì thế chưa phân biệt được các chính sách truy xuất. Muốn so chúng ở đây cần một bộ kết luận khác.
- Mô hình stance v0.4 được huấn luyện có FEVER-NLI (split train), nên cải thiện trên FEVER dev một phần đến từ việc cùng miền Wikipedia. Mô hình không cải thiện AVeriTeC. Kết quả tiền đăng ký trên fixture vẫn dùng mô hình chỉ huấn luyện trên MNLI.
- DeepResearch Bench và chấm RACE/FACT không chạy (quyết định D5).
- Chưa có nhãn người. [Phiếu chấm mù](../results/v2/review/GUIDE.md) gồm 282 dòng từ sáu chính sách, cân bằng 45–49 dòng mỗi chính sách; khóa giải mù nằm ngoài thư mục kết quả.
- Báo cáo do Claude Haiku viết không tất định; kết quả kiểm tra dựa trên bản lưu trong `results/v2/llm/`. Bộ tổng hợp LLM chạy cục bộ (`LLMSynthesizer`) có mã nhưng chưa chạy.

## Tái lập

Lệnh cho từng bước nằm trong bảng *Thực nghiệm* của [README](../README.md). Mã, cấu hình, mô hình và dữ liệu được đóng băng bằng hash trong [PREREGISTRATION.md](PREREGISTRATION.md); các thay đổi sau khi đóng băng được liệt kê ở cuối tài liệu đó.
