# B2 — Rời rạc hóa và Apriori (v1)

- **Created**: 2026-12-30T09:49:14+07:00 (Tiền, AI hỗ trợ)
- **Last Updated**: 2026-12-30T09:49:14+07:00 (Tiền, AI hỗ trợ) — tạo bản nháp kế hoạch, cài đặt module `rules` và khung notebook B2
- **Status**: In Progress
- **Duyệt**: chưa — chờ Thư duyệt desc và kiểm tra G1 trước khi chạy normal run chốt báo cáo
- **Người phụ trách**: Tiền | **Mã việc**: B2 (#19) trong docs/TASKS.md
- **References**: docs/PURPOSE.md §4, §7, §9; docs/TASKS.md §3.3; docs/rules/RULES_v1.md §2–§4; docs/rules/INTERFACES_v1.md §4

---

## Background

B2 thực hiện bước rời rạc hóa các đặc trưng số hình thái hạt đậu theo phân vị (chỉ học ngưỡng trên tập train) và khai phá luật kết hợp dạng `{tổ hợp khoảng giá trị} → giống` bằng Apriori riêng trên từng giống đậu (support tối thiểu theo từng lớp để không bỏ sót lớp thiểu số như `BOMBAY`).

Đầu ra của B2 dùng đầu vào `split.load_train()` từ B1 và bàn giao module `src/rules/rules.py` cùng bảng luật cho B3 (CBA), B6 (đánh giá luật trên tập test tại G3).

## Purpose

- `QuantileDiscretizer(n_bins)` học ngưỡng phân vị chỉ trong `fit(X)` và biến đổi dữ liệu thành giá trị dạng `"Area=q2"`, hỗ trợ `n_bins = 3` và `n_bins = 5`.
- `to_onehot(X_disc)` chuyển bảng rời rạc thành bảng `bool` chuẩn đầu vào cho `mlxtend.frequent_patterns.apriori`.
- `mine_class_rules(X_disc, y, min_support_in_class, min_confidence, max_len)` chạy Apriori riêng cho từng giống và trả bảng luật đủ 8 cột: `antecedent`, `consequent`, `support`, `support_in_class`, `confidence`, `lift`, `kulczynski`, `imbalance_ratio`.
- `score_rules(rules, X_disc, y)` tính lại các chỉ số của bảng luật trên một tập dữ liệu khác (phục vụ B6 tại G3).
- `notebooks/B2_luat_ket_hop.ipynb` so sánh 2 cấu hình rời rạc hóa (3 bin và 5 bin) trên **train**, xuất bảng luật từng giống và danh sách giống không đạt ngưỡng (`support_in_class >= 0.05`, `confidence >= 0.8`).
- Unit test trong `tests/test_rules.py` kiểm đúng công thức tính tay, chống rò rỉ ngưỡng phân vị, xử lý cạnh biên trùng và các trường hợp lỗi.

**Không làm:**
- Không xây dựng bộ phân lớp CBA, xếp hạng/tỉa database coverage — thuộc B3.
- Không so sánh với Decision Tree tương đương số lá — thuộc B4.
- Không đọc tập test (`load_test(allow=True)`) trước gate G3 — thuộc B6.
- Không sửa `src/config.py`, `src/*/__init__.py` hoặc module của thành viên khác.

## Input / Output

### Input

| Dữ liệu | Nguồn | Cách đọc |
|---|---|---|
| Dữ liệu gốc Dry Bean (13.611 × 17) | `data/raw/Dry_Bean_Dataset.xlsx` (không commit) | `src.data.load_raw()` → `drop_exact_duplicates()` |
| Chỉ số chia train/test cố định | `data/splits/split_v1.json` | `src.split.load_train(df)` (chỉ 80% train = 10.834 dòng; **không đọc test**) |
| Cấu hình chung | `src/config.py` | `SEED`, `FEATURES`, `TARGET`, `OUTPUTS`, `SMOKE` |

### Output

| Đầu ra | Normal run | Smoke run | Nội dung |
|---|---|---|---|
| Bảng luật đầy đủ (3 bin & 5 bin) | `outputs/results/B2_rules_3bins.csv`, `outputs/results/B2_rules_5bins.csv` | `outputs/_smoke/results/` | Các luật đã khai phá trên train kèm đủ 6 chỉ số |
| Tổng hợp theo giống & giống không đạt ngưỡng | `outputs/results/B2_class_summary.csv`, `outputs/results/B2_classes_below_threshold.csv` | `outputs/_smoke/results/` | Số luật, luật tốt nhất, cờ đạt ngưỡng (`support_in_class >= 0.05`, `confidence >= 0.8`) |
| Hình minh họa so sánh 3 vs 5 bin | `outputs/figures/B2_rules_comparison.png` | `outputs/_smoke/figures/` | Số luật đạt ngưỡng theo từng giống |
| Log chạy | `outputs/logs/<run_id>/` | `outputs/_smoke/logs/<run_id>/` | `config.json`, `env.json`, `run.log` |

### Code

- `src/rules/rules.py`
- `tests/test_rules.py`
- `notebooks/B2_luat_ket_hop.ipynb`

## Kỹ thuật và nguồn

| Kỹ thuật | Nguồn | Tham số chính |
|---|---|---|
| Quantile Discretization (phân vị) | Slide chương tiền xử lý / `PURPOSE.md §7` | `n_bins` ∈ `{3, 5}`, học trên train |
| Apriori theo từng lớp (class-specific min support) | Slide chương 6 + Liu et al. (2000) trong `docs/references.md #6` | `min_support_in_class = 0.05`, `max_len = 3` |
| Chỉ số đánh giá luật (`support`, `confidence`, `lift`, `kulczynski`, `IR`) | Slide chương 6 / `PURPOSE.md §4, §7` | Lọc đạt ngưỡng báo cáo trên train: `confidence >= 0.8` |

## Success criteria

- **Test / assert**: `python -m pytest -q` → toàn bộ unit test (bao gồm `tests/test_rules.py`) PASS, không còn `NotImplementedError` ở `src/rules/rules.py`.
- **Smoke run**: `KTDL_SMOKE=1` chạy hết `notebooks/B2_luat_ket_hop.ipynb`, sinh đủ file trong `outputs/_smoke/results/`, `outputs/_smoke/figures/` và log 3 phần (`RUN START`, `RUN END`, `SUMMARY`) trong `outputs/_smoke/logs/<run_id>/`.
- **Normal run** *(chỉ chốt sau khi Gate G1 được Thư ký duyệt)*: chạy hết trên 10.834 dòng train (không đọc test), lưu đủ CSV/PNG/log và 1 dòng vào `docs/experiments/experiment_log.md`.

## Đánh giá

| Đánh giá cái gì | Đo bằng gì | Thế nào là đạt | Output |
|---|---|---|---|
| Ngưỡng rời rạc hóa không rò rỉ | Unit test thay đổi dữ liệu `transform` ngoài khoảng `fit` | Bin edges không đổi sau `transform`; giá trị ngoài biên kẹp vào `q1`/`qk` | `tests/test_rules.py` |
| Độ chính xác chỉ số luật | Unit test đối chiếu phép tính tay (`support`, `support_in_class`, `confidence`, `lift`, `kulczynski`, `imbalance_ratio`) | Sai số `< 1e-12` | `tests/test_rules.py` |
| Khả năng phủ 7 giống đậu | Đếm số luật đạt `support_in_class >= 0.05`, `confidence >= 0.8` trên train cho từng giống | Mỗi giống có ≥ 1 luật đạt ngưỡng; giống không đạt được liệt kê riêng kèm thống kê | `B2_class_summary.csv`, `B2_classes_below_threshold.csv` |
| So sánh số bin (3 vs 5 bin) | Một biến thay đổi: `n_bins` (giữ nguyên `min_support_in_class=0.05`, `max_len=3`, tập train) | Ghi rõ số luật tổng, số luật đạt ngưỡng và số giống đạt ngưỡng cho cả 2 cấu hình | `B2_class_summary.csv`, `B2_rules_comparison.png` |

## How-to-do

1. Hoàn thiện `QuantileDiscretizer` (`fit`, `transform`) và `to_onehot` trong `src/rules/rules.py`.
2. Hoàn thiện `mine_class_rules` và `score_rules` trong `src/rules/rules.py`.
3. Viết unit test đầy đủ trong `tests/test_rules.py` và chạy `python -m pytest`.
4. Dựng `notebooks/B2_luat_ket_hop.ipynb` hỗ trợ `KTDL_SMOKE=1` và logging qua `src.run_log`.
5. Chạy smoke run, kiểm tra file đầu ra và log.
6. Khi đủ dữ liệu & G1: chạy normal run, ghi `experiment_log.md` và điền kết quả audit.
7. Cập nhật `progress_status.md`, `AI_usage.md`, `docs/TASKS.md` và mở PR `Closes #19`.

## Detailed plan

- **Bước 1 — `QuantileDiscretizer(n_bins: int = 5)`** ở `src/rules/rules.py`:
  - `fit(X)`: kiểm tra `n_bins >= 2`, `X` là `DataFrame` không rỗng, không có NaN; tính `np.quantile(vals, np.linspace(0, 1, n_bins + 1))` rồi `np.unique` để gộp cạnh trùng. `[đề xuất]` Gộp cạnh trùng và đánh nhãn `q1..q{k}` (khớp ví dụ `"Area=q2"` trong `INTERFACES_v1.md`).
  - `transform(X)`: dùng `np.searchsorted(edges[1:-1], vals, side="left")` để ánh xạ giống khoảng `(edges[i], edges[i+1]]` (riêng `q1` gồm `<= edges[1]`), đồng thời tự kẹp giá trị ngoài `[min, max]` của train vào `q1` / `qk`. `[đề xuất]` Kẹp biên ngoài thay vì trả NaN để tương thích Apriori.
  - Kiểm bằng: `test_quantile_discretizer_*` (nhãn, không rò rỉ khi transform, trùng cạnh, cột hằng, lỗi input).
- **Bước 2 — `to_onehot(X_disc: pd.DataFrame) -> pd.DataFrame`** ở `src/rules/rules.py`:
  - Dùng `pd.get_dummies(X_disc, prefix="", prefix_sep="", dtype=bool)` và sắp xếp tên cột tăng dần để kết quả tái lập.
  - Kiểm tra không có NaN và tên cột không trùng.
- **Bước 3 — `mine_class_rules(...) -> pd.DataFrame`** ở `src/rules/rules.py`:
  - Với từng lớp `cls` trong `sorted(y.unique())`, cắt `onehot` theo lớp đó, bỏ cột toàn `False` rồi gọi `mlxtend.frequent_patterns.apriori(sub, min_support=min_support_in_class, use_colnames=True, max_len=max_len)`.
  - Tính lại `n(A)` và `n(A ∩ C)` trên toàn bộ tập truyền vào để tính đủ 6 chỉ số:
    - `support = n(A ∩ C) / N`
    - `support_in_class = n(A ∩ C) / n(C)`
    - `confidence = n(A ∩ C) / n(A)`
    - `lift = confidence / (n(C) / N)`
    - `kulczynski = 0.5 * (confidence + support_in_class)`
    - `imbalance_ratio = |n(A) - n(C)| / (n(A) + n(C) - n(A ∩ C))`
  - Lọc `confidence >= min_confidence`, sắp xếp giảm dần theo `confidence`, `support`, tăng dần theo độ dài `antecedent`, `consequent`, tuple tên item.
- **Bước 4 — `score_rules(rules, X_disc, y) -> pd.DataFrame`** ở `src/rules/rules.py`:
  - Không làm biến đổi `rules` đầu vào.
  - Nếu item trong `antecedent` không xuất hiện ở tập mới hoặc `n(A) == 0`: gán `support = 0.0`, `confidence = np.nan`, `lift = np.nan`, `kulczynski = np.nan` (và tính `support_in_class = 0.0` nếu `n(C) > 0`). `[đề xuất]` Dùng `np.nan` cho phép chia `0/0` để phân biệt rõ "không có mẫu khớp" với "khớp nhưng sai hết".
- **Bước 5 — `notebooks/B2_luat_ket_hop.ipynb`**:
  - Gọi `src.data.load_raw()` → `drop_exact_duplicates()` → `src.split.load_train()` (tuyệt đối không gọi `load_test`).
  - Dùng `src.run_log` (`start_run`, `log`, `end_run`).
  - Chế độ `KTDL_SMOKE=1`: lấy mẫu phân tầng `SMOKE_N = 500` dòng train, ghi vào `outputs/_smoke/`.
  - So sánh `n_bins=3` và `n_bins=5`, giữ cố định `min_support_in_class=0.05`, `min_confidence=0.0` khi khai phá (sau đó lọc `confidence >= 0.8` để xác định luật đạt ngưỡng theo `PURPOSE.md §4` và lưu cả bảng đầy đủ cho B3).
  - `[cần chốt]` Có cần lọc thêm `lift > 1` ở bước báo cáo danh sách giống đạt ngưỡng trong B2 không (B3 sẽ bắt buộc loại `lift < 1` theo `PURPOSE.md §7`).
- **Gotcha**:
  - `Dry_Bean_Dataset.xlsx` phải đọc sheet `Dry_Beans_Dataset` (đã xử lý sẵn trong `src.data.load_raw`).
  - Không ghi đè file `outputs/results/` từ smoke run — smoke luôn ghi dưới `outputs/_smoke/`.
  - Khi lưu CSV, cột `antecedent` là `frozenset` nên cần chuyển sang chuỗi ổn định (ví dụ `" & ".join(sorted(a))`) trong bản CSV xuất ra, còn DataFrame trả về từ `src/rules/rules.py` giữ nguyên kiểu `frozenset` theo `INTERFACES_v1.md §4`.

## Quyết định

- 2026-12-30: Tiền đã chạy B1 và bắt đầu triển khai B2 trên nhánh `B2-luat-ket-hop`. Chữ ký hàm giữ đúng `docs/rules/INTERFACES_v1.md §4`. Các chi tiết đánh `[đề xuất]` / `[cần chốt]` chờ Thư duyệt khi review desc/PR.

## Kết quả audit

| Tiêu chí | ✔ / ✘ | Bằng chứng (file, run_id, dòng log) | Ghi chú / lý do không sửa |
|---|---|---|---|
| Unit test `tests/test_rules.py` | ✔ | `python3.11 -m pytest -q` → `77 passed, 1 warning in 5.03s` (trong đó `tests/test_rules.py`: 15/15 passed) | Đã chạy kiểm với `Dry_Bean_Dataset.xlsx` tải từ UCI |
| Smoke run B2 | ✔ | `outputs/_smoke/logs/20261230_025955_681003_B2_SMOKE/` (500 dòng train phân tầng) | Đủ 3 file log (`config.json`, `env.json`, `run.log` có `RUN START`/`RUN END`/`SUMMARY`), 4 CSV và 1 PNG. **Số smoke không dùng để báo cáo.** |
| Normal run B2 | TBD | `outputs/logs/<run_id>/` | Chưa chạy chốt do chưa có biên bản duyệt Gate G1 (`docs/reviews/G1_*.md`) |

## Q&A dự kiến khi vấn đáp

| Câu hỏi | Ý trả lời | Nguồn |
|---|---|---|
| Vì sao chạy Apriori riêng từng giống thay vì chạy chung trên toàn bộ train? | Dữ liệu mất cân bằng lớp (`BOMBAY` chỉ 522/13.543 mẫu ≈ 3,85%). Nếu dùng một ngưỡng support chung (ví dụ 5%), toàn bộ mẫu `BOMBAY` sẽ bị loại khỏi tập phổ biến. Dùng `min_support_in_class` theo từng lớp giúp giữ được luật đặc trưng cho giống ít mẫu. | PURPOSE.md §5, §7; references.md #6 |
| Vì sao học ngưỡng phân vị chỉ trong `fit(X)` của train? | Tránh rò rỉ dữ liệu (data leakage) từ tập validation/test vào cách chia bin; trong CV và khi đánh giá test, bin edges phải cố định theo train. | RULES_v1.md §3 |
| Sự khác nhau giữa `support` và `support_in_class`? | `support = n(A ∩ C) / N` (tỉ lệ trên toàn bộ tập), còn `support_in_class = n(A ∩ C) / n(C) = P(A \| C)` (tỉ lệ hạt thuộc giống `C` thỏa điều kiện `A`). | INTERFACES_v1.md §4 |
| Vì sao cần cả `lift` và `Kulczynski + IR` bên cạnh `confidence`? | `confidence` có thể cao giả tạo nếu lớp đích quá phổ biến (`DERMASON`). `lift` so sánh với xác suất nền của lớp đích; `Kulczynski` bất biến trước giao dịch rỗng (null-invariant) và `IR` cho biết mức mất cân bằng giữa vế trái và vế phải. | Slide Ch6; PURPOSE.md §4, §7 |
| Nếu một giống không có luật đạt ngưỡng thì xử lý thế nào? | Báo cáo riêng giống đó trong `B2_classes_below_threshold.csv` và phân tích nguyên nhân (số bin quá ít/nhiều, đặc trưng chồng lấn với giống khác) thay vì tự ý hạ ngưỡng ngầm. | PURPOSE.md §4, §9 |
