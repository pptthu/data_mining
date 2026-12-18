# Tiến độ đồ án KTDL Dry Bean

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-18T14:16:00+07:00 (Tiền) — cập nhật tiến độ B1, kết quả Smoke/Normal và logging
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
| B1 | Pipeline, file chia dữ liệu | Tiền | 🟨 | PASS | PASS | 54 passed | Chờ review | PR #32 đã mở, liên kết Issue #18; đã kiểm tra logging |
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

- `python -m pytest -q` → **54 passed** (2026-12-18).
- Smoke B1 → **PASS**:
  `outputs/_smoke/logs/20261218_071356_353914_B1_SMOKE/`
- Normal B1 → **PASS**:
  `outputs/logs/20261218_071407_707579_B1_NORMAL/`
- Cả hai lần chạy đều tạo đủ:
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

## 4. Nhật ký

Mỗi buổi làm một dòng (tóm tắt 5 dòng thì ghi ở issue của việc đó, ở đây chỉ một dòng).

- 2026-12-18 Tiền: B1 hoàn thiện các module data, split, preprocess, run_log và unit tests; mở PR #32, liên kết Issue #18 → `python -m pytest -q`: 54 passed.
- 2026-12-18 Tiền: Kiểm tra Smoke và Normal B1 thành công; xác nhận logging tạo đủ `config.json`, `env.json`, `run.log`, có `RUN START`, `RUN END` và `SUMMARY`.

## 5. Blockers

- B1 đã triển khai và kiểm thử; hiện chờ Toàn cross-review và Thư review, phê duyệt PR #32.
- Chưa đánh dấu B1 hoàn tất cho đến khi hoàn thành audit và review theo quy trình nhóm.

## 6. Bước tiếp theo

- Tiền: cập nhật bằng chứng Smoke/Normal và tài liệu audit B1 trong PR #32.
- Toàn: cross-review B1; tích hợp `run_log` vào `evaluate.py` theo interface chung.
- Thư: review và phê duyệt PR #32.