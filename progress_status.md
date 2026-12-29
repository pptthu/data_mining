# Tiến độ đồ án KTDL Dry Bean

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-18T10:28:52+07:00 (Toàn, AI hỗ trợ) — A0 bước S6 (PR #31)
- **Status**: In Progress
- **Purpose**: File sống, cập nhật sau mỗi bước: bảng tiến độ theo mã việc, kiểm chứng, nhật ký, blocker. Thư đọc file này để nắm toàn bài.
- **Dựa trên**: khuôn PROGRESS của skill `verify-first-workflow`.
- **References**: [docs/TASKS.md](docs/TASKS.md), [docs/reviews/](docs/reviews/)

---

## 1. Bảng tiến độ

Trạng thái: ⬜ chưa làm · 🟨 đang làm · ✅ xong (chỉ ✅ sau khi audit).

| Mã | Việc | Người | Trạng thái | Smoke run | Normal run | Test | Audit | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| L0 | Dựng repo và quy tắc | Thư | 🟨 | — | — | — | — | |
| B1 | Pipeline, file chia dữ liệu | Tiền | ⬜ | | | | | Chờ L0 |
| A0 | Khung code phân lớp, phân cụm | Toàn | 🟨 | `20261218_101421_smoke_A2`, `20261218_101924_smoke_A4` | — (chờ G1) | 46 passed | chờ review PR #31 | Nhánh `A0-khung-code`; S0–S6 xong; bàn giao `docs/reviews/HANDOFF_A0_20261218.md` |
| A1–A6 | Phân lớp, chọn đặc trưng, phân cụm | Toàn | ⬜ | | | | | Chờ G1 |
| B2–B7 | Luật kết hợp, CBA, đối chiếu bài gốc | Tiền | ⬜ | | | | | Chờ G1 |

## 2. Gate

| Gate | Ngày dự kiến | Trạng thái | Biên bản |
|---|---|---|---|
| G1: pipeline và file chia dữ liệu | Ngày 3 | ⬜ | `docs/reviews/G1_<YYYYMMDD>.md` |
| G2: họp giữa kỳ | Ngày 7 | ⬜ | `docs/reviews/G2_<YYYYMMDD>.md` |
| G3: chốt trước khi mở test | Ngày 11 | ⬜ | `docs/reviews/G3_<YYYYMMDD>.md` |

## 3. Audit nhanh (cái gì chạy thật)

- `<lệnh>` → <pass/fail + output chính> (YYYY-MM-DD)
- `python -m pytest -q` (Python 3.11.9, nhánh `A0-khung-code`) → 34 passed in 1.19s (2026-12-18, Toàn)
- `python -m pytest -q` sau khi điền `src/evaluate/evaluate.py` → 44 passed in 1.71s (2026-12-18, Toàn)
- `python -m pytest -q` sau S4 → 46 passed in 1.82s (2026-12-18, Toàn)

## 4. Nhật ký

Mỗi buổi làm một dòng (tóm tắt 5 dòng thì ghi ở issue của việc đó, ở đây chỉ một dòng).

- YYYY-MM-DD <người>: <mã việc> <đổi gì> → <kiểm bằng gì>
- 2026-12-18 Toàn: A0 dựng venv 3.11, tạo nhánh, chép dữ liệu vào `data/raw/`; chốt nested CV cho A2 → pytest 34 passed, kiểm file xlsx 13.611 × 17, 68 dòng trùng (HOROZ)
- 2026-12-18 Toàn: A1 (làm sớm) điền 4 hàm `evaluate.py`, thêm 10 test (đáp án slide Ch4 s59, `load_iris`) → pytest 44 passed
- 2026-12-18 Toàn: A0 khung `notebooks/A2_phan_lop.ipynb` (dữ liệu, chia TẠM, baseline, confusion matrix) + `classify.make_baselines` → pytest 46 passed; smoke `20261218_101421_smoke_A2` chạy hết (500 dòng, 10 fold)

## 5. Blockers

- <cái gì chặn> — cần <ai / cái gì> để gỡ

## 6. Bước tiếp theo

- <MỘT việc cụ thể, có người làm>
- 2026-12-18 Toàn: A0 khung `notebooks/A4_phan_cum.ipynb` (dữ liệu, chia TẠM, bảng thang đo đặc trưng, danh sách việc A4) → smoke `20261218_101924_smoke_A4` chạy hết; pytest 46 passed
