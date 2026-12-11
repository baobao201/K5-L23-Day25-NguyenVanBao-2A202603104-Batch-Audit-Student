# TK-1 · Lỗi độ cao cả lô (L-Z) trên lo6: toàn bộ box bay cao khỏi mặt đường ~0,45 m

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ 6/6 frame của `lo6` (192 box: 128 `Car`, 59 `Cyclist`, 5 `Pedestrian`) bị dịch lên trên theo trục `z` khoảng `+0,44` đến `+0,52 m`, khiến `135/192` box (`70,3%`) bị cờ `E2`: `Car` có `median_base = -1,230 m` (so với tham chiếu `-1,74 m`), `median(base - ground_z) = +0,518 m`, `E2 = 77,8%`; `Cyclist` có `median_base = -0,890 m` (tham chiếu `-1,56 m`), `median(base - ground_z) = +0,555 m`, `E2 = 71,4%`; `Pedestrian` có `median_base = -0,852 m` (tham chiếu `-1,46 m`), `median(base - ground_z) = +0,873 m`, `E2 = 80,0%`.
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_base`, cờ `L-Z` đồng thời cho cả 3 class `Car`, `Cyclist`, `Pedestrian`); đối chiếu với 5 lô còn lại (`lo1..lo5` có `Car median(base - ground_z)` chỉ từ `+0,049` đến `+0,143 m`, trung vị `+0,079 m`, lệch so với `lo6` đúng `+0,439 m`); kiểm tra trực quan góc nhìn bên và ảnh camera trên CVAT (`D25-004-lo6`, Task 30) xác nhận box bay lơ lửng khỏi mặt đất, độ hạ đo được khi chỉnh khớp mặt đường là `median_dz = -0,454 m`; chi tiết mở box ghi trong `ket-qua/audit_log.csv` (mã vai `P1`, vòng 2).
- **Ví dụ:** `s01f56:p11` (`pp_id=573`, `Car`, `r=9,2 m`, `base - ground_z = +0,476 m`, hạ khớp mặt đường `-0,453 m`); `s02f34:p11` (`pp_id=929`, `Car`, `r=19,5 m`, `base - ground_z = +0,488 m`, hạ khớp mặt đường `-0,454 m`); `s01f43:p7` (`pp_id=620`, `Cyclist`, `r=14,3 m`, `base - ground_z = +0,560 m`, hạ khớp mặt đường `-0,495 m`).
- **Tác động:** Ảnh hưởng trực tiếp toàn bộ 192 box của `lo6` trên cả 3 class (`Car`, `Cyclist`, `Pedestrian`). Nếu Release bản gốc, `70,3%` box lệch cao độ > `0,3 m` (`E2`), làm sai vị trí 3D toàn lô và đội công sửa thủ công rất lớn.
- **Đề nghị:** Kiểm tra và hiệu chỉnh lại tham số offset trục `z` / chiều cao lắp đặt cảm biến LiDAR (giảm khoảng `0,45 m`) trong pipeline xuất pre-label cho `lo6`.
- **Đã làm:** Đã chạy `python scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.45` trên toàn bộ 192 box (bản xem trực quan trên CVAT: task `D25-004-lo6-fixed`, Task 31). Sau sửa, `batch_rule_base` chuyển từ `L-Z` về `L-NONE`, tổng cờ `E2` giảm từ `135/192` xuống `73/192`, `Car median_base` từ `-1,230 m` về `-1,680 m` (`base - ground_z` từ `+0,518 m` về `+0,068 m`), `Cyclist` `base - ground_z` từ `+0,555 m` về `+0,105 m`. Cần `P2` xác minh thêm ≥ 2 box khác ở Vòng 3 trên `lo6_fixed.json`.
