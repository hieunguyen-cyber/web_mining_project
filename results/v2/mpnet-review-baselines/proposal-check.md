# AMP-WM và năm đối chứng của đề xuất nghiên cứu

Đối chiếu mục 04, trang 5. Cả 288 lượt chạy dùng cùng snapshot Fixture v2, MPNet, BM25, LexicalNLI, bộ tổng hợp extractive-v2 và cấu hình fixture-review. Không hệ thống nào nhận danh sách góc nhìn chuẩn. Mỗi tác vụ có tối đa 4 lượt tìm, 25 ứng viên mỗi lượt, 6 trang, 4.000 token và 120 giây.

B1 dùng truy vấn cố định. B2 dùng danh sách truy vấn cố định và đa dạng hóa tài liệu. B3 luân phiên các góc nhìn. B4 mở rộng truy vấn theo nhận định có nhiều bằng chứng nhất trong đồ thị đã đọc. B5 tìm thêm cho nhận định có độ tin cậy thấp. B3 và B4 là bản mô phỏng. B4 không lập chỉ mục cộng đồng toàn kho như GraphRAG đầy đủ.

## Ngưỡng thành công

Chọn đối chứng tốt nhất riêng cho từng chỉ số trên các cặp có điểm ở cả hai phía. Khoảng 95% dưới đây là bootstrap theo tác vụ của bộ đánh giá. Chênh lệch tính bằng điểm phần trăm theo chiều AMP-WM trừ đối chứng. Mức giảm tương đối dùng tỷ lệ của đối chứng làm mẫu số.

- **Độ bao phủ** so với B2 Multi-query trên 24 cặp. AMP-WM đạt 79.17%, đối chứng đạt 65.83%. Mức cải thiện +13.33 điểm phần trăm, mục tiêu 10 điểm phần trăm. **Đạt** theo ước lượng điểm. Khoảng 95% của chênh lệch tuyệt đối [+5.63, +21.25], p sau hiệu chỉnh Holm bằng 0.0054.
- **Tỷ lệ nhận định thiếu căn cứ** so với B3 STORM-style trên 48 cặp. AMP-WM đạt 11.74%, đối chứng đạt 10.49%. Mức cải thiện -11.92% tương đối, mục tiêu 15% tương đối. **Chưa đạt** theo ước lượng điểm. Khoảng 95% của chênh lệch tuyệt đối [-3.33, +5.80], p sau hiệu chỉnh Holm bằng 1.0000.

## Tổng hợp (48)

Các chỉ số chất lượng tính theo %, trừ số tác vụ có mẫu số hợp lệ (n). F1 lập trường và độ chính xác trích dẫn dùng cách chấm mềm. Dấu gạch ngang biểu thị chỉ số không áp dụng.

| Hệ thống | Bao phủ | Thiếu căn cứ ↓ | n | Đúng và có căn cứ | F1 lập trường | Trích dẫn | Recall@10 | Recall nguồn độc lập |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AMP-WM | 79.17 | 11.74 | 48 | 84.69 | 69.72 | 94.41 | 59.75 | 77.56 |
| B1 Hybrid | 55.83 | 12.12 | 48 | 75.38 | 55.61 | 98.37 | 42.81 | 49.45 |
| B2 Multi-query | 65.83 | 13.40 | 48 | 77.26 | 60.22 | 98.96 | 45.96 | 54.82 |
| B3 STORM-style | 58.54 | 10.49 | 48 | 77.15 | 59.54 | 98.54 | 45.80 | 52.93 |
| B4 GraphRAG-style | 46.88 | 10.89 | 47 | 76.28 | 55.29 | 97.66 | 44.50 | 46.50 |
| B5 Confidence | 28.75 | 12.23 | 47 | 75.60 | 41.56 | 99.04 | 30.93 | 36.52 |

## Nghiên cứu mở (24)

Các chỉ số chất lượng tính theo %, trừ số tác vụ có mẫu số hợp lệ (n). F1 lập trường và độ chính xác trích dẫn dùng cách chấm mềm. Dấu gạch ngang biểu thị chỉ số không áp dụng.

| Hệ thống | Bao phủ | Thiếu căn cứ ↓ | n | Đúng và có căn cứ | F1 lập trường | Trích dẫn | Recall@10 | Recall nguồn độc lập |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AMP-WM | 79.17 | 17.85 | 24 | 82.15 | 67.54 | 90.71 | 60.02 | 76.55 |
| B1 Hybrid | 55.83 | 15.07 | 24 | 84.93 | 48.77 | 97.57 | 39.09 | 45.25 |
| B2 Multi-query | 65.83 | 16.04 | 24 | 83.96 | 56.21 | 98.61 | 43.27 | 52.15 |
| B3 STORM-style | 58.54 | 14.03 | 24 | 85.97 | 56.68 | 98.61 | 43.87 | 49.98 |
| B4 GraphRAG-style | 46.88 | 12.68 | 23 | 87.32 | 47.81 | 96.09 | 41.31 | 40.12 |
| B5 Confidence | 28.75 | 15.22 | 23 | 84.78 | 26.62 | 100.00 | 19.30 | 21.88 |

## Kiểm chứng (24)

Các chỉ số chất lượng tính theo %, trừ số tác vụ có mẫu số hợp lệ (n). F1 lập trường và độ chính xác trích dẫn dùng cách chấm mềm. Dấu gạch ngang biểu thị chỉ số không áp dụng.

| Hệ thống | Bao phủ | Thiếu căn cứ ↓ | n | Đúng và có căn cứ | F1 lập trường | Trích dẫn | Recall@10 | Recall nguồn độc lập |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AMP-WM | — | 5.62 | 24 | 87.22 | 71.90 | 98.12 | 59.47 | 78.57 |
| B1 Hybrid | — | 9.17 | 24 | 65.83 | 62.44 | 99.17 | 46.52 | 53.65 |
| B2 Multi-query | — | 10.76 | 24 | 70.56 | 64.22 | 99.31 | 48.64 | 57.50 |
| B3 STORM-style | — | 6.94 | 24 | 68.33 | 62.39 | 98.47 | 47.72 | 55.89 |
| B4 GraphRAG-style | — | 9.17 | 24 | 65.69 | 62.77 | 99.17 | 47.70 | 52.88 |
| B5 Confidence | — | 9.38 | 24 | 66.81 | 56.50 | 98.12 | 42.57 | 51.17 |

## Tài nguyên trung bình mỗi tác vụ

| Hệ thống | Lượt tìm | Trang đọc | Trang lãng phí | Token | Giây | Bằng chứng mỗi lượt tìm |
|---|---:|---:|---:|---:|---:|---:|
| AMP-WM | 3.000 | 6.000 | 0.521 | 611.208 | 0.778 | 1.965 |
| B1 Hybrid | 3.000 | 6.000 | 2.146 | 619.479 | 0.124 | 1.403 |
| B2 Multi-query | 3.000 | 6.000 | 1.729 | 581.625 | 1.336 | 1.507 |
| B3 STORM-style | 3.000 | 6.000 | 1.792 | 617.833 | 0.553 | 1.507 |
| B4 GraphRAG-style | 3.000 | 6.000 | 2.000 | 618.792 | 0.132 | 1.458 |
| B5 Confidence | 2.146 | 4.292 | 1.542 | 444.792 | 0.096 | 1.458 |

## Phạm vi kết luận

Đây là thử nghiệm trên dữ liệu tổng hợp đã được xem ở các vòng trước. Độ bao phủ do máy chấm trên 24 câu nghiên cứu mở, chưa có người chấm độc lập phân xử. Mỗi chủ đề có hai tác vụ liên quan. Các khoảng tin cậy theo tác vụ không điều chỉnh cho việc tái sử dụng tập test hoặc lựa chọn đối chứng sau khi xem kết quả.

Mỗi hệ thống chạy một lần mỗi tác vụ, dùng chung bộ nhớ đệm embedding và chạy AMP-WM trước. Thời gian không gồm khởi tạo chỉ mục và không đủ để kết luận về tốc độ vận hành thực tế. Đơn giá được đặt bằng 0, do đó chưa đo chi phí tiền thật.

Xem [kết quả chi tiết](evaluation.json) và [so sánh theo cặp](comparison.md).

## Kiểm tra độ nhạy theo chủ đề

Giữ nguyên đối chứng đã chọn theo từng chỉ số, lấy mẫu lại 24 chủ đề 10.000 lần với seed 42. Chỉ dùng tác vụ có điểm cho cả hai hệ thống. Đơn vị là điểm phần trăm, AMP-WM trừ đối chứng.

- aspect_coverage so với B2 Multi-query có khoảng 95% [+5.83, +21.25].
- unsupported_claim_rate so với B3 STORM-style có khoảng 95% [-3.82, +6.28].

## Kết luận theo đề xuất

Đạt 1 trong 2 ngưỡng theo ước lượng điểm trên Fixture v2. Khoảng tin cậy cho độ bao phủ vẫn chứa mức tăng dưới 10 điểm. Để đạt mục tiêu thứ hai với B3, tỷ lệ thiếu căn cứ phải giảm xuống tối đa 8,91%. Ở nhóm kiểm chứng, AMP-WM giảm 19% tương đối so với B3. Ở nhóm nghiên cứu mở, tỷ lệ này tăng từ 14,03% lên 17,85%.

AMP-WM thu được 1,965 bằng chứng mỗi lượt tìm, so với 1,507 của B2. Cả 48 lần chạy AMP-WM đều dừng ở giới hạn 6 trang. Cần phân tích riêng tác dụng của dừng sớm và các thành phần bị loại bỏ. Đây chưa phải xác nhận trên web thực hoặc đánh giá do người chấm phân xử.

## Tái lập

Dùng biến PowerShell $mpnet trỏ tới thư mục checkpoint all-mpnet-base-v2 như trong README. Chạy từ thư mục gốc.

```powershell
python scripts/run_benchmarks.py --data data/fixture_v2 --config configs/fixture-review.json --variants ampwm hybrid multiquery storm graphrag confidence --embedder $mpnet --split test --name mpnet-review-baselines
```
