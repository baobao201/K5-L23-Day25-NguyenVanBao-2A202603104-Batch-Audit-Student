# Guideline Cá Nhân · P3 · Vũ Duy Khanh (Nhật ký, Ngân sách & Lỗi Model)

- **Mã vai:** `P3` (dùng đúng `P3` trong mọi nhật ký `audit_log.csv`, `qc.csv`)
- **MSSV:** `2A202603142` · **GitHub:** `@o0DzeroK0o`
- **Vai trò chính:** **Phụ trách Nhật ký & Báo cáo lỗi model** — Thủ quỹ ngân sách **40 lượt mở box** (`audit_log.csv`, `fix_log.csv`), chạy `audit_report.py`, viết `model_defect_report.md`, viết `TK-3.md` và điều phối đủ ≥ 3 phiếu lỗi (`tickets/TK-*.md`). Host task CVAT gốc: `D25-<MÃ_NHÓM>-lo3` và `D25-<MÃ_NHÓM>-lo4`.
- **Bản đồ nhóm:** Xem [guidelines/README.md](README.md).

---

## 1. Tóm tắt Song song vs. Phụ thuộc của P3

| Giai đoạn | Việc P3 làm SONG SONG | P3 phải ĐỢI ai | Ai đang ĐỢI P3 |
| --- | --- | --- | --- |
| **Pre-lab** | Cài `.venv`, kiểm tra CVAT local, tải `d25-lots.enc`, đọc mẫu `audit_log.csv`, `fix_log.csv`, `model_defect_report.md`, `ticket.md` | Đợi P1 gửi URL fork public | — |
| **14:00–14:10** | Giải nén gói lô vào `data/`, tạo task CVAT `lo3` và `lo4` | Đợi Coach công bố **mật khẩu** & **mã nhóm** | — |
| **T1 (14:10–14:40)** | Chép `templates/audit_log.csv` & `templates/fix_log.csv` sang `ket-qua/`; chuẩn bị tóm tắt lỗi Day 24 của nhóm | — | — |
| **T2 (14:40–15:00)** | Soạn **Mục 3 (Chia ngân sách 40 lượt & cách rút box)** gửi P1 trước **14:50** | — | **P1** đợi Mục 3 để push `audit_plan.md` trước 15:00 |
| **T3 (15:00–15:50)** | Soạn sẵn khung `ket-qua/model_defect_report.md` (Mục 4 đối chiếu Day 24), nháp Slide 2 & Slide 5 trong `local/` | — | — |
| **T4 Vòng 1 (15:50–16:05)** | Đọc báo cáo script của **`lo5`** (KHÔNG mở CVAT) | Đợi `ket-qua/batch_report.json` từ P2 | **P4** đợi ghi chú `lo5` lúc 16:05 |
| **T4 Vòng 2 (16:05–16:30)** | Mở box & sửa **`lo3`, `lo4`** trên máy mình + **liên tục ghi `audit_log.csv` & `fix_log.csv`** cho cả 4 người | Đợi **P2** bàn giao ghi chú `lo3, lo4`; đợi cả 4 người gửi dòng log | **P4** đợi sang máy P3 xác minh `lo3, lo4`; cả nhóm đợi cảnh báo ngân sách |
| **T4 Vòng 3 (16:30–16:42)** | Sang máy **P2** xác minh ≥ 2 box khác của **`lo1`, `lo2`** + cập nhật `audit_log.csv` & `fix_log.csv` | Đợi P2 sửa xong `lo1, lo2` | **P1** đợi `audit_log.csv` & `fix_log.csv` hoàn chỉnh lúc 16:42 |
| **T5 (16:45–17:10)** | Viết **`ket-qua/model_defect_report.md`** + **`ket-qua/tickets/TK-3.md`** + đôn đốc TK-1, TK-2 | Đợi **P2** gửi bảng `class × khoảng cách × batch` (trước 16:55) và P1/P2 gửi `TK-1, TK-2` | **P4** đợi bằng chứng T5 để đối chiếu sang `diagnosis.json` |
| **T6 (17:10–17:25)** | Chấm QC cho **`lo3`, `lo4`** | Đợi P1 chạy `qc_sample.py draw` chia `qc.csv` | **P4** đợi kết quả chấm QC `lo3, lo4` trước **17:19** |
| **T7–T8 & Nộp** | Làm **Slide 2** (Ngân sách) & **Slide 5** (Bài học), tự viết báo cáo cá nhân + 3 câu Exit Ticket | Đợi đáp án Coach ở T7 | **P1** đợi Slide 2, 5 và báo cáo cá nhân để push `submit-d25` |

---

## 2. Danh sách file P3 tạo / sở hữu

| Đường dẫn file | Nguồn / Template | Thời hạn xong | Ghi chú quan trọng |
| --- | --- | --- | --- |
| `ket-qua/audit_log.csv` | Chép từ `templates/audit_log.csv` | Chốt lúc **16:42** | Tổng dòng `opened=Y` **≤ 40** (vượt mỗi 5 lượt trừ 1 điểm); đủ 12 cột |
| `ket-qua/fix_log.csv` | Chép từ `templates/fix_log.csv` | Chốt lúc **16:42** | Đủ 10 cột, mỗi phép chạy `fix_lot.py` giữ lại ghi 1 dòng |
| `ket-qua/lo3_fixed.json`, `ket-qua/lo4_fixed.json` | Output `scripts/fix_lot.py` | Trước **16:30** | Chỉ tạo cho lô nào thật sự có lỗi cả lô |
| `ket-qua/model_defect_report.md` | Chép từ `templates/model_defect_report.md` | Trước **17:10** | Có bảng class × khoảng cách × batch, đối chiếu ≥ 2 điểm yếu Day 24, nguyên nhân gốc, mục Chưa xem |
| `ket-qua/tickets/TK-3.md` | Chép từ `templates/ticket.md` | Trước **17:08** | Điều phối nhóm đủ tối thiểu 3 phiếu (`TK-1`, `TK-2`, `TK-3`) |
| `report/team/<MSSV>_VuDuyKhanh.md` | Theo `ngay-25/phieu-ca-nhan.md` | Trước `submit-d25` | Kiểm tra MSSV khớp `TEAM.md` (theo chỉ dẫn Coach về tiền tố `2A`) + 3 câu Exit Ticket |

---

## 3. Quy trình & Lệnh chi tiết theo từng mốc thời gian

### Chặng 0 · Pre-lab
1. Clone fork của nhóm sau khi P1 gửi link, cài `.venv` và tải `d25-lots.enc`:

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python check_setup.py
curl.exe -fL -o d25-lots.enc https://github.com/VinUni-AI20k/K5-L23-Day25-Batch-Audit-Student/releases/download/d25-lots-v1/d25-lots.enc
```
*(Nếu dùng Git Bash/Linux/macOS: thay `.venv/bin/activate` và `curl -fL`.)*

### 14:00–14:10 · Giải nén gói lô & tạo task CVAT `lo3`, `lo4`
*(Có thể giải nén đủ 6 lô để tiện tra cứu khi viết báo cáo, hoặc chỉ kiểm các lô được giao bằng `--lots lo3 lo4`.)*
```sh
python -c "from pathlib import Path; Path('ket-qua/tickets').mkdir(parents=True, exist_ok=True); Path('local').mkdir(exist_ok=True)"
python -m labkit.vault unlock d25-lots.enc --out data
python check_setup.py --data data --lots lo3 lo4 --cvat-url http://localhost:8080
python scripts/prelabel.py create --group <NHOM> --lot 3 --lot 4 --host http://localhost:8080 --user <TAI_KHOAN>
```

### 14:10–15:00 · T1 & T2 (Song song)
1. Chép mẫu CSV sang `ket-qua/` để sẵn sàng dùng:
   - `templates/audit_log.csv` → `ket-qua/audit_log.csv` (12 cột: `lot,frame,box_id,class,pass,reviewer,opened,code,level,scope,fixed,note`)
   - `templates/fix_log.csv` → `ket-qua/fix_log.csv` (10 cột: `lot,scope,class,param,value,reason,n_boxes,before,after,rechecked`)
2. Soạn **Mục 3 (Ngân sách 40 lần mở box)** cho `audit_plan.md` và gửi **P1** trước **14:50**:
   - Đề xuất phân bổ hợp lý (tổng = 40): ví dụ Vòng 2 mỗi lô 3–4 lượt (~22 lượt), Vòng 3 mỗi lô 2 lượt (12 lượt), Dự phòng (6 lượt) — và hỏi **P4** xem T1 có lỡ mở box nào của 6 lô không (nếu có phải trừ vào cột `T1 đã mở`).
   - Ghi rõ cách rút box (ví dụ: `3 box bị script cảnh báo + 2 box ngẫu nhiên ở vùng nghi vấn`).

### 15:00–15:50 · T3 (Chuẩn bị cho T5)
- Chép `templates/model_defect_report.md` sang `ket-qua/model_defect_report.md`.
- Điền trước **Mục 4 (So với Day 24)**: rà lại ít nhất **2 điểm yếu của nhóm ở Day 24** (ví dụ: lệch tâm `E7`, quên gắn cờ/lệch độ cao `E2`, hoặc sai hướng `E1` ở class nhỏ) để lát nữa đối chiếu với lỗi model Day 25.

### 15:50–16:45 · T4 — 3 vòng & Thủ quỹ 40 lượt
- **Vòng 1 (15:50–16:05):** Đọc `batch_report.json` và `flags.csv` của **`lo5`** (không mở CVAT), tóm tắt điểm nghi vấn & danh sách box nên mở bàn giao cho **P4**.
- **Vòng 2 (16:05–16:30):** Nhận tóm tắt **`lo3`, `lo4`** từ **P2**.
  - Mở box nghi ngờ trên task `D25-<NHOM>-lo3` và `D25-<NHOM>-lo4` trên máy mình (mỗi lô nghi lỗi cả lô mở tối đa 3 box).
  - Nếu xác nhận lỗi cả lô, dùng `scripts/fix_lot.py` sửa (thử ra `local/` trước, kiểm tra ổn mới ghi vào `ket-qua/lo3_fixed.json` hoặc `ket-qua/lo4_fixed.json`):
    ```sh
    python scripts/fix_lot.py data/lo3/prelabel.json --out ket-qua/lo3_fixed.json --dz -0.4
    ```
- **Vòng 3 (16:30–16:42):** Sang máy **P2**, mở ≥ 2 box khác của **`lo1`, `lo2`** để xác minh sau sửa.
- **Nhiệm vụ XUYÊN SUỐT T4 (Quản lý log & ngân sách):**
  - Mỗi khi bất kỳ thành viên nào (`P1–P4`) mở box ở Vòng 2 hoặc Vòng 3, thu dòng ghi vào `ket-qua/audit_log.csv`.
  - **Quy chuẩn bắt buộc của `audit_log.csv`:**
    - `opened`: chỉ là `Y` hoặc `N` (dòng `opened=Y` mới trừ vào ngân sách 40; dòng `reviewer` không được để trống khi `opened=Y`, chỉ ghi `P1`, `P2`, `P3`, hoặc `P4` — **không ghi tên thật**).
    - `code`: để trống hoặc `OK` hoặc `E1`..`E8`. `level`: `nang`, `chinh`, `nhe`.
    - Nếu ghi chú `note` có dấu phẩy `,`, nhớ bọc toàn bộ ô `note` trong dấu ngoặc kép `"..."` để không sai số cột CSV!
  - Mỗi khi có phép sửa được giữ lại, ghi một dòng vào `ket-qua/fix_log.csv`.
  - Chạy kiểm tra ngân sách giữa T4 (lúc ~16:25) và cuối T4 (lúc 16:42):
    ```sh
    python scripts/audit_report.py ket-qua/audit_log.csv
    ```
  - Cảnh báo ngay cả nhóm trên kênh chat nếu tổng `opened` tiến sát `36/40`.
  - Commit & push trước **16:45**:
    ```sh
    git add ket-qua/audit_log.csv ket-qua/fix_log.csv ket-qua/lo3_fixed.json ket-qua/lo4_fixed.json
    git commit -m "Update audit_log, fix_log and P3 fixed lots"
    git push
    ```
    *(Bỏ `lo3_fixed.json` hoặc `lo4_fixed.json` khỏi `git add` nếu lô đó không sửa.)*

### 16:45–17:10 · T5 — Báo cáo lỗi model & Phiếu lỗi
1. Nhận bảng thống kê `Batch × Class × (< 15m | 15–30m | 30–50m)` từ **P2**, điền vào **Mục 2** của `ket-qua/model_defect_report.md` (nhớ ghi cột `Nguồn số`, ví dụ `flags.csv + batch_report.json`).
2. Điền đầy đủ **Mục 1 (Tóm tắt 3–5 câu)**, **Mục 3 (Nguyên nhân gốc: chỉ dùng `nhãn`, `model`, `cảm biến`, hoặc `quy trình` + bằng chứng)**, **Mục 4 (So với ≥ 2 điểm yếu Day 24)**, và **Mục 5 (Chưa xem — trung thực nêu các class/khoảng cách chưa kịp mở box)**.
3. Chép `templates/ticket.md` thành `ket-qua/tickets/TK-3.md` và viết đầy đủ các trường (có số, ví dụ `frame` + `box_id`, không đính kèm ảnh). Đôn đốc P1 hoàn thành `TK-1.md`, P2 hoàn thành `TK-2.md` trước **17:08**.
4. Commit & push trước **17:10**:
```sh
git add ket-qua/model_defect_report.md ket-qua/tickets/TK-3.md
git commit -m "Add model defect report and TK-3"
git push
```

### 17:10–17:25 · T6 — Chấm QC `lo3`, `lo4`
1. Đợi P1 rút và push `ket-qua/qc.csv` (~17:12), `git pull --rebase`.
2. Trên máy mình, chấm toàn bộ box của **`lo3`, `lo4`** trong `qc.csv` (mở box bằng `pp_id` tra từ `ket-qua/lo<n>_fixed.json` hoặc `data/lo<n>/prelabel.json`; điền `reviewer=P3`, `code=OK` + `level` rỗng hoặc `code=E1..E8` + `level=nang/chinh/nhe`; **không sửa `lot_sha256`**).
3. Gửi kết quả các dòng `lo3`, `lo4` cho **P4** trước **17:19**.

### 17:25–18:00 & Sau T8 · Slide 2, Slide 5 & Báo cáo cá nhân
1. Sau T7, dùng output của `python scripts/audit_report.py ket-qua/audit_log.csv` làm **Slide 2** (Ngân sách đã dùng theo lô & theo người) và soạn **Slide 5** (Một bài học về việc tin kết quả của model), gửi cho P1 ghép vào `present.pdf`. Gửi 1 dòng "điều tôi bỏ sót" cho Slide 4.
2. Tự viết báo cáo cá nhân `report/team/<MSSV>_VuDuyKhanh.md` (dùng đúng MSSV thống nhất với `TEAM.md`), theo cấu trúc [ngay-25/phieu-ca-nhan.md](../ngay-25/phieu-ca-nhan.md) kèm **3 câu Exit Ticket** ở cuối.
3. Commit & push trước `submit-d25`:
```sh
git pull --rebase
git add report/team/*_VuDuyKhanh.md
git commit -m "Add P3 individual report"
git push
```
4. Sau khi P1 báo đã push `submit-d25`, **tự nộp URL fork public** lên LMS bằng tài khoản cá nhân.
