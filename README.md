# Phân loại 7 giống đậu khô – Dry Bean Dataset

Đồ án môn **Khai thác dữ liệu** – Nhóm 3 người: Thư, Toàn, Tiền.

## Mục tiêu đề tài

Phân loại 7 giống đậu khô (Barbunya, Bombay, Cali, Dermason, Horoz, Seker, Sira) dựa trên các đặc trưng hình dạng trích từ ảnh hạt đậu. Các nội dung chính:

1. **Classification** – xây dựng và so sánh các mô hình phân lớp.
2. **Feature selection** – chọn đặc trưng, đánh giá ảnh hưởng tới mô hình.
3. **Clustering** – phân cụm, đối chiếu cụm với nhãn thật.
4. **Association rules** – khai thác luật kết hợp trên dữ liệu đã rời rạc hóa.
5. **Rule-based classification** – phân lớp dựa trên luật (ví dụ CBA).

## Nguồn dữ liệu

- **UCI Dry Bean Dataset** (UCI #602): https://archive.ics.uci.edu/dataset/602/dry+bean+dataset
- DOI dữ liệu: [10.24432/C50S4B](https://doi.org/10.24432/C50S4B)
- Giấy phép: **CC BY 4.0**
- Bài báo gốc: Koklu, M. & Ozkan, I. A. (2020). *Multiclass classification of dry beans using computer vision and machine learning techniques*. Computers and Electronics in Agriculture, 174, 105507. DOI [10.1016/j.compag.2020.105507](https://doi.org/10.1016/j.compag.2020.105507)

Dữ liệu gốc **không commit** lên repo; tải bằng script (thư viện `ucimlrepo`) vào `data/raw/`.

## Cấu trúc thư mục

```
data_mining/
├── README.md
├── CONTRIBUTING.md             # quy tắc làm việc
├── requirements.txt            # thư viện chính
├── requirements-ext.txt        # thư viện cho phần mở rộng
├── .gitignore
├── .github/PULL_REQUEST_TEMPLATE.md
├── data/raw/                   # dữ liệu gốc UCI, chỉ đọc, không commit
├── data/splits/                # file chia train/test dùng chung (tạo ở việc B1)
├── src/                        # code dùng chung (pipeline, hàm đánh giá)
├── notebooks/                  # mỗi người một notebook theo mã việc
├── tests/                      # unit test
├── results/                    # bảng kết quả và hình
└── docs/                       # biên bản họp, biên bản gate, nhật ký tiến độ
```

## Cài đặt (Windows, Python 3.11)

Yêu cầu: Python **3.11** (kiểm tra bằng `py -0p`), git.

```powershell
git clone https://github.com/pptthu/data_mining.git
cd data_mining

# Tạo môi trường ảo bằng Python 3.11
py -3.11 -m venv .venv

# Kích hoạt (PowerShell)
.\.venv\Scripts\Activate.ps1
# hoặc với cmd: .venv\Scripts\activate.bat

python -m pip install --upgrade pip
pip install -r requirements.txt

# (Tùy chọn) thư viện cho phần mở rộng
pip install -r requirements-ext.txt
```

Nếu PowerShell báo lỗi không cho chạy script khi kích hoạt, chạy một lần:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

## Chạy test

```powershell
pytest
```

## Thành viên và vai trò

| Thành viên | Vai trò | Mã việc |
|---|---|---|
| Thư | Trưởng nhóm: quản lý, review, báo cáo | L0–L9 |
| Toàn | Classification, feature selection, clustering | A0–A6 |
| Tiền | Pipeline, association rules, rule-based classification | B1–B7 |

Quy tắc làm việc chi tiết: xem [CONTRIBUTING.md](CONTRIBUTING.md).
