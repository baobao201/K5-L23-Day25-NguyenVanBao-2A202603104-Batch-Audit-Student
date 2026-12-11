# TK-2 · Lô lo1 dịch hệ thống mặt bằng XY (+0,40 m, −0,40 m) trên toàn bộ các class

- **Mã:** TK-2
- **Batch:** lo1
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** Toàn bộ 220 box trong `lo1` bị dịch ngang khoảng `(+0,40 m, −0,40 m)` so với cụm điểm LiDAR thật, làm `Cyclist` lệch tâm `0,321 m`, `Pedestrian` lệch `0,324 m` và `18/219` box (`8,2%`) bị rỗng điểm (`E6 < 5 điểm`).
- **Bằng chứng:** `ket-qua/batch_report.json` (`batch_rule_xy`: `median_dxy_cyclist = [+0,213, −0,240] m`, `offset_xy_cyclist = 0,321 m`, `n_pts_cyclist = 65`; `median_dxy_pedestrian = [+0,215, −0,243] m`, `offset_xy_pedestrian = 0,324 m`, `n_pts_pedestrian = 7`; `e6_rate_car = 0,085`, `e6_rate_cyclist = 0,058`, `e6_rate_pedestrian = 0,222`). Kiểm tra trực quan trên task `D25-004-lo1` trong CVAT (`audit_log.csv`, reviewer `P2`, Vòng 2) ở `s05f39:p15` (`pp_id=178`), `s05f39:p43` (`pp_id=424`) và `s03f49:p11` (`pp_id=596`) xác nhận cụm điểm LiDAR nằm lệch đồng loạt sang hướng `(−0,40, +0,40) m` so với khung box gốc. Sau khi dịch bù `dx = −0,40 m, dy = +0,40 m` ở `ket-qua/batch_report_sau_sua.json`, `lo1` hết cờ (`L-NONE`), `offset_xy_cyclist` giảm còn `0,021 m`, `offset_xy_pedestrian` giảm còn `0,013 m`, số cờ `E6` giảm từ `18` xuống `5` (`Cyclist` và `Pedestrian` giảm xuống `0%` `E6`).
- **Ví dụ:** `s05f39:p15` (Car, `25,9 m`, từ `1` lên `314` điểm LiDAR trong box sau sửa), `s05f39:p43` (Pedestrian, `24,4 m`, từ `2` lên `78` điểm), `s03f49:p34` (Car, `26,5 m`, từ `1` lên `76` điểm), `s03f49:p11` (Cyclist, `21,3 m`, từ `2` lên `35` điểm).
- **Tác động:** Ảnh hưởng toàn bộ `220` box của `lo1` (`142 Car`, `69 Cyclist`, `9 Pedestrian` trong bán kính 50 m; cộng thêm `1` Car ban đầu nằm ngoài 50 m và đi vào phạm vi `<= 50 m` sau phép dịch). Nếu Release bản gốc, tâm mọi đối tượng đều lệch `~0,57 m` (`hypot(-0,4, +0,4) ≈ 0,566 m`), vượt ngưỡng `0,3 m` (`E7`) và đẩy công sửa thủ công lên toàn bộ lô.
- **Đề nghị:** Đội model / quy trình kiểm tra lại phép chiếu tọa độ hoặc hiệu chuẩn extrinsic LiDAR–label đầu vào khi sinh/xuất pre-label cho lô `lo1` (lệch đồng nhất mọi class, không phụ thuộc khoảng cách hay kích thước).
- **Đã làm:** Chạy `scripts/fix_lot.py data/lo1/prelabel.json --out ket-qua/lo1_fixed.json --dx -0.4 --dy 0.4` sửa toàn bộ `220` box (`0` box bị xóa). Kết quả `ket-qua/batch_report_sau_sua.json` chuyển `lo1` về `L-NONE`, tổng cờ `E6` giảm từ `18` xuống `5` (`Car` còn `5` box ở rìa/bị che). Vẫn còn các box thiếu (`E5`) hoặc box ma rải rác không thuộc phép dịch chung để xử lý ở mức lỗi lẻ khi hậu kiểm.
