# Quy ước viết file Markdown (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Header chuẩn, ngày giờ, version, nhãn trạng thái, đặt tên file và checklist trước khi lưu cho mọi file `.md` trong repo.
- **Dựa trên**: `verify-first-workflow/references/md-conventions.md` (môn Deep Learning), rút gọn cho dự án 15 ngày.
- **References**: [FOLDER_STRUCTURE_v1.md](FOLDER_STRUCTURE_v1.md)

---

## 1. Header chuẩn

Mọi file md (trừ README thư mục con ngắn, CLAUDE.md, mẫu PR/issue) bắt đầu bằng:

```markdown
# <Tên ngắn, cụ thể> (v<N>)

- **Created**: 2026-12-16T10:51:47+07:00 (<người tạo>)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (<người sửa>, AI hỗ trợ) — <đổi gì, 1 dòng>
- **Status**: To Do | In Progress | Review | Done | On Hold | Archived
- **Duyệt**: <tên>, <YYYY-MM-DD> | chưa
- **Purpose**: <1 câu: file để làm gì, ai đọc>
- **Dựa trên**: <file gốc hoặc bản _vN-1, nếu có>
- **Thay đổi so với v<N-1>**: <chỉ có từ v2>
- **References**: <đường dẫn tương đối>

---
```

- `Created` không đổi. `Last Updated` đổi mỗi lần sửa nội dung, kèm người sửa và 1 dòng "đổi gì".
- Ghi "AI hỗ trợ" khi AI viết hoặc sửa phần đáng kể (khớp với `AI_usage.md`).

## 2. Ngày giờ

| Dùng ở | Định dạng | Ví dụ |
|---|---|---|
| Header | ISO 8601 có múi giờ | `2026-12-16T10:51:47+07:00` |
| Nhật ký, "Quyết định", bảng | `YYYY-MM-DD` | `2026-12-16` |
| Tên thư mục log | `YYYYMMDD_HHMMSS_<smoke|normal>_<mã>` | `20261220_201500_normal_A2` |

- Giờ Việt Nam, lấy từ máy, không đoán: `python .claude/skills/verify-first-workflow/scripts/mdtool.py now`.
- Không viết "hôm nay", "tuần trước" trong file.

## 3. Version `_vN` (đã thống nhất: chỉ dùng cho rules và desc)

| Loại file | Có version? | Khi sửa |
|---|---|---|
| `docs/rules/*`, `docs/plans/*` (desc) | **Có** `_v1`, `_v2`, … | Sửa nội dung đáng kể → tạo `_vN+1` (`mdtool.py bump`), ghi "Dựa trên" và "Thay đổi so với vN"; bản cũ giữ nguyên. Sửa nhỏ (typo, link) thì sửa tại chỗ |
| `docs/templates/*`, `docs/guides/*` | Có `_v1`, ít khi đổi | Như trên |
| File sống: `README.md`, `AGENTS.md`, `progress_status.md`, `AI_usage.md`, `docs/TASKS.md`, `docs/00_README.md`, `experiment_log.md`, `bugs/README.md` | **Không** | Sửa tại chỗ, cập nhật `Last Updated` và mục nhật ký |
| `docs/PURPOSE.md` | Không | Chỉ chép lại khi bản đăng ký nộp thầy thay đổi |

Luôn dùng bản số lớn nhất.

## 4. Nhãn

| Nhãn | Dùng khi |
|---|---|
| `[đề xuất]` | AI tự thêm ý chưa có trong dàn ý của người |
| `[cần chốt]` | có nhiều lựa chọn, người phải quyết |
| `[cần nguồn]` | khẳng định chưa có nguồn chắc chắn |
| `TBD` | số liệu chưa có; ghi kèm lệnh sẽ sinh ra số đó |
| `Duyệt: <tên>, <ngày>` | người đã đọc và đồng ý; bỏ các nhãn `[đề xuất]` đã giữ |

Status: `To Do` → `In Progress` → `Review` → `Done` (chỉ sau audit). Bug: `Open | In Progress | Resolved | Won't Fix`.

## 5. Đặt tên file

- Tiếng Việt không dấu hoặc tiếng Anh; `snake_case`, hoặc `UPPER_SNAKE` cho file quy ước (`RULES_v1.md`, `BUG_01_IQR_LEAK.md`). Không dấu cách, không ký tự `& # '`.
- Desc: `docs/plans/<mã>_<tên>_v<N>.md`, ví dụ `B3_cba_v1.md`. Biên bản gate: `docs/reviews/G1_<YYYYMMDD>.md`.

## 6. Thân file

- Tiếng Việt, giữ thuật ngữ tiếng Anh; tên biến, hàm, file trong backtick.
- Bảng cho so sánh và phân công; gạch đầu dòng cho ý rời; danh sách đánh số cho các bước.
- Trích code theo `đường/dẫn/file.py:dòng`; link tương đối.
- Mỗi số liệu có nguồn (`run_id`, đường dẫn file kết quả) hoặc nhãn bằng chứng.
- File dài hơn 100 dòng: có mục lục ngay sau header.
- Chỉ ghi tên thành viên (Thư, Toàn, Tiền), không ghi họ, không ghi MSSV.

## 7. Checklist trước khi lưu

- [ ] Header đủ trường; `Last Updated` là giờ thật lấy từ máy
- [ ] Đúng version (không sửa đè bản đã duyệt)
- [ ] Mọi số liệu có nguồn hoặc ghi `TBD` kèm lệnh
- [ ] Đường dẫn, tên hàm, tên file khớp repo thật (đã mở kiểm)
- [ ] `[đề xuất]` / `[cần chốt]` còn lại là cố ý
- [ ] File chỉ mục (`docs/00_README.md`, `bugs/README.md`) đã thêm dòng cho file mới
