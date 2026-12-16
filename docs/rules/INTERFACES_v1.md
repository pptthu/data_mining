# Module, người sở hữu và chữ ký hàm (v1)

- **Created**: 2026-12-17T05:31:36+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-17T05:31:36+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa (chốt ở buổi họp L1)
- **Purpose**: Hợp đồng giữa các thành viên: mỗi module một thư mục con, một script, một người sở hữu, chữ ký hàm cố định. Mỗi người chỉ sửa module của mình nên không dẫm chân nhau. AI agent đọc file này trước khi viết code trong `src/`.
- **Dựa trên**: ghi chú vibe coding của cô (môn Deep Learning): "mỗi sub-folder là 1 module, mỗi module là 1 script, mỗi bạn một module"; `Lab-DL/labs/lab3/project_description.md` §2.4.
- **References**: [FOLDER_STRUCTURE_v1.md](FOLDER_STRUCTURE_v1.md), [RULES_v1.md](RULES_v1.md), [../TASKS.md](../TASKS.md)

---

## Mục lục
- [1. Luật sở hữu](#1-luật-sở-hữu)
- [2. Bảng module](#2-bảng-module)
- [3. Luồng dữ liệu](#3-luồng-dữ-liệu)
- [4. Chữ ký hàm từng module](#4-chữ-ký-hàm-từng-module)
- [5. Quy ước chung](#5-quy-ước-chung)

## 1. Luật sở hữu

1. **Một module = một thư mục con trong `src/` = một script cùng tên** (`src/<module>/<module>.py`) + một file test `tests/test_<module>.py`. Người sở hữu là người duy nhất sửa hai file này.
2. Dùng module của người khác: **chỉ import, không sửa**. Cần đổi hoặc thêm hàm thì mở issue gắn nhãn `interface`, nhờ người sở hữu sửa; đổi chữ ký phải được Thư duyệt và cập nhật file này lên `_v2`.
3. **Khung (skeleton) do Thư tạo ở L0b**: đủ thư mục, `__init__.py`, chữ ký hàm, docstring, thân hàm `raise NotImplementedError`. Người sở hữu chỉ điền thân hàm, không đổi tên hay tham số.
4. File dùng chung `src/config.py` và mọi `__init__.py`: chỉ Thư sửa (qua PR).
5. Notebook: mỗi mã việc một notebook, chỉ người phụ trách sửa. Notebook gọi hàm trong `src/`, không chép lại logic.
6. `requirements.txt`: ai cần thư viện mới thì thêm một dòng trong PR của mình và ghi lý do; Thư gộp khi merge.

## 2. Bảng module

| Module (`src/<module>/<module>.py`) | Người sở hữu | Mã việc | Phụ thuộc (chỉ import) | Được dùng bởi |
|---|---|---|---|---|
| `config.py` (file, không phải module) | Thư | L0b | — | tất cả |
| `run_log` | Tiền | B1 | `config` | tất cả |
| `data` | Tiền | B1 | `config` | `split`, notebook |
| `split` | Tiền | B1 | `config`, `data` | mọi notebook |
| `preprocess` | Tiền | B1 | `config` | `classify`, `cluster` |
| `evaluate` | Toàn | A1 | `config`, `run_log` | A2, A3, B3, B5 |
| `classify` | Toàn | A2 | `preprocess` | A2, A3, A5, B5 |
| `feature_select` | Toàn | A3 | `config` | A3, A5 |
| `cluster` | Toàn | A4 | `preprocess` | A4 |
| `rules` | Tiền | B2 | `config` | `cba`, B2, B6 |
| `cba` | Tiền | B3 | `rules` | B3, B4, B6 |
| `image_features` (mở rộng) | Tiền | B-ext | — | notebook EXT |

Toàn sở hữu 4 module, Tiền sở hữu 6 module; ba module `data`, `split`, `preprocess` của Tiền nhỏ và xong trong ngày 1–3.

## 3. Luồng dữ liệu

    data.load_raw → data.drop_exact_duplicates → split.make_split → data/splits/split_v1.json
                                                         │
                     split.load_train ───────────────────┼──────────────────────────┐
                            │                            │                          │
      classify / feature_select (+ preprocess) ──► evaluate.cv_evaluate ◄── cba.CBAClassifier (dùng rules)
                            │                                                       │
                     cluster (+ preprocess)                                    rules (bảng luật)
                            │
      split.load_test(allow=True)  ── chỉ tại gate G3 ──► A5, B6

Điểm nối quan trọng: **mọi bộ phân lớp, kể cả `CBAClassifier`, theo API scikit-learn (`fit`, `predict`)**, nên chạy chung một hàm `evaluate.cv_evaluate`, và các bước học tham số tự nằm trong từng fold.

## 4. Chữ ký hàm từng module

Kiểu dữ liệu chung: `X` là `pd.DataFrame` 16 cột giữ tên gốc (`AspectRation`, `roundness`); `y` là `pd.Series` tên `Class`.

### `config.py` (Thư)
- `SEED = 42`, `N_FOLDS = 10`, `TEST_SIZE = 0.2`, `TARGET = "Class"`
- `FEATURES: list[str]` — 16 tên cột gốc, đúng thứ tự file UCI
- `ROOT`, `DATA_RAW`, `SPLIT_FILE`, `OUTPUTS`: `pathlib.Path`, tính từ vị trí repo (không có đường dẫn tuyệt đối)
- `SMOKE: bool` — đọc từ biến môi trường `KTDL_SMOKE` (mặc định `False`)

### `run_log` (Tiền, B1)
- `start_run(task_code: str, config: dict, smoke: bool = False) -> Path` — tạo `outputs/[_smoke/]logs/<run_id>/`, ghi `config.json`, `env.json`, phần đầu `run.log`; trả đường dẫn thư mục
- `log(run_dir: Path, line: str) -> None` — thêm một dòng vào `run.log`
- `end_run(run_dir: Path, summary: dict) -> None` — ghi phần cuối `run.log`

### `data` (Tiền, B1)
- `load_raw(path: Path | None = None) -> pd.DataFrame` — 13.611 × 17, giữ tên cột gốc
- `drop_exact_duplicates(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]` — trả dữ liệu 13.543 dòng (đặt lại index 0…n−1) và báo cáo `{"n_removed", "by_class"}`
- `get_xy(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]`

### `split` (Tiền, B1)
- `make_split(df: pd.DataFrame, test_size: float = TEST_SIZE, seed: int = SEED) -> dict` — `{"seed", "test_size", "n_rows", "train_idx", "test_idx", "content_hash"}`, phân tầng theo `Class`
- `save_split(split: dict, path: Path = SPLIT_FILE) -> None` / `read_split(path: Path = SPLIT_FILE) -> dict`
- `load_train(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]`
- `load_test(df: pd.DataFrame, allow: bool = False) -> tuple[pd.DataFrame, pd.Series]` — **ném `PermissionError` nếu `allow` khác `True`**; chỉ gọi tại gate G3

### `preprocess` (Tiền, B1)
- `make_pipeline(model, scale: bool = True) -> sklearn.pipeline.Pipeline` — `[("scale", StandardScaler()), ("model", model)]`
- `iqr_outlier_mask(X_fit: pd.DataFrame, X: pd.DataFrame | None = None, k: float = 1.5) -> pd.Series` — ngưỡng học trên `X_fit` (train của fold), trả mặt nạ `True` = ngoại lai cho `X`

### `evaluate` (Toàn, A1)
- `cv_splitter(n_splits: int = N_FOLDS, seed: int = SEED) -> StratifiedKFold`
- `compute_metrics(y_true, y_pred) -> dict` — `{"macro_f1", "accuracy", "per_class": pd.DataFrame, "confusion": pd.DataFrame}`
- `cv_evaluate(estimator, X, y, run_dir: Path | None = None, fit_params_fn=None) -> pd.DataFrame` — mỗi fold một dòng (`fold, n_train, n_val, macro_f1, accuracy, time_s`); `fit_params_fn(y_train) -> dict` dùng cho trọng số mẫu (XGBoost)
- `summarize_cv(folds: pd.DataFrame) -> dict` — mean ± std từng chỉ số

### `classify` (Toàn, A2)
- `make_baselines() -> dict[str, estimator]` — `DummyClassifier`, `DecisionTreeClassifier()` mặc định
- `make_models(class_weight: bool) -> dict[str, estimator]` — DT, Naive Bayes, kNN, Random Forest, XGBoost (XGBoost bọc mã hóa nhãn bên trong)
- `param_grids() -> dict[str, dict]` — lưới nhỏ cho GridSearchCV
- `make_svm_paper() -> estimator` — SVM cho thí nghiệm đối chiếu bài gốc (B5 của Tiền chỉ gọi, không sửa)

### `feature_select` (Toàn, A3)
- `correlation_filter(X_fit: pd.DataFrame, threshold: float = 0.95) -> list[str]` — tên cột giữ lại
- `rank_info_gain(X_fit: pd.DataFrame, y_fit: pd.Series, seed: int = SEED) -> pd.Series` — giảm dần
- `class TopKSelector(BaseEstimator, TransformerMixin)`: `__init__(k: int, corr_threshold: float = 0.95)`; `fit(X, y)` học trên train của fold; `transform(X)`; thuộc tính `selected_: list[str]`

### `cluster` (Toàn, A4)
- `stratified_sample(X, y, n: int = 3000, seed: int = SEED) -> pd.Index`
- `run_kmeans(X, k, seed=SEED) -> np.ndarray` · `run_hierarchical(X, k, linkage="ward") -> np.ndarray` · `run_dbscan(X, eps, min_samples) -> np.ndarray` (nhãn `-1` = nhiễu)
- `k_distance(X, k: int) -> np.ndarray` — khoảng cách tới láng giềng thứ k, đã sắp xếp
- `internal_scores(X, labels) -> dict` — `{"sse", "silhouette"}`
- `external_scores(labels, y) -> dict` — `{"entropy", "purity"}`

### `rules` (Tiền, B2)
- `class QuantileDiscretizer(BaseEstimator, TransformerMixin)`: `__init__(n_bins: int = 5)`; `fit(X)` học ngưỡng trên train; `transform(X) -> pd.DataFrame` (giá trị dạng `"Area=q2"`)
- `to_onehot(X_disc: pd.DataFrame) -> pd.DataFrame` — bảng bool cho Apriori
- `mine_class_rules(X_disc, y, min_support_in_class: float = 0.05, min_confidence: float = 0.0, max_len: int = 3) -> pd.DataFrame` — cột `antecedent` (frozenset), `consequent`, `support`, `support_in_class`, `confidence`, `lift`, `kulczynski`, `imbalance_ratio`
- `score_rules(rules: pd.DataFrame, X_disc, y) -> pd.DataFrame` — tính lại support, confidence trên tập khác (dùng ở B6)

### `cba` (Tiền, B3)
- `class CBAClassifier(BaseEstimator, ClassifierMixin)`:
  - `__init__(n_bins=5, min_support_in_class=0.05, min_confidence=0.5, max_len=3, predict_mode="first")` — `predict_mode` ∈ `{"first", "vote"}`
  - `fit(X, y)` — rời rạc hóa, khai phá, xếp hạng (confidence → support → luật ngắn), tỉa database coverage, loại lift < 1, chọn giống mặc định; tất cả chỉ trên dữ liệu được truyền vào
  - `predict(X) -> np.ndarray`
  - Thuộc tính sau `fit`: `rules_: pd.DataFrame`, `default_class_`, `n_rules_`, `avg_rule_len_`

### `image_features` (Tiền, mở rộng)
- `segment(image: np.ndarray) -> list[np.ndarray]` — mặt nạ từng hạt (ngưỡng Otsu)
- `base_measures(mask: np.ndarray) -> dict` — 6 số đo gốc
- `derive_features(base: dict) -> dict` — 16 đặc trưng theo công thức đã kiểm trên dữ liệu

## 5. Quy ước chung

- Hàm nhận và trả `pandas`/`numpy`, không đọc ghi file ngầm (trừ `run_log`, `split.save_split`, `data.load_raw`).
- Không có đường dẫn tuyệt đối; mọi đường dẫn lấy từ `config.py`.
- Mỗi hàm có docstring tiếng Việt ngắn (mục đích, đầu vào, đầu ra) và ít nhất một test trong `tests/test_<module>.py`.
- Hàm nào nhận dữ liệu để học tham số thì tên tham số là `X_fit`/`y_fit` hoặc nằm trong `fit()`, để người đọc thấy ngay chỗ có nguy cơ rò rỉ.
