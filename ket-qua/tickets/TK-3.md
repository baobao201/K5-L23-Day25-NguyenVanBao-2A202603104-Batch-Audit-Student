# TK-3 · Car ở lo4 bị co đồng thời theo ba chiều

| Trường | Nội dung |
|---|---|
| Mã và lô | TK-3 · lo4 |
| Mức | `chinh` đề xuất cho sai kích thước lặp trên cả lớp |
| Trạng thái | Mở cho đội model. P3 đã giữ phép sửa vòng 2. P4 đã xác minh hai Car khác ở vòng 3 và giữ phép sửa. |
| Kiểu | L-SIZE ở cấp lô, E3 ở cấp box |
| Hiện tượng | 0/135 Car đạt cả ba khoảng kích thước Bảng 4.3. Trung vị dài × rộng × cao là 3,540 × 1,486 × 1,274 m, dưới ba cận tương ứng 3,8 × 1,7 × 1,4 m. |
| Bằng chứng | `batch_rule_size` nêu đích danh Car. Trong lo4, 48 Car bị cờ E3 kể cả khi nới giới hạn 15%. Trong lo3, 84/138 Car đạt đủ ba khoảng gốc. |
| Ví dụ để tái kiểm | `s04f27:p1` ở 9,87 m có kích thước 3,796 × 1,389 × 1,215 m. `s04f07:p2` ở 14,31 m có kích thước 3,195 × 1,429 × 1,233 m. Cả hai là Car và có cờ E3. |
| Tác động | 135 Car trên 6 frame có ít nhất một cạnh ngoài khoảng gốc. Box quá hẹp có thể cắt bớt thân xe và giảm phần giao với nhãn chuẩn. |
| Đề nghị | So sánh hệ số ba trục ở bước xuất Car của lo4 với năm lô khác. Trên máy host, đối chiếu mép thân, nóc và mặt đường ở nhiều frame. Đối chiếu thêm bề rộng tại vị trí gương xe khi chấm QC. |
| Đã làm | Tăng ba cạnh của 135 Car lên 1,16 lần, giữ đáy. Box s04f07:p2 chứa 153/224 điểm của cụm bề mặt trước sửa và 224/224 sau sửa. Ở s04f27:p1, số tương ứng là 279/575 và 565/575. Tỷ lệ đạt Bảng 4.3 tăng từ 0 lên 71/135, E3 Car giảm từ 48 xuống 1. E2 Car tăng từ 36 lên 39. |

[Báo cáo T3](../batch_report.json) · [Danh sách cờ](../flags.csv) · [Báo cáo T5](../model_defect_report.md)

**Cách đếm điểm bề mặt.** Với mỗi box gốc, lấy điểm cao hơn đáy 0,30 m, dưới nóc cộng 0,55 m, mở rộng mỗi bên theo trục dài 0,45 m và trục ngang 0,35 m. Nối các điểm cách nhau tối đa 0,27 m. Chọn cụm liên thông có nhiều điểm trong box gốc nhất, rồi đếm trên cùng cụm cho cả hai phiên bản. Cụm chỉ mô tả phần bề mặt LiDAR thu được. P4 đã mở s02f06:p12 và s03f52:p14 ở vòng 3. Hai box khớp chiều dài sau sửa, đáy hạ lần lượt 0,14 m và 0,04 m. P4 ghi E3 nhẹ do phần rộng tăng 0,24 m và 0,14 m, rồi xác nhận giữ lo4_fixed.json. [Nhật ký vòng 3](../audit_log.csv) · [Phép sửa đã tái kiểm](../fix_log.csv)
