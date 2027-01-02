# Tiến độ dự án KTDL Dry Bean

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2027-01-02T23:32:00+07:00 (Tiền, AI hỗ trợ) — thêm mục B4 (so sánh CBA vs Decision Tree số lá tương đương) trong `notebooks/B3_cba.ipynb`
- **Status**: In Progress
- **Purpose**: File sống, cập nhật sau mỗi bước: bảng tiến độ theo mã việc, kiểm chứng, nhật ký, blocker. Thư đọc file này để nắm toàn bộ bài.
- **Dựa trên**: khuôn PROGRESS của skill `verify-first-workflow`.
- **References**: [docs/TASKS.md](docs/TASKS.md), [docs/reviews/](docs/reviews/)

---

## 1. Bảng tiến độ

Trạng thái: ⬜ chưa làm · 🟡 đang làm · ✅ xong (chỉ ✅ sau khi audit).

| Mã | Việc | Người | Trạng thái | Smoke run | Normal run | Test | Audit | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| L0 | Dựng repo và quy tắc | Thư | 🟡 | — | — | — | — | |
| B1 | Pipeline, file chia dữ liệu | Tiền | 🟡 | PASS | PASS | 54 passed | Chờ review | PR #32 đã mở, liên kết Issue #18; đã kiểm tra logging |
| A0 | Khung code phân lớp, phân cụm | Toàn | 🟡 | `20261218_101421_smoke_A2`, `20261218_101924_smoke_A4` | — (chờ G1) | 46 passed | Chờ review PR #31 | Nhánh `A0-khung-code`; S0–S6 xong; bàn giao `docs/reviews/HANDOFF_A0_20261218.md` |
| A1–A6 | Phân lớp, chọn đặc trưng, phân cụm | Toàn | ⬜ | | | | | Chờ G1 |
| B2 | Rời rạc hóa phân vị, Apriori theo từng giống | Tiền | 🟡 | PASS (`20261230_025955_681003_B2_SMOKE`) | — (chờ G1) | 77 passed | Chờ duyệt desc & PR | Nhánh `B2-luat-ket-hop`; đủ `rules.py`, 15 test `test_rules.py`, `notebooks/B2_luat_ket_hop.ipynb` |
| B3 | Bộ phân lớp kiểu CBA (`first`, `vote`) | Tiền | 🟡 | PASS (`20270102_162502_167329_B3_SMOKE`) | — (chờ B2 merge & G1) | 84 passed | Chờ duyệt desc & PR | Nhánh `B3-cba` tách từ `origin/B2-luat-ket-hop`; đủ `cba.py`, 11 test `test_cba.py`, `notebooks/B3_cba.ipynb` |
| B4 | So với Decision Tree có số lá tương đương số luật | Tiền | 🟡 | PASS (`20270102_163233_841830_B3_SMOKE`) | — (chờ B2/B3 merge & G1) | 84 passed | Chờ review PR | Nhánh `B4-so-sanh-dt` tách từ `origin/B3-cba`; mục 5 trong `notebooks/B3_cba.ipynb` |
| B5–B7 | Đối chiếu bài gốc, test G3, báo cáo | Tiền | ⬜ | | | | | Chờ G1 / A2 (`make_svm_paper`) |

## 2. Gate

| Gate | Ngày dự kiến | Trạng thái | Biên bản |
|---|---|---|---|
| G1: pipeline và file chia dữ liệu | Ngày 3 | ⬜ | `docs/reviews/G1_<YYYYMMDD>.md` |
| G2: hợp giữa kỳ | Ngày 7 | ⬜ | `docs/reviews/G2_<YYYYMMDD>.md` |
| G3: chốt trước khi mở test | Ngày 11 | ⬜ | `docs/reviews/G3_<YYYYMMDD>.md` |

## 3. Audit nhanh (cái gì chạy thật)

### B1 — Tiền

- `python -m pytest -q` → **54 passed** (2026-12-18).
- Smoke B1 → **PASS**:
  `outputs/_smoke/logs/20261218_071356_353914_B1_SMOKE/`
- Normal B1 → **PASS**:
  `outputs/logs/20261218_071407_707579_B1_NORMAL/`
- Cả hai lần chạy đều tạo:
  - `config.json`
  - `env.json`
  - `run.log`
- Log có ghi nhận `RUN START`, `RUN END` và `SUMMARY`.
- Dữ liệu xử lý:
  - Raw rows: 13.611.
  - Clean rows: 13.543.
  - Duplicates removed: 68.
  - Train rows: 10.834.
  - Test rows: 2.709.

**Lưu ý:** Smoke và Normal xác nhận các module B1 cùng cơ chế logging hoạt động trên dữ liệu đầy đủ. Đây chưa phải kết quả huấn luyện hoặc đánh giá mô hình end-to-end.

### B4 — Tiền

- `python3.11 -m pytest -q` → **84 passed, 1 warning in 3.71s** (2027-01-02).
- Smoke B3+B4 → **PASS** (500 dòng train phân tầng, 3 fold, không đọc test):
  `outputs/_smoke/logs/20270102_163233_841830_B3_SMOKE/`
- Kiểm đủ file smoke B4: `B4_cba_vs_dt_folds.csv`, `B4_cba_vs_dt_summary.csv`, `B4_cba_vs_dt_comparison.png`, cùng `config.json`, `env.json`, `run.log` (`RUN START`, `RUN END`, `SUMMARY`).
- Lưu ý: trên smoke 500 dòng (~333 dòng train/fold), DT đạt lá thuần ở `dt_n_leaves_mean = 36.67` trước khi chạm `max_leaf_nodes` — trên normal run (~9.750 dòng/fold) cần kiểm lại cột `dt_n_leaves` so với `cba_n_rules`.
- Chưa chạy Normal run để tuân thủ `RULES_v1.md §2` (chờ PR B2/B3 merge & biên bản Gate G1 từ Thư).

### B3 — Tiền

- `python3.11 -m pytest -q` → **84 passed, 1 warning in 3.99s** (2027-01-02; riêng `tests/test_cba.py`: **11/11 passed**).
- Smoke B3 → **PASS** (500 dòng train phân tầng, 3 fold, không đọc test):
  `outputs/_smoke/logs/20270102_162502_167329_B3_SMOKE/`
- Kiểm đủ file smoke: `config.json`, `env.json`, `run.log` (`RUN START`, `RUN END`, `SUMMARY`), `B3_cba_folds.csv`, `B3_cba_cv.csv`, `B3_cba_rules_3bins.csv`, `B3_cba_rules_5bins.csv`, `B3_cba_comparison.png`.
- Chưa chạy Normal run để tuân thủ `RULES_v1.md §2` (chờ PR B2 merge & biên bản Gate G1 từ Thư).

### B2 — Tiền

- `python3.11 -m pytest -q` → **77 passed, 1 warning in 5.03s** (2026-12-30; riêng `tests/test_rules.py`: **15/15 passed**).
- Smoke B2 → **PASS** (500 dòng train phân tầng, không đọc test):
  `outputs/_smoke/logs/20261230_025955_681003_B2_SMOKE/`
- Kiểm đủ file smoke: `config.json`, `env.json`, `run.log` (`RUN START`, `RUN END`, `SUMMARY`), `B2_rules_3bins.csv`, `B2_rules_5bins.csv`, `B2_class_summary.csv`, `B2_classes_below_threshold.csv`, `B2_rules_comparison.png`.
- Chưa chạy Normal run để tuân thủ `RULES_v1.md §2` (chờ biên bản Gate G1 từ Thư).

### A0/A1 — Toàn

- `python -m pytest -q` trên nhánh `A0-khung-code`, Python 3.11.9 → **34 passed in 1.19s** (2026-12-18).
- Sau khi điền `src/evaluate/evaluate.py` → **44 passed in 1.71s**.
- Sau S4 → **46 passed in 1.82s**.
- Smoke A2: `20261218_101421_smoke_A2` chạy hoàn tất (500 dòng, 10 folds).
- Smoke A4: `20261218_101924_smoke_A4` chạy hoàn tất.
- Đã đọc lại file Excel bằng pandas và đối chiếu dữ liệu; ghi nhận 13.611 dòng × 17 cột, có 68 dòng trùng HOROZ.

## 4. Nhật ký

Mỗi buổi làm một dòng (tóm tắt 5 dòng thì ghi ở issue của việc đó, ở đây chỉ một dòng).

- 2026-12-18 — Tiền: B1 hoàn thiện các module data, split, preprocess, run_log và unit tests; mở PR #32, liên kết Issue #18 → `python -m pytest -q`: 54 passed.
- 2026-12-18 — Tiền: Kiểm tra Smoke và Normal B1 thành công; xác nhận logging tạo `config.json`, `env.json`, `run.log`, có `RUN START`, `RUN END` và `SUMMARY`.
- 2026-12-18 — Toàn: A0 dựng venv 3.11, tạo nhánh, chép dữ liệu vào `data/raw/`; chốt nested CV cho A2 → pytest 34 passed, kiểm tra file Excel 13.611 × 17, 68 dòng trùng (HOROZ).
- 2026-12-18 — Toàn: A1 làm sớm, điền 4 hàm `src/evaluate/evaluate.py`, thêm 10 test; đáp án đối chiếu slide Ch4 s59 và `load_iris` → pytest 44 passed.
- 2026-12-18 — Toàn: A0 dựng khung `notebooks/A2_phan_lop.ipynb` (dữ liệu, chia tạm, baseline, confusion matrix) và `classify.make_baselines` → pytest 46 passed; smoke `20261218_101421_smoke_A2` chạy hoàn tất (500 dòng, 10 folds).
- 2026-12-18 — Toàn: A0 dựng khung `notebooks/A4_phan_cum.ipynb` (dữ liệu, chia tạm, bảng thang đo đặc trưng, danh sách việc A4) → smoke `20261218_101924_smoke_A4` chạy hoàn tất; pytest 46 passed.
- 2026-12-30 — Tiền: B2 hoàn thiện `src/rules/rules.py` (`QuantileDiscretizer`, `to_onehot`, `mine_class_rules`, `score_rules`), 15 unit test trong `tests/test_rules.py`, `docs/plans/B2_luat_ket_hop_v1.md` và `notebooks/B2_luat_ket_hop.ipynb` trên nhánh `B2-luat-ket-hop` → `python3.11 -m pytest -q`: 77 passed; smoke `20261230_025955_681003_B2_SMOKE` PASS.
- 2027-01-02 — Tiền: B3 hoàn thiện `src/cba/cba.py` (`CBAClassifier`: ranking, lọc `lift < 1`, database coverage, `default_class_`, `first`/`vote`), 11 unit test trong `tests/test_cba.py`, `docs/plans/B3_cba_v1.md` và `notebooks/B3_cba.ipynb` trên nhánh `B3-cba` (tách từ `origin/B2-luat-ket-hop`) → `python3.11 -m pytest -q`: 84 passed; smoke `20270102_162502_167329_B3_SMOKE` PASS.
- 2027-01-02 — Tiền: B4 thêm mục 5 so sánh CBA vs `DecisionTreeClassifier(max_leaf_nodes=max(2, n_rules))` vào `notebooks/B3_cba.ipynb` trên nhánh `B4-so-sanh-dt` (tách từ `origin/B3-cba`) → `python3.11 -m pytest -q`: 84 passed; smoke `20270102_163233_841830_B3_SMOKE` PASS.

## 5. Blockers

- B1: Đã triển khai và kiểm thử; đang chờ Toàn cross-review và Thư review, phê duyệt PR #32.
- A0: Đã hoàn thành các bước S0–S6; đang chờ review PR #31.
- Toàn: Cross-review B1 và tích hợp `run_log` vào `evaluate.py` theo interface chung.
- Chưa đánh dấu B1 hoàn tất cho đến khi hoàn thành audit và review theo quy trình nhóm.

## 6. Bước tiếp theo

- Tiền: Cập nhật bằng chứng Smoke/Normal và tài liệu audit B1 trong PR #32.
- Toàn: Cross-review B1; tích hợp `run_log` vào `evaluate.py` theo interface chung; tiếp tục các phần A1–A6 sau G1.
- Thư: Review và phê duyệt PR #32.
- Nhóm: Hoàn thành G1 trước khi chuyển sang các phần việc tiếp theo.
