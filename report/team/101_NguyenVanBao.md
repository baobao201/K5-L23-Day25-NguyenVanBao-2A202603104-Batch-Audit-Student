# Báo cáo cá nhân · P1 · Nguyễn Văn Bảo (`101`)

- **Họ và tên:** Nguyễn Văn Bảo (`@baobao201`)
- **MSSV:** `101` (đã thống nhất theo quy ước lớp trong `TEAM.md` khớp `labkit/git_gate.py`)
- **Mã vai:** `P1` (Lead) · **Nhóm:** `004` · **Lớp:** `K5-L23`
- **Máy CVAT phụ trách:** `D25-004-lo6` (Task `30`), `D25-004-lo6-fixed` (Task `31`), kiêm máy chung giữ đủ 6 lô `data/lo1` … `data/lo6`.

## 1. Tóm tắt phần việc đã thực hiện

- **Chuẩn bị & Quản lý repo:** Tạo fork public, đồng bộ `cvat-sdk==2.85.0` với CVAT `2.85.1`, giải nén đủ 6 lô vào `data/`, hoàn thiện `TEAM.md` và `guidelines/` cho 4 thành viên.
- **Chặng T1–T2 (`audit_plan.md`):** Chạy `check_setup.py --data data --counts` (36 frame, 1.092 box), soạn 4 giả thuyết bác bỏ được (`L-Z`, `L-SIZE`, `L-XY`, `L-YAW`) cùng phân bổ ngân sách 40 lượt soi, kiểm tra `labkit --checkpoint plan` và push trước hạn.
- **Chặng T4 · Vòng 1 (`lo1`, `lo2`):** Đọc báo cáo `batch_report.json` và `flags.csv` (0 lượt mở box), chỉ ra `lo1` bị `L-XY` (`Cyclist` `offset_xy = 0,321 m`, 18 cờ `E6`) và `lo2` sạch (`L-NONE`, lưu ý `Bus n=2 < 5`), bàn giao danh sách box cho `P2` mở kiểm chứng ở Vòng 2.
- **Chặng T4 · Vòng 2 (`lo6`):** Mở 3 box trên CVAT Task `30` (`s01f56:p11`, `s02f34:p11`, `s01f43:p7`), xác nhận box bay cao đồng loạt (`median_dz = -0,454 m`), áp dụng `scripts/fix_lot.py --dz -0.45` sửa toàn bộ 192 box ra `ket-qua/lo6_fixed.json` và đẩy lên Task `31` (`D25-004-lo6-fixed`) để `P2` xác minh Vòng 3.
- **Chặng T5 (`TK-1.md`):** Viết phiếu lỗi `ket-qua/tickets/TK-1.md` cho `lo6` kèm số liệu trước/sau và ví dụ `frame:box_id`.
- **Chặng T6 (`qc.csv`):** Chạy `qc_sample.py draw` với seed `"004"` (60 box cho 6 lô), chấm đủ 12/12 box QC của `lo6` trên Task `31` (`4 OK`, `8 E6 chinh`, `0 E2` ở xe thật), kiểm soát ngân sách (`25/40` lượt trong `audit_log.csv`).

## 2. Phiếu cá nhân · Day 25

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Đã thống kê đủ 6 lô & chốt kế hoạch `audit_plan.md` cho nhóm `004` (phối hợp số liệu T1 từ `P4`) | 6 lô có 36 frame (1.092 box); chỉ `lo2` có `Bus` (4, còn 2 trong 50 m) và `Truck` (11, còn 8 trong 50 m) | Đẩy tiếp sang T3 viết quy tắc kiểm định cho 5 class |
| Lô của tôi ở vòng 1 (`lo1, lo2`) | `lo1`: nghi `L-XY` (dịch ngang); `lo2`: `L-NONE` (sạch cấp lô, có lỗi lẻ) | `lo1`: `Cyclist` (`n_pts=65`) lệch `(+0,213, -0,240) m`, `offset_xy=0,321 m`, `E6=18`; `lo2`: `Car` `med_base=-1,753 m`, `med_bgz=+0,079 m`, `26` cờ lẻ | Bàn giao `P2` mở Vòng 2 xác nhận `lo1` lệch đồng loạt và kiểm lẻ `lo2` |
| Lô của tôi ở vòng 2 (`lo6`) | Xác nhận `L-Z` toàn lô → sửa `dz = -0,45 m` ra `ket-qua/lo6_fixed.json` (192 box) | `Car` `med_base=-1,230 m` (`med_bgz=+0,518 m`, `E2=77,8%`), `Cyclist` `med_bgz=+0,555 m`; 3 box mở trên Task `30` đều bay cao `0,45–0,50 m` | Đẩy Task `31` cho `P2` xác minh Vòng 3 (`s05f41:p1`, `s01f43:p19` đều `OK`) |
| Lô của tôi ở vòng 3 (`lo5`) | Theo sát log mở Vòng 2 của `P4` và bảng sau sửa (`L-NONE`) | `lo5` có `Car` `med_bgz=+0,143 m`, `Cyclist` `+0,026 m`; 3 box Vòng 2 `P4` mở chỉ thấy 2 box ma `E6` và 1 xe lệch nhẹ | Chấm QC `lo5` (11 box) và `lo6` (12 box) để đối chiếu tỷ lệ `E6` chung của model |
| Một cảnh báo của script mà tôi cho là nhầm | Starter `batch_rule_base` (ngưỡng `\|med_base - REF_BASE\| > 0,25 m`) báo nhầm `lo1` và `lo4` ở `Cyclist` | `lo1` `Cyclist` `med_base=-1,183 m` (lệch `+0,377 m`) và `lo4` `-1,139 m` (`+0,421 m`) nhưng `med_bgz` chỉ `+0,209 m` và `+0,213 m` do nền đường/vỉa hè cao hơn | Kết hợp điều kiện `\|med(base - ground_z)\| > 0,35 m` để loại bỏ cảnh báo nhầm |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Box ma `E6` có mật độ điểm cao trong QC `lo6` (vd `s05f41:p5`, `149` điểm; `s03f57:p5`, `154` điểm) | Nếu chỉ nhìn số điểm LiDAR (`>= 5` điểm, không bị cờ `E6`) dễ tưởng xe thật, nhưng mở kiểm trên Task `31` thấy đáy cao `+0,69` đến `+1,06 m` nằm trên tường/vật cản | Gắn `E6` `chinh` trong `qc.csv` và ghi nhận lỗi box ma chung của PointPillars |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:
- Trên `lo6`, khi sửa tay lần đầu trên CVAT Task `30` chỉ giữ lại `69/192` box (xóa `126` box) sẽ làm tăng công sửa vượt ngưỡng cho phép, nên mình đã đổi sang dùng `scripts/fix_lot.py --dz -0.45` trên toàn bộ `192` box dựa theo `median_dz = -0,454 m` đo được; đồng thời lưu ý tỷ lệ `E6` box ma `score` thấp/null ở cả `lo5` (`9/11`) và `lo6` (`8/12`) là đặc thù chung của model PointPillars chứ không phải lỗi cả lô `L-*`. *(Cập nhật thêm đối chiếu sau T7 nếu có.)*

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Lỗi một box xảy ra rời rạc trên từng đối tượng đơn lẻ (ví dụ một box ma `E6` hay một xe lệch cao độ `E2` cục bộ), không kéo lệch phân phối chung của cả lô và không sửa được bằng một phép biến đổi chung. Ngược lại, **lỗi cả lô** là cùng một sai lệch hệ thống lặp lại đồng loạt trên đa số box của một class hoặc toàn lô và có thể khắc phục bằng một phép biến đổi duy nhất cho cả tập box.
   - Ví dụ mã **`L-Z`** ở **`lo6`**: trên toàn bộ `6/6` frame gốc (`data/lo6/prelabel.json`), `Car` (`n=128`) có `median_base = -1,230 m` (so với `REF_BASE = -1,74 m`) và `median(base - ground_z) = +0,518 m` (`n_ground = 117`, tỷ lệ cờ `E2 = 77,8%`); `Cyclist` (`n=59`) có `median_base = -0,890 m` và `median(base - ground_z) = +0,555 m` (`E2 = 71,4%`). Mức lệch này cao hơn `lo1..lo5` khoảng `+0,44 m` và được xác minh trực tiếp trên CVAT Task `30` (`s01f56:p11`, `s02f34:p11`, `s01f43:p7` có `median_dz = -0,454 m`).

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Chỉ giữ phép sửa khi **cả chỉ số tổng hợp của script sau sửa hết cờ `L-*` (hoặc giảm rõ rệt mà không phá sang class/lỗi khác) VÀ kiểm tra trực quan trên ít nhất 2 box mới (khác các box dùng để ước lượng lúc Vòng 2) cho kết quả khớp vật thật/mặt đất**. Ngược lại, nếu chỉ số tệ hơn, phát sinh lỗi mới nghiêm trọng, hoặc box xác minh bị lệch khỏi LiDAR/mặt đất thì phải hoàn tác ngay.
   - Ví dụ phép sửa `lo6` bằng `scripts/fix_lot.py --dz -0.45`: chỉ số của `batch_checks.py` chuyển `lo6` từ `L-Z` về `L-NONE`, tổng cờ `E2` giảm từ `135/192` xuống `73/192`, `Car median_base` từ `-1,230 m` về `-1,680 m` (`base - ground_z` từ `+0,518 m` về `+0,068 m`), `Cyclist` `base - ground_z` từ `+0,555 m` về `+0,105 m`. Ở Vòng 3, `P2` mở độc lập 2 box khác trên CVAT Task `31` (`s05f41:p1` đạt `b-gz = +0,184 m` và `s01f43:p19` đạt `b-gz = +0,107 m`, cả hai `OK`), xác nhận giữ `ket-qua/lo6_fixed.json`.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Nhóm chọn quyết định **`Hold`**, ghi nguyên nhân cụ thể vào trường **`qc_shortfall`** của lô đó trong **`ket-qua/diagnosis.json`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`), xem hết toàn bộ 7 box hiện có và **giữ nguyên `Hold` cho đến lúc nộp `submit-d25`** (không được đổi quyết định trong `verdict_revised.json`).
