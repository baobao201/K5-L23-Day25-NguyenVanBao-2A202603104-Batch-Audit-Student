# Bản đồ điều phối nhóm · Day 25 (Batch Audit)

Tài liệu này là **bản đồ tổng thể** cho nhóm 4 thành viên: phân vai, phân bổ máy CVAT, những việc làm **song song**, những việc **phải đợi người khác**, danh sách sở hữu từng file để tránh xung đột Git và các cảnh báo kỹ thuật bắt buộc phải biết trước giờ lab.

---

## 1. Thành viên, Mã vai & Máy CVAT gốc

| Mã vai | Họ và tên | GitHub | MSSV | Vai trò chính | Máy CVAT gốc (host task) | Guideline riêng |
| --- | --- | --- | --- | --- | --- | --- |
| `P1` | Nguyễn Văn Bảo | `@baobao201` | `2A202603104` | **Lead** · Kế hoạch (T2), máy chung 6 lô, Git Gate (`15:00`, `lock-d25`, `submit-d25`), `present.pdf`, `group_report.md` | `D25-004-lo6` (máy chung giữ đủ `lo1..lo6`) | [P1-NguyenVanBao.md](P1-NguyenVanBao.md) |
| `P2` | Hồ Trung Kiên | `@TrungKien0905` | `2A202603090` | **Script & Sửa lô** · `src/batch_checks.py`, `batch_report.json`, hỗ trợ `fix_lot.py`, `batch_report_sau_sua.json`, bảng T5 | `D25-004-lo1`, `D25-004-lo2` (cài đủ `lo1..lo6` để chạy script) | [P2-HoTrungKien.md](P2-HoTrungKien.md) |
| `P3` | Vũ Duy Khanh | `@o0DzeroK0o` | `2A202603142` | **Nhật ký & Lỗi model** · Thủ quỹ ngân sách 40 lượt (`audit_log.csv`, `fix_log.csv`), `model_defect_report.md`, điều phối ≥ 3 tickets | `D25-004-lo3`, `D25-004-lo4` | [P3-VuDuyKhanh.md](P3-VuDuyKhanh.md) |
| `P4` | Nguyễn Tuấn Điệp | `@diepnguyentuan` | `2A202603057` | **Mốc đối chiếu & QC** · T1 (`prelabel_report.md`), T6 (`qc.csv`, `decision.md`, `diagnosis.json`), rà soát bằng chứng tickets | `D25-004-lo5` + task 1 frame Day 24 (T1) | [P4-NguyenTuanDiep.md](P4-NguyenTuanDiep.md) |

### Số lượng frame & box 6 lô (từ `check_setup.py --data data --counts`)

| Lô | Số frame | Car | Cyclist | Pedestrian | Truck | Bus | Tổng box | Ghi chú đặc biệt cho T2/T3 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `lo1` | 6 | 142 | 69 | 9 | 0 | 0 | **220** | Lô nhiều box nhất (đặc biệt `Cyclist` = 69) |
| `lo2` | 6 | 82 | 34 | 14 | 11 | 4 | **145** | **Lô duy nhất có `Bus` (4 < 5) và `Truck` (11)** |
| `lo3` | 6 | 138 | 38 | 7 | 0 | 0 | **183** | Chủ yếu `Car` & `Cyclist` |
| `lo4` | 6 | 135 | 30 | 5 | 0 | 0 | **170** | `Pedestrian` ít (5) |
| `lo5` | 6 | 123 | 49 | 10 | 0 | 0 | **182** | Đủ mẫu cho `Car`, `Cyclist`, `Pedestrian` |
| `lo6` | 6 | 128 | 59 | 5 | 0 | 0 | **192** | `Pedestrian` ít (5) |
| **Tổng** | **36** | **748** | **279** | **50** | **11** | **4** | **1.092** | `Car` & `Cyclist` đủ mẫu ở cả 6 lô |

---

## 2. Cảnh báo kỹ thuật sống còn (Đọc trước giờ lab)

> [!CAUTION]
> **1. Vấn đề regex MSSV có chữ `2A` trong `labkit/git_gate.py`:**
> Trong [labkit/git_gate.py](../labkit/git_gate.py#L10-L58), bộ kiểm tra `team_members()` và `check_member_reports()` đang dùng mẫu `[0-9]+` (chỉ khớp toàn chữ số), trong khi MSSV của 4 thành viên đều bắt đầu bằng `2A` (`2A202603104`, `2A202603090`, `2A202603142`, `2A202603057`).
> - **TUYỆT ĐỐI KHÔNG tự sửa `labkit/git_gate.py`** (vì bộ chấm của Coach dùng cùng quy tắc).
> - **Việc P1 phải làm ngay trước 14:10:** Hỏi Coach cách xử lý: (a) dùng phần số `202603104`, `202603090`, `202603142`, `202603057` ở cả [TEAM.md](../TEAM.md) và tên file `report/team/<MSSV>_<HoTen>.md`, hay (b) Coach cho phép giữ `2A...` và sẽ cập nhật `labkit`. Phải thống nhất một quy ước duy nhất trước `lock-d25`!

> [!IMPORTANT]
> **2. Luật khóa sau `lock-d25` (17:25):**
> - Toàn bộ `TEAM.md`, `guidelines/*.md`, `src/*` và các kết quả T1–T6 trong `ket-qua/` phải được commit và tag `lock-d25` lúc **17:25**.
> - Sau `lock-d25`, [labkit/git_gate.py](../labkit/git_gate.py#L9-L35) CẤM sửa bất kỳ file nào đã khóa. Chỉ được phép thêm/sửa đúng 4 nhóm file sau khi phản biện:
>   1. `ket-qua/present.pdf`
>   2. `ket-qua/verdict_revised.json` (chỉ tạo sau `lock-d25`, tuyệt đối không tạo trước `lock-d25`)
>   3. `report/team/group_report.md`
>   4. `report/team/<MSSV>_<HoTen>.md` (4 file cho 4 thành viên)

> [!WARNING]
> **3. Bảo mật dữ liệu VF & chống leak lên fork public:**
> - **KHÔNG commit:** `data/`, `local/`, `*.enc`, `*.bin`, `*.pcd`, `*.zip`, `*.jpg`, `*.png`, `prelabel.json`, `calib.json`, mật khẩu CVAT.
> - Slide `ket-qua/present.pdf` **chỉ dùng bảng, biểu đồ, sơ đồ**; cấm chèn ảnh camera, ảnh chụp CVAT hay ảnh BEV.
> - Khi mô tả lỗi trong nhật ký/báo cáo, ghi mã vai (`P1`–`P4`), **không ghi tên thật**.

> **4. Quy tắc Git chống conflict:**
> - Mỗi file trong `ket-qua/` chỉ có **1 chủ sở hữu duy nhất (Single Owner)** chỉnh sửa và push. Người khác gửi số liệu/nội dung qua chat nhóm hoặc file nháp (không commit file tạm ngoài vùng cho phép).
> - Luôn `git pull --rebase` trước khi làm việc và trước khi push.

---

## 3. Luồng công việc Song song vs. Phụ thuộc (Ai đợi ai?)

```mermaid
flowchart TD
    PRE["Pre-lab: P1 tạo fork + mời P2,P3,P4 -> Cả 4 clone, cài .venv, tải d25-lots.enc; P4 chuẩn bị frame Day 24"]
    START["14:00-14:10: Nhận mật khẩu -> Giải nén data/ -> P1..P4 tạo task CVAT lô của mình; P1 hỏi Coach vụ MSSV 2A"]

    T1_P4["14:10-14:40 T1 · P4: Chạy prelabel T1 trên frame Day 24 -> ket-qua/prelabel_report.md"]
    T1_P1["Song song T1 · P1: Chạy check_setup --counts, dựng khung ket-qua/audit_plan.md"]
    T1_P2["Song song T1 · P2: Đọc trước src/batch_checks.py, chuẩn bị công thức batch_rule_*"]
    T1_P3["Song song T1 · P3: Chuẩn bị khung audit_log.csv, fix_log.csv, phần Day 24 cho T5"]

    T2["14:40-15:00 T2: P2/P3/P4 gửi Mục 2,3,4 -> P1 gộp audit_plan.md (tổng 40 lượt) -> PUSH TRƯỚC 15:00"]

    T3_P2["15:00-15:50 T3 · P2 (ĐƯỜNG GĂNG): Viết batch_checks.py -> chạy ra batch_report.json + flags.csv + script_note.md"]
    T3_OTHERS["Song song T3 · P1 rà soát code P2 | P3 chuẩn bị so sánh Day 24 | P4 tạo nháp decision.md & diagnosis.json"]

    T4_R1["15:50-16:05 T4 Vòng 1 (SONG SONG, KHÔNG MỞ CVAT): Đọc batch_report.json -> P1(lo1,2) P2(lo3,4) P3(lo5) P4(lo6)"]
    T4_R2["16:05-16:30 T4 Vòng 2 (SONG SONG trên máy host): Bàn giao kết quả Vòng 1 -> P1(lo6) P2(lo1,2) P3(lo3,4) P4(lo5) mở box & fix_lot.py"]
    T4_R3["16:30-16:42 T4 Vòng 3 (SONG SONG, ĐỔI MÁY): P1->máy P4(lo5), P2->máy P1(lo6), P3->máy P2(lo1,2), P4->máy P3(lo3,4) xác minh >=2 box"]
    T4_END["16:42-16:45 Cuối T4: Gom lo*_fixed.json về máy chung -> P2 chạy batch_report_sau_sua.json | P3 chốt audit_log.csv & fix_log.csv -> P1 chạy --checkpoint audit"]

    T5_P2["16:45-16:55 T5 · P2: Xuất bảng lỗi class x khoảng cách x batch gửi P3"]
    T5_TK["16:45-17:10 T5 (SONG SONG): P1 viết TK-1 | P2 viết TK-2 | P3 viết TK-3 & model_defect_report.md | P4 rà soát bằng chứng & viết TK-4"]

    T6_DRAW["17:10 T6 · P1: Chạy qc_sample.py draw -> chia qc.csv cho 4 người"]
    T6_RATE["17:12-17:19 T6 (SONG SONG): P2 chấm lo1,2 | P3 chấm lo3,4 | P4 chấm lo5 | P1 chấm lo6 -> gửi về P4"]
    T6_LOCK["17:19-17:25 T6: P4 chạy qc_sample.py summary + chốt decision.md & diagnosis.json -> P1 chạy --checkpoint lock & PUSH TAG lock-d25 lúc 17:25"]

    T78["17:25-18:00+ T7-T8: Nghe đáp án, ghi 'điều tôi bỏ sót' -> P1,P2,P3,P4 ghép present.pdf + verdict_revised.json (nếu đổi) + group_report.md + 4 báo cáo cá nhân -> PUSH submit-d25 & nộp LMS"]

    PRE --> START
    START --> T1_P4
    START --> T1_P1
    START --> T1_P2
    START --> T1_P3
    T1_P4 --> T2
    T1_P1 --> T2
    T1_P2 --> T2
    T1_P3 --> T2
    T2 --> T3_P2
    T2 --> T3_OTHERS
    T3_P2 --> T4_R1
    T3_OTHERS --> T4_R1
    T4_R1 --> T4_R2
    T4_R2 --> T4_R3
    T4_R3 --> T4_END
    T4_END --> T5_P2
    T4_END --> T5_TK
    T5_P2 --> T5_TK
    T5_TK --> T6_DRAW
    T6_DRAW --> T6_RATE
    T6_RATE --> T6_LOCK
    T6_LOCK --> T78
```

### Bảng tóm tắt điểm chờ (Critical Path)

| Chặng | Ai là đường găng (người khác phải chờ) | Việc 3 người còn lại làm SONG SONG trong lúc chờ |
| --- | --- | --- |
| **14:00–14:10** | **P1** hỏi Coach vụ MSSV `2A`, chia mã nhóm & mật khẩu | P2, P3, P4 giải nén `data/` và tạo task CVAT lô của mình ngay khi có mật khẩu |
| **T1 (14:10–14:40)** | **P4** chạy mốc đối chiếu frame Day 24 → `prelabel_report.md` | P1 chạy `--counts` & lập khung `audit_plan.md`; P2 đọc code `batch_checks.py`; P3 dựng khung `audit_log.csv`, `fix_log.csv` |
| **T2 (14:40–15:00)** | **P1** chốt và `git push` `audit_plan.md` trước **15:00** | P2 chốt chỉ số/ngưỡng (Mục 2), P3 chốt bảng chia 40 lượt (Mục 3), P4 chốt điều kiện dừng (Mục 4) trước 14:50 |
| **T3 (15:00–15:50)** | **P2** hoàn thành `src/batch_checks.py` → `batch_report.json` | P1 review ngưỡng/logic cùng P2; P3 tổng hợp lỗi Day 24; P4 chép sẵn `decision.md` & `diagnosis.json` |
| **T4 · Vòng 1→2** | Kết thúc Vòng 1 (16:05), từng cặp phải bàn giao ghi chú đọc script cho người giữ máy host ở Vòng 2 (`P1→P2` cho `lo1,2`; `P2→P3` cho `lo3,4`; `P3→P4` cho `lo5`; `P4→P1` cho `lo6`) | Cả 4 người đọc báo cáo song song theo lô được phân công (không mở CVAT ở Vòng 1) |
| **T4 · Vòng 2→3** | Kết thúc Vòng 2 (16:30), hoàn tất chạy `fix_lot.py` trên lô cần sửa trước khi người Vòng 3 sang máy xác minh | P3 cập nhật liên tục `audit_log.csv` & `fix_log.csv` để kiểm soát ngân sách ≤ 40 |
| **T4 · Chốt (16:42)** | **P1, P2, P3, P4** đẩy các file `lo<n>_fixed.json` lên repo/máy chung để **P2** chạy `batch_report_sau_sua.json` | P3 chạy `audit_report.py` kiểm ngân sách; P1 chạy `labkit --checkpoint audit` |
| **T5 (16:45–17:10)** | **P2** xuất số bảng `class × khoảng cách × batch` gửi **P3** để hoàn thành `model_defect_report.md` | P1 viết `TK-1`, P2 viết `TK-2`, P3 viết `TK-3`, P4 kiểm tra chéo bằng chứng & viết `TK-4` |
| **T6 (17:10–17:25)** | **P1** chạy `qc_sample.py draw` → cả 4 chấm QC → **P4** gộp `qc.csv` + chốt `diagnosis.json` → **P1** push tag `lock-d25` lúc **17:25** | Ngay khi P1 phát `qc.csv`, cả 4 chấm song song theo lô mình host |
| **T7–T8 (17:25+)** | Toàn nhóm họp 5 phút chốt "điều bỏ sót" & giữ/đổi quyết định → **P1** ghép `present.pdf` & push tag `submit-d25` | Mỗi người tự viết phần của mình trong `present.pdf` và tự viết báo cáo cá nhân `report/team/<MSSV>_<HoTen>.md` |

---

## 4. Bảng sở hữu file (File Ownership Matrix)

| File nộp | Mẫu gốc (`templates/`) | Chủ sở hữu (người push chính) | Người đóng góp nội dung | Mốc `labkit` kiểm tra |
| --- | --- | --- | --- | --- |
| `TEAM.md` | (có sẵn) | **P1** | Cả nhóm (cập nhật mã nhóm trước `lock-d25`) | `lock` |
| `guidelines/*.md` | (tạo mới) | **P1** | Cả nhóm đọc và tuân thủ | (commit trước `lock-d25`) |
| `src/batch_checks.py` | (có sẵn) | **P2** | P1 (review ngưỡng) | `script`, `lock` |
| `src/fix_lot.py` | (chỉ nộp nếu sửa `scripts/fix_lot.py`) | **P2** | — | `lock` (nếu có) |
| `ket-qua/prelabel_report.md` | `templates/prelabel_report.md` | **P4** | — | `lock` |
| `ket-qua/audit_plan.md` | `templates/audit_plan.md` | **P1** | P2 (Mục 2), P3 (Mục 3), P4 (Mục 4) | `plan` (trước **15:00**) |
| `ket-qua/batch_report.json` | (output script) | **P2** | — | `script` |
| `ket-qua/flags.csv` | (output script) | **P2** | — | `script` (tùy chọn) |
| `ket-qua/script_note.md` | `templates/script_note.md` | **P2** | P1 | `script` |
| `ket-qua/audit_log.csv` | `templates/audit_log.csv` | **P3** | P1, P2, P3, P4 (gửi dòng cho P3) | `audit` |
| `ket-qua/fix_log.csv` | `templates/fix_log.csv` | **P3** | P1, P2, P3, P4 (gửi dòng cho P3) | `audit` |
| `ket-qua/lo<n>_fixed.json` | (output `fix_lot.py`) | Chủ máy host lô (`lo1,2`: P2; `lo3,4`: P3; `lo5`: P4; `lo6`: P1) | — | `audit`, `lock` |
| `ket-qua/batch_report_sau_sua.json` | (output script `--fixed`) | **P2** | P1, P3, P4 (gửi `_fixed.json` trước) | `audit` |
| `ket-qua/model_defect_report.md` | `templates/model_defect_report.md` | **P3** | P2 (bảng khoảng cách), P1/P4 (rà soát) | `lock` |
| `ket-qua/tickets/TK-1.md` | `templates/ticket.md` | **P1** | P4 (rà soát bằng chứng) | `lock` (tối thiểu 3 tickets) |
| `ket-qua/tickets/TK-2.md` | `templates/ticket.md` | **P2** | P4 (rà soát bằng chứng) | `lock` |
| `ket-qua/tickets/TK-3.md` | `templates/ticket.md` | **P3** | P4 (rà soát bằng chứng) | `lock` |
| `ket-qua/tickets/TK-4.md` (nếu có) | `templates/ticket.md` | **P4** | — | `lock` |
| `ket-qua/qc.csv` | (output `qc_sample.py draw`) | **P4** (gộp) / **P1** (draw) | P1, P2, P3, P4 (chấm theo lô mình host) | `lock` |
| `ket-qua/decision.md` | `templates/decision.md` | **P4** | P1 (duyệt luật quyết định) | `lock` |
| `ket-qua/diagnosis.json` | `templates/diagnosis.example.json` | **P4** | P1, P2, P3 (cung cấp bằng chứng lô mình sửa) | `lock` |
| `ket-qua/present.pdf` | (5 slide theo `lab-25.md`) | **P1** (ghép PDF) | P4 (Slide 1,4), P3 (Slide 2,5), P2 (Slide 3) | `submit` |
| `ket-qua/verdict_revised.json` (nếu đổi) | `templates/verdict_revised.example.json` | **P1** / **P4** | Cả nhóm | `submit` (chỉ tạo sau `lock-d25`) |
| `report/team/group_report.md` | (có sẵn) | **P1** | Cả nhóm | `submit` |
| `report/team/<MSSV>_<HoTen>.md` | `ngay-25/phieu-ca-nhan.md` | Từng thành viên tự viết & commit | — | `submit` |

---

## 5. Tra cứu nhanh quy chuẩn cho cả 4 thành viên

- **Mã lỗi 1 box (`E1–E8`) & Mức lỗi (`level`):**
  - `E1`: Ngược hướng, lệch yaw > 90° | `E2`: Đáy box lệch mặt đất > 0,3 m | `E3`: Kích thước lệch > 15% hoặc ngoài Bảng 4.3 | `E4`: Sai class
  - `E5`: Thiếu box cho vật có thật | `E6`: Box ma, không có vật | `E7`: Tâm lệch > 0,3 m | `E8`: Đánh dấu bị che (`occluded`) sai
  - Mức: `nang` (nặng), `chinh` (đáng kể), `nhe` (nhỏ). Trong `qc.csv`, box đúng ghi `OK` và **để trống** `level`.
- **Mã lỗi cả lô (`L-*`):** `L-YAW` (ngược hướng), `L-SIZE` (sai kích thước), `L-Z` (sai độ cao), `L-XY` (lệch vị trí mặt bằng), `L-OTHER` (kiểu lặp khác), `L-NONE` (không có lỗi cả lô).
- **Nguyên nhân gốc (`root_cause`):** Bắt buộc là một trong 4 chuỗi chính xác: `nhãn`, `model`, `cảm biến`, `quy trình` (phải có nếu phán quyết là `Hold` hoặc `Rework`).
- **Ba câu Exit Ticket (bắt buộc ở cuối `report/team/<MSSV>_<HoTen>.md`):**
  1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.
  2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.
  3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu? *(Đáp án chuẩn trong `ngay-25/lab-25.md`: Chọn **Hold** và ghi trường `qc_shortfall` trong `ket-qua/diagnosis.json`, giữ Hold đến lúc nộp).*
