# TEAM · Day 25

- Mã nhóm: `<MÃ_NHÓM>` (điền khi Coach công bố, ví dụ `N03`)
- Lớp: `K5-L23` (cập nhật nếu Coach công bố khác)

Mỗi người có một mã vai `P1` … `P4`; dùng đúng mã này trong mọi nhật ký (`audit_log.csv`, `qc.csv`). T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603104 | Nguyễn Văn Bảo (@baobao201) | P1 | Lead: máy chung (6 lô), CVAT lo6, kế hoạch T2 (audit_plan.md), Git Gate (15:00, lock-d25, submit-d25), TK-1, present.pdf, group_report.md |
| 2A202603090 | Hồ Trung Kiên (@TrungKien0905) | P2 | Script & Sửa lô: CVAT lo1-lo2, T3 (src/batch_checks.py, batch_report.json, script_note.md), hỗ trợ fix_lot.py, batch_report_sau_sua.json, bảng thống kê T5, TK-2, QC lo1-lo2 |
| 2A202603142 | Vũ Duy Khanh (@o0DzeroK0o) | P3 | Nhật ký & Lỗi model: CVAT lo3-lo4, giữ ngân sách 40 lượt (audit_log.csv, fix_log.csv), T5 (model_defect_report.md, điều phối TK-1..TK-4, viết TK-3), QC lo3-lo4 |
| 2A202603057 | Nguyễn Tuấn Điệp (@diepnguyentuan) | P4 | Mốc đối chiếu & QC: CVAT lo5 + task T1 Day 24, T1 (prelabel_report.md), rà soát bằng chứng phiếu T5, T6 (tổng hợp qc.csv, decision.md, diagnosis.json), QC lo5 |

> [!WARNING]
> **Lưu ý kiểm tra `labkit` với MSSV có chữ (`2A...`):** Hiện tại [`labkit/git_gate.py`](labkit/git_gate.py#L36-L58) đang dùng regex `[0-9]+` cho MSSV ở bảng `## Thành viên` và tên file `report/team/<MSSV>_<HoTen>.md`. **Không tự ý sửa `labkit/git_gate.py`**; P1 cần hỏi Coach ngay đầu buổi (trước 14:10) để xác nhận giữ `2A...` hay dùng phần số (`202603104`, `202603090`, `202603142`, `202603057`) cho đồng bộ cả `TEAM.md` và tên báo cáo cá nhân.

## Chia vòng

**Nhóm 4 người** (áp dụng cho nhóm)

| Vòng | P1 (Bảo) | P2 (Kiên) | P3 (Khanh) | P4 (Điệp) |
| --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script (không mở CVAT) | lo1, lo2 | lo3, lo4 | lo5 | lo6 |
| 2 · Mở box và sửa (ngồi đúng máy host của mình) | lo6 (nhận từ P4) | lo1, lo2 (nhận từ P1) | lo3, lo4 (nhận từ P2) | lo5 (nhận từ P3) |
| 3 · Xác minh sau sửa (≥ 2 box khác, sang máy host của lô) | lo5 (máy P4) | lo6 (máy P1) | lo1, lo2 (máy P2) | lo3, lo4 (máy P3) |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Nguyễn Văn Bảo (@baobao201) |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Hồ Trung Kiên (@TrungKien0905) |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Vũ Duy Khanh (@o0DzeroK0o) |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Nguyễn Tuấn Điệp (@diepnguyentuan) |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | Kiêm nhiệm: P1 · Nguyễn Văn Bảo (nhắc giờ, đổi vòng, tên tệp, ghép slide) |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.

## Phân bổ máy CVAT, phụ thuộc & Guideline

| Thành viên | Mã vai | Máy CVAT gốc (host task) | Quyền dữ liệu cục bộ | Guideline chi tiết |
| --- | --- | --- | --- | --- |
| Nguyễn Văn Bảo (@baobao201) | `P1` | `D25-<MÃ_NHÓM>-lo6` | Máy chung: đủ `data/lo1` … `data/lo6` | [P1-NguyenVanBao.md](guidelines/P1-NguyenVanBao.md) |
| Hồ Trung Kiên (@TrungKien0905) | `P2` | `D25-<MÃ_NHÓM>-lo1`, `D25-<MÃ_NHÓM>-lo2` | Đủ `data/lo1` … `data/lo6` để viết & chạy script | [P2-HoTrungKien.md](guidelines/P2-HoTrungKien.md) |
| Vũ Duy Khanh (@o0DzeroK0o) | `P3` | `D25-<MÃ_NHÓM>-lo3`, `D25-<MÃ_NHÓM>-lo4` | Tối thiểu `data/lo3`, `data/lo4` (khuyến nghị đủ 6 lô) | [P3-VuDuyKhanh.md](guidelines/P3-VuDuyKhanh.md) |
| Nguyễn Tuấn Điệp (@diepnguyentuan) | `P4` | `D25-<MÃ_NHÓM>-lo5` + task 1 frame Day 24 (T1) | Tối thiểu `data/lo5` + frame Day 24 (khuyến nghị đủ 6 lô) | [P4-NguyenTuanDiep.md](guidelines/P4-NguyenTuanDiep.md) |

Xem bản đồ luồng song song, điểm phụ thuộc (ai chờ ai) và bảng sở hữu toàn bộ file nộp tại [guidelines/README.md](guidelines/README.md).
