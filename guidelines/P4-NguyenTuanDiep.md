# Guideline Cá Nhân · P4 · Nguyễn Tuấn Điệp (T1 Mốc đối chiếu & T6 QC / Quyết định)

- **Mã vai:** `P4` (dùng đúng `P4` trong mọi nhật ký `audit_log.csv`, `qc.csv`)
- **MSSV:** `2A202603057` · **GitHub:** `@diepnguyentuan`
- **Vai trò chính:** **Phụ trách T1 & T6 (QC, Quyết định)** — Thực hiện chặng T1 đo mốc đối chiếu trên frame Day 24 (`ket-qua/prelabel_report.md`), tổng hợp `ket-qua/qc.csv`, chạy `qc_sample.py summary`, hoàn thiện `ket-qua/decision.md` & `ket-qua/diagnosis.json` ở T6. Host task CVAT gốc: `D25-<MÃ_NHÓM>-lo5` (+ task CVAT riêng cho 1 frame Day 24 ở T1).
- **Bản đồ nhóm:** Xem [guidelines/README.md](README.md).

---

## 1. Tóm tắt Song song vs. Phụ thuộc của P4

| Giai đoạn | Việc P4 làm SONG SONG | P4 phải ĐỢI ai | Ai đang ĐỢI P4 |
| --- | --- | --- | --- |
| **Pre-lab** | Cài `.venv`, kiểm tra CVAT, tải `d25-lots.enc`, **chuẩn bị sẵn `local/t1_pp.json` và `local/day24_v1.csv` từ Day 14/Day 24** | Đợi P1 gửi URL fork public | — |
| **14:00–14:10** | Giải nén gói lô vào `data/`, tạo task CVAT `lo5` | Đợi Coach công bố **mật khẩu**, **mã nhóm** (và frame Day 24 nếu thiếu) | — |
| **T1 (14:10–14:40)** | **TRỌNG TÂM P4:** Tạo task CVAT 1 frame Day 24, sửa 10 box đầu, chạy `prelabel.py cost` + `checks.py` → `ket-qua/prelabel_report.md` | — | **P1** (nếu cần số liệu T1); cả nhóm |
| **T2 (14:40–15:00)** | Soạn **Mục 4 (Khi nào dừng, khi nào kết luận)** gửi P1 trước **14:50** | — | **P1** đợi Mục 4 để push `audit_plan.md` trước 15:00 |
| **T3 (15:00–15:50)** | Tạo khung sẵn `ket-qua/decision.md` & `ket-qua/diagnosis.json`, chạy thử `qc_sample.py` ra `local/` | — | — |
| **T4 Vòng 1 (15:50–16:05)** | Đọc báo cáo script của **`lo6`** (KHÔNG mở CVAT) | Đợi `ket-qua/batch_report.json` của P2 | **P1** đợi ghi chú `lo6` lúc 16:05 |
| **T4 Vòng 2 (16:05–16:30)** | Mở box & sửa **`lo5`** trên máy mình, gửi dòng log cho P3 | Đợi **P3** bàn giao ghi chú `lo5` | **P1** đợi sang máy P4 xác minh `lo5` ở Vòng 3; **P3** đợi log |
| **T4 Vòng 3 (16:30–16:42)** | Sang máy **P3** xác minh ≥ 2 box khác của **`lo3`, `lo4`**, gửi log cho P3 | Đợi P3 sửa xong `lo3, lo4` | **P3** đợi xác nhận `rechecked` |
| **T5 (16:45–17:10)** | Rà soát chéo bằng chứng trong `TK-1..TK-3`, viết `ket-qua/tickets/TK-4.md` (nếu có vấn đề thứ 4) | Đợi P1, P2, P3 có draft phiếu lỗi | P3 & P1 |
| **T6 (17:10–17:25)** | **TRỌNG TÂM P4:** Chấm QC **`lo5`**, gộp `qc.csv`, chạy `qc_sample.py summary`, chốt `decision.md` & `diagnosis.json` | Đợi **P1** chạy `qc_sample.py draw`; đợi P1, P2, P3 gửi kết quả QC trước **17:19** | **P1** đợi bộ 3 file T6 trước **17:22** để kịp chạy `--checkpoint lock` & push tag `lock-d25` đúng **17:25** |
| **T7–T8 & Nộp** | Làm **Slide 1** & **Slide 4**, phối hợp P1 viết `verdict_revised.json` (nếu đổi), tự viết báo cáo cá nhân + 3 câu Exit Ticket | Đợi đáp án Coach ở T7 & phiên phản biện T8 | **P1** đợi Slide 1, 4 và báo cáo cá nhân để push `submit-d25` |

---

## 2. Danh sách file P4 tạo / sở hữu

| Đường dẫn file | Nguồn / Template | Thời hạn xong | Ghi chú quan trọng |
| --- | --- | --- | --- |
| `ket-qua/prelabel_report.md` | Chép từ `templates/prelabel_report.md` | Trước **14:40** (chậm nhất trước `lock-d25`) | Đủ bảng 3 lệnh `cost`, 3 box tin, 3 box không tin |
| `ket-qua/lo5_fixed.json` | Output `scripts/fix_lot.py` | Trước **16:30** | Chỉ tạo nếu `lo5` thật sự có lỗi cả lô |
| `ket-qua/tickets/TK-4.md` | Chép từ `templates/ticket.md` (tùy chọn) | Trước **17:08** | Viết thêm nếu phát hiện vấn đề thứ 4 hoặc rà soát bằng chứng cho `TK-1..TK-3` |
| `ket-qua/qc.csv` | Nhận bản draw từ P1, gộp kết quả cả 4 người | Trước **17:21** | Đủ ≥ 60 box (≥ 8/lô), KHÔNG sửa `lot_sha256`, `OK` để trống `level` |
| `ket-qua/decision.md` | Chép từ `templates/decision.md` | Trước **17:22** | BẮT BUỘC có dòng khớp mẫu `random.seed("<MÃ_NHÓM>")` |
| `ket-qua/diagnosis.json` | Chép từ `templates/diagnosis.example.json` | Trước **17:22** | Đủ 6 lô `lo1..lo6`; `final_file` đúng tên `lo<n>_fixed.json` hoặc `""`; Hold/Rework cần `root_cause` |
| `report/team/<MSSV>_NguyenTuanDiep.md` | Theo `ngay-25/phieu-ca-nhan.md` | Trước `submit-d25` | Kiểm tra MSSV khớp `TEAM.md` (theo chỉ dẫn Coach về tiền tố `2A`) + 3 câu Exit Ticket |

---

## 3. Quy trình & Lệnh chi tiết theo từng mốc thời gian

### Chặng 0 · Pre-lab (Đặc biệt quan trọng với P4!)
1. Clone fork của nhóm, cài `.venv` và tải `d25-lots.enc`:

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python check_setup.py
curl.exe -fL -o d25-lots.enc https://github.com/VinUni-AI20k/K5-L23-Day25-Batch-Audit-Student/releases/download/d25-lots-v1/d25-lots.enc
```
*(Nếu dùng Git Bash/Linux/macOS: thay `.venv/bin/activate` và `curl -fL`.)*

2. **Chuẩn bị trước nguyên liệu cho T1 (làm ở repo Day 14 & Day 24):**
   - Chọn 1 frame Day 24 của nhóm (ví dụ `s01f02`) và lấy bản CSV Day 24 v1 mà Coach chỉ định, lưu vào repo Day 25 thành `local/day24_v1.csv`.
   - Ở repo **Day 14** (`K5-L23-Day14-PointPillars-Prelabel`, dùng venv có PyTorch của Day 14), chạy:
     ```sh
     python scripts/pp_prelabel.py --data "DATA_VF" --frames s01f02 --out day25_t1_pp.json
     ```
     *(Thêm `--config best_config.json` nếu nhóm có cấu hình Day 14.)* Chép file kết quả sang repo Day 25 thành `local/t1_pp.json`.
   - Nếu thiếu point cloud, bản v1 hoặc model, báo ngay Coach đầu giờ (14:00) để nhận frame có sẵn.

### 14:00–14:10 · Giải nén gói lô & tạo task CVAT `lo5`
```sh
python -c "from pathlib import Path; Path('ket-qua/tickets').mkdir(parents=True, exist_ok=True); Path('local').mkdir(exist_ok=True)"
python -m labkit.vault unlock d25-lots.enc --out data
python check_setup.py --data data --lots lo5 --cvat-url http://localhost:8080
python scripts/prelabel.py create --group <NHOM> --lot 5 --host http://localhost:8080 --user <TAI_KHOAN>
```

### 14:10–14:40 · T1 — Đo mốc đối chiếu (Trọng tâm của P4)
> [!CAUTION]
> T1 làm trên **1 frame Day 24**, KHÔNG làm trên 6 lô hôm nay (nếu mở box của 6 lô trong T1 phải ghi `audit_log.csv` và bị trừ vào ngân sách 40).

1. Trong CVAT (`http://localhost:8080`), tạo **1 task 3D riêng cho T1** chỉ chứa 1 frame Day 24 đó (tên file PCD phải dạng `sSSfII.pcd`, dùng bộ nhãn `templates/cvat_labels.json` ở tab Raw). Ghi lại `<TASK_T1_ID>` và `<JOB_T1_ID>`.
2. Đẩy pre-label vào task T1 và chuyển JSON sang CSV:
```sh
python scripts/prelabel.py push local/t1_pp.json --host http://localhost:8080 --user <TAI_KHOAN> --task <TASK_T1_ID>
python scripts/prelabel.py to-csv local/t1_pp.json --out local/t1_pre.csv
```
3. Mở job `<JOB_T1_ID>` trên CVAT, xử lý **10 box đầu theo `pp_id`**: giữ nguyên, sửa lại cho khớp hoặc xóa nếu box ma. Ghi nhận các vật có thật mà model bỏ sót, rồi bấm **Save** trong CVAT.
4. Xuất snapshot sau sửa và chạy **3 lệnh `cost`** (thay `s01f02` bằng tên frame thật):
```sh
python scripts/quality_3d.py fetch-job --host http://localhost:8080 --user <TAI_KHOAN> --job <JOB_T1_ID> --out local/t1_final.csv
python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s01f02
python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame s01f02
python scripts/prelabel.py cost local/t1_final.csv local/day24_v1.csv --frame s01f02
```
5. Chạy thêm `checks.py` ở repo **Day 24** trên `local/t1_pre.csv` (với `--data-vf` trỏ dữ liệu Day 24) để xem nó bắt được lỗi nào và bỏ sót lỗi nào.
6. Chép `templates/prelabel_report.md` thành `ket-qua/prelabel_report.md`, điền đầy đủ bảng 3 dòng so sánh, công tiết kiệm được, 1 lỗi `checks.py` bắt được / 1 lỗi bỏ sót, bảng **3 box tôi tin** và **3 box tôi không tin** (có `pp_score`), rồi commit & push:
```sh
git add ket-qua/prelabel_report.md
git commit -m "Add T1 prelabel report"
git push
```

### 14:40–15:00 · T2 (Đóng góp Mục 4)
Soạn **Mục 4 (Khi nào dừng, khi nào kết luận)** của `audit_plan.md` và gửi **P1** trước **14:50**:
- Khi script cảnh báo một lô: mở tối đa 3 box, xem góc nhìn bên + ảnh camera để xác nhận trước khi sửa cả lô.
- Coi lô không có lỗi cả lô khi không có chỉ số vượt ngưỡng rõ rệt; vẫn mở ngẫu nhiên 2 box (trong tổng ngân sách) để tránh bỏ sót.
- Kết luận lỗi cả lô khi cùng một mã `L-*` lặp lại trên cùng class với độ lệch vượt ngưỡng và xác nhận được trên ≥ 2–3 box đã mở.

### 15:00–15:50 · T3 (Chuẩn bị sẵn khung T6)
- Chép `templates/decision.md` → `ket-qua/decision.md` (điền sẵn dòng `Seed QC: random.seed("<NHOM>")`).
- Chép `templates/diagnosis.example.json` → `ket-qua/diagnosis.json`, mở rộng sẵn khung đủ 6 khóa `"lo1"`, `"lo2"`, `"lo3"`, `"lo4"`, `"lo5"`, `"lo6"` và `"group": "<NHOM>"`.

### 15:50–16:45 · T4 — 3 vòng & Chuẩn bị dữ liệu cho `diagnosis.json`
- **Vòng 1 (15:50–16:05):** Đọc `ket-qua/batch_report.json` cho **`lo6`** (không mở CVAT), tóm tắt bàn giao cho **P1** lúc 16:05.
- **Vòng 2 (16:05–16:30):** Nhận tóm tắt **`lo5`** từ **P3**. Mở box nghi ngờ trên task `D25-<NHOM>-lo5` (nhớ gửi dòng log cho P3). Nếu xác nhận lỗi cả lô, chạy `fix_lot.py`:
  ```sh
  python scripts/fix_lot.py data/lo5/prelabel.json --out ket-qua/lo5_fixed.json --dz -0.4
  ```
  *(Thay bằng tham số thực đo được; thử ra `local/` trước nếu chưa chắc; gửi dòng log sửa cho P3 và push `ket-qua/lo5_fixed.json` trước 16:42.)*
- **Vòng 3 (16:30–16:42):** Sang máy **P3**, mở ≥ 2 box khác của **`lo3`, `lo4`** để xác minh sau sửa (nhắn P3 ghi `opened=Y`, `pass=3`, `reviewer=P4`).

### 16:45–17:10 · T5 (Rà soát bằng chứng phiếu lỗi)
- Rà lại các phiếu `TK-1.md`, `TK-2.md`, `TK-3.md` xem mỗi phiếu đã có số liệu + `frame`, `box_id` khớp `audit_log.csv` và `batch_report.json` chưa. Nếu nhóm phát hiện thêm lỗi đáng chú ý thứ 4, viết `ket-qua/tickets/TK-4.md`.

### 17:10–17:25 · T6 — Chấm QC, Tổng hợp & Chốt `decision.md` + `diagnosis.json` (Trọng tâm!)
1. Đợi **P1** chạy `qc_sample.py draw` và push `ket-qua/qc.csv` (~17:12), `git pull --rebase`.
2. Trên máy mình, chấm toàn bộ box thuộc **`lo5`** trong `qc.csv`.
3. Nhận kết quả chấm QC `lo1, lo2` (từ P2), `lo3, lo4` (từ P3), `lo6` (từ P1) trước **17:19**, ghép vào `ket-qua/qc.csv`.
   - **Kiểm tra kỹ từng dòng trong `qc.csv`:**
     - **KHÔNG sửa** 5 cột đầu (`lot, frame, box_id, class, lot_sha256`).
     - `reviewer`: `P1`, `P2`, `P3` hoặc `P4` (không để trống).
     - Box đúng: `code` = `OK` và `level` = **rỗng** `""`.
     - Box sai: `code` thuộc `E1`..`E8` và `level` thuộc `nang`, `chinh`, `nhe`.
4. Chạy tổng hợp QC (trên máy đủ `data/` và `ket-qua/*_fixed.json`, hoặc phối hợp P1 chạy trên máy chung):
```sh
python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua
```
5. Hoàn thiện **`ket-qua/decision.md`**:
   - Ghi đủ bảng 6 lô (`Quyết định`, `Lỗi hàng loạt`, `Số lỗi chinh`, `Số lỗi nang`, `Nguyên nhân gốc`, `Số liệu`).
   - Phải có đúng chuỗi `random.seed("<NHOM>")` và số box đã kiểm (`>= 60` hoặc số thực tế nếu toàn tập < 60).
6. Hoàn thiện **`ket-qua/diagnosis.json`** đủ 6 lô `lo1..lo6` (tham khảo [templates/diagnosis.example.json](../templates/diagnosis.example.json)):
   - `flag`: `true` nếu `type != "L-NONE"`, ngược lại `false` (hai trường phải khớp nhau).
   - `type`: một trong `L-YAW`, `L-SIZE`, `L-Z`, `L-XY`, `L-OTHER`, `L-NONE`.
   - `verdict`: `Release`, `Hold`, hoặc `Rework` (xét trên **bản sau sửa** theo bảng trong [README.md](../README.md#tra-cứu-nhanh)).
   - `root_cause`: bắt buộc phải là một trong `nhãn`, `model`, `cảm biến`, `quy trình` nếu `verdict` là `Hold` hoặc `Rework`.
   - `final_file`: điền chính xác `"lo<n>_fixed.json"` nếu file đó tồn tại trong `ket-qua/`, để chuỗi rỗng `""` nếu giữ `prelabel.json` gốc.
   - **Trường hợp đặc biệt (lô < 8 box đủ điều kiện QC):** Chọn `verdict: "Hold"` và thêm trường `"qc_shortfall": "Còn <k> box trong bán kính 50 m sau sửa"`.
7. Commit & push trước **17:22** để P1 kịp khóa tag `lock-d25` lúc **17:25**:
```sh
git add ket-qua/qc.csv ket-qua/decision.md ket-qua/diagnosis.json
git commit -m "Complete T6 QC, decision and diagnosis"
git push
```

### 17:25–18:00 & Sau T8 · Slide 1, Slide 4 & Báo cáo cá nhân
1. Làm **Slide 1** (Lô hỏng và số liệu) và khung **Slide 4** (Quyết định, nguyên nhân gốc, tổng hợp 4 dòng "điều tôi bỏ sót", số liệu giữ/đổi quyết định).
2. Nếu sau phản biện T8 nhóm quyết định đổi phán quyết cho lô nào: cùng P1 tạo **`ket-qua/verdict_revised.json`** theo [templates/verdict_revised.example.json](../templates/verdict_revised.example.json) (nhớ điền `root_cause` nếu phán quyết mới là `Hold` hoặc `Rework`, và **tuyệt đối không sửa `diagnosis.json`**).
3. Tự viết báo cáo cá nhân `report/team/<MSSV>_NguyenTuanDiep.md` (dùng đúng MSSV thống nhất với `TEAM.md`), theo [ngay-25/phieu-ca-nhan.md](../ngay-25/phieu-ca-nhan.md) kèm **3 câu Exit Ticket** ở cuối.
4. Commit & push trước `submit-d25`:
```sh
git pull --rebase
git add report/team/*_NguyenTuanDiep.md
git commit -m "Add P4 individual report"
git push
```
5. Sau khi P1 báo đã push `submit-d25`, **tự nộp URL fork public** lên LMS bằng tài khoản cá nhân.
