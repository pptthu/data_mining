# B1 — Pipeline và chia dữ liệu (v1)

- **Created**: 2026-12-18T00:00:00+07:00 (Tiền, AI hỗ trợ)
- **Last Updated**: 2026-12-18T14:16:00+07:00 (Tiền, AI hỗ trợ) — cập nhật kết quả triển khai, unit test, Smoke/Normal và logging B1
- **Status**: In Progress
- **Duyệt**: chưa — chờ Toàn cross-review và Thư review PR #32
- **Người phụ trách**: Tiền | **Mã việc**: B1 trong docs/TASKS.md
- **References**: docs/PURPOSE.md §5, §6, §7; docs/TASKS.md §3.3, §4; docs/rules/RULES_v1.md §2, §3, §4; docs/rules/INTERFACES_v1.md §4

---

## Background

B1 xây dựng pipeline dữ liệu dùng chung cho toàn bộ đồ án Dry Bean. Công việc này chuẩn bị dữ liệu từ UCI, loại bỏ các dòng trùng hoàn toàn, tạo file chia train/test cố định và cung cấp các hàm tiền xử lý để Toàn và Tiền sử dụng thống nhất trong các thí nghiệm.

Đầu ra của B1 được bàn giao cho các phần phân lớp, chọn đặc trưng, phân cụm, khai phá luật kết hợp và phân lớp dựa trên luật.

## Purpose

- `load_raw()` đọc được dữ liệu Dry Bean gồm 13.611 dòng, 16 đặc trưng và 1 cột nhãn `Class`, giữ nguyên tên cột gốc.
- `drop_exact_duplicates()` loại đúng 68 dòng trùng hoàn toàn, còn 13.543 dòng và tạo báo cáo số dòng đã loại theo lớp.
- `get_xy()` tách được ma trận đặc trưng X gồm 16 cột và nhãn y.
- `make_split()` tạo phân chia train/test theo phương pháp phân tầng với tỷ lệ 80/20 và seed 42.
- `save_split()` lưu thông tin chia dữ liệu vào `data/splits/split_v1.json`.
- `read_split()` đọc lại được file chia dữ liệu và kiểm tra tính nhất quán.
- `load_train()` lấy được dữ liệu train theo file chia dùng chung.
- `load_test()` từ chối truy cập khi `allow=False`, chỉ cho phép lấy test khi `allow=True` tại gate G3.
- `make_pipeline()` tạo Pipeline chứa StandardScaler và mô hình, bảo đảm tham số chuẩn hóa được học trên tập train của từng fold.
- `iqr_outlier_mask()` phát hiện ngoại lai theo IQR, trong đó ngưỡng được tính từ dữ liệu `X_fit`.
- `start_run()`, `log()` và `end_run()` ghi lại cấu hình, môi trường và tóm tắt của từng lần chạy.
- Các module B1 có unit test cho cả trường hợp hợp lệ và trường hợp lỗi.

**Không làm:**
- Không xây dựng các thuật toán phân lớp chính — thuộc A1, A2.
- Không thực hiện chọn đặc trưng — thuộc A3.
- Không thực hiện phân cụm — thuộc A4.
- Không rời rạc hóa và khai phá luật kết hợp — thuộc B2.
- Không xây dựng bộ phân lớp CBA — thuộc B3.
- Không điều chỉnh hoặc thay đổi cấu trúc các module do Thư và Toàn sở hữu.
- Không sử dụng tập test để lựa chọn mô hình, điều chỉnh tham số hoặc quyết định phương pháp tiền xử lý trước G3.
- Không tự ý loại bỏ ngoại lai khỏi dữ liệu gốc; IQR chỉ được sử dụng để phát hiện và tạo mặt nạ ngoại lai.

## Input / Output

### Input

| Dữ liệu | Nguồn | Mô tả |
|---|---|---|
| Dry Bean Dataset | UCI Machine Learning Repository | 13.611 dòng, 16 đặc trưng và 1 nhãn Class |
| Cấu hình | `src/config.py` | SEED = 42, TEST_SIZE = 0.2, TARGET = Class |
| Dữ liệu train | `data/splits/split_v1.json` | Chỉ số dòng train được tạo từ dữ liệu đã loại trùng |
| Dữ liệu cần đánh dấu ngoại lai | DataFrame X | Dữ liệu cần kiểm tra theo ngưỡng IQR học từ X_fit |

### Output

| Đầu ra | Đường dẫn | Nội dung |
|---|---|---|
| Dữ liệu sau loại trùng | DataFrame | 13.543 dòng, 17 cột |
| Báo cáo loại trùng | Bộ dict | `n_removed`, `by_class` |
| File chia dữ liệu | `data/splits/split_v1.json` | seed, test_size, n_rows, train_idx, test_idx, content_hash |
| Pipeline chuẩn hóa | sklearn Pipeline | StandardScaler và model |
| Mặt nạ ngoại lai | pandas Series | True = ngoại lai, False = không ngoại lai |
| Log chạy | `outputs/logs/<run_id>/` | config.json, env.json, run.log |
| Log smoke | `outputs/_smoke/logs/<run_id>/` | Log riêng cho smoke run |

### Code

- `src/data/data.py`
- `src/split/split.py`
- `src/preprocess/preprocess.py`
- `src/run_log/run_log.py`
- `tests/test_data.py`
- `tests/test_split.py`
- `tests/test_preprocess.py`
- `tests/test_run_log.py`

## Kỹ thuật và nguồn

| Kỹ thuật | Nội dung áp dụng | Tham số chính |
|---|---|---|
| Duplicate Removal | Loại các dòng trùng hoàn toàn trên toàn bộ 17 cột | Giữ một dòng đại diện |
| Stratified Train/Test Split | Chia dữ liệu theo tỷ lệ lớp | test_size = 0.2, seed = 42 |
| Standardization (Z-score) | Chuẩn hóa đặc trưng trong Pipeline | StandardScaler |
| IQR Outlier Detection | Phát hiện ngoại lai theo khoảng tứ phân vị | k = 1.5 |
| Run Logging | Ghi cấu hình, môi trường và kết quả chạy | run_id riêng cho mỗi lần chạy |

Nguồn phương pháp: slide môn Khai thác dữ liệu, chương tiền xử lý dữ liệu; tài liệu UCI Dry Bean Dataset và quy định trong `docs/PURPOSE.md`.

## Success criteria

### 1. Unit test

Lệnh:

`python -m pytest tests/test_data.py tests/test_split.py tests/test_preprocess.py tests/test_run_log.py -v`

Kết quả mong đợi:

- Tất cả test của bốn module đều PASS.
- Không còn lỗi `NotImplementedError`.
- Có kiểm tra trường hợp dữ liệu thiếu cột, dữ liệu trùng, file chia không hợp lệ và truy cập test trái phép.
- Kiểm tra được khả năng tái lập kết quả chia dữ liệu với cùng seed.

**Kết quả thực tế đã ghi nhận:** `python -m pytest -q` đạt **54 passed**.

### 2. Kiểm tra dữ liệu

- Dữ liệu gốc có 13.611 dòng và 17 cột.
- Sau khi loại trùng còn 13.543 dòng.
- Số dòng bị loại là 68.
- Không có dòng trùng hoàn toàn sau xử lý.
- Không có giá trị thiếu trong dữ liệu gốc.
- Tên và thứ tự 16 đặc trưng được giữ nguyên.

### 3. Kiểm tra chia dữ liệu

- Train chiếm 80%, test chiếm 20% (sai số làm tròn theo số lượng mẫu).
- Phân phối các lớp được duy trì tương đối giữa train và test.
- Không có index giao nhau giữa train và test.
- Tổng số mẫu train và test bằng 13.543.
- File JSON có thể đọc lại và sử dụng thống nhất.
- Hash nội dung phải khớp với dữ liệu đã tạo split.

### 4. Kiểm tra khóa test

- `load_test(df, allow=False)` phải ném `PermissionError`.
- `load_test(df, allow=True)` mới được phép trả về X_test và y_test.
- Không có bước nào trong B1 tự động đọc hoặc sử dụng test để điều chỉnh tham số.

### 5. Kiểm tra tiền xử lý

- Pipeline có StandardScaler khi `scale=True`.
- Pipeline không có bước scale khi `scale=False`.
- IQR chỉ học ngưỡng từ X_fit.
- Mặt nạ ngoại lai trả về có kiểu bool và giữ index tương ứng với X.
- Không thay đổi dữ liệu đầu vào khi phát hiện ngoại lai.

### 6. Kiểm tra logging

- Mỗi lần chạy tạo một thư mục run riêng.
- Có đủ `config.json`, `env.json`, `run.log`.
- Log ghi được thông tin bắt đầu, nội dung và kết thúc.
- Smoke run và normal run được lưu riêng.

**Kết quả thực tế đã ghi nhận:**

- Smoke run: PASS.
- Normal run: PASS.
- Cả hai lần chạy đều tạo đủ ba file logging.
- Log có thông tin `RUN START`, `RUN END` và `SUMMARY`.

## Đánh giá

| Đánh giá cái gì | Đo bằng gì | Thế nào là đạt | Output |
|---|---|---|---|
| Chất lượng dữ liệu | Số dòng, số cột, giá trị thiếu | 13.611 × 17, không có missing | Báo cáo kiểm tra dữ liệu |
| Loại trùng | Số dòng bị loại | Loại đúng 68 dòng, còn 13.543 | Báo cáo duplicate |
| Phân phối lớp | Value counts trước và sau split | Duy trì phân tầng | Bảng phân phối lớp |
| Tính toàn vẹn split | Kiểm tra index và hash | Không trùng index, hash khớp | split_v1.json |
| Khóa test | Unit test PermissionError | Không cho đọc khi allow=False | test_split.py |
| Chuẩn hóa | Kiểm tra Pipeline | StandardScaler nằm trong Pipeline | test_preprocess.py |
| IQR | Kiểm tra mask và ngưỡng | Học từ X_fit, không rò rỉ dữ liệu | test_preprocess.py |
| Logging | Kiểm tra file đầu ra | Đủ 3 file trong mỗi run | outputs/logs/ |

## How-to-do

1. Kiểm tra cấu trúc dữ liệu UCI và xác định đường dẫn file dữ liệu trong `data/raw/`.
2. Hoàn thiện `load_raw()` để đọc dữ liệu gốc và kiểm tra cấu trúc 17 cột.
3. Hoàn thiện `drop_exact_duplicates()` để loại dòng trùng hoàn toàn và tạo báo cáo.
4. Hoàn thiện `get_xy()` để tách 16 đặc trưng và nhãn Class.
5. Hoàn thiện `make_split()` để chia train/test phân tầng với seed cố định.
6. Hoàn thiện `save_split()` và `read_split()` để lưu và đọc file JSON.
7. Hoàn thiện `load_train()` và `load_test()` để lấy dữ liệu theo split và kiểm soát quyền truy cập test.
8. Hoàn thiện `make_pipeline()` để đóng gói StandardScaler và estimator.
9. Hoàn thiện `iqr_outlier_mask()` để phát hiện ngoại lai theo IQR.
10. Hoàn thiện `start_run()`, `log()` và `end_run()` để ghi log.
11. Bổ sung unit test cho từng module và các trường hợp biên.
12. Chạy unit test, sửa lỗi cho đến khi tất cả test PASS.
13. Chạy smoke run với `KTDL_SMOKE=1`, kiểm tra cấu trúc file và log.
14. Chạy normal run trên dữ liệu đầy đủ, tạo `split_v1.json`.
15. Kiểm tra toàn bộ Success criteria và Đánh giá.
16. Bàn giao file split và module tiền xử lý cho các thành viên còn lại.

## Detailed plan [AI chi tiết hóa]

### Bước 1 — Đọc dữ liệu

- Hàm: `load_raw(path: Path | None = None) -> pd.DataFrame`
- File: `src/data/data.py`
- Kiểm tra:
  - File tồn tại.
  - Có đúng 17 cột.
  - Có đủ 16 đặc trưng và cột `Class`.
  - Không tự đổi tên cột gốc.
- Trường hợp file không tồn tại hoặc dữ liệu không hợp lệ phải báo lỗi rõ ràng.

### Bước 2 — Loại dòng trùng

- Hàm: `drop_exact_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]`
- File: `src/data/data.py`
- Loại trùng trên toàn bộ các cột.
- Giữ lại một bản đại diện.
- Reset index sau khi loại trùng.
- Báo cáo số dòng bị loại và thống kê theo lớp.

### Bước 3 — Tách X và y

- Hàm: `get_xy(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]`
- File: `src/data/data.py`
- X chứa đúng 16 đặc trưng theo `config.FEATURES`.
- y chứa cột `Class`.
- Không đưa nhãn vào X.

### Bước 4 — Tạo train/test split

- Hàm: `make_split(df, test_size=TEST_SIZE, seed=SEED) -> dict`
- File: `src/split/split.py`
- Sử dụng `train_test_split` với `stratify=df["Class"]`.
- Tạo hash nội dung để kiểm tra dữ liệu khi đọc split.
- Lưu index train và test theo thứ tự dữ liệu đã loại trùng.

### Bước 5 — Lưu và đọc split

- Hàm:
  - `save_split(split, path=SPLIT_FILE) -> None`
  - `read_split(path=SPLIT_FILE) -> dict`
- File: `src/split/split.py`
- Sử dụng JSON.
- Tạo thư mục cha nếu chưa tồn tại.
- Kiểm tra dữ liệu đọc lại có đủ các trường bắt buộc.

### Bước 6 — Kiểm soát truy cập train/test

- Hàm:
  - `load_train(df) -> tuple[pd.DataFrame, pd.Series]`
  - `load_test(df, allow=False) -> tuple[pd.DataFrame, pd.Series]`
- File: `src/split/split.py`
- Dữ liệu lấy theo index trong `split_v1.json`.
- `load_test()` phải ném `PermissionError` nếu chưa được cho phép.
- Kiểm tra số lượng và hash dữ liệu trước khi lấy mẫu.

### Bước 7 — Pipeline chuẩn hóa

- Hàm: `make_pipeline(model, scale=True) -> sklearn.pipeline.Pipeline`
- File: `src/preprocess/preprocess.py`
- Khi scale=True: Pipeline gồm StandardScaler và model.
- Khi scale=False: chỉ có model.
- Không fit scaler trước khi thực hiện cross-validation.

### Bước 8 — Phát hiện ngoại lai

- Hàm: `iqr_outlier_mask(X_fit, X=None, k=1.5) -> pd.Series`
- File: `src/preprocess/preprocess.py`
- Tính Q1, Q3 và IQR từ X_fit.
- Cận dưới = Q1 − k × IQR.
- Cận trên = Q3 + k × IQR.
- Một dòng được đánh dấu ngoại lai nếu có ít nhất một đặc trưng nằm ngoài khoảng tương ứng.
- Không xóa dòng dữ liệu bên trong hàm.

### Bước 9 — Ghi log

- Hàm:
  - `start_run(task_code, config, smoke=False) -> Path`
  - `log(run_dir, line) -> None`
  - `end_run(run_dir, summary) -> None`
- File: `src/run_log/run_log.py`
- Ghi cấu hình, môi trường Python và các thư viện cần thiết.
- Tạo run_id riêng cho từng lần chạy.
- Tách biệt smoke run và normal run.

### Bước 10 — Kiểm thử và bàn giao

- Bổ sung test trong bốn file test tương ứng.
- Kiểm tra trường hợp đầu vào hợp lệ và không hợp lệ.
- Chạy test toàn bộ dự án để đảm bảo không ảnh hưởng module của người khác.
- Tạo `data/splits/split_v1.json`.
- Bàn giao module và hướng dẫn sử dụng cho Toàn.

### Gotcha

- Phải loại trùng trước khi chia train/test.
- Không tính ngưỡng IQR trên toàn bộ dữ liệu nếu đang đánh giá trong từng fold.
- Không fit StandardScaler trước cross-validation.
- Không dùng test để chọn tham số.
- Không thay đổi tên cột `AspectRation` và `roundness`.
- Không tự sửa `src/config.py` vì module này thuộc quyền sở hữu của Thư.
- Không thay đổi chữ ký hàm đã quy định trong `INTERFACES_v1.md`.

## Quyết định

- 2026-12-18: Sử dụng seed 42 và tỷ lệ chia train/test 80/20 theo cấu hình chung của nhóm.
- 2026-12-18: Loại trùng hoàn toàn trước khi chia dữ liệu, giữ một bản đại diện cho mỗi nhóm dòng trùng.
- 2026-12-18: IQR chỉ dùng để phát hiện ngoại lai, không tự động xóa mẫu.
- 2026-12-18: StandardScaler được đặt trong Pipeline để tránh data leakage.
- 2026-12-18: Tập test chỉ được truy cập khi có `allow=True` tại gate G3.
- 2026-12-18: Smoke và Normal run được lưu riêng để kiểm tra module B1 và cơ chế logging.

## Kết quả audit

| Tiêu chí | ✔ / ✘ | Bằng chứng | Ghi chú |
|---|---|---|---|
| Đọc được dữ liệu gốc | Đạt | `load_raw()`, Smoke/Normal log | 13.611 dòng, 17 cột |
| Loại đúng 68 dòng trùng | Đạt | `drop_exact_duplicates()`, Smoke/Normal log | Còn 13.543 dòng |
| Tạo split 80/20 | Đạt | `split_v1.json`, Smoke/Normal log | Train 10.834, Test 2.709 |
| Lưu và đọc JSON | Đạt | `save_split()`, `read_split()`, unit test | File split hiện tại được đọc và xác thực hash |
| Khóa test | Đạt | `load_test()`, `tests/test_split.py` | Kiểm tra qua unit test |
| Pipeline chuẩn hóa | Đạt | `make_pipeline()`, `tests/test_preprocess.py` | Kiểm tra qua unit test |
| IQR không leakage | Đạt | `iqr_outlier_mask()`, `tests/test_preprocess.py` | Kiểm tra qua unit test |
| Run logging | Đạt | `src/run_log/run_log.py`, hai run log | Đủ config.json, env.json, run.log; có START, END và SUMMARY |
| Unit test PASS | Đạt | `python -m pytest -q`: 54 passed | Đã chạy |
| Smoke run PASS | Đạt | `outputs/_smoke/logs/20261218_071356_353914_B1_SMOKE/` | Kiểm tra module B1 và logging trên dữ liệu đầy đủ |
| Normal run PASS | Đạt | `outputs/logs/20261218_071407_707579_B1_NORMAL/` | Kiểm tra module B1 và logging trên dữ liệu đầy đủ |

**Lưu ý về phạm vi audit:** Smoke và Normal đã xác nhận các module B1 cùng cơ chế logging hoạt động trên dữ liệu đầy đủ. Hai lần chạy này chưa thực hiện huấn luyện hoặc đánh giá mô hình end-to-end.

### Bằng chứng Smoke run

- **Run ID:** `20261218_071356_353914_B1_SMOKE`
- **Task code:** `B1_SMOKE`
- **Smoke mode:** `True`
- **Trạng thái:** PASS
- **Thư mục:** `outputs/_smoke/logs/20261218_071356_353914_B1_SMOKE/`

### Bằng chứng Normal run

- **Run ID:** `20261218_071407_707579_B1_NORMAL`
- **Task code:** `B1_NORMAL`
- **Smoke mode:** `False`
- **Trạng thái:** PASS
- **Thư mục:** `outputs/logs/20261218_071407_707579_B1_NORMAL/`

### Nội dung logging đã xác nhận

Cả hai lần chạy đều tạo đủ ba file:

- `config.json`
- `env.json`
- `run.log`

Trong `run.log` có các thông tin:

- `RUN START`
- Run ID
- Task code
- Smoke mode
- Thời điểm bắt đầu
- Thông tin xử lý dữ liệu
- `RUN END`
- Thời điểm kết thúc
- `SUMMARY`

### Kết quả dữ liệu trong hai lần chạy

| Thông tin | Kết quả |
|---|---:|
| Raw rows | 13.611 |
| Clean rows | 13.543 |
| Duplicates removed | 68 |
| Train rows | 10.834 |
| Test rows | 2.709 |
| Split rows | 13.543 |

## Q&A dự kiến khi vấn đáp

| Câu hỏi | Ý trả lời | Nguồn |
|---|---|---|
| Vì sao phải loại dòng trùng trước khi chia dữ liệu? | Nếu giữ các dòng trùng, những mẫu giống nhau có thể xuất hiện ở cả train và test, khiến kết quả đánh giá bị lạc quan. | PURPOSE.md §5, RULES_v1.md §3 |
| Vì sao sử dụng Stratified Train/Test Split? | Vì dữ liệu có 7 lớp với số lượng mẫu không đồng đều. Stratified giúp duy trì tỷ lệ các lớp giữa train và test. | PURPOSE.md §5, §7 |
| Vì sao dùng seed cố định? | Đảm bảo kết quả chia dữ liệu có thể tái lập và tất cả thành viên sử dụng cùng một tập train/test. | RULES_v1.md §3 |
| Vì sao StandardScaler phải nằm trong Pipeline? | Để scaler chỉ học trung bình và độ lệch chuẩn từ tập train của từng fold, tránh rò rỉ thông tin từ validation. | RULES_v1.md §3 |
| Vì sao IQR chỉ dùng để phát hiện ngoại lai? | Để nhóm có thể đánh giá ảnh hưởng của ngoại lai khi giữ và khi xử lý, thay vì loại bỏ dữ liệu ngay từ đầu. Ngưỡng phải học từ train. | PURPOSE.md §6, §7 |