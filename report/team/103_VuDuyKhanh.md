# Phiếu cá nhân Day 25 · Vũ Duy Khanh

Nhóm 004 · P3 · mã nộp 103 theo TEAM.md · MSSV 2A202603142. Tôi phụ trách nhật ký, báo cáo lỗi model và QC hai lô. Ở vòng 2, tôi đối chiếu 183 cuboid của lo3 và 170 của lo4 với hai task gốc, rồi mở bốn box để kiểm tra. Ở T6, tôi đã chấm đủ 20/20 box trên hai bản nhãn sau sửa.

| Phần | Kết luận khi kiểm | Dấu hiệu | Kết quả đối chiếu hoặc điểm cần theo dõi |
|---|---|---|---|
| T1 · Frame đo mốc | P3 phụ trách nhật ký. Kế hoạch ghi 0 lượt T1 trên sáu lô. | Bảng ngân sách của P1 dành 18 lượt vòng 2, 12 lượt vòng 3 và 10 lượt dự phòng. | Ở frame s02f28, P4 ghi 4 box ma phải xóa và 4 xe thật thiếu so với Day 24. Tính đủ phần thêm xe, sửa pre-label tốn 5,20 công so với 11,00 công vẽ mới. |
| Vòng 1 · lo5 | Script trả L-NONE, vẫn có box cần xem riêng. | 66/182 box có cờ. Riêng Pedestrian lệch nền cục bộ +0,494 m, lệch đáy tham chiếu +0,127 m. | P4 kiểm tra cả s01f40:p29 và s01f18:p9, ghi E6 cho cả hai box ma. |
| Vòng 2 · lo3, lo4 | Giữ yaw gốc cho lo3. Áp dụng hệ số 1,16 cho ba cạnh của 135 Car ở lo4 và giữ đáy. | Hai Cyclist cách hướng Car lân cận 177,3° và 175,7° nhưng chưa xác nhận được hướng thật. Với hai Car, số điểm bề mặt trong box tăng từ 153 lên 224 và từ 279 lên 565. | P4 xác nhận giữ bản sửa lo4 khi mở s02f06:p12 và s03f52:p14. Ở lo3, P4 xác nhận một Cyclist khác ngược hướng trên camera. Nhóm sau đó xoay 38 Cyclist. |
| Vòng 3 · lo1, lo2 | Đã mở bốn box khác vòng 2 trên hai bản sao cục bộ từ nhãn P2 bàn giao. Giữ phép dịch XY của lo1 và bản gốc lo2. | Ở lo1, số điểm cụm bề mặt trong box s01f29:p13 tăng từ 203 lên 420 và s01f59:p32 từ 134 lên 350. Ở lo2, Truck s01f05:p8 có 648 điểm trong box và Car s02f22:p9 có 45 điểm. | Đáy lo2 s02f22:p9 cao hơn nền ước lượng 0,36 m. Mật độ điểm gần box chưa đủ để xác nhận E2. |
| Cảnh báo của script cần kiểm lại | Ở lo5 `s01f18:p9`, tôi ghi nhận hai cờ E2 và E6. | Điểm tin cậy của Car là 0,9199. Khi mở box, P4 ghi nhận 0 điểm LiDAR và xác nhận box ma (E6). | Tôi bỏ giả thuyết cần sửa độ cao của xe ở vị trí này. Với vật thể có thật, tôi đo nền sát box trước khi chốt E2. |
| Một box cần sửa sau khi kiểm tra | lo4 s04f27:p1 dài 3,796 m, nhưng phần thân xe vượt ra ngoài box. | Box gốc chứa 279/575 điểm của cụm, box đã sửa chứa 565/575. | Hai box độc lập của P4 có mức hạ đáy 0,14 m và 0,04 m, còn lỗi nhẹ ở bề rộng. |

**Điều tôi bỏ sót (slide 4).** Ở vòng 2, tôi giữ hướng gốc vì chưa nhận ra đầu xe ở hai Cyclist đã mở. Đến vòng 3, P4 thấy hướng box lệch 165,6° tại `s03f45:p2` trên camera. Tôi đổi nhận định về lo3 sau lần kiểm này. Phần đối chiếu với đáp án chính thức T7 còn chờ Coach.

## QC trên bản nhãn sau sửa

| Lô | Box đã chấm | OK | Nhẹ | Chính | Nặng | Gợi ý của `qc_sample.py` |
|---|---:|---:|---:|---:|---:|---|
| lo3 | 9 | 3 | 1 (E8) | 5 (3 E6, 1 E2, 1 E3) | 0 | Rework |
| lo4 | 11 | 6 | 3 (E3) | 1 (E2) | 1 (E2) | Release |

**lo3.** Ba box Car ở `s03f14:p14`, `s03f45:p19` và `s05f12:p25` đều là box ma. Riêng `s03f14:p14` có tới 1.223 điểm LiDAR, nhưng cả hai camera cho thấy lề đường, bụi cây và cọc trong box. E6 lặp ở 3/9 mẫu (33,3%), vượt ngưỡng 30% của công cụ. Quyết định nhóm đang ghi là `Release`. Khi giải trình, P4 có thể đối chiếu ba lỗi Car này với phạm vi phép xoay đã áp dụng cho 38 Cyclist. [Kết quả từng box](../../ket-qua/qc.csv) · [Quyết định của nhóm](../../ket-qua/decision.md)

**lo4.** Cả hai lỗi E2 đều là đáy box cao hơn nền. Ở `s03f52:p9`, độ lệch là 0,52 m (mức chính). Ở `s04f07:p8`, độ lệch trên 1,56 m, lớn hơn cả chiều cao box 1,505 m (mức nặng). Ba lỗi E3 nhẹ còn lại gồm một box thấp hơn cận chiều cao và hai box hẹp hơn cận chiều rộng của Bảng 4.3. [Kết quả từng box](../../ket-qua/qc.csv)

## Nội dung bàn giao cho nhóm

P1 có thể ghép hai trang của tệp PowerPoint vào vị trí 2 và 5 trong bài trình bày chung. Trang đầu có bảng ngân sách, trang sau có ví dụ đối chiếu hướng xe. [Tải slide 2 và 5 của P3](103_Slides_2_5.pptx)

- **Slide 2 · Ngân sách.** Nhóm dùng 25/40 lượt, còn 15. Theo thứ tự lo1 đến lo6, số lượt là **5, 4, 4, 4, 3, 5**. Theo người, P1 dùng 3 lượt, P2 dùng 7, P3 dùng 8 và P4 dùng 7. Tám lượt của tôi chia đều cho vòng 2 và vòng 3. Hai mươi box QC ở T6 được tính riêng. [Nhật ký mở box](../../ket-qua/audit_log.csv)
- **Slide 5 · Khi nào có thể tin hướng xe do model gán?** Dùng góc lệch với xe lân cận để chọn mẫu, rồi xác định đầu xe trên camera. Xoay box 180° vẫn giữ nguyên đường bao khi nhìn từ trên. Sau khi nhóm xoay 38 Cyclist của lo3, số cặp Cyclist–Car lệch trên 135° giảm từ 7/17 xuống 3/17. [Nhật ký sửa](../../ket-qua/fix_log.csv)
- **Báo cáo lỗi model.** Tôi tổng hợp cờ theo lớp và khoảng cách, đối chiếu hai điểm yếu từ Day 24 và lập TK-3 cho lỗi kích thước Car ở lo4. Nhóm đã có ba phiếu TK-1, TK-2 và TK-3. [Báo cáo lỗi model](../../ket-qua/model_defect_report.md) · [Phiếu TK-3](../../ket-qua/tickets/TK-3.md)

Khi soát nhật ký T4, tôi thấy phép xoay lo3 còn ghi `rechecked=N`. Hai lượt của P4 trên lo3 thuộc bản trước khi xoay. P4 phụ trách xác minh bản sau xoay. Với lo5, nhật ký hiện có ba lượt mở vòng 2 của P4 và còn thiếu hai dòng xác minh vòng 3 của P1. Ngân sách trên slide 2 lấy theo các lượt đã thực ghi. [Phân công](../../TEAM.md) · [Nhật ký mở box](../../ket-qua/audit_log.csv) · [Nhật ký sửa](../../ket-qua/fix_log.csv)

## Exit ticket

1. Một box E3 có thể là một xe nhỏ. Ở lo4, cả 135/135 Car đều ngoài Bảng 4.3, trung vị cả ba cạnh thấp hơn cận dưới. Dấu hiệu lặp qua 6 frame là lý do điều tra L-SIZE. Có thể kiểm lại kích thước tại s04f27:p1 và s04f07:p2.
2. Trên bản gốc, 0/135 Car lo4 đạt đủ ba khoảng chuẩn. Nhân cả ba cạnh với 1,16 và giữ đáy đưa 71/135 Car vào khoảng. P4 kiểm hai Car khác ở vòng 3, `s02f06:p12` và `s03f52:p14`. Chiều dài khớp thân xe, mức hạ đáy cần thiết lớn nhất là 0,14 m, dưới ngưỡng E2 là 0,30 m. Tôi giữ phép sửa kích thước. Nếu box trùm sang vật bên cạnh hoặc độ lệch đáy tăng qua ngưỡng trên các mẫu kiểm lại, tôi sẽ hoàn tác và thử lại.
3. Nếu chỉ còn 7 box hợp lệ trong 50 m thì xem đủ 7, ghi `Hold` và `qc_shortfall` nêu số 7 cho lô đó trong `diagnosis.json`, ghi lý do và mẫu thực tế trong `decision.md`. Giữ Hold khi nộp, dùng các lô còn dư để bù tổng 60 nếu đủ box.
