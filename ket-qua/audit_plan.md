# Kế hoạch kiểm định · Nhóm 004

Thống kê sơ bộ từ `python check_setup.py --data data --counts` (chỉ đọc số frame & số box theo class, chưa mở xem box):

| Lô | Frames (6/lô) | Car | Cyclist | Pedestrian | Truck | Bus | Tổng |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `lo1` | `s01f29, s01f59, s03f21, s03f49, s04f15, s05f39` | 142 | 69 | 9 | 0 | 0 | 220 |
| `lo2` | `s01f05, s01f44, s02f22, s03f33, s04f12, s05f28` | 82 | 34 | 14 | 11 | 4 | 145 |
| `lo3` | `s01f33, s03f14, s03f45, s04f59, s05f12, s05f24` | 138 | 38 | 7 | 0 | 0 | 183 |
| `lo4` | `s02f06, s02f27, s03f52, s04f07, s04f27, s05f09` | 135 | 30 | 5 | 0 | 0 | 170 |
| `lo5` | `s01f18, s01f40, s02f33, s04f13, s04f58, s05f19` | 123 | 49 | 10 | 0 | 0 | 182 |
| `lo6` | `s01f43, s01f56, s02f34, s03f57, s04f47, s05f41` | 128 | 59 | 5 | 0 | 0 | 192 |
| **Cộng** | **36 frame** | **748** | **279** | **50** | **11** | **4** | **1.092** |

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` — Sai độ cao đáy box):** Ít nhất một lô có trung vị đáy box (`z - h/2`) của `Car` (`n = 82..142`) hoặc `Cyclist` (`n = 30..69`) lệch hệ thống khỏi mặt đường thực tế (lơ lửng hoặc chìm) do lệch trục `z` của pre-label hoặc calib. **Bác bỏ nếu:** trên cả 6 lô, mọi class có `n >= 10` đều có `|median(base) - REF_BASE| <= 0,20 m` (tham chiếu `Car: -1,74 m`, `Cyclist: -1,56 m`, `Truck: -1,65 m`, `Pedestrian: -1,46 m`) VÀ `|median(base - ground_z)| <= 0,20 m`, đồng thời các box mở kiểm chứng không bị bay/chìm đồng loạt.
- **H2 (`L-SIZE` — Sai kích thước hàng loạt):** Ít nhất một lô có kích thước `(length, width, height)` của một class đủ mẫu (`n >= 10`) bị co giãn hệ thống so với Bảng 4.3 (làm tỷ lệ box hợp lệ tụt giảm rõ rệt). **Bác bỏ nếu:** trên cả 6 lô, tỷ lệ box `Car` và `Cyclist` nằm trọn trong khoảng Bảng 4.3 đều `>= 85%` VÀ trung vị `(l, w, h)` của mỗi lô lệch không quá `10%` so với trung vị chung 6 lô (và kích thước trung vị `Car` gần `4,42 × 1,80 × 1,55 m`).
- **H3 (`L-XY` — Lệch vị trí trên mặt bằng):** Ít nhất một lô có tâm phẳng `(x, y)` của box bị dịch hệ thống so với cụm điểm LiDAR bên trong box (`ctx.points_in`) theo một vector `(dx, dy)` nhất quán. **Bác bỏ nếu:** trên cả 6 lô, các box có `>= 5` điểm LiDAR đều có trung vị độ lệch tâm phẳng giữa box và cụm điểm `<= 0,25 m` (và độ lệch có dấu theo trục dọc/ngang gần `0`), không phát hiện dịch ngang đồng loạt khi mở box.
- **H4 (`L-YAW` — Ngược hướng hàng loạt):** Ít nhất một lô có `Cyclist` (`n = 30..69` mỗi lô) hoặc `Car` bị gán ngược hướng (`|Δyaw| > 135°`) so với hướng dòng xe `Car` gần nhất trong bán kính `8 m`. **Bác bỏ nếu:** trên cả 6 lô, tỷ lệ `Cyclist` ngược hướng so với `Car` lân cận `<= 25%`, HOẶC khi mở xem ≥ 2–3 box bị cờ kèm ảnh camera đều xác nhận đó là xe đi ngược chiều thật chứ không phải lỗi `E1`.
- **Lưu ý mẫu nhỏ (`lo2`):** `lo2` là lô duy nhất có `Bus` (`n = 4 < 5`) và `Truck` (`n = 11`). Không kết luận lỗi cả lô chỉ dựa vào `Bus` vì mẫu quá nhỏ; mọi cảnh báo ở `Bus` hoặc `Pedestrian` (`n = 5..14`) phải đối chiếu chéo với `Car`/`Cyclist` hoặc mở kiểm tra trực tiếp trước khi kết luận.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo đề xuất |
| --- | --- | --- | --- |
| Trung vị đáy box (`z - h/2`) & độ lệch `base - ctx.ground_z` | `Car`, `Cyclist`, `Truck`, `Pedestrian` (`n >= 5`) | `REF_BASE` trong README & `ctx.ground_z` từng box | `\|median(base) - REF_BASE\| > 0,20 m` hoặc `\|median(base - ground_z)\| > 0,20 m` (`L-Z`) |
| Trung vị `(l, w, h)` & tỷ lệ trong Bảng 4.3 | `Car`, `Cyclist`, `Truck`, `Pedestrian` (`n >= 5`) | Bảng 4.3 & trung vị chung 6 lô | Tỷ lệ trong Bảng 4.3 `< 85%` hoặc trung vị cạnh lệch `> 12%` (`L-SIZE`) |
| Độ lệch giữa tâm box `(x, y)` và tâm điểm `ctx.points_in` | `Car`, `Cyclist` (`>= 5` điểm trong box, `n >= 5`) | Đám mây điểm LiDAR thực tế | Trung vị `hypot(dx, dy) > 0,25 m` hoặc độ lệch có dấu `> 0,20 m` (`L-XY`) |
| Tỷ lệ `Cyclist` ngược hướng (`\|Δyaw\| > 135°`) với `Car` trong `8 m` (`ctx.neighbors`) | `Cyclist` (`>= 5` cặp lân cận) | Hướng `Car` gần nhất trong `8 m` | Tỷ lệ `> 30%` → gắn nghi vấn `L-YAW` (bắt buộc mở ảnh camera ≥ 2 box xác nhận) |
| Tỷ lệ box bị cờ theo từng mã `E2`, `E3`, `E6` | Toàn bộ 5 class | Mức trung bình giữa 6 lô | Tỷ lệ `E2` hoặc `E3` `> 20%` hoặc tăng đột biến `> 2×` so với các lô sạch |

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 1 | 6 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 2 | 7 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

Cách rút box: Ở mỗi lô bị script cảnh báo, ưu tiên mở `3` box bị gắn cờ rõ nhất theo class nghi ngờ (chọn rải trên nhiều frame, bán kính `<= 50 m`). Ở lô không bị cảnh báo, vẫn mở tối thiểu `2` box ngẫu nhiên (hoặc box có `pp_score` thấp / ít điểm) để tránh bỏ sót lỗi `L-YAW` hoặc `E5/E6` mà script không bắt được. Phần dự phòng `10` lượt dùng cho `lo2` (lô có `Truck`/`Bus`) hoặc mở thêm khi bằng chứng chưa rõ, đảm bảo tổng `opened=Y` trong `audit_log.csv` không vượt `40`.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một batch: mở tối đa `3` box ở Vòng 2, xem cả góc nhìn bên (side view) và ảnh camera để xác nhận trước khi chạy `scripts/fix_lot.py` sửa cả batch; sau khi sửa, người Vòng 3 mở lại ít nhất `2` box khác (chưa mở ở Vòng 2) để xác minh chỉ số và hình học đều cải thiện.
- Coi batch không có lỗi hàng loạt (`L-NONE`) khi không có chỉ số `batch_rule_*` nào vượt ngưỡng rõ rệt so với các lô còn lại; vẫn mở ngẫu nhiên `2` box (hoặc box có cờ `E*`) để tránh bỏ sót lỗi mà script chưa đo được.
- Kết luận là lỗi hàng loạt (`L-*`) khi cùng một kiểu lệch lặp lại trên đa số box của một class đủ mẫu (`n >= 5`, tối thiểu `2/3` hoặc `3/3` box mở kiểm tra đều xác nhận cùng lỗi trên LiDAR/camera), độ lệch vượt ngưỡng và tách biệt rõ với sai số tự nhiên của các lô sạch.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

-
