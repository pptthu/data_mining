# Quy ước file Markdown

## Mục lục
- [1. Header chuẩn](#1-header-chuẩn)
- [2. Ngày giờ](#2-ngày-giờ)
- [3. Version _vN](#3-version-_vn)
- [4. Trạng thái và nhãn duyệt](#4-trạng-thái-và-nhãn-duyệt)
- [5. Đặt tên file và cấu trúc docs/](#5-đặt-tên-file-và-cấu-trúc-docs)
- [6. Thân file](#6-thân-file)
- [7. Checklist trước khi lưu](#7-checklist-trước-khi-lưu)

---

## 1. Header chuẩn

Mọi file md (trừ README thư mục con ngắn dưới 30 dòng) bắt đầu bằng header này:

```markdown
# <Tên ngắn, cụ thể> (v<N>)

- **Created**: 2026-12-07T11:20:00+07:00 (<người tạo>)
- **Last Updated**: 2026-12-07T11:20:00+07:00 (<người cập nhật>, AI hỗ trợ) — <đổi gì, 1 dòng>
- **Status**: To Do | In Progress | Review | Done | On Hold | Archived
- **Duyệt**: <tên>, <YYYY-MM-DD> | chưa
- **Purpose**: <1 câu: file này để làm gì, ai đọc (người / AI agent / giảng viên / mentor)>
- **Dựa trên**: <file gốc hoặc bản _vN-1, nếu có>
- **Thay đổi so với v<N-1>**: <gạch đầu dòng ngắn; chỉ có từ v2 trở đi>
- **References**: <đường dẫn tương đối tới file liên quan; link ngoài kèm ngày tra>

---
```

Quy tắc:
- `Created` không bao giờ đổi. `Last Updated` đổi mỗi lần sửa nội dung, kèm người sửa và 1 dòng "đổi gì".
- Ghi "AI hỗ trợ" khi AI viết/sửa phần đáng kể (khớp với `AI_usage.md`).
- File cũ dùng header khác (5 trường Motivation/Background, Purpose, Overview Pipeline, Detailed Plan, References; hay dòng "Tác giả | Tạo | Cập nhật"): **không sửa ngược**. Bản `_vN+1` mới dùng header này.
- File tài liệu dài, nhiều phần (phase doc, báo cáo) có thể thêm `**Detailed Plan**: §1 …; §2 …` để người đọc biết bố cục.

## 2. Ngày giờ

| Dùng ở | Định dạng | Ví dụ |
|---|---|---|
| Header (Created / Last Updated) | ISO 8601 có múi giờ | `2026-12-07T11:20:00+07:00` |
| Log trong file, mục "Quyết định", bảng | `YYYY-MM-DD` | `2026-12-07` |
| Tên thư mục log / run_id | `YYYYMMDD_HHMMSS_<smoke|normal>` | `20261207_112000_normal` |

- Giờ Việt Nam (UTC+7). Lấy từ máy, không đoán:
  - `python scripts/mdtool.py now`
  - hoặc `python -c "from datetime import datetime,timezone,timedelta as t; print(datetime.now(timezone(t(hours=7))).isoformat(timespec='seconds'))"`
- Không viết ngày kiểu "hôm nay", "tuần trước" trong file: người đọc sau không biết là ngày nào.

## 3. Version _vN

- Tên file có hậu tố `_v0`, `_v1`, … cho tài liệu sẽ được duyệt và sửa nhiều lần: rules, templates, desc, plan, phase doc, research.
- **Luôn dùng bản số lớn nhất.** Sửa nội dung đáng kể (đổi quy tắc, đổi kế hoạch, đổi kết luận) → tạo `_vN+1`, ghi "Dựa trên" và "Thay đổi so với vN". Bản cũ giữ nguyên làm lịch sử, đổi Status thành `Archived` nếu cần.
- Sửa nhỏ không đổi ý (typo, link hỏng, định dạng) → sửa tại chỗ, cập nhật `Last Updated`.
- File "sống" cập nhật liên tục **không** đánh version: `progress_status.md`, `experiment_log.md`, `AI_usage.md`, `README.md`, `AGENTS.md`. Thay vào đó có mục Log theo ngày.
- Tạo bản mới bằng `python scripts/mdtool.py bump <file_vN.md> --by "<tên>" --note "<đổi gì>"`.

## 4. Trạng thái và nhãn duyệt

| Nhãn | Dùng khi |
|---|---|
| `[đề xuất]` | AI tự thêm ý chưa có trong dàn ý của người |
| `[cần chốt]` | có nhiều lựa chọn, người phải quyết |
| `[cần nguồn]` | khẳng định chưa có nguồn chắc chắn |
| `TBD` | số liệu chưa có; ghi kèm lệnh sẽ sinh ra số đó |
| `Duyệt: <tên>, <ngày>` | người đã đọc và đồng ý; bỏ các nhãn `[đề xuất]` đã giữ |

Status: `To Do` → `In Progress` → `Review` → `Done` (chỉ sau audit). Nhánh phụ: `On Hold`, `Archived`.
Bug: `Open | In Progress | Resolved | Won't Fix`.

## 5. Đặt tên file và cấu trúc docs/

- Tên file tiếng Anh hoặc tiếng Việt không dấu, `snake_case` hoặc `UPPER_SNAKE` cho file quy ước (`RULES_v3.md`, `BUG_02_TOKENIZER_PAD.md`). Không dấu cách, không ký tự `& # '`.
- Cấu trúc gợi ý (lấy phần cần dùng, không tạo thư mục rỗng):

```
<repo>/
├── README.md               # người ngoài chạy được chỉ bằng file này
├── AGENTS.md               # ngắn, trỏ tới rules (xem templates.md)
├── project_description.md  # hoặc docs/PURPOSE.md: nguồn sự thật về đề bài
├── progress_status.md      # file sống
├── AI_usage.md             # file sống, là một phần bài nộp
└── docs/
    ├── rules/        RULES_vN.md, FOLDER_STRUCTURE_vN.md   (luôn bật)
    ├── templates/    *_TEMPLATE_vN.md                       (khung rỗng, không có số thật)
    ├── plans/        desc / detail plan có version
    ├── phases/       đặc tả từng phase/module
    ├── experiments/  experiment_log.md, EXP_<NN>_<tên>.md
    ├── bugs/         README.md (chỉ mục), BUG_<NN>_<tên>.md
    ├── models/       model card
    ├── research/     ghi chép lý thuyết có nguồn
    └── references.md nguồn ngoài, kèm ngày tra
```

- Thư mục có nhiều file cùng loại (`bugs/`, `experiments/`) có `README.md` chỉ mục: bảng `ID | Tiêu đề | Trạng thái | Ngày | File`.

## 6. Thân file

- Tiếng Việt, giữ thuật ngữ tiếng Anh. Tên biến, hàm, file trong backtick.
- Bảng cho so sánh (metric, tham số, phân công); gạch đầu dòng cho ý rời; danh sách đánh số cho các bước.
- Trích code/repo theo `đường/dẫn/file.py:dòng` hoặc `file.md §mục`. Link tương đối.
- Mỗi số liệu có nguồn: `run_id`, đường dẫn file kết quả, hoặc nhãn bằng chứng (SKILL.md §4).
- Thí nghiệm: khối `> **Changed**: … / **Held constant**: …` trước phần kết quả; bảng so sánh có cột Δ.
- File > 100 dòng: có mục lục ngay sau header. Thêm/đổi mục thì cập nhật mục lục.
- Không ghi kế hoạch theo kiểu "sẽ làm sau" mà không có người phụ trách và bước tiếp theo cụ thể.

## 7. Checklist trước khi lưu

- [ ] Header đủ trường; `Last Updated` là giờ thật lấy từ máy
- [ ] Đúng version (không sửa đè bản đã duyệt)
- [ ] Mọi số liệu có nguồn hoặc ghi `TBD` kèm lệnh
- [ ] Đường dẫn, tên hàm, tên file khớp repo thật (đã mở kiểm)
- [ ] `[đề xuất]` / `[cần chốt]` còn lại là cố ý
- [ ] Link mục lục và link tương đối mở được
- [ ] File chỉ mục (`README.md` của thư mục, `MD_PROMPTS.md` nếu có) đã thêm dòng cho file mới
