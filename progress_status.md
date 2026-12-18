# Tiến độ đồ án KTDL Dry Bean

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-18 (Tiền) — cập nhật tiến độ B1 và PR #32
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
| B1 | Pipeline, file chia dữ liệu | Tiền | 🟨 | Chưa ghi nhận | Chưa ghi nhận | 54 passed | Chờ audit | PR #32 đã mở, liên kết Issue #18 |
| A0 | Khung code phân lớp, phân cụm | Toàn | ⬜ | | | | | |
| A1–A6 | Phân lớp, chọn đặc trưng, phân cụm | Toàn | ⬜ | | | | | Chờ G1 |
| B2–B7 | Luật kết hợp, CBA, đối chiếu bài gốc | Tiền | ⬜ | | | | | Chờ G1 |

## 2. Gate

| Gate | Ngày dự kiến | Trạng thái | Biên bản |
|---|---|---|---|
| G1: pipeline và file chia dữ liệu | Ngày 3 | ⬜ | `docs/reviews/G1_<YYYYMMDD>.md` |
| G2: họp giữa kỳ | Ngày 7 | ⬜ | `docs/reviews/G2_<YYYYMMDD>.md` |
| G3: chốt trước khi mở test | Ngày 11 | ⬜ | `docs/reviews/G3_<YYYYMMDD>.md` |

## 3. Audit nhanh (cái gì chạy thật)

- `python -m pytest -q` → 54 passed (2026-12-18).

## 4. Nhật ký

Mỗi buổi làm một dòng (tóm tắt 5 dòng thì ghi ở issue của việc đó, ở đây chỉ một dòng).

- 2026-12-18 Tiền: B1 hoàn thiện các module data, split, preprocess, run_log và unit tests; mở PR #32, liên kết Issue #18 → `python -m pytest -q`: 54 passed.

## 5. Blockers

- B1 chưa hoàn tất audit — cần review chéo từ Toàn và phê duyệt PR từ Thư.

## 6. Bước tiếp theo

- Tiền: bổ sung bằng chứng Smoke/Normal run và hoàn thiện audit B1 trong PR #32.