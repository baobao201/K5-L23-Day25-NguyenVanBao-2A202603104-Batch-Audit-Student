# Báo cáo lỗi model · Nhóm 004

## 1. Tóm tắt

Trên 1.060 box trong 50 m, script gắn 516 cờ cho 456 box duy nhất ở bản gốc. Vòng 2, P3 mở hai Cyclist ở lo3 và hai Car ở lo4. Hai Car đều cắt cụm bề mặt LiDAR. Sau khi tăng ba cạnh Car 1,16 lần và giữ đáy, lo4 hết cờ L-SIZE. Ở lo3, P3 giữ hướng gốc tại vòng 2. Sau khi P4 xác minh một Cyclist ngược hướng trên camera ở vòng 3, nhóm xoay 38 Cyclist khoảng 180° và lo3 hết cờ L-YAW.

## 2. Cờ theo lớp, khoảng cách và lô

Mỗi ô ghi **số box có ít nhất một cờ E2/E3/E6 trên số box của lớp trong dải**. Box có hai cờ vẫn chỉ tính một lần. Khoảng cách là bán kính ngang từ tâm box. Ô 0/0 nghĩa là dải đó không có box của lớp. Gói gốc có 1.092 box, trong đó 32 box nằm ngoài phạm vi. Nguồn là `ket-qua/flags.csv` tại commit `aaa6c76`, ghép với `data/lo*/prelabel.json` bằng lô, frame và thứ tự box trong frame.

| Lô | Lớp | Dưới 15 m | Từ 15 đến dưới 30 m | Từ 30 đến 50 m |
|---|---|---:|---:|---:|
| lo1 | Car | 10/29 | 22/55 | 24/57 |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 |
| lo1 | Pedestrian | 0/1 | 2/3 | 4/5 |
| lo2 | Car | 1/17 | 3/17 | 4/27 |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 |
| lo2 | Truck | 0/3 | 1/3 | 0/2 |
| lo2 | Bus | 0/0 | 0/0 | 1/2 |
| lo3 | Car | 4/31 | 6/43 | 23/64 |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 |
| lo4 | Car | 17/28 | 24/51 | 24/56 |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 |
| lo4 | Pedestrian | 0/0 | 0/2 | 2/3 |
| lo5 | Car | 8/29 | 17/36 | 16/58 |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 |
| lo6 | Car | 29/32 | 32/51 | 32/45 |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 |
| lo6 | Pedestrian | 0/0 | 2/3 | 2/2 |

Ở lo4, 48/135 Car bị cờ E3 theo quy tắc từng box có dung sai 15%. Con số 135/135 ngoài Bảng 4.3 dùng khoảng kích thước gốc. Hai phép đếm trả lời hai câu hỏi khác nhau. Cờ L-YAW của lo3 được tính theo cặp Cyclist–Car và không nằm trong các tử số E2/E3/E6 ở bảng trên. [Kết quả theo lô](batch_report.json) · [Cờ từng box](flags.csv) · [Ngưỡng của script](script_note.md)

## 3. Nguyên nhân cần kiểm chứng

| Lô | Giả thuyết | Bằng chứng và phép kiểm phân biệt |
|---|---|---|
| lo1 | quy trình | Trên 65 Cyclist đủ điểm, tâm box lệch trung vị (+0,213, −0,240) m so với điểm trong box. P2 kiểm tra ba box rồi dịch 220 box (−0,40 m, +0,40 m). Độ lệch tâm Cyclist giảm còn 0,021 m. P3 kiểm hai Cyclist khác trên bản sao lo1_fixed.json ở vòng 3. Số điểm của cùng cụm bề mặt nằm trong box tăng từ 203 lên 420 ở s01f29:p13 và từ 134 lên 350 ở s01f59:p32. |
| lo2 | Chưa quy nguyên nhân | Script trả L-NONE. Chỉ 2 Bus nằm trong 50 m. Cần xem lớp thật nếu gặp Bus kích thước bất thường. |
| lo3 | nhãn | 7/17 cặp gần nhau lệch trên 135°. Cặp Cyclist p25 và Car p4 ở s03f14 lệch 177,3°. Ở vòng 3, P4 đối chiếu camera và xác nhận một Cyclist khác, s03f45:p2, ngược hướng 165,6°. |
| lo4 | quy trình | Trung vị dài × rộng × cao của 135 Car là 3,540 × 1,486 × 1,274 m. Trung vị các giá trị tương ứng của năm lô kia là 4,038 × 1,737 × 1,496 m. Trong cùng lo4, 29/30 Cyclist đạt Bảng 4.3. Ưu tiên kiểm tra bước đổi tỷ lệ riêng cho Car. |
| lo5 | Chưa quy nguyên nhân | L-NONE ở cấp lô. Lớp Pedestrian có độ lệch đáy so với nền cục bộ +0,494 m nhưng chỉ lệch +0,127 m so với đáy tham chiếu. P4 xác nhận hai box ma s01f40:p29 và s01f18:p9. Nhóm giữ nhãn gốc cho lo5. |
| lo6 | quy trình | Đáy cao hơn nền cục bộ lần lượt +0,518 m ở Car, +0,555 m ở Cyclist và +0,873 m ở Pedestrian. P1 hạ 192 box xuống 0,45 m. Trung vị đáy Car so với nền còn +0,068 m. P2 tái kiểm hai box và xác nhận giữ phép sửa. |

**Kết quả vòng 2.** Trên lo3, thử xoay 38 Cyclist thêm 180° đưa số cặp lệch trên 135° từ 7/17 xuống 3/17. Phép quay giữ nguyên hình hộp và hai frame chưa đủ bằng chứng xác định hướng thật. Trên lo4, áp dụng hệ số 1,16 cho 135 Car làm số box đạt Bảng 4.3 tăng từ 0 lên 71, cờ E3 giảm từ 48 xuống 1. Hai cụm điểm ở s04f07:p2 và s04f27:p1 có lần lượt 153/224 và 279/575 điểm trong box gốc. Sau sửa, các số tương ứng là 224/224 và 565/575. Cờ E2 của Car tăng từ 36 lên 39 dù trung vị đáy giữ ở −1,699 m. Ở vòng 3, P4 giữ phép sửa sau khi kiểm s02f06:p12 và s03f52:p14. Nhật ký ghi mức hạ đáy 0,14 m và 0,04 m, cùng lỗi nhẹ E3 về bề rộng. Với lo3, sau phép xoay, số cặp lệch trên 135° giảm từ 7/17 xuống 3/17. Nhật ký sửa vẫn ghi lo3 chưa tái kiểm trên bản sau xoay. [Bản lo4 đã chốt](lo4_fixed.json) · [Nhật ký mở box](audit_log.csv) · [Nhật ký sửa](fix_log.csv)

## 4. So với Day 24 của nhóm 004

- **Nhận biết đầu và đuôi xe.** Ngày 24, bốn xe ở L4 đi qua hai lượt gán/kiểm với hướng sai khoảng 180°, trong đó có `s02f28 #1533`. Hình chữ nhật nhìn từ trên vẫn khớp khi xoay 180°. Ngày 25, 7 cặp lệch hướng ở lo3 là lý do chọn box để xem đầu xe. Chỉ số cặp chưa cho biết hướng thật của từng Cyclist.
- **Đổi kích thước làm thay đổi đáy.** Ngày 24, sau khi nới box `s01f52 #5350`, lượt K2 ghi đáy lệch −0,31 m so với nền đường dốc. Với 135 Car của lo4 hôm nay, cần đo lại cả ba cạnh và đáy sau mỗi phép thử co giãn. Tỷ lệ lọt Bảng 4.3 tăng chỉ xác minh được kích thước.

Nguồn đối chiếu là `ket-qua/gold_report.md` mục 4 và dòng `s01f52,5350` trong `ket-qua/audit_log_r2.csv` của repo Day 24 nhóm 004.

## 5. Phạm vi chưa xem

Mẫu QC rút với seed `004` có những dải khoảng cách chưa được đại diện. Ở lo3, cả 3 Cyclist được chấm đều ở dải 15 đến dưới 30 m. Mẫu chưa có Cyclist nào trong số 9 box dưới 15 m hoặc 14 box từ 30 đến 50 m. Ở lo4, mẫu chưa có Pedestrian nào trong số 5 box đủ điều kiện (2 ở dải 15 đến dưới 30 m và 3 ở dải 30 đến 50 m). Kết quả QC của hai lô vì vậy chưa xác nhận được hướng Cyclist và độ cao đáy Pedestrian ở các dải tương ứng. [Mẫu QC](qc.csv) · [Nhãn lo3](lo3_fixed.json) · [Nhãn lo4](lo4_fixed.json)

Bảng mục 2 dùng nhãn gốc trên cả ba dải khoảng cách. Ở vòng 2, P3 mở bốn box thuộc lo3 và lo4. Hướng thật của hai Cyclist còn chưa rõ. Phép đo bề mặt trên hai Car chỉ kiểm độ khớp hình học. Ở vòng 3 trên máy P3, hai bản sao dùng lo1_fixed.json và pre-label lo2 do P2 chốt. P3 đã kiểm bốn box mới. Đáy của lo1 s01f59:p32 và lo2 s02f22:p9 cao hơn mức nền ước lượng trong vành 4 m lần lượt 0,62 m và 0,36 m. Điểm sát box quá thưa để xác nhận E2 ở hai vị trí này.

**Đối chiếu bổ sung ở T6.** P3 chấm đủ 9 box trên lo3_fixed.json và 11 box trên lo4_fixed.json. Ba box Car của lo3 là E6. Ở `s03f14:p14`, 1.223 điểm LiDAR bám lề đường và cọc. Ở `s03f45:p19`, 17 điểm rời rạc nằm trong vùng cây bụi. Ở `s05f12:p25`, cả 160 điểm dồn vào dải 0,66 m ở mép box và chiếu lên cụm xe hai bánh. Cả ba trường hợp minh họa vì sao phải kiểm vật thể trên camera trước khi dùng số điểm để kết luận. Mẫu được rút từ các box có sẵn nên chưa đo được tỷ lệ vật thể bị bỏ sót (E5). [Bằng chứng camera và LiDAR ghi ở từng dòng QC](qc.csv)
