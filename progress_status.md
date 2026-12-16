# Tiến độ đồ án KTDL Dry Bean

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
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

- `<lệnh>` → <pass/fail + output chính> (YYYY-MM-DD)

## 4. Nhật ký

Mỗi buổi làm một dòng (tóm tắt 5 dòng thì ghi ở issue của việc đó, ở đây chỉ một dòng).

- YYYY-MM-DD <người>: <mã việc> <đổi gì> → <kiểm bằng gì>

## 5. Blockers

- <cái gì chặn> — cần <ai / cái gì> để gỡ

## 6. Bước tiếp theo

- <MỘT việc cụ thể, có người làm>
