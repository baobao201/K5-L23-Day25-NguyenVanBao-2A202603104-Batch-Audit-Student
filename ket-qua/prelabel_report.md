# Pre-label có tiết kiệm công không · Nhóm 004

Frame Day 24 đã đo: `s02f28` (thuộc phần việc `L4` Day 24; đối chiếu chuẩn `local/day24_v1.csv` chép từ `r1_L4_K1.csv`) · bản CSV sau khi sửa (xuất từ CVAT Task `25` / Job `28` `D25-004-T1-s02f28`): `local/t1_final.csv` · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s02f28` (kèm 2 lệnh đối chiếu `local/day24_v1.csv`).

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 7 | 0 | 4 | 0 | 1,20 |
| pre-label → Day 24 v1 | 7 | 0 | 4 | 4 | 5,20 |
| bản bạn sửa → Day 24 v1 | 7 | 0 | 0 | 4 | 4,00 |

Vẽ mới toàn bộ tốn `1 × 11 = 11,0` công (theo 11 box thật của `s02f28` trong `day24_v1.csv`, hoặc `1 × 7 = 7,0` công cho 7 box thật đã giữ ở `t1_final.csv`). Sửa pre-label tiết kiệm được: **`5,80` công** (`82,9%` trên 7 box đã xử lý ở `t1_final.csv` với công `1,20`; và **`52,7%`** so với vẽ mới toàn bộ 11 box `day24_v1.csv` ngay cả khi tính đủ 4 xe bị thiếu `E5` phải vẽ thêm `4,00` công: `1,20 + 4,00 = 5,20` công).

*(Ghi chú thao tác & kiểm chứng: Frame `s02f28` có tổng cộng 11 box pre-label, nên `P4` xử lý trọn cả 11/11 box — gồm đủ 10 box đầu theo `pp_id` và xóa nốt box ma thứ 11 `p11` — đồng thời trực tiếp soi mắt kiểm lại trên ảnh camera + Side View/BEV ở CVAT. Hai box xe thật `p1 / pp_id=0` và `p5 / pp_id=4` đã được tinh chỉnh hạ đáy lần lượt `-0,276 m` và `-0,234 m` để sát mặt đường (sai khác độ cao so với `day24_v1.csv` còn `< 0,001 m`); vì độ lệch đều `< 0,30 m` — dưới ngưỡng `EDIT_CENTER_M = 0,3 m` của `prelabel.py cost` — nên bảng công sửa tính cả 7 box là "Giữ nguyên". Trong `t1_final.csv`, `P4` giữ phạm vi chỉ sửa/xóa trên 11 box pre-label sẵn có và ghi nhận 4 xe thật bị thiếu `E5` bằng mắt chứ chưa vẽ thêm vào `t1_final.csv`, nên dòng so `t1_final → day24_v1` ghi nhận `Thêm = 4`.)*

Một lỗi `checks.py` (Day 24) bắt được trên `local/t1_pre.csv`: **`s02f28 / p9` (`pp_id=8`, Car, `pp_score=0,59`, cách `45,0 m`) bị cờ `E7 / R_CENTER_OFFSET`** (box ma lệch tâm cụm điểm ở rìa xa, kiểm tra trên `cam06` không có xe). · Một lỗi nó bỏ sót: **3 box ma khác (`p8` Cyclist `pp_score=0,65` ở `38,5 m`; `p10` Car `pp_score=0,53` ở `30,9 m` bám `101` điểm tường/cây trên `cam09`; `p11` Car `pp_score=0,53` ở `15,1 m` bám `797` điểm nền/lề trên `cam08`, theo `npts` của `local/t1_pp.json`) và toàn bộ 4 xe thật bị thiếu (`E5`: `v1#1530` Car `45,0 m`, `v1#1531` Car `33,6 m`, `v1#1532` Car `13,6 m`, `v1#1533` Car `41,7 m`)** vì `checks.py` chỉ kiểm tra hình học trên box có sẵn nên không lọc được box ma nhiều điểm cũng như không thấy vật bị thiếu.

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| `s02f28` | `p2` (`pp_id=1`) | `Car` | `0,95` | Cách `16,3 m`, có `473` điểm LiDAR (`npts` trong `t1_pp.json`), kiểm trực quan trên `cam03` và BEV thấy rõ thân xe khớp khít hộp và trùng chuẩn Day 24 v1 (`v1#1523`, `BEV IoU=1,00`, lệch tâm `0,00 m`). |
| `s02f28` | `p3` (`pp_id=2`) | `Car` | `0,92` | Cách `22,6 m`, có `257` điểm LiDAR (`npts`), đáy sát mặt đường (`+0,046 m`), kiểm trực quan trên `cam03` thấy đúng hướng và kích thước xe, khớp chuẩn Day 24 v1 (`v1#1524`, `IoU=1,00`). |
| `s02f28` | `p6` (`pp_id=5`) | `Car` | `0,90` | Cách `17,8 m`, có `428` điểm LiDAR (`npts`), đáy sát nền (`+0,069 m`), kiểm trực quan trên `cam09` thấy hộp ôm gọn thân xe, khớp chuẩn Day 24 v1 (`v1#1527`, `IoU=1,00`). |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| `s02f28` | `p8` (`pp_id=7`) | `Cyclist` | `0,65` | Ở xa `38,5 m` chỉ có `21` điểm LiDAR thưa, soi `cam05` không thấy xe đạp/xe máy thật tại vị trí hộp và không có trong Day 24 v1 → xóa (`E6`). |
| `s02f28` | `p9` (`pp_id=8`) | `Car` | `0,59` | Ở rìa xa `45,0 m` (`14` điểm theo `npts`), bị `checks.py` gắn cờ `E7 / R_CENTER_OFFSET`, soi `cam06` không thấy ô tô thật → xóa (`E6`). |
| `s02f28` | `p10` (`pp_id=9`) | `Car` | `0,53` | Cách `30,9 m`, dù chứa `101` điểm LiDAR (`npts`) nhưng soi `cam09` và BEV chỉ là dải cây/lề đường, không có xe thật → xóa (`E6`). |

Tôi tin model ở **`Car` trong bán kính `≤ 50 m` có `pp_score ≥ 0,80`** vì `7/7` box (`p1`–`p7`, bán kính `5,0–45,63 m`, `pp_score 0,82–0,95`) khi kiểm trực quan trên camera và LiDAR đều khớp xe thật và khớp chuẩn `Day 24 v1` (`BEV IoU=1,00`, `0` lỗi sửa `> 0,3 m`), chỉ cần kiểm biên đáy ở xe gần (`p5` `5,0 m`, `p1` `22,0 m`); ngược lại **không tin** nhóm box **`pp_score < 0,70`** (`4/4` box `p8`–`p11` có `score 0,53–0,65` đều là box ma `E6`) và phải luôn rà thêm **vật bị thiếu (`E5`)** ở rìa xa `> 30 m` hoặc góc khuất (`4` xe thiếu ở `13,6–45,0 m`).
