# AMP-WM · Báo cáo triển khai và thực nghiệm

## Câu hỏi nghiên cứu

Đồ thị mệnh đề và nguồn gốc có giúp tìm thêm bằng chứng độc lập hoặc góc nhìn còn thiếu trong cùng ngân sách truy xuất hay không? Nguyên mẫu đã chạy khép kín từ câu hỏi đến báo cáo có trích dẫn. Các lần thử dưới đây kiểm tra tính khả thi và phát hiện lỗi. Bằng chứng hiện có chưa xác lập lợi thế chất lượng của AMP-WM trước baseline mạnh nhất.

## Phương pháp

Mỗi lượt tìm thêm đoạn văn vào snapshot đang khảo sát. Các đoạn có thể ủng hộ, phản bác, hạn định hoặc chưa đủ rõ cho một mệnh đề. Bộ điều khiển dùng các góc chưa được bao phủ, số nhóm nguồn gốc và cạnh bất đồng để chấm điểm các hành động. Chương trình lưu lựa chọn cùng các phương án cân nhắc. Mỗi kết luận giữ các cạnh bằng chứng và offset trong văn bản để kiểm tra độc lập.

Gói demo đánh giá chính gồm 24 trang hư cấu thuộc bốn chủ đề. Một chủ đề dành cho chọn hệ số, ba chủ đề riêng cho đánh giá. Các URL, quan hệ đăng lại và cạnh tham chiếu được biên soạn trong bộ dữ liệu. Bộ đánh giá chỉ mở gold sau khi hệ thống xuất kết luận. Tất cả baseline dùng cùng mô hình và ảnh chụp dữ liệu. Cấu hình gốc, năm baseline và bảy ablation chạy ba lần trên từng task, tổng cộng 117 lần chạy demo chính. Một fixture acceptance nhỏ riêng có hai task để kiểm tra trực tiếp hai ngưỡng mục tiêu; xem [kết quả acceptance](../results/acceptance/README.md). Các chi tiết về baseline thay thế, ngân sách và khoảng tin cậy có trong [quy trình](EXPERIMENTS.md).

## Kết quả đã đo

| Bộ dữ liệu | Phạm vi đã chạy | Kết quả AMP-WM |
|---|---|---|
| Fixture có rubric | 3 task đánh giá, 24 trang trong chỉ mục | Coverage 1,00; citation precision 1,00; stance F1 1,00. B1 cũng đạt các giá trị này. |
| FEVER dev | 7 claim, 401 trang Wikipedia, 6 chính sách × 3 lần | Verdict đúng 4/7, recall@10 1,00, micro stance edge F1 0,524. |
| AVeriTeC dev | Claim 133, 34 URL sau khử trùng, 6 chính sách × 3 lần | Recall URL@10 bằng 0. Hệ thống kết luận thiếu bằng chứng trong khi nhãn chính thức là Supported. |
| DeepResearch Bench | Đề 68 về autoscaling, 3 trang Kubernetes, 6 chính sách × 3 lần | Báo cáo có trích dẫn, một publisher, một nhóm nguồn và các đoạn đã đối chiếu offset. Chưa có điểm RACE/FACT hoặc điểm của người chấm. |
| BART-large-MNLI diagnostic | 7 claim FEVER, cấu hình chuẩn, một lần chạy | Precision cạnh 0,051; F1 cạnh 0,093; unsupported 0,714; trung bình 19 giây/task. Mô hình sinh cạnh phản bác sai cho đoạn ngoài chủ đề. Đã thêm bộ lọc overlap 0,08 và cần chạy lại đánh giá đầy đủ trước khi dùng kết quả này. |

Trên demo, khi bỏ mô hình phụ thuộc nguồn, độ chính xác phân cụm theo cặp giảm từ 1,00 xuống 0,80. Trong chủ đề Linden, ba URL dẫn về một báo cáo gốc, còn báo cáo kiểm chứng độc lập đưa bằng chứng trái chiều. Người đọc có thể lần theo cả bốn trích dẫn trong [ví dụ đầu ra](../results/demo-report.md).

Tăng trần tìm kiếm từ 1 lên 3 lượt trên fixture đưa coverage trung bình từ 0,667 lên 1,00 và stance F1 từ 0,502 lên 1,00. Nâng trần lên 5 không cải thiện hai số đo này. Ở trần 5, AMP-WM dùng trung bình 5 lượt trong khi B5 dùng 3. Latency trung bình AMP-WM khoảng 7 ms/task trên fixture, B1 khoảng 5 ms/task; cả hai có chi phí API bằng 0. Trên mẫu FEVER, hai giá trị tương ứng khoảng 97 và 71 ms. Đây là latency replay trên máy thử. Dữ liệu gốc lưu thời gian từng lượt chạy. [Đường chất lượng–ngân sách](../results/budget-curve.json) · [Bảng demo](../results/demo-comparison.md)

Hai tiêu chí nghiên cứu cần đọc riêng với acceptance fixture. Trên fixture đánh giá chính và các lát cắt benchmark, kết quả đã đo chưa xác nhận mức tăng coverage +10 điểm phần trăm hoặc mức giảm unsupported tương đối 15%; khi baseline có unsupported bằng 0, mức giảm tương đối không xác định. Acceptance fixture mới đạt +16,7 điểm coverage và giảm 100% unsupported trên hai task hư cấu được thiết kế để kiểm thử vòng lặp tìm góc thiếu và bằng chứng trái chiều. Đây là kiểm tra chức năng, không phải ước lượng hiệu quả ngoài dữ liệu tổng hợp. Các CI ghép cặp và số task có mẫu số hợp lệ nằm trong [demo](../results/demo-evaluation.json), [FEVER](../results/fever-slice.json), [AVeriTeC](../results/averitec-slice.json) và [DeepResearch Bench](../results/deepresearch-slice.json).

## Kiểm toán lỗi

- **Truy xuất được trang nhưng sai nghĩa.** Trên FEVER, claim 101985 dùng từ *minor*, còn câu gốc dùng *major*. Nhiều từ còn lại giống nhau khiến bộ luật đưa kết luận sai. Recall trang cao chưa giải quyết được vấn đề suy diễn.
- **Nguồn tham chiếu thiếu trong pool.** Mẫu AVeriTeC được tạo từ phần đầu kho dev và bỏ các bản ghi đánh dấu gold. Không hệ thống nào tìm thấy URL gold trong top 10 của lần thử. Một số trang dài còn vượt số token được phép nhận. Nhật ký lưu cả hit và trang được dùng để phân biệt các nguyên nhân.
- **Giới hạn về sự độc lập.** Ba tài liệu Kubernetes đến từ cùng publisher. Bộ trích xuất có thể đưa ra nhiều kết luận được dẫn nguồn mà vẫn thiếu kinh nghiệm vận hành từ các tổ chức sử dụng. Gộp theo publisher cũng có thể gộp nhầm hai khảo sát độc lập của cùng tổ chức. Attribution, URL, liên kết thường và quan hệ kế thừa vẫn được lưu riêng.
- **Chất lượng diễn đạt và liên quan ngữ cảnh.** Báo cáo dùng trích xuất câu và quy tắc tách mệnh đề tiếng Anh. Câu dài, phủ định có phạm vi hẹp, quan hệ nhân quả và câu hỏi đa ngôn ngữ cần kiểm tra chuyên sâu hơn. Chạy BART-large-MNLI trên 7 claim phát hiện các dự đoán phản bác sai từ đoạn ngoài chủ đề. Bộ NLI hiện yêu cầu overlap từ vựng tối thiểu 0,08 trước khi gắn stance. Kết quả diagnostic trước bộ lọc được giữ ở [diagnostic trước bộ lọc](../results/neural-unfiltered-diagnostic.json); lần xác minh sau khi sửa chỉ là smoke test, chưa thay cho đánh giá mô hình có đối chứng. Các bảng so sánh chính dùng backend lexical chung cho mọi chính sách.

## Khả năng tái lập và phần cần người chấm

Đã đọc toàn bộ tệp phát hành dùng để kiểm tra định dạng (19.998 FEVER dev, 500 AVeriTeC dev, 100 DeepResearch Bench prompts). Chỉ các mẫu ghi trong bảng được dùng để chạy so sánh. Cả 7 claim FEVER trong lát cắt có chung bài *Cordilleran Ice Sheet*, vì vậy chúng ít đa dạng hơn 7 chủ đề độc lập. Bộ công cụ chạy trong bộ nhớ và có thể dùng các shard riêng của kho lớn. Bản thử nghiệm chưa đo khả năng phục vụ toàn bộ Wikipedia trong một chỉ mục đơn.

Dự án cung cấp 60 đề pilot và công cụ xuất phiếu chấm mù, tính Cohen’s κ và hợp nhất nhãn sau phân xử. Việc duyệt rubric và chấm độc lập của con người vẫn đang chờ thực hiện. Không dùng automated judge trong các số đo công bố ở đây.

| Yêu cầu của đề xuất | Bằng chứng bàn giao |
|---|---|
| P1 – tác vụ, đạo đức và benchmark | README, quy trình thực nghiệm, manifest quyền truy cập, 60 đề pilot và hash tệp công khai |
| P2 – thu nhận và provenance | Hai adapter online, replay offline, cache theo phiên bản, giới hạn HTTP và test robots/redirect/offset |
| P3 – claim và đồ thị | Schema JSON, bảng cạnh có phương pháp và thời điểm, kiểm chứng lexical và Transformer |
| P4 – vòng lặp và dừng | Log điểm các hành động, lựa chọn theo đồ thị, giới hạn tiền/trang/lượt/token/thời gian |
| P5 – đối chứng | 5 baseline, 7 ablation, ba lần lặp, paired bootstrap, công cụ chấm mù và [báo cáo acceptance](../results/acceptance/README.md) |
| P6 – báo cáo và demo | Báo cáo này, ví dụ chạy một lệnh, bảng lỗi, mã nguồn, test và [gói demo acceptance tái lập](../results/acceptance/README.md) |
