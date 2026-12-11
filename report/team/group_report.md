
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
| `lo1` | `L-XY` (`Cyclist offset=0,321 m`, `E6=18`) | `lo1_fixed.json` (`--dx -0.4 --dy 0.4`, `220` box, `rechecked=Y`) | *(Chờ P2 chốt 9/9)* | `Release` | `<chờ sau T8>` | `quy trình` |
| `lo2` | `L-NONE` (`Bus n=2 < 5`, sạch cấp lô) | Giữ `prelabel.json` gốc | *(Chờ P2 chốt 8/8)* | `Release` | `<chờ sau T8>` | `-` |
| `lo3` | `L-YAW` (`7/10` cặp song song ngược `>135°`) | `lo3_fixed.json` (`--class Cyclist --dyaw 3.1416`, `38` box) | `9/9` (`0` `nang`, `5` `chinh`: `3 E6, 1 E2, 1 E3`; `3 OK`, `1 E8 nhe`) | `Release` | `<chờ sau T8>` | `nhãn` |
| `lo4` | `L-SIZE` (`Car 0/135` Bảng 4.3, `E3=48`) | `lo4_fixed.json` (`--class Car --scale-* 1.16 --keep-base`, `rechecked=Y`) | `11/11` (`1` `nang`, `1` `chinh`: `2 E2`; `6 OK`, `3 E3 nhe`) | `Release` | `<chờ sau T8>` | `quy trình` |
| `lo5` | `L-NONE` (lỗi lẻ `E6` box ma model) | Giữ `prelabel.json` gốc | `11/11` (`0` `nang`, `10` `chinh`: `9 E6 + 1 E2`) | `Release` | `<chờ sau T8>` | `-` |
| `lo6` | `L-Z` (`Car b-gz=+0,518 m`, `E2=135/192`) | `lo6_fixed.json` (`--dz -0.45`, `192` box, `rechecked=Y`) | `12/12` (`0` `nang`, `8` `chinh`: `8 E6`) | `Release` | `<chờ sau T8>` | `quy trình` |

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

- **Quyết định giữ / đổi sau T7–T8 (kèm số liệu):** `<điền sau T8>`
- **Điều nhóm bỏ sót:** `<tổng hợp từ 4 thành viên ở slide 4>`
- **Bài học rút ra:** `<tóm tắt từ slide 5>`
