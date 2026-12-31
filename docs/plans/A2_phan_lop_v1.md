# A2 — Phân lớp 7 giống đậu (v1)

- **Created**: 2026-12-31T08:17:53+07:00 (Toàn, AI soạn nháp theo yêu cầu của Toàn)
- **Last Updated**: 2026-12-31T08:18:51+07:00 (Toàn, AI hỗ trợ) — chốt 3 quyết định
- **Status**: Review
- **Duyệt**: chưa
- **Người phụ trách**: Toàn | **Mã việc**: A2 (#13) trong docs/TASKS.md
- **References**: docs/PURPOSE.md §4, §6, §7, §9; docs/TASKS.md §3.2, §6; docs/rules/RULES_v1.md §3; docs/rules/INTERFACES_v1.md §4; slide Ch4; issue #13

> **Bản nháp do AI soạn.** Các mục `[Người viết]` lấy từ issue #13, PURPOSE, TASKS và quyết định Toàn đã chốt; ý AI tự thêm đánh `[đề xuất]`. Toàn đồng ý 3 điểm chốt ngày 2026-12-31 (mục Quyết định); chờ Thư duyệt.

---

## Background
A2 trả lời câu hỏi: thuật toán nào phân loại 7 giống đậu tốt nhất khi dùng đủ 16 đặc trưng, và trọng số lớp có giúp ích không (PURPOSE §4, §6). A2 dùng file chia dữ liệu và pipeline của B1 (Tiền), hàm CV và baseline của A1. Kết quả dùng cho A3 (chọn đặc trưng), A5 (chạy test) và chương 4 của báo cáo.

## Purpose
- `make_models(class_weight)` trả các mô hình Decision Tree, Naive Bayes, kNN, Random Forest, XGBoost; `param_grids()` trả lưới nhỏ cho từng mô hình.
- `outputs/results/A2_cv.csv` có Macro-F1 và Accuracy (mean ± std qua 10 fold) của từng mô hình, có và không có trọng số lớp.
- Có Precision/Recall/F1 từng giống và confusion matrix từ dự đoán trên fold validation.
- Có danh sách tham số được chọn ở từng fold.
- Không làm:
  - Chọn đặc trưng: thuộc A3. A2 luôn dùng đủ 16 đặc trưng.
  - Chạy trên tập test: thuộc A5, chỉ sau gate G3.
  - SVM đối chiếu bài gốc: thí nghiệm thuộc B5; hàm `make_svm_paper()` làm riêng, không nằm trong bảng A2.
  - SMOTE, oversampling, threshold-moving: PURPOSE §7 chỉ chọn trọng số lớp.

## Input / Output
- Input:
  - `X`, `y`: 10.834 dòng train × 16 đặc trưng, lấy từ `data/splits/split_v1.json` bằng `split.load_train(df)`.
  - Baseline để so: `outputs/results/A1_baseline_cv.csv`.
- Output:
  - `outputs/results/A2_cv.csv`: `model, class_weight, macro_f1_mean, macro_f1_std, accuracy_mean, accuracy_std, time_s_mean`.
  - `outputs/results/A2_per_class.csv` `[đề xuất]`: `model, class_weight, class, precision, recall, f1, support`.
  - `outputs/results/A2_best_params.csv` `[đề xuất]`: `model, class_weight, fold, params`.
  - `outputs/figures/A2_cm_<model>_<cw|nocw>.png`: confusion matrix.
- Code: `src/classify/classify.py`, `tests/test_classify.py`, `notebooks/A2_phan_lop.ipynb`; sửa nhỏ `src/evaluate/evaluate.py` (bước 3).

## Kỹ thuật và nguồn
| Kỹ thuật | Slide | Tham số chính |
|---|---|---|
| Decision Tree | Ch4 s10–19 | `max_depth`, `min_samples_leaf` |
| Naive Bayes (Gaussian, vì đặc trưng liên tục) | Ch4 s21–32, công thức Gaussian s24 | `var_smoothing` |
| kNN (khoảng cách Euclid) | Ch4 s36–38 | `n_neighbors`; bản có trọng số dùng `weights="distance"` |
| Random Forest | Ch4 s74–76 | `n_estimators`, `max_depth` |
| XGBoost | Ch4 s73, s76 | `max_depth`, `learning_rate` |
| Trọng số lớp | Ch4 s79 | `balanced` |
| Stratified 10-fold CV | Ch4 s62 | `n_splits=10`, `seed=42` |
| Chuẩn hóa z-score, GridSearchCV | PURPOSE §7; chưa thấy trong text slide Ch4 `[cần nguồn]` | học trên train của từng fold |

## Success criteria
- Test: `python -m pytest` → pass, gồm test mới của `classify` và `evaluate`.
- Smoke run (`KTDL_SMOKE=1`): chạy hết; đủ `config.json`, `env.json`, `run.log`, bảng kết quả và hình.
- Normal run: `A2_cv.csv` có 9 dòng (5 mô hình không trọng số + 4 mô hình có trọng số), mỗi dòng đủ 10 fold; có confusion matrix và tham số từng fold.
- Notebook không gọi `load_test`.

## Đánh giá
| Đánh giá cái gì | Đo bằng gì | Thế nào là đạt | Output |
|---|---|---|---|
| Mô hình tốt nhất | Macro-F1 (CV), kèm Accuracy | Cao hơn Dummy (0,0593 ± 0,0001) và Decision Tree mặc định (0,9126 ± 0,0097), số từ run A1 `20261231_011408_530321_A1` | `A2_cv.csv` |
| Trọng số lớp có giúp không | Chênh lệch Macro-F1 giữa hai bản của cùng mô hình | Chênh lệch nhỏ hơn std thì ghi "không kết luận được" (RULES §3) | `A2_cv.csv` |
| Lớp thiểu số BOMBAY | Recall riêng | Báo cáo số, so hai bản có và không trọng số | `A2_per_class.csv` |
| Cặp giống dễ nhầm | Confusion matrix | Nêu các cặp nhầm nhiều nhất; A4 dùng để đối chiếu cụm | `A2_cm_*.png` |
| Độ ổn định của tham số | Tham số chọn ở 10 fold | Báo cáo số fold chọn cùng một bộ | `A2_best_params.csv` |

- **Changed**: có hoặc không có trọng số lớp. **Held constant**: 16 đặc trưng, 10 fold ngoài, seed, lưới tham số.
- Mục tiêu Macro-F1 ≥ 0,90 ở PURPOSE §4 tính trên test, nên chỉ kết luận ở A5.

## How-to-do
1. Viết test rồi điền `make_models(class_weight)`.
2. Viết test rồi điền `param_grids()`.
3. Cho `cv_evaluate` ghi tham số được chọn ở từng fold; kiểm trọng số mẫu chia đúng trong vòng trong.
4. Thêm phần A2 vào notebook: chạy nested CV, bảng kết quả, confusion matrix.
5. Smoke run → kiểm file và log, đo thời gian để ước lượng normal run.
6. Normal run → `outputs/logs/<run_id>/`, thêm dòng vào `experiment_log.md`.
7. Audit theo Success criteria và Đánh giá.

## Detailed plan
- **Bước 1**: `make_models(class_weight: bool) -> dict[str, estimator]` ở `src/classify/classify.py`; tên `dt`, `nb`, `knn`, `rf`, `xgb`. `[đề xuất]`
  - Mọi mô hình bọc bằng `preprocess.make_pipeline`: `scale=True` cho kNN và Naive Bayes, `scale=False` cho ba mô hình cây.
  - `class_weight=True`: DT và RF dùng `class_weight="balanced"`; kNN dùng `weights="distance"`; XGBoost nhận `sample_weight` qua `fit_params_fn`; không trả `nb`.
  - XGBoost cần nhãn số: lớp con nhỏ của `XGBClassifier` mã hóa nhãn trong `fit`, giải mã trong `predict`.
  - Kiểm: test fit/predict trên `load_iris` với nhãn chữ, `clone` được, dự đoán trả nhãn chữ.
- **Bước 2**: `param_grids() -> dict[str, dict]`, key có tiền tố `model__`. Lưới `[đề xuất]`:

  | Mô hình | Lưới | Số bộ |
  |---|---|---|
  | dt | `max_depth`: 5, 10, None; `min_samples_leaf`: 1, 5 | 6 |
  | nb | `var_smoothing`: 1e-9, 1e-6, 1e-3 | 3 |
  | knn | `n_neighbors`: 5, 11, 21 | 3 |
  | rf | `n_estimators`: 100, 300; `max_depth`: 10, None | 4 |
  | xgb | `max_depth`: 3, 6; `learning_rate`: 0,1, 0,3 (`n_estimators=300` cố định) | 4 |

  - Kiểm: mọi key có trong `get_params()` của mô hình tương ứng.
- **Bước 3**: `cv_evaluate` ghi thêm `best_params.csv` vào `run_dir` khi mô hình có `best_params_`; không đổi chữ ký và bảng trả về. `[đề xuất]`
  - Kiểm: test `GridSearchCV` + `model__sample_weight`, xác nhận mỗi fold trong nhận đúng trọng số của các dòng tương ứng.
- **Bước 4**: với mỗi mô hình gọi `cv_evaluate(GridSearchCV(model, grid, cv=5, scoring="f1_macro"), X, y, run_dir=...)`. Vòng trong dùng `StratifiedKFold` 5 fold, có xáo trộn, seed 42.
- **Số lần fit** mỗi mô hình: 10 × (số bộ × 5 + 1). RF và XGBoost: 210 lần mỗi bản. Đo thử một lần fit trên toàn train: RF 300 cây 0,63 s, XGBoost 300 cây độ sâu 6 1,13 s (2026-12-31, máy Toàn). Thời gian thật lấy từ smoke run.
- **Gotcha**:
  - Naive Bayes phải chuẩn hóa: `var_smoothing` nhân với phương sai lớn nhất trong các đặc trưng, nên Area (rất lớn) sẽ lấn át ShapeFactor (rất nhỏ).
  - Naive Bayes giả định đặc trưng độc lập, còn 10/16 đặc trưng là hàm của 6 số đo gốc; cần nhắc khi giải thích kết quả.
  - `weights="distance"` của kNN là trọng số theo khoảng cách (1/d), không phải theo lớp; slide s37 dùng 1/d². Báo cáo phải ghi rõ để không gọi nhầm là trọng số lớp.
  - `sample_weight` của XGBoost tính trên train của fold ngoài rồi chia cho vòng trong.

## Quyết định
- 2026-12-18 (Toàn): dùng nested CV, vòng ngoài 10 fold, vòng trong `GridSearchCV` 5 fold; tránh Macro-F1 lạc quan do chọn tham số và đánh giá trên cùng fold.
- 2026-12-18 (Toàn): nếu chạy quá chậm thì vòng trong 3 fold hoặc thu nhỏ lưới (TASKS §6 mục 4).
- 2026-12-18 (Toàn): tại G3 chạy `GridSearchCV` một lần trên toàn 80% train để chốt tham số, rồi A5 đánh giá test một lần.
- 2026-12-31 (Toàn, theo đề xuất của AI): Naive Bayes chỉ có bản không trọng số, vì `GaussianNB` không có `class_weight` và PURPOSE không nêu cách làm.
- 2026-12-31 (Toàn, theo đề xuất của AI): dùng lưới tham số ở bước 2; đủ nhỏ để chạy nested CV.
- 2026-12-31 (Toàn, theo đề xuất của AI): thêm `A2_per_class.csv`, `A2_best_params.csv`; `cv_evaluate` ghi thêm `best_params.csv`, không đổi chữ ký.

## Kết quả audit
| Tiêu chí | ✔ / ✘ | Bằng chứng (file, run_id, dòng log) | Ghi chú / lý do không sửa |
|---|---|---|---|

## Q&A dự kiến khi vấn đáp
| Câu hỏi | Ý trả lời | Nguồn |
|---|---|---|
| Vì sao dùng Macro-F1 thay vì chỉ Accuracy? | Các giống mất cân bằng; Macro-F1 tính mỗi giống ngang nhau nên thấy được lỗi ở giống ít mẫu. Dummy: Accuracy 0,26, Macro-F1 0,06 | `A1_baseline_cv.csv` |
| Vì sao cần nested CV? | Chọn tham số và đánh giá trên cùng fold làm điểm lạc quan; vòng trong chọn tham số, vòng ngoài chỉ đánh giá | Quyết định 2026-12-18 |
| Vì sao kNN cần chuẩn hóa còn cây thì không? | kNN dùng khoảng cách Euclid nên đặc trưng lớn như Area lấn át; cây chia theo ngưỡng từng đặc trưng | Slide Ch4 s13, s36, s76 |
| Trọng số lớp làm gì? | Tăng mức phạt khi đoán sai giống ít mẫu | Slide Ch4 s79 |
| Vì sao Naive Bayes có thể kém hơn ở bộ dữ liệu này? | Giả định đặc trưng độc lập bị vi phạm: nhiều đặc trưng là hàm của nhau | Slide Ch4 s24, PURPOSE §5 |
