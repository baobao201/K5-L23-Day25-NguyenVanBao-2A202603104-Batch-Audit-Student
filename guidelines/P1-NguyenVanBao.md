# Guideline Cá Nhân · P1 · Nguyễn Văn Bảo (Lead)

- **Mã vai:** `P1` (dùng đúng `P1` trong mọi nhật ký `audit_log.csv`, `qc.csv`)
- **MSSV:** `2A202603104` · **GitHub:** `@baobao201`
- **Vai trò chính:** **Lead** — Chủ máy chung (giữ đủ 6 lô `data/lo1` … `data/lo6`), host task CVAT gốc `D25-004-lo6`, phụ trách kế hoạch T2 (`audit_plan.md`), điều phối giờ/vòng T4, kiểm soát Git Gate (`15:00`, `lock-d25`, `submit-d25`), ghép slide `present.pdf` và hoàn thiện `group_report.md`.
- **Bản đồ nhóm:** Xem [guidelines/README.md](README.md) để nắm luồng toàn nhóm.

---

## 1. Tóm tắt Song song vs. Phụ thuộc của P1

| Giai đoạn | Việc P1 làm SONG SONG | P1 phải ĐỢI ai | Ai đang ĐỢI P1 |
| --- | --- | --- | --- |
| **Pre-lab** | Tạo fork public, mời 3 bạn làm collaborator, tải `d25-lots.enc`, kiểm tra `.venv` & CVAT | — | P2, P3, P4 đợi URL fork để clone |
| **14:00–14:10** | Giải nén 6 lô, tạo task CVAT `lo6`, hỏi Coach vụ regex MSSV `2A...` trong `labkit/git_gate.py` | Đợi Coach công bố **mật khẩu gói** & **mã nhóm** | P2, P3, P4 đợi mã nhóm & kết quả hỏi Coach vụ MSSV |
| **T1 (14:10–14:40)** | Chạy `--counts`, chép & dựng khung `ket-qua/audit_plan.md` | — | Cả nhóm đợi khung kế hoạch để điền |
| **T2 (14:40–15:00)** | Soạn Mục 1 (giả thuyết ≥ 3) của `audit_plan.md` | Đợi P2 (Mục 2), P3 (Mục 3), P4 (Mục 4) gửi trước **14:50** | Coach & cả nhóm đợi P1 **`git push` trước 15:00** |
| **T3 (15:00–15:50)** | Review ngưỡng & code `batch_rule_*` cùng P2, nhắc giờ | Đợi P2 chạy xong `batch_report.json` | — |
| **T4 Vòng 1 (15:50–16:05)** | Đọc báo cáo script của **`lo1`, `lo2`** (KHÔNG mở CVAT) | Đợi `ket-qua/batch_report.json` của P2 | **P2** đợi ghi chú `lo1, lo2` để mở box Vòng 2 |
| **T4 Vòng 2 (16:05–16:30)** | Mở box & sửa **`lo6`** trên máy mình, gửi dòng log cho P3 | Đợi **P4** bàn giao ghi chú đọc script của `lo6` | **P2** đợi sang máy P1 xác minh `lo6` ở Vòng 3; **P3** đợi log |
| **T4 Vòng 3 (16:30–16:42)** | Sang máy **P4** xác minh ≥ 2 box khác của **`lo5`**, gửi log cho P3 | Đợi P4 sửa xong `lo5` | **P2** đợi file `lo6_fixed.json` (nếu có) để chạy lại script |
| **T5 (16:45–17:10)** | Viết `ket-qua/tickets/TK-1.md`, rà soát nguyên nhân gốc với P3 | — | P3 đợi `TK-1.md` để đủ ≥ 3 phiếu |
| **T6 (17:10–17:25)** | Rút `qc.csv`, chấm QC **`lo6`**, rà soát `decision.md` & `diagnosis.json` | Đợi P4 tổng hợp xong `qc.csv`, `decision.md`, `diagnosis.json` trước **17:22** | Cả nhóm đợi P1 chạy `labkit --checkpoint lock` & push tag **`lock-d25`** đúng **17:25** |
| **T7–T8 & Nộp** | Điều phối phản biện, ghép `ket-qua/present.pdf`, viết `verdict_revised.json` (nếu đổi), chốt `group_report.md` & báo cáo cá nhân | Đợi P2 (Slide 3), P3 (Slide 2, 5), P4 (Slide 1, 4) và 3 báo cáo cá nhân đã push | Cả nhóm đợi tag **`submit-d25`** để lấy URL nộp lên LMS |

---

## 2. Danh sách file P1 tạo / sở hữu

| Đường dẫn file | Nguồn / Template | Thời hạn xong | Ghi chú quan trọng |
| --- | --- | --- | --- |
| `TEAM.md` | Có sẵn (đã điền sẵn) | Trước `lock-d25` | Cập nhật `TEAM.md` (đã điền mã nhóm `004`) & kiểm tra cột MSSV sau khi hỏi Coach |
| `ket-qua/audit_plan.md` | Chép từ `templates/audit_plan.md` | **Push trước 15:00** | Đủ ≥ 3 giả thuyết bác bỏ được bằng số, tổng ngân sách = `40` |
| `ket-qua/lo6_fixed.json` | Output `scripts/fix_lot.py` | Trước **16:42** (chỉ tạo nếu `lo6` có lỗi cả lô) | Không tự sửa nếu `lo6` không có lỗi hàng loạt |
| `ket-qua/tickets/TK-1.md` | Chép từ `templates/ticket.md` | Trước **17:08** | Có số liệu và ví dụ `frame`, `box_id` cụ thể |
| `ket-qua/present.pdf` | Xuất PDF 5 slide (từ PowerPoint/Canva/Google Slides) | Trước **17:40** / `submit-d25` | **CHỈ dùng bảng/biểu đồ/sơ đồ; CẤM ảnh camera/CVAT/BEV** |
| `ket-qua/verdict_revised.json` | Chép từ `templates/verdict_revised.example.json` | Sau T8 (chỉ tạo NẾU đổi quyết định) | Tuyệt đối không tạo trước `lock-d25`; giữ nguyên `diagnosis.json` |
| `report/team/group_report.md` | Có sẵn (đã tạo khung) | Trước `submit-d25` | Điền bảng 6 lô & kết luận sau phản biện |
| `report/team/<MSSV>_NguyenVanBao.md` | Theo `ngay-25/phieu-ca-nhan.md` | Trước `submit-d25` | Dùng đúng MSSV khớp `TEAM.md` (`2A202603104` hoặc theo chỉ dẫn Coach) + 3 câu Exit Ticket |

---

## 3. Quy trình & Lệnh chi tiết theo từng mốc thời gian

### Chặng 0 · Chuẩn bị trước giờ lab (Pre-lab)
1. Kiểm tra fork public đúng quy ước tên trong [SUBMISSION.md](../SUBMISSION.md) (ví dụ `K5-L23-DAY25-<TenNhom>-Batch-Audit`) và đảm bảo đã mời `@TrungKien0905`, `@o0DzeroK0o`, `@diepnguyentuan` làm collaborator.
2. Tạo và kích hoạt môi trường ảo, kiểm tra starter & tải `d25-lots.enc` (163.952.712 byte):

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python check_setup.py
curl.exe -fL -o d25-lots.enc https://github.com/VinUni-AI20k/K5-L23-Day25-Batch-Audit-Student/releases/download/d25-lots-v1/d25-lots.enc
```

**Git Bash / Linux / macOS:**
```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python check_setup.py
curl -fL -o d25-lots.enc https://github.com/VinUni-AI20k/K5-L23-Day25-Batch-Audit-Student/releases/download/d25-lots-v1/d25-lots.enc
```
3. Bật Docker CVAT local tại `http://localhost:8080`.

### 14:00–14:10 · Nhận lô, hỏi Coach & tạo task CVAT `lo6`
1. **Hỏi Coach ngay việc quan trọng:** Cho Coach xem MSSV nhóm có tiền tố `2A` (`2A202603104`...) trong khi [labkit/git_gate.py](../labkit/git_gate.py#L36-L58) đang kiểm `[0-9]+`. Hỏi Coach xem nên giữ `2A...` hay bỏ `2A` chỉ ghi phần số ở `TEAM.md` và `report/team/<MSSV>_<HoTen>.md`. Cập nhật `TEAM.md` (kiểm tra lại mã nhóm `004` và MSSV thống nhất) rồi commit & push luôn.
2. Khi Coach đọc mật khẩu, tạo thư mục nộp/nháp, giải nén đủ 6 lô vào `data/` và tạo riêng task CVAT cho `lo6` (thay `<TAI_KHOAN>` bằng tài khoản CVAT trên máy bạn):
```sh
python -c "from pathlib import Path; Path('ket-qua/tickets').mkdir(parents=True, exist_ok=True); Path('local').mkdir(exist_ok=True)"
python -m labkit.vault unlock d25-lots.enc --out data
python check_setup.py --data data --cvat-url http://localhost:8080
python scripts/prelabel.py create --group 004 --lot 6 --host http://localhost:8080 --user <TAI_KHOAN>
```
*(Nếu `check_setup.py` báo lệch phiên bản `cvat-sdk`, chạy đúng lệnh `pip install` mà `check_setup.py` in ra.)*

### 14:10–14:40 · T1 (Song song với P4)
P4 chạy mốc đối chiếu trên frame Day 24. Trong lúc đó P1 chạy thống kê sơ bộ (chỉ xem số đếm, **không mở box 6 lô**):
```sh
python check_setup.py --data data --counts
```
Chép `templates/audit_plan.md` thành `ket-qua/audit_plan.md` và soạn trước **Mục 1 (≥ 3 giả thuyết bác bỏ được bằng số)**.

### 14:40–15:00 · T2 — Chốt & Push kế hoạch trước 15:00 (Hạn Git 1)
1. Nhận Mục 2 (từ P2), Mục 3 (từ P3 — đảm bảo tổng = **40** lượt, tính cả nếu T1 có lỡ mở box thuộc 6 lô), Mục 4 (từ P4) trước **14:50**.
2. Kiểm tra lại `ket-qua/audit_plan.md`, chạy `labkit` và push lên GitHub **trước 15:00**:
```sh
python -m labkit --checkpoint plan
git add TEAM.md guidelines ket-qua/audit_plan.md report/team/group_report.md
git commit -m "Lock Day 25 audit plan"
git push
```
3. Mở trang GitHub của nhóm kiểm tra lại `ket-qua/audit_plan.md` đã hiển thị trước 15:00. *(Nếu sau 15:00 phải đổi kế hoạch, giữ nguyên phần trên và thêm dòng `thay đổi <hh:mm>: <gì> vì <lý do>` vào Mục 5.)*

### 15:00–15:50 · T3 (Hỗ trợ P2)
Cùng P2 kiểm tra logic các hàm `batch_rule_*` trong `src/batch_checks.py` (so với Mục 2 của `audit_plan.md`). Nhắc P2 chạy `python -m labkit --checkpoint script` và push trước **15:50**.

### 15:50–16:45 · T4 — Điều phối 3 vòng & Xác minh
Nhắc cả nhóm đổi vòng đúng giờ (15:50 → 16:05 → 16:30 → 16:42) và gửi mỗi lần mở box cho P3 ghi vào `audit_log.csv`:
- **Vòng 1 (15:50–16:05):** Kéo `batch_report.json` của P2 về, đọc báo cáo của **`lo1` và `lo2`** (không mở CVAT), tóm tắt điểm bất thường bàn giao cho **P2** lúc 16:05.
- **Vòng 2 (16:05–16:30):** Nhận tóm tắt **`lo6`** từ **P4**. Mở box nghi ngờ trên task `D25-004-lo6` (máy P1; nghi lỗi cả lô mở tối đa 3 box, nhớ gửi chi tiết cho P3 ghi `audit_log.csv`). Nếu `lo6` thật sự có lỗi cả lô, chạy lệnh sửa (tham số ví dụ, thay bằng số thực đo được):
  ```sh
  # Chạy thử ra local/ trước nếu chưa chắc tham số:
  python scripts/fix_lot.py data/lo6/prelabel.json --out local/lo6_test.json --dz -0.4
  # Chốt bản chính thức vào ket-qua/:
  python scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.4
  ```
  Nếu muốn kiểm tra trực quan bản sửa trong CVAT, tạo 1 task mới từ `data/lo6/cvat.zip` rồi đẩy bản sửa:
  ```sh
  python scripts/prelabel.py push ket-qua/lo6_fixed.json --host http://localhost:8080 --user <TAI_KHOAN> --task <TASK_MOI_ID>
  ```
  Gửi dòng log phép sửa cho P3 ghi `fix_log.csv`.
- **Vòng 3 (16:30–16:42):** Di chuyển sang máy **P4** (hoặc màn hình của P4), mở ≥ 2 box khác của **`lo5`** để xác minh sau sửa (báo P3 ghi `opened=Y`, `pass=3`, `reviewer=P1`).
- **Chốt T4 (16:42–16:45):** Đảm bảo các file `lo<n>_fixed.json` của cả 4 người được push lên repo về máy chung, để P2 chạy `batch_report_sau_sua.json` và P3 chạy `audit_report.py`. Sau đó P1 chạy:
  ```sh
  git pull --rebase
  python -m labkit --checkpoint audit
  ```

### 16:45–17:10 · T5 (Song song)
Chép `templates/ticket.md` thành `ket-qua/tickets/TK-1.md`, điền đầy đủ các trường (`Mã`, `Batch`, `Mức`, `Kiểu`, `Hiện tượng` có số, `Bằng chứng`, `Ví dụ` frame/box_id, `Tác động`, `Đề nghị`, `Đã làm`). Hỗ trợ P3 rà soát bảng nguyên nhân gốc (`nhãn`, `model`, `cảm biến`, `quy trình`) trong `model_defect_report.md`.

### 17:10–17:25 · T6 — Rút mẫu QC & Khóa bài `lock-d25` (Hạn Git 2)
1. Ngay khi `17:10`, trên máy chung (đã có đủ `data/` và tất cả `ket-qua/lo*_fixed.json`), chạy lệnh rút mẫu QC bằng đúng `004` làm seed:
```sh
python scripts/qc_sample.py draw data --group 004 --fixed ket-qua --out ket-qua/qc.csv
```
2. Push hoặc gửi `ket-qua/qc.csv` cho cả nhóm ngay lập tức. P1 chấm phần **`lo6`** trên máy mình (nhờ tìm box theo `frame` + `box_id` trong `lo6_fixed.json` hoặc `prelabel.json` để lấy `pp_id` rồi mở trong CVAT; ghi `reviewer=P1`, `code=OK` với `level` rỗng hoặc `E1–E8` với `nang`/`chinh`/`nhe`; **không sửa `lot_sha256`**). Gửi kết quả cho P4 tổng hợp trước **17:19**.
3. Sau khi P4 hoàn tất `ket-qua/qc.csv`, `ket-qua/decision.md` và `ket-qua/diagnosis.json`, P1 pull về máy chung và chạy tuần tự bộ lệnh khóa bài lúc **17:25**:
```sh
git pull --rebase
git add TEAM.md src ket-qua
python -m labkit --checkpoint lock
```
*(Nếu `labkit` báo lỗi hoặc thiếu trường: sửa ngay, chạy lại `git add` rồi chạy lại `python -m labkit --checkpoint lock` cho tới khi trả về mã thoát 0 `Đủ cấu trúc hồ sơ ở mốc lock`.)*
Khi đã pass `--checkpoint lock`:
```sh
git commit -m "Lock Day 25 audit"
git tag lock-d25
git push --atomic origin HEAD refs/tags/lock-d25
```

### 17:25–18:00 & Sau T8 · Phản biện & Nộp `submit-d25` (Hạn Git 3)
1. **T7 (17:25–17:40):** Ghi nhận đáp án thật từ Coach, mỗi thành viên viết 1 câu "điều tôi bỏ sót" đưa vào Slide 4.
2. **T8 (17:40–18:00):** Trình bày 3 phút, phản biện 4 phút. Chuẩn bị sẵn số liệu từ `audit_log.csv`, `batch_report.json`, `qc.csv`.
3. **Sau T8:**
   - Tổng hợp 5 slide từ P4 (Slide 1, 4), P3 (Slide 2, 5), P2 (Slide 3) thành **`ket-qua/present.pdf`** (tuyệt đối không có ảnh camera/CVAT/BEV).
   - Nếu đổi quyết định sau phản biện: chép `templates/verdict_revised.example.json` thành **`ket-qua/verdict_revised.json`**, điền phán quyết mới, `evidence` mới và `root_cause` (nếu là Hold/Rework). **Không sửa `ket-qua/diagnosis.json`**.
   - Hoàn thiện [`report/team/group_report.md`](../report/team/group_report.md).
   - Tự viết báo cáo cá nhân `report/team/<MSSV>_NguyenVanBao.md` (theo [ngay-25/phieu-ca-nhan.md](../ngay-25/phieu-ca-nhan.md)) gồm bảng công việc và **3 câu Exit Ticket** ở cuối.
   - Đợi cả P2, P3, P4 hoàn thành & push báo cáo cá nhân, sau đó chạy bộ lệnh nộp bài cuối:
```sh
git pull --rebase
git add ket-qua report/team
python -m labkit --checkpoint submit
git commit -m "Submit Day 25"
git tag submit-d25
git push --atomic origin HEAD refs/tags/submit-d25
```
4. Cuối cùng, **chính P1** (và cả 3 bạn còn lại) tự nộp **URL fork public** lên LMS đúng hạn (mặc định 11:59 GMT+7 ngày hôm sau nếu học ca chiều).
