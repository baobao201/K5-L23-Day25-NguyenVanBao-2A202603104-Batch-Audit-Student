
# Báo cáo nhóm · Day 25

- **Mã nhóm:** `<MÃ_NHÓM>` (điền khi Coach công bố)
- **Lớp / Level:** `K5-L23`
- **Điều phối & Hướng dẫn chi tiết:** [TEAM.md](../../TEAM.md) · [guidelines/README.md](../../guidelines/README.md)

## 1. Phân công nhóm (4 thành viên)

| Mã vai | MSSV | Họ và tên | GitHub | Máy CVAT gốc | Nhiệm vụ chính | Báo cáo cá nhân |
| --- | --- | --- | --- | --- | --- | --- |
| `P1` | `2A202603104` | Nguyễn Văn Bảo (Lead) | `@baobao201` | `lo6` (máy chung 6 lô) | Kế hoạch T2 (`audit_plan.md`), Git Gate (`15:00`, `lock-d25`, `submit-d25`), `TK-1`, `present.pdf`, `group_report.md` | `2A202603104_NguyenVanBao.md` |
| `P2` | `2A202603090` | Hồ Trung Kiên | `@TrungKien0905` | `lo1`, `lo2` | Script T3 (`src/batch_checks.py`, `batch_report.json`, `script_note.md`), hỗ trợ `fix_lot.py`, `batch_report_sau_sua.json`, bảng T5, `TK-2`, QC `lo1–lo2` | `2A202603090_HoTrungKien.md` |
| `P3` | `2A202603142` | Vũ Duy Khanh | `@o0DzeroK0o` | `lo3`, `lo4` | Nhật ký & ngân sách 40 lượt (`audit_log.csv`, `fix_log.csv`), T5 (`model_defect_report.md`, `TK-3`, điều phối ≥ 3 tickets), QC `lo3–lo4` | `2A202603142_VuDuyKhanh.md` |
| `P4` | `2A202603057` | Nguyễn Tuấn Điệp | `@diepnguyentuan` | `lo5` (+ frame T1) | Mốc đối chiếu T1 (`prelabel_report.md`), T6 (`qc.csv`, `decision.md`, `diagnosis.json`), rà soát bằng chứng tickets, QC `lo5` | `2A202603057_NguyenTuanDiep.md` |

> Lưu ý: Kiểm tra lại với Coach về tiền tố `2A` trong tên file báo cáo cá nhân trước `submit-d25` (xem cảnh báo `labkit/git_gate.py` trong [guidelines/README.md](../../guidelines/README.md)).

## 2. Bảng tổng hợp 6 lô (Batch)

| Lô | Chẩn đoán ban đầu (`L-*`) | Phép sửa giữ lại (`lo<n>_fixed.json`) | Kết quả QC (`n`, lỗi `nang`/`chinh`) | Quyết định ban đầu (`lock-d25`) | Quyết định cuối (`submit-d25`) | Nguyên nhân gốc |
| --- | --- | --- | --- | --- | --- | --- |
| `lo1` | | | | | | |
| `lo2` | | | | | | |
| `lo3` | | | | | | |
| `lo4` | | | | | | |
| `lo5` | | | | | | |
| `lo6` | | | | | | |

## 3. Dẫn chứng trong thư mục bài nộp

- Thư mục bài nộp: [ket-qua/](../../ket-qua/)
- Kế hoạch & ngân sách: `ket-qua/audit_plan.md` · `ket-qua/audit_log.csv` · `ket-qua/fix_log.csv`
- Script & chẩn đoán: `src/batch_checks.py` · `ket-qua/batch_report.json` · `ket-qua/batch_report_sau_sua.json` · `ket-qua/script_note.md`
- Mốc đối chiếu & lỗi model: `ket-qua/prelabel_report.md` · `ket-qua/model_defect_report.md` · `ket-qua/tickets/`
- QC, quyết định & phản biện: `ket-qua/qc.csv` · `ket-qua/decision.md` · `ket-qua/diagnosis.json` · `ket-qua/present.pdf` (và `ket-qua/verdict_revised.json` nếu có)

## 4. Kết luận sau phản biện và điều nhóm bỏ sót

- **Quyết định giữ / đổi sau T7–T8 (kèm số liệu):** `<điền sau T8>`
- **Điều nhóm bỏ sót:** `<tổng hợp từ 4 thành viên ở slide 4>`
- **Bài học rút ra:** `<tóm tắt từ slide 5>`
