# Tiến độ dự án KTDL Dry Bean

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-31T08:17:53+07:00 (Toàn, AI hỗ trợ) — nháp desc A2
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
| A0 | Khung code phân lớp, phân cụm | Toàn | 🟡 | `20261218_101421_smoke_A2`, `20261218_101924_smoke_A4` | — (chờ G1) | 46 passed | PR #31 đã merge | Nhánh `A0-khung-code`; S0–S6 xong; bàn giao `docs/reviews/HANDOFF_A0_20261218.md` |
| A1 | Baseline (Dummy, Decision Tree) | Toàn | 🟡 | `20261231_010916_228087_A1` | `20261231_011408_530321_A1` (tạm, Thư chưa duyệt G1) | 66 passed | Chờ review | Nhánh `A1-baseline` |
| A2 | Phân lớp 5 mô hình | Toàn | 🟡 | | | | | Nháp desc `docs/plans/A2_phan_lop_v1.md`, chờ Thư duyệt |
| A3–A6 | Chọn đặc trưng, phân cụm, test, báo cáo | Toàn | ⬜ | | | | | Chờ A2, G1, G3 |
| B2–B7 | Luật kết hợp, CBA, đối chiếu bài gốc | Tiền | ⬜ | | | | | Chờ G1 |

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
- 2026-12-31 — Toàn: A1 thay bản chia TẠM trong `notebooks/A2_phan_lop.ipynb` bằng `load_raw`, `drop_exact_duplicates`, `load_train`; nối `run_log`; đổi tên kết quả thành `A1_baseline_cv.csv` → smoke `20261231_010916_228087_A1` chạy hết (500 dòng, 10 fold), pytest 66 passed.
- 2026-12-31 — Toàn: A1 chạy normal run `20261231_011408_530321_A1` theo ý Toàn, giả định G1 đạt (Thư chưa duyệt) → Decision Tree Macro-F1 0,9126 ± 0,0097; tính lại từ `oof_pred.csv` khớp.
- 2026-12-31 — Toàn: A2 có bản nháp desc do AI soạn → Toàn chốt 3 quyết định theo đề xuất; chờ Thư duyệt.

## 5. Blockers

- B1: Đã triển khai và kiểm thử; đang chờ Toàn cross-review và Thư review, phê duyệt PR #32.
- A1: Normal run đã chạy tạm; cần Thư duyệt G1 (#4) để số chính thức. Nếu file split đổi thì chạy lại.
- Toàn: Cross-review B1 và tích hợp `run_log` vào `evaluate.py` theo interface chung.
- Chưa đánh dấu B1 hoàn tất cho đến khi hoàn thành audit và review theo quy trình nhóm.

## 6. Bước tiếp theo

- Tiền: Cập nhật bằng chứng Smoke/Normal và tài liệu audit B1 trong PR #32.
- Toàn: Cross-review B1; tích hợp `run_log` vào `evaluate.py` theo interface chung; tiếp tục các phần A1–A6 sau G1.
- Thư: Review và phê duyệt PR #32.
- Nhóm: Hoàn thành G1 trước khi chuyển sang các phần việc tiếp theo.
