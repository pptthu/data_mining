# B3 — Bộ phân lớp kiểu CBA (v1)

- **Created**: 2027-01-02T23:07:49+07:00 (Tiền, AI hỗ trợ)
- **Last Updated**: 2027-01-02T23:07:49+07:00 (Tiền, AI hỗ trợ) — tạo bản nháp kế hoạch và triển khai module `cba`
- **Status**: In Progress
- **Duyệt**: chưa — chờ Thư duyệt desc trước khi chốt kết quả normal run
- **Người phụ trách**: Tiền | **Mã việc**: B3 (#20) trong docs/TASKS.md
- **References**: docs/PURPOSE.md §4, §7, §9; docs/TASKS.md §3.3; docs/rules/RULES_v1.md §2–§4; docs/rules/INTERFACES_v1.md §4; docs/references.md #5, #6

---

## Background

B3 xây dựng bộ phân lớp dựa trên luật kết hợp (`CBAClassifier`, theo API scikit-learn `fit`/`predict`) dùng lại `QuantileDiscretizer`, `to_onehot` và `mine_class_rules` từ B2 (`src/rules/rules.py`). Vì tuân theo API scikit-learn, `CBAClassifier` chạy trực tiếp trong `src.evaluate.cv_evaluate` dùng chung với nhóm mô hình của Toàn (A1/A2), đảm bảo mọi bước rời rạc hóa và khai phá luật đều nằm gọn bên trong từng fold.

## Purpose

- `CBAClassifier(n_bins=5, min_support_in_class=0.05, min_confidence=0.5, max_len=3, predict_mode="first")` hoàn chỉnh trong `src/cba/cba.py` đúng chữ ký `INTERFACES_v1.md §4`.
- `fit(X, y)`: rời rạc hóa trên `X`, khai phá luật riêng từng giống, loại luật `lift < 1`, xếp hạng (`confidence` giảm → `support` giảm → độ dài luật tăng), tỉa bằng database coverage, chọn giống mặc định trên các mẫu chưa được phủ.
- Sau `fit`, có đủ thuộc tính: `rules_` (DataFrame 8 cột chuẩn), `default_class_`, `n_rules_`, `avg_rule_len_`.
- `predict(X)`: hỗ trợ 2 chế độ `predict_mode="first"` (luật đầu tiên khớp) và `predict_mode="vote"` (bỏ phiếu đa số giữa các luật khớp; rơi về `default_class_` khi không luật nào khớp).
- Unit test đầy đủ trong `tests/test_cba.py` kiểm ranking, database coverage, lọc `lift < 1`, lớp mặc định, cả 2 `predict_mode`, sklearn `clone` / `cv_evaluate`, không rò rỉ dữ liệu và xử lý lỗi.
- `notebooks/B3_cba.ipynb`: so sánh `first` vs `vote` (và đối chiếu `n_bins=3` vs `5` bằng 10-fold CV trên train), xuất bảng Macro-F1 (mean ± std), Accuracy, số luật, độ dài luật trung bình, tỉ lệ fallback `default_class_`.

**Không làm:**
- Không so sánh với Decision Tree có số lá tương đương — thuộc B4.
- Không đọc tập test (`load_test(allow=True)`) trước gate G3 — thuộc B6.
- Không sửa `src/config.py`, `src/*/__init__.py`, `src/evaluate/evaluate.py` hoặc module của Toàn.

## Input / Output

### Input

| Dữ liệu | Nguồn | Cách đọc |
|---|---|---|
| Dữ liệu gốc Dry Bean (13.611 × 17) | `data/raw/Dry_Bean_Dataset.xlsx` (không commit) | `src.data.load_raw()` → `drop_exact_duplicates()` |
| Chỉ số chia train/test cố định | `data/splits/split_v1.json` | `src.split.load_train(df)` (chỉ 80% train = 10.834 dòng; **không đọc test**) |
| Module luật (B2) | `src/rules/rules.py` | `QuantileDiscretizer`, `to_onehot`, `mine_class_rules`, `RULE_COLUMNS` |
| Hàm CV dùng chung (A1) | `src/evaluate/evaluate.py` | `cv_splitter`, `cv_evaluate`, `summarize_cv` |

### Output

| Đầu ra | Normal run | Smoke run | Nội dung |
|---|---|---|---|
| Bảng kết quả CV tổng hợp | `outputs/results/B3_cba_cv.csv` | `outputs/_smoke/results/` | `n_bins`, `predict_mode`, `macro_f1_mean/std`, `accuracy_mean/std`, `n_rules_mean/std`, `avg_rule_len_mean/std`, `default_rate_mean/std`, `time_s_mean` |
| Bảng chi tiết từng fold | `outputs/results/B3_cba_folds.csv` | `outputs/_smoke/results/` | Kết quả từng fold cho mỗi cấu hình |
| Bảng luật của mô hình fit trên toàn train | `outputs/results/B3_cba_rules_<nbins>bins.csv` | `outputs/_smoke/results/` | Bộ luật sau tỉa database coverage kèm 6 chỉ số |
| Hình so sánh `first` vs `vote` | `outputs/figures/B3_cba_comparison.png` | `outputs/_smoke/figures/` | Macro-F1 (mean ± std) theo `n_bins` và `predict_mode` |
| Log chạy | `outputs/logs/<run_id>/` | `outputs/_smoke/logs/<run_id>/` | `config.json`, `env.json`, `run.log` |

### Code

- `src/cba/cba.py`
- `tests/test_cba.py`
- `notebooks/B3_cba.ipynb`

## Kỹ thuật và nguồn

| Kỹ thuật | Nguồn | Tham số chính |
|---|---|---|
| Ranking & Database coverage pruning (CBA) | Liu et al. (1998), `docs/references.md #5`; `PURPOSE.md §7` | `confidence` ↓ → `support` ↓ → `len(antecedent)` ↑ |
| Class-specific min support (msCBA) | Liu et al. (2000), `docs/references.md #6` | `min_support_in_class = 0.05` |
| Loại luật tương quan âm (`lift < 1`) | Slide Ch6; `PURPOSE.md §7` | `lift >= 1.0` |
| 2 cơ chế dự đoán (`first`, `vote`) | `PURPOSE.md §7`; `INTERFACES_v1.md §4` | `predict_mode` ∈ `{"first", "vote"}` |
| Stratified 10-fold CV | `RULES_v1.md §3`; `src/evaluate/evaluate.py` | `N_FOLDS = 10`, `SEED = 42` |

## Success criteria

- **Test / assert**: `python -m pytest -q` → toàn bộ unit test (bao gồm `tests/test_cba.py`) PASS, không còn `NotImplementedError` ở `src/cba/cba.py`.
- **Tương thích CV**: `sklearn.base.clone(CBAClassifier())` hoạt động đúng và chạy thông qua `src.evaluate.cv_evaluate`.
- **Smoke run**: `KTDL_SMOKE=1` chạy hết `notebooks/B3_cba.ipynb`, đủ file CSV/PNG và log 3 phần (`RUN START`, `RUN END`, `SUMMARY`) trong `outputs/_smoke/`.
- **Normal run** *(chỉ chốt sau khi B2 được merge và Gate G1 được Thư duyệt)*: chạy 10-fold CV đầy đủ trên train (không đọc test), lưu đủ file và ghi 1 dòng vào `docs/experiments/experiment_log.md`.

## Đánh giá

| Đánh giá cái gì | Đo bằng gì | Thế nào là đạt | Output |
|---|---|---|---|
| Logic ranking & database coverage | Unit test trên tập dữ liệu nhỏ có thể truy vết tay | Giữ đúng thứ tự ưu tiên, mọi luật giữ lại đều có `lift >= 1` và phủ đúng ≥ 1 mẫu chưa phủ | `tests/test_cba.py` |
| Chống rò rỉ trong CV | Chạy qua `cv_evaluate` (`clone` mỗi fold) | Mỗi fold tự học ngưỡng phân vị, luật và `default_class_` trên `X_tr, y_tr` của fold đó | `tests/test_cba.py` |
| So sánh `first` vs `vote` | Một biến thay đổi: `predict_mode` (giữ cố định `n_bins`, `min_support_in_class`, `min_confidence`, `max_len`, folds) | Báo cáo `macro_f1` mean ± std, `accuracy` mean ± std, `n_rules`, `avg_rule_len`, `default_rate` | `B3_cba_cv.csv`, `B3_cba_comparison.png` |
| So sánh `n_bins=3` vs `n_bins=5` | Một biến thay đổi: `n_bins` | Định lượng rõ chênh lệch Macro-F1 và độ phức tạp bộ luật (số luật, độ dài TB) | `B3_cba_cv.csv` |

## How-to-do

1. Cài đặt `CBAClassifier` trong `src/cba/cba.py` (tái sử dụng `src.rules.rules`).
2. Viết unit test đầy đủ trong `tests/test_cba.py` và chạy `python -m pytest -q`.
3. Dựng `notebooks/B3_cba.ipynb` hỗ trợ `KTDL_SMOKE=1` và logging qua `src.run_log`.
4. Chạy smoke run, kiểm file đầu ra và log.
5. *(Chờ B2 merge & G1)* Chạy normal run trên toàn train, ghi `experiment_log.md` và audit.
6. Cập nhật `progress_status.md`, `AI_usage.md`, `docs/TASKS.md` và mở PR `Closes #20`.

## Detailed plan

- **Bước 1 — `CBAClassifier.__init__`** ở `src/cba/cba.py`:
  - Giữ đúng tham số mặc định: `(n_bins=5, min_support_in_class=0.05, min_confidence=0.5, max_len=3, predict_mode="first")`. Không biến đổi tham số trong `__init__` để tương thích `sklearn.base.clone`.
- **Bước 2 — `CBAClassifier.fit(X, y)`**:
  - Rời rạc hóa `X` bằng `QuantileDiscretizer(n_bins=self.n_bins).fit(X)` → `to_onehot(X_disc)`.
  - Khai phá luật ứng viên bằng `mine_class_rules(X_disc, y_arr, min_support_in_class=..., min_confidence=..., max_len=...)`.
  - `[đề xuất]` Loại luật có `lift < 1.0` (hoặc `NaN`) **trước** khi tỉa database coverage để luật tương quan âm không chiếm mất độ phủ của luật tốt và đảm bảo toàn bộ luật sau tỉa có `lift >= 1.0`.
  - Xếp hạng tất định: `confidence` ↓, `support` ↓, `len(antecedent)` ↑, `consequent` ↑, `tuple(sorted(antecedent))` ↑.
  - Database coverage: duyệt luật theo thứ tự; nếu có ít nhất 1 mẫu chưa phủ được luật này **phân loại đúng** (`uncovered & match & (y == cls)`), giữ luật và đánh dấu toàn bộ mẫu khớp tiền đề `match` là đã phủ (`uncovered &= ~match`). Dừng sớm khi `uncovered` rỗng.
  - `default_class_`: lớp đa số trong `y_arr[uncovered]` (nếu còn mẫu chưa phủ), ngược lại lấy lớp đa số của toàn bộ `y_arr`; hòa phiếu thì chọn theo thứ tự tên lớp tăng dần.
  - Ghi `rules_` (8 cột chuẩn `RULE_COLUMNS`), `default_class_`, `n_rules_`, `avg_rule_len_`, `classes_`.
- **Bước 3 — `CBAClassifier.predict(X)`**:
  - Biến đổi `X` bằng `self.discretizer_.transform(X)` đã học trong `fit` (tuyệt đối không `fit` lại).
  - `predict_mode == "first"`: trả nhãn của luật đầu tiên khớp trong `rules_`; không luật nào khớp thì trả `default_class_`.
  - `predict_mode == "vote"`: cộng phiếu giữa tất cả các luật khớp; không luật nào khớp thì trả `default_class_`. `[đề xuất]` Khi nhiều lớp hòa phiếu cao nhất, chọn lớp của luật có thứ hạng cao nhất (đứng trước trong `rules_`) trong nhóm lớp hòa phiếu để đảm bảo tất định và bám sát ranking CBA.
- **Bước 4 — Tối ưu tốc độ & kiểm soát**:
  - Tính mặt nạ khớp luật bằng phép `&` nối tiếp trên từng cột bool 1D thay vì cắt mảng 2D để tránh cấp phát bộ nhớ dư khi chạy 10-fold CV.
- **Bước 5 — `notebooks/B3_cba.ipynb`**:
  - Gọi `src.data` → `src.split.load_train()` (tuyệt đối không đọc test).
  - Chạy `cv_splitter` / `compute_metrics` trên 4 cấu hình (`n_bins` ∈ `{3, 5}` × `predict_mode` ∈ `{"first", "vote"}`), ghi cả `n_rules`, `avg_rule_len` và `default_rate` mỗi fold.
  - `KTDL_SMOKE=1`: lấy mẫu phân tầng `SMOKE_N = 500` dòng train, chạy `SMOKE_FOLDS = 3` fold, ghi vào `outputs/_smoke/`.
  - `SMOKE = False`: chạy đủ `N_FOLDS = 10` fold trên toàn bộ train (10.834 dòng), ghi vào `outputs/`.
- **Gotcha**:
  - Khi chạy trên tập validation/test, một bin hoặc item trong `rules_` có thể không xuất hiện trong `onehot.columns` của `X_val` — xử lý bằng cách bỏ qua luật đó (khớp 0 mẫu) thay vì ném `KeyError`.
  - Nếu `rules_` rỗng (ngưỡng quá chặt), `avg_rule_len_ = 0.0`, `n_rules_ = 0` và `predict()` trả toàn bộ `default_class_`.
  - Trong `vote`, kiểm kỹ trường hợp `rules_` rỗng hoặc mẫu không khớp luật nào phải trả `default_class_`.

## Quyết định

- 2027-01-02: Nhánh `B3-cba` tách từ `origin/B2-luat-ket-hop` (`560866e`) vì Issue #20 phụ thuộc B2 (PR B2 chưa merge vào `main`). Chữ ký `CBAClassifier` giữ đúng `docs/rules/INTERFACES_v1.md §4`. Các chi tiết đánh `[đề xuất]` chờ Thư duyệt khi review desc/PR.

## Kết quả audit

| Tiêu chí | ✔ / ✘ | Bằng chứng (file, run_id, dòng log) | Ghi chú / lý do không sửa |
|---|---|---|---|
| Unit test `tests/test_cba.py` | ✔ | `python3.11 -m pytest -q` → `84 passed, 1 warning in 3.99s` (riêng `tests/test_cba.py`: 11/11 passed) | Gồm test tích hợp `sklearn.base.clone` & `src.evaluate.cv_evaluate` |
| Smoke run B3 | ✔ | `outputs/_smoke/logs/20270102_162502_167329_B3_SMOKE/` (500 dòng train phân tầng, 3 fold) | Đủ 3 file log (`config.json`, `env.json`, `run.log` có `RUN START`/`RUN END`/`SUMMARY`), 4 CSV và 1 PNG. **Số smoke không dùng để báo cáo.** |
| Normal run B3 | TBD | `outputs/logs/<run_id>/` | Chờ PR B2 merge & biên bản Gate G1 từ Thư |

## Q&A dự kiến khi vấn đáp

| Câu hỏi | Ý trả lời | Nguồn |
|---|---|---|
| Vì sao tỉa database coverage lại đánh dấu **mọi** mẫu khớp `match` là đã phủ (kể cả mẫu đoán sai)? | Vì ở chế độ `first` (mặc định của CBA), khi dự đoán những mẫu khớp tiền đề của luật đó sẽ bị chặn lại bởi luật này chứ không đi tiếp xuống luật dưới. Do đó chỉ những mẫu không khớp bất kỳ luật nào đã giữ mới rơi xuống lớp mặc định `default_class_`. | Liu et al. (1998), `references.md #5` |
| Vì sao cần loại bỏ luật có `lift < 1` trước khi tỉa? | `lift < 1` nghĩa là khi tiền đề xuất hiện thì xác suất ra lớp đích còn **thấp hơn** xác suất nền của lớp đó (tương quan âm), dù `confidence` vẫn có thể cao với lớp đa số. Loại trước ngăn luật kém chiếm độ phủ của luật tốt. | PURPOSE.md §7; Slide Ch6 |
| Khi nào `predict_mode="vote"` khác `predict_mode="first"`? | `first` chỉ tin luật đứng đầu (nhạy với thứ tự luật và biên quyết định cục bộ), còn `vote` lấy đa số giữa tất cả luật khớp nên có thể ổn định hơn khi nhiều luật trung bình cùng ủng hộ một lớp, đổi lại kém dễ giải thích bằng một luật đơn lẻ. | PURPOSE.md §4, §7 |
| Vì sao phải giữ `default_class_` là lớp đa số trong phần mẫu **chưa phủ** thay vì toàn bộ train? | Vì các mẫu đã phủ được xử lý bởi tập luật `rules_`; `default_class_` chỉ phục vụ phần còn lại chưa khớp luật nào nên phải tối ưu trên phân phối phần dư đó. | PURPOSE.md §7 |
| Vì sao `CBAClassifier` phải tương thích API scikit-learn (`BaseEstimator`, `ClassifierMixin`, `fit`, `predict`)? | Để chạy chung `evaluate.cv_evaluate()` với các mô hình phân lớp của Toàn (DT, NB, kNN, RF, XGBoost); mỗi fold tự `clone` và `fit` lại từ đầu nên không bị rò rỉ ngưỡng phân vị hay luật từ validation. | INTERFACES_v1.md §3, §4 |
