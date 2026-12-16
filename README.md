# Khai thác dữ liệu hình thái hạt đậu khô (Dry Bean, UCI)

Đồ án môn Khai thác dữ liệu, nhóm 3 người: Thư (trưởng nhóm), Toàn, Tiền.
Nguồn sự thật về đề tài: [docs/PURPOSE.md](docs/PURPOSE.md). Mục lục tài liệu: [docs/00_README.md](docs/00_README.md).

## 1. Tổng quan

Phân loại 7 giống đậu khô từ 16 đặc trưng hình dạng hạt, với mục tiêu dùng ít đặc trưng và giải thích được bằng luật dễ hiểu.
Đề tài gồm 4 phần: phân lớp, chọn đặc trưng, phân cụm, khai phá luật kết hợp và phân lớp dựa trên luật (associative classification).

## 2. Bài toán

- **Input:** 16 đặc trưng số của một hạt (Area, Perimeter, MajorAxisLength, …, ShapeFactor4).
- **Output:** giống đậu (DERMASON, SIRA, SEKER, HOROZ, CALI, BARBUNYA, BOMBAY), kèm độ tin cậy và luật giải thích.
- **Chỉ số chính:** Macro-F1. Chọn mô hình bằng stratified 10-fold CV trên 80% train; tập test 20% chỉ dùng một lần.

## 3. Dữ liệu

- UCI Machine Learning Repository – Dry Bean Dataset (ID 602): https://archive.ics.uci.edu/dataset/602/dry+bean+dataset, DOI 10.24432/C50S4B, giấy phép CC BY 4.0.
- Bài báo gốc: Koklu, M., & Ozkan, I. A. (2020), *Computers and Electronics in Agriculture*, 174, 105507, DOI 10.1016/j.compag.2020.105507.
- Dữ liệu gốc **không commit**; tải bằng script ở việc B1 (xem [docs/TASKS.md](docs/TASKS.md)).

## 4. Cấu trúc thư mục

Xem [docs/rules/FOLDER_STRUCTURE_v1.md](docs/rules/FOLDER_STRUCTURE_v1.md). Cây thư mục ở file đó phải khớp repo thật.

## 5. Cài đặt và chạy (Windows)

Yêu cầu: **Python 3.11** (kiểm tra bằng `py -0p`), git.

```powershell
py -3.11 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest
```

Lệnh chạy từng phần: TBD (cập nhật khi xong B1, A2, B3).

## 6. Kết quả chính

TBD. Chỉ điền từ file kết quả của normal run, kèm `run_id` (xem [docs/experiments/experiment_log.md](docs/experiments/experiment_log.md)).

## 7. Thành viên và vai trò

| Thành viên | Vai trò |
|---|---|
| Thư | Trưởng nhóm: repo và quy tắc, quản lý, duyệt gate, review, báo cáo |
| Toàn | Phân lớp, chọn đặc trưng, phân cụm |
| Tiền | Pipeline và file chia dữ liệu, luật kết hợp, phân lớp dựa trên luật |
