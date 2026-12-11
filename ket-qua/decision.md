# Quyết định cho 6 batch · Nhóm 004

Seed QC: `random.seed("004")` · lệnh: `python scripts/qc_sample.py draw data --group 004 --fixed ket-qua --out ket-qua/qc.csv` · số box: `<CHỜ ĐIỀN TỪ qc_sample.py summary SAU T6, >= 60>`

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---:|---:|---|---|
| lo1 | Release | L-XY | `<QC_LO1_CHINH>` | `<QC_LO1_NANG>` | quy trình | Đã sửa `lo1_fixed.json` (`--dx -0.4 --dy 0.4`, `220` box); `batch_report_sau_sua.json` về `L-NONE`, `offset_xy_cyclist` giảm `0,321 → 0,021 m`, `E6` giảm `18 → 5`. |
| lo2 | Release | L-NONE | `<QC_LO2_CHINH>` | `<QC_LO2_NANG>` | - | Lô sạch ở cả 2 lần chạy script (`114` box `≤ 50 m`; `Bus n=2 < 5` không kết luận lỗi cả lô); P2 mở kiểm `2` box xác nhận sạch; giữ nguyên `prelabel.json` gốc. |
| lo3 | Release | L-YAW | `<QC_LO3_CHINH>` | `<QC_LO3_NANG>` | nhãn | P4 xác nhận trực quan `s03f45:p2` ngược `165,6°`; đã sửa `lo3_fixed.json` (`--class Cyclist --dyaw 3.1416`, `38` box); `opp_rate_parallel` giảm `0,700 → 0,300` (`7/10 → 3/10`), `opp_rate_all` giảm `0,412 → 0,176`, `batch_report_sau_sua.json` về `L-NONE`. |
| lo4 | Release | L-SIZE | `<QC_LO4_CHINH>` | `<QC_LO4_NANG>` | quy trình | Đã sửa `lo4_fixed.json` (`--class Car --scale-l/w/h 1.16 --keep-base`, `135` box); `batch_report_sau_sua.json` về `L-NONE`, đạt Bảng 4.3 tăng `0 → 71/135`, `E3 Car` giảm `48 → 1`; P4 xác minh Vòng 3 `rechecked=Y`. |
| lo5 | Release | L-NONE | 10 | 0 | - | Lô sạch không bị cài lỗi cả lô (`Car` Bảng 4.3 `69,1%`, `E3=0%`, `Cyclist gd=+0,026 m`); giữ nguyên `prelabel.json` gốc. Trong `11` box QC (`9 E6 + 1 E2 + 1 OK`), các box ma `E6` (`score` thấp, trung vị `0,319`) là lỗi chung của model PointPillars lặp đều ở mọi lô (`lo1/lo3/lo4/lo5/lo6` đều có `~45–60` box `score < 0,5`), không phải lỗi cả lô `L-*` nên vẫn chọn `Release` và ghi nhận ở báo cáo lỗi model. |
| lo6 | Release | L-Z | 8 | 0 | quy trình | Đã sửa `lo6_fixed.json` (`--dz -0.45`, `192` box); `batch_report_sau_sua.json` về `L-NONE`, `Car gd` giảm `+0,518 → +0,068 m`, tổng cờ `E2` giảm `135 → 73/192`; P2 xác minh Vòng 3 `rechecked=Y`. Các lỗi `E6` (`8/12`) trong mẫu QC là box ma `score` thấp chung của model PointPillars, không phải lỗi cả lô `L-Z`. |

Luật quyết định nhóm dùng: Giữ đúng luật quyết định trong `README.md` (xét trên bản cuối `final_file` sau khi sửa: hoàn tác nếu phép sửa làm tệ hơn; `Hold` nếu mẫu quá nhỏ `< 8` box hoặc bằng chứng mơ hồ; lỗi chung mọi lô của model như box ma `E6` `score` thấp trên `lo5` vẫn `Release` và ghi vào `model_defect_report.md`; `Rework` nếu vẫn còn lỗi cả lô lặp `> 30%` mẫu QC hoặc vẫn bị `batch_report_sau_sua.json` cảnh báo rõ; cả `6/6` lô sau sửa đều hết cờ `L-*` nên chọn `Release`).
