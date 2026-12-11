
# Báo cáo nhóm · Day 25

- **Mã nhóm:** `004`
- **Lớp / Level:** `K5-L23`
- **Điều phối & Hướng dẫn chi tiết:** [TEAM.md](../../TEAM.md) · [guidelines/README.md](../../guidelines/README.md)

## 1. Phân công nhóm (4 thành viên)

| Mã vai | MSSV | Họ và tên | GitHub | Máy CVAT gốc | Nhiệm vụ chính | Báo cáo cá nhân |
| --- | --- | --- | --- | --- | --- | --- |
| `P1` | `101` | Nguyễn Văn Bảo (Lead) | `@baobao201` | `lo6` (máy chung 6 lô) | Kế hoạch T2 (`audit_plan.md`), Git Gate (`15:00`, `lock-d25`, `submit-d25`), `TK-1`, `present.pdf`, `group_report.md` | `101_NguyenVanBao.md` |
| `P2` | `102` | Hồ Trung Kiên | `@TrungKien0905` | `lo1`, `lo2` | Script T3 (`src/batch_checks.py`, `batch_report.json`, `script_note.md`), hỗ trợ `fix_lot.py`, `batch_report_sau_sua.json`, bảng T5, `TK-2`, QC `lo1–lo2` | `102_HoTrungKien.md` |
| `P3` | `103` | Vũ Duy Khanh | `@o0DzeroK0o` | `lo3`, `lo4` | Nhật ký & ngân sách 40 lượt (`audit_log.csv`, `fix_log.csv`), T5 (`model_defect_report.md`, `TK-3`, điều phối ≥ 3 tickets), QC `lo3–lo4` | `103_VuDuyKhanh.md` |
| `P4` | `104` | Nguyễn Tuấn Điệp | `@diepnguyentuan` | `lo5` (+ frame T1) | Mốc đối chiếu T1 (`prelabel_report.md`), T6 (`qc.csv`, `decision.md`, `diagnosis.json`), rà soát bằng chứng tickets, QC `lo5` | `104_NguyenTuanDiep.md` |

> Lưu ý: Dùng đúng tên tệp báo cáo cá nhân `101_NguyenVanBao.md` … `104_NguyenTuanDiep.md` khớp cột MSSV trong [TEAM.md](../../TEAM.md).

## 2. Bảng tổng hợp 6 lô (Batch)

| Lô | Chẩn đoán ban đầu (`L-*`) | Phép sửa giữ lại (`lo<n>_fixed.json`) | Kết quả QC (`n`, lỗi `nang`/`chinh`) | Quyết định ban đầu (`lock-d25`) | Quyết định cuối (`submit-d25`) | Nguyên nhân gốc |
| --- | --- | --- | --- | --- | --- | --- |
| `lo1` | `L-XY` (`Cyclist offset=0,321 m`, `E6=18`) | `lo1_fixed.json` (`--dx -0.4 --dy 0.4`, `220` box, `rechecked=Y`) | `9/9` (`0` `nang`, `3` `chinh`: `2 E6, 1 E2`; `6 OK`, `0 E7`) | `Release` | `Release` | `quy trình` |
| `lo2` | `L-NONE` (`Bus n=2 < 5`, sạch cấp lô) | Giữ `prelabel.json` gốc | `8/8` (`0` `nang`, `2` `chinh`: `1 E2, 1 E3`; `5 OK`, `1 E3 nhe`) | `Release` | `Release` | `-` |
| `lo3` | `L-YAW` (`7/10` cặp song song ngược `>135°`) | `lo3_fixed.json` (`--class Cyclist --dyaw 3.1416`, `38` box) | `9/9` (`0` `nang`, `5` `chinh`: `3 E6, 1 E2, 1 E3`; `3 OK`, `1 E8 nhe`) | `Release` | `Release` | `nhãn` |
| `lo4` | `L-SIZE` (`Car 0/135` Bảng 4.3, `E3=48`) | `lo4_fixed.json` (`--class Car --scale-* 1.16 --keep-base`, `rechecked=Y`) | `11/11` (`1` `nang`, `1` `chinh`: `2 E2`; `6 OK`, `3 E3 nhe`) | `Release` | `Release` | `quy trình` |
| `lo5` | `L-NONE` (lỗi lẻ `E6` box ma model) | Giữ `prelabel.json` gốc | `11/11` (`0` `nang`, `10` `chinh`: `9 E6 + 1 E2`; `1 OK`) | `Release` | `Release` | `-` |
| `lo6` | `L-Z` (`Car b-gz=+0,518 m`, `E2=135/192`) | `lo6_fixed.json` (`--dz -0.45`, `192` box, `rechecked=Y`) | `12/12` (`0` `nang`, `8` `chinh`: `8 E6`; `4 OK`, `0 E2` xe thật) | `Release` | `Release` | `quy trình` |

- **Ngân sách mở box (`audit_log.csv`):** **`25 / 40`** lượt (`P1: 3`, `P2: 7`, `P3: 8`, `P4: 7`), còn dư `15` lượt.
- **Kết quả script sau sửa (`batch_report_sau_sua.json`):** Cả `6/6` lô đều về **`L-NONE`**.

## 3. Dẫn chứng trong thư mục bài nộp

- Thư mục bài nộp: [ket-qua/](../../ket-qua/)
- Kế hoạch & ngân sách: `ket-qua/audit_plan.md` · `ket-qua/audit_log.csv` · `ket-qua/fix_log.csv`
- Script & chẩn đoán: `src/batch_checks.py` · `ket-qua/batch_report.json` · `ket-qua/batch_report_sau_sua.json` · `ket-qua/script_note.md`
- Mốc đối chiếu & lỗi model: `ket-qua/prelabel_report.md` · `ket-qua/model_defect_report.md` · `ket-qua/tickets/TK-1.md`, `TK-2.md`, `TK-3.md`
- QC, quyết định & phản biện: `ket-qua/qc.csv` · `ket-qua/decision.md` · `ket-qua/diagnosis.json` · `ket-qua/present.pdf` (và `ket-qua/verdict_revised.json` nếu có)
- Báo cáo cá nhân: `101_NguyenVanBao.md`, `102_HoTrungKien.md`, `103_VuDuyKhanh.md`, `104_NguyenTuanDiep.md`

## 4. Kết luận sau phản biện và điều nhóm bỏ sót

- **Quyết định giữ / đổi (`lock-d25` → `submit-d25`):** Giữ nguyên toàn bộ **`6/6 Release`** như bản đã khóa trong `ket-qua/diagnosis.json` và `ket-qua/decision.md` (không tạo `verdict_revised.json`). Số liệu chứng minh: cả `6/6` lô đều về `L-NONE` trong `ket-qua/batch_report_sau_sua.json`; kết quả QC `60/60` box (`random.seed("004")`) cho thấy 4/4 lỗi cả lô đã được xử lý triệt để (`0 E7` ở `lo1`, `0 E1` ở `lo3`, `0 E3` nặng ở `lo4`, `0 E2` xe thật ở `lo6`). Tỷ lệ `E6` box ma xuất hiện lặp lại ở `lo1` (`2/9`), `lo3` (`3/9`), `lo6` (`8/12`) và chính lô chuẩn không cài lỗi `lo5` (`9/11`) là đặc thù chung của model PointPillars, đã ghi nhận ở `model_defect_report.md` nên theo bảng quyết định `README.md` vẫn giữ `Release`.
- **Điều nhóm bỏ sót / đã điều chỉnh (tổng hợp 4 thành viên ở Slide 4):**
  - `P1 (101)`: Lần đầu sửa tay trên CVAT Task `30` (`lo6`) xóa `126/192` box sẽ làm tăng công sửa → đổi sang `scripts/fix_lot.py --dz -0.45` giữ đủ `192` box theo `median_dz = -0,454 m`.
  - `P2 (102)`: Ban đầu ước lượng `lo1` lệch `(+0,21; −0,24) m` do `points_in` bị vỏ box gốc cắt cụt; khi tối ưu mật độ điểm non-ground cả 3 class mới xác định độ dịch thật là `(+0,40; −0,40) m`.
  - `P3 (103)`: Vòng 2 giữ yaw gốc ở `lo3` vì 2 box ở xa khó thấy đầu xe trên camera; sang Vòng 3 `P4` mở box gần (`s03f45:p2`, `8,3 m`) thấy lệch `165,6°` → nhóm xoay `38` `Cyclist`; đồng thời ghi nhận còn thiếu lượt xác minh `rechecked` sau xoay của `lo3` và Vòng 3 của `lo5` trong nhật ký T4.
  - `P4 (104)`: Ban đầu định giữ `lo3` (`Rework`) khi soi box ở `~22,7 m`; nhờ đổi sang mở box gần (`8,3 m`, `510` điểm) mới đủ bằng chứng sửa `lo3_fixed.json` về `Release`.
- **Bài học rút ra:** Không thể tin `pp_score` hay số điểm LiDAR đơn lẻ (`s01f18:p9` `score=0,92` nhưng `0` điểm; `s03f14:p14` `1.223` điểm nhưng là bụi cây; `lo3` xoay `180°` giữ nguyên hình hộp LiDAR 2D). Cần kết hợp thống kê cấp lô (`batch_checks.py`) để khoanh mẫu, đối chiếu mặt đất cục bộ + ảnh camera trên CVAT, và tách lỗi hệ thống `L-*` khỏi lỗi rải rác của model.
