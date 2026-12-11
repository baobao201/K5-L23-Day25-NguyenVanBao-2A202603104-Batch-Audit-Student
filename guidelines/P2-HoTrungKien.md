# Guideline Cá Nhân · P2 · Hồ Trung Kiên (Script & Sửa lô)

- **Mã vai:** `P2` (dùng đúng `P2` trong mọi nhật ký `audit_log.csv`, `qc.csv`)
- **MSSV:** `2A202603090` · **GitHub:** `@TrungKien0905`
- **Vai trò chính:** **Phụ trách Script** — Phát triển quy tắc đo cả lô trong `src/batch_checks.py`, chạy `batch_report.json`, `flags.csv`, viết `script_note.md`, chạy `batch_report_sau_sua.json`, hỗ trợ nhóm dùng `scripts/fix_lot.py` (tạo `src/fix_lot.py` chỉ khi có chỉnh sửa code công cụ). Host task CVAT gốc: `D25-<MÃ_NHÓM>-lo1` và `D25-<MÃ_NHÓM>-lo2`.
- **Bản đồ nhóm:** Xem [guidelines/README.md](README.md).

---

## 1. Tóm tắt Song song vs. Phụ thuộc của P2

| Giai đoạn | Việc P2 làm SONG SONG | P2 phải ĐỢI ai | Ai đang ĐỢI P2 |
| --- | --- | --- | --- |
| **Pre-lab** | Cài `.venv`, kiểm tra CVAT local, tải `d25-lots.enc`, đọc trước `src/batch_checks.py` & `scripts/fix_lot.py` | Đợi P1 gửi URL fork public | — |
| **14:00–14:10** | Giải nén đủ 6 lô vào `data/`, tạo task CVAT `lo1` và `lo2` | Đợi Coach công bố **mật khẩu** & **mã nhóm** | — |
| **T1 (14:10–14:40)** | Phác thảo công thức các hàm `batch_rule_*` trong `src/batch_checks.py` | — | — |
| **T2 (14:40–15:00)** | Soạn **Mục 2 (Thống kê sẽ tính & ngưỡng)** gửi P1 trước **14:50** | — | **P1** đợi Mục 2 để ghép & push `audit_plan.md` trước 15:00 |
| **T3 (15:00–15:50)** | **ĐƯỜNG GĂNG:** Viết `src/batch_checks.py`, chạy `batch_report.json` + `flags.csv`, viết `script_note.md`, chạy `--checkpoint script` | Đợi `audit_plan.md` chốt ngưỡng (15:00) | **CẢ NHÓM** đợi `batch_report.json` lúc **15:50** để bắt đầu T4 Vòng 1 |
| **T4 Vòng 1 (15:50–16:05)** | Đọc báo cáo script của **`lo3`, `lo4`** (KHÔNG mở CVAT) | Đợi `batch_report.json` của chính mình | **P3** đợi ghi chú `lo3, lo4` lúc 16:05 |
| **T4 Vòng 2 (16:05–16:30)** | Mở box & sửa **`lo1`, `lo2`** trên máy mình, gửi dòng log cho P3 | Đợi **P1** bàn giao ghi chú `lo1, lo2` | **P3** đợi sang máy P2 xác minh `lo1, lo2` ở Vòng 3; **P3** đợi log |
| **T4 Vòng 3 (16:30–16:42)** | Sang máy **P1** xác minh ≥ 2 box khác của **`lo6`**, gửi log cho P3 | Đợi P1 sửa xong `lo6` | **P3** đợi xác nhận `rechecked` |
| **Cuối T4 (16:42–16:45)** | Chạy `batch_checks.py --fixed` → `batch_report_sau_sua.json` | Đợi P1, P3, P4 push các file `lo*_fixed.json` | **P1** đợi để chạy `labkit --checkpoint audit` |
| **T5 (16:45–17:10)** | Chạy script tính bảng `class × khoảng cách × batch` gửi P3; viết `ket-qua/tickets/TK-2.md` | — | **P3** đợi bảng số liệu để hoàn thành `model_defect_report.md` |
| **T6 (17:10–17:25)** | Chấm QC cho **`lo1`, `lo2`** (nếu nhiều box nhờ P1/P4 chia bớt) | Đợi P1 chạy `qc_sample.py draw` chia `qc.csv` | **P4** đợi kết quả chấm QC `lo1, lo2` trước **17:19** |
| **T7–T8 & Nộp** | Làm **Slide 3** (Script đúng/nhầm), tự viết báo cáo cá nhân + 3 câu Exit Ticket | Đợi đáp án Coach ở T7 để rà sót | **P1** đợi Slide 3 và file báo cáo cá nhân để push `submit-d25` |

---

## 2. Danh sách file P2 tạo / sở hữu

| Đường dẫn file | Nguồn / Template | Thời hạn xong | Ghi chú quan trọng |
| --- | --- | --- | --- |
| `src/batch_checks.py` | Sửa trực tiếp từ starter có sẵn | Trước **15:45** | Thêm các hàm `batch_rule_*`, KHÔNG phá vỡ `rule_*` cũ hay format JSON |
| `src/fix_lot.py` | Chép từ `scripts/fix_lot.py` (CHỈ khi nhóm sửa code công cụ) | Trước `lock-d25` | Nếu dùng nguyên `scripts/fix_lot.py` thì **không cần** tạo file này |
| `ket-qua/batch_report.json` | Output của `src/batch_checks.py` | Trước **15:50** | Phải đủ cả 6 lô `lo1`..`lo6`, đúng JSON schema |
| `ket-qua/flags.csv` | Output của `src/batch_checks.py --flags` | Trước **15:50** | Ghi cờ từng box, rất hữu ích cho Vòng 1 T4 |
| `ket-qua/script_note.md` | Chép từ `templates/script_note.md` | Trước **15:50** | Nêu quy tắc bắt được gì, cảnh báo nhầm & thứ script bỏ sót |
| `ket-qua/lo1_fixed.json`, `ket-qua/lo2_fixed.json` | Output `scripts/fix_lot.py` | Trước **16:30** | Chỉ tạo cho lô nào thật sự có lỗi cả lô |
| `ket-qua/batch_report_sau_sua.json` | Output `src/batch_checks.py --fixed ket-qua` | Trước **16:45** | Kiểm tra lại toàn bộ 6 lô sau khi ghép các bản sửa |
| `ket-qua/tickets/TK-2.md` | Chép từ `templates/ticket.md` | Trước **17:08** | Có số liệu và `frame`, `box_id` cụ thể |
| `report/team/<MSSV>_HoTrungKien.md` | Theo `ngay-25/phieu-ca-nhan.md` | Trước `submit-d25` | Kiểm tra MSSV khớp `TEAM.md` (theo chỉ dẫn Coach về tiền tố `2A`) + 3 câu Exit Ticket |

---

## 3. Quy trình & Lệnh chi tiết theo từng mốc thời gian

### Chặng 0 · Pre-lab
1. Clone fork của nhóm sau khi P1 gửi link, cài `.venv` và kiểm tra setup:

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python check_setup.py
curl.exe -fL -o d25-lots.enc https://github.com/VinUni-AI20k/K5-L23-Day25-Batch-Audit-Student/releases/download/d25-lots-v1/d25-lots.enc
```
*(Nếu dùng Git Bash/Linux/macOS: thay `.venv/bin/activate` và `curl -fL`.)*
2. Đọc kỹ [src/batch_checks.py](../src/batch_checks.py) để nắm sẵn `LotContext` (`ctx.ground_z(box)`, `ctx.points_in(box)`, `ctx.neighbors(box, radius)`), `SIZES` (Bảng 4.3) và `REF_BASE`.

### 14:00–14:10 · Giải nén đủ 6 lô & tạo task CVAT `lo1`, `lo2`
P2 cần **đủ 6 lô** trong `data/` để viết và chạy `src/batch_checks.py`, nhưng **chỉ tạo task CVAT cho lô 1 và lô 2**:
```sh
python -c "from pathlib import Path; Path('ket-qua/tickets').mkdir(parents=True, exist_ok=True); Path('local').mkdir(exist_ok=True)"
python -m labkit.vault unlock d25-lots.enc --out data
python check_setup.py --data data --cvat-url http://localhost:8080
python scripts/prelabel.py create --group <NHOM> --lot 1 --lot 2 --host http://localhost:8080 --user <TAI_KHOAN>
```

### 14:10–15:00 · T1 & T2 (Song song)
- Dựa vào bảng chỉ số trong [ngay-25/lab-25.md](../ngay-25/lab-25.md#t3--viết-script-đo-cả-batch-15001550), chốt các chỉ số và ngưỡng cảnh báo cho **Mục 2** của `audit_plan.md` rồi gửi cho **P1** trước **14:50**.
- Lưu ý: KHÔNG mở xem box 6 lô trên CVAT trong lúc này để không phạm ngân sách 40 lượt.

### 15:00–15:50 · T3 — Viết `src/batch_checks.py` (Đường găng!)
1. Mở [src/batch_checks.py](../src/batch_checks.py). Starter đã có sẵn `batch_rule_base` (kiểm `L-Z`). Bạn cần viết thêm các hàm `batch_rule_*` (mỗi hàm nhận `(lot, ctx)` và trả về `{"flag": bool, "type": "L-...", "evidence": {...}}` với `type` thuộc `("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")`):
   - **Kích thước (`L-SIZE`):** Tính trung vị `l, w, h` theo từng class (khi đủ số box, vd `n >= 5`) và tỉ lệ box nằm trong khoảng Bảng 4.3 (`SIZES[cls]`). Gắn cờ nếu trung vị lệch rõ hoặc tỉ lệ nằm trong Bảng 4.3 tụt thấp bất thường so với các lô khác.
   - **Độ cao đáy (`L-Z`):** Nâng cấp hoặc bổ sung `batch_rule_base`: ngoài so `base(box)` với `REF_BASE`, tính thêm độ lệch `base(box) - ctx.ground_z(box)` (chỉ tính các box có `ground_z is not None`) để tránh nhầm đường dốc!
   - **Lệch tâm mặt bằng (`L-XY`):** Với các box có `len(ctx.points_in(box)) >= 5`, tính độ lệch giữa tâm `(box["x"], box["y"])` và trung bình/trung vị `(x, y)` của các điểm `ctx.points_in(box)` (hoặc chiếu theo trục dọc/ngang của box) để phát hiện lô bị dịch ngang `dx/dy`.
   - **Ngược hướng (`L-YAW`):** Kiểm tra tỉ lệ `Cyclist` quay ngược (`yaw_diff > 135°`) so với `Car` gần nhất trong bán kính 8 m (`ctx.neighbors(box, 8.0)`). Lưu ý: đây mới là dấu hiệu nghi vấn, ghi rõ vào `evidence` cần mở ảnh camera ít nhất 2 lần để xác nhận!
   - **Tổng hợp tỉ lệ cờ box (`E2`, `E3`, `E6`):** Thống kê tỉ lệ box bị cảnh báo theo từng mã E trong mỗi lô để phát hiện dấu hiệu bất thường.
2. **Kiểm tra hợp lệ của mọi `batch_rule_*`:**
   - Khi một lô KHÔNG có lỗi nào được phát hiện bởi các `batch_rule_*`, `run()` tự động ghi `L-NONE` với `flag: false`.
   - Chỉ đặt `flag: true` khi độ lệch rõ và đủ mẫu (tránh cảnh báo nhầm, vì báo lỗi cả lô ở lô không có lỗi bị **trừ điểm** trong Rubric!).
3. Chạy xuất báo cáo và cờ từng box:
```sh
python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
```
4. Chép `templates/script_note.md` thành `ket-qua/script_note.md`, điền đủ 3 ý (quy tắc bắt được gì với ngưỡng nào; cảnh báo nhầm đã thấy; thứ script không bắt được như `E5` thiếu box / `E1` ở lô ít xe & cách bù bằng mở box).
5. Kiểm tra mốc `script` và push ngay trước **15:50** để cả nhóm vào T4:
```sh
python -m labkit --checkpoint script
git add src/batch_checks.py ket-qua/batch_report.json ket-qua/flags.csv ket-qua/script_note.md
git commit -m "Add T3 batch checks and report"
git push
```

### 15:50–16:45 · T4 — 3 vòng & Sửa lô
- **Vòng 1 (15:50–16:05):** Đọc `ket-qua/batch_report.json` và `ket-qua/flags.csv` cho **`lo3`, `lo4`** (không mở CVAT). Tóm tắt: class nào có cờ, ngưỡng lệch bao nhiêu, đề xuất tối đa 2–3 box cụ thể (`frame`, `box_id`) cần mở, bàn giao cho **P3** lúc 16:05.
- **Vòng 2 (16:05–16:30):** Nhận tóm tắt **`lo1`, `lo2`** từ **P1**.
  - Mở box nghi ngờ trên task `D25-<NHOM>-lo1`, `D25-<NHOM>-lo2` ở máy mình. **Mỗi lần mở box phải nhắn ngay cho P3** các trường: `lot, frame, box_id, class, pass=2, reviewer=P2, opened=Y, code, level, scope, fixed, note`.
  - Nếu có lỗi cả lô, thử tham số sửa ra `local/` trước, kiểm tra bằng `batch_checks.py` hoặc trực quan trong CVAT, thấy cải thiện mới xuất ra `ket-qua/lo<n>_fixed.json`:
    ```sh
    # Ví dụ sửa độ cao z cho Car ở lo1:
    python scripts/fix_lot.py data/lo1/prelabel.json --out ket-qua/lo1_fixed.json --class Car --dz -0.2
    # Ví dụ xoay ngược hướng 180 độ (pi rad ≈ 3.1416) hoặc co giãn kích thước (giữ đáy hộp):
    python scripts/fix_lot.py data/lo2/prelabel.json --out ket-qua/lo2_fixed.json --class Car --scale-l 0.9 --scale-w 0.9 --scale-h 0.9 --keep-base
    ```
    Gửi ngay thông tin phép sửa cho P3 ghi `fix_log.csv`.
- **Vòng 3 (16:30–16:42):** Sang máy **P1**, mở ≥ 2 box khác của **`lo6`** để xác minh sau sửa (nhắn P3 ghi `opened=Y`, `pass=3`, `reviewer=P2`).
- **Chốt T4 (16:42–16:45):** Push các file `lo1_fixed.json` / `lo2_fixed.json` (nếu có), sau đó `git pull --rebase` để lấy file `_fixed.json` của P1/P3/P4 và chạy lại script sau sửa:
```sh
git pull --rebase
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
git add ket-qua/lo1_fixed.json ket-qua/lo2_fixed.json ket-qua/batch_report_sau_sua.json
git commit -m "Update fixed lots and post-fix batch report"
git push
```
*(Nếu `lo1` hoặc `lo2` không sửa thì bỏ tên file đó khỏi lệnh `git add`.)*

### 16:45–17:10 · T5 (Song song)
1. **Ưu tiên ngay đầu T5 (16:45–16:55):** Viết một đoạn script Python ngắn trong `local/` (KHÔNG commit vào `src/` hay `ket-qua/`) để thống kê lỗi/cờ theo bảng `Batch × Class × (< 15 m | 15–30 m | 30–50 m)` từ `flags.csv` / `batch_report.json` / `prelabel.json` (tính khoảng cách `math.hypot(x, y)`), rồi gửi kết quả bảng số liệu cho **P3** đưa vào `model_defect_report.md`.
2. Chép `templates/ticket.md` thành `ket-qua/tickets/TK-2.md`, hoàn thiện 1 phiếu lỗi có số và ví dụ `frame`, `box_id` cụ thể, rồi commit & push trước **17:08**:
```sh
git add ket-qua/tickets/TK-2.md
git commit -m "Add ticket TK-2"
git push
```

### 17:10–17:25 · T6 — Chấm QC `lo1`, `lo2`
1. Đợi P1 chạy `qc_sample.py draw` và push `ket-qua/qc.csv` (lúc ~17:12), `git pull --rebase`.
2. Trên máy mình, mở CVAT task `lo1` và `lo2`, đối chiếu từng dòng thuộc `lo1`, `lo2` trong `qc.csv` (lấy `pp_id` từ `ket-qua/lo<n>_fixed.json` nếu lô đã sửa, hoặc `data/lo<n>/prelabel.json` nếu không sửa, bằng cặp `frame` + `box_id` `p<n>`).
3. Gửi danh sách dòng đã điền (`reviewer=P2`, `code=OK` với `level` rỗng, hoặc `code=E1..E8` với `level=nang/chinh/nhe`, giữ nguyên `lot_sha256`) cho **P4** trước **17:19**.

### 17:25–18:00 & Sau T8 · Slide 3 & Báo cáo cá nhân
1. Sau khi nghe Coach công bố đáp án ở T7, làm **Slide 3** (Script cảnh báo đúng ở lô nào, cảnh báo nhầm/bỏ sót chỗ nào kèm số liệu cụ thể) và gửi cho P1 trước khi ghép `present.pdf`. Gửi thêm 1 dòng "điều tôi bỏ sót" cho Slide 4.
2. Tạo báo cáo cá nhân `report/team/<MSSV>_HoTrungKien.md` (dùng đúng MSSV thống nhất với `TEAM.md`), chép cấu trúc từ [ngay-25/phieu-ca-nhan.md](../ngay-25/phieu-ca-nhan.md), điền đầy đủ bảng cá nhân và **3 câu Exit Ticket** ở cuối.
3. Commit & push báo cáo cá nhân để P1 gắn tag `submit-d25`:
```sh
git pull --rebase
git add report/team/*_HoTrungKien.md
git commit -m "Add P2 individual report"
git push
```
4. Sau khi P1 báo đã push `submit-d25`, **tự nộp URL fork public** của nhóm lên LMS bằng tài khoản cá nhân của mình.
