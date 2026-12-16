# Mục lục tài liệu

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-17T05:36:55+07:00 (Thư, AI hỗ trợ) — thêm INTERFACES_v1.md
- **Status**: In Progress
- **Purpose**: Mục lục mọi tài liệu trong `docs/`, gom theo vai trò. Thêm file mới thì thêm một dòng ở đây.

---

## 1. Đọc trước tiên

| File | Nội dung |
|---|---|
| [PURPOSE.md](PURPOSE.md) | Bản đăng ký đề tài 10 mục — **nguồn sự thật** |
| [TASKS.md](TASKS.md) | Việc của từng người, file bàn giao, lịch, thứ tự cắt khi trễ |
| [rules/RULES_v1.md](rules/RULES_v1.md) | Quy trình một việc, 3 gate, luật đánh giá và chống rò rỉ, phân vai người và AI |
| [rules/FOLDER_STRUCTURE_v1.md](rules/FOLDER_STRUCTURE_v1.md) | Cây thư mục, input/output, đặt tên log |
| [rules/INTERFACES_v1.md](rules/INTERFACES_v1.md) | Module trong `src/`, người sở hữu, chữ ký hàm (hợp đồng giữa các thành viên) |
| [rules/MD_CONVENTIONS_v1.md](rules/MD_CONVENTIONS_v1.md) | Header, ngày giờ, version, nhãn, checklist khi viết md |

## 2. Hướng dẫn và khuôn

| File | Dùng khi |
|---|---|
| [guides/PROMPTS_v1.md](guides/PROMPTS_v1.md) | Cần prompt mẫu cho Claude Code ở từng bước |
| [templates/DESC_TEMPLATE_v1.md](templates/DESC_TEMPLATE_v1.md) | Viết desc cho việc có dấu ★ trong TASKS |
| [templates/MODULE_GUIDE_TEMPLATE_v1.md](templates/MODULE_GUIDE_TEMPLATE_v1.md) | Thêm bảng "Dành cho AI" vào desc có code trong `src/` |
| [templates/EXPERIMENT_TEMPLATE_v1.md](templates/EXPERIMENT_TEMPLATE_v1.md) | So sánh hai cấu hình |
| [templates/RUN_LOG_TEMPLATE_v1.md](templates/RUN_LOG_TEMPLATE_v1.md) | Mọi lần chạy (smoke và normal) |
| [templates/BUG_TEMPLATE_v1.md](templates/BUG_TEMPLATE_v1.md) | Gặp lỗi không tầm thường |
| [templates/HANDOFF_TEMPLATE_v1.md](templates/HANDOFF_TEMPLATE_v1.md) | Dừng giữa chừng hoặc chuyển việc |
| [templates/GATE_REVIEW_TEMPLATE_v1.md](templates/GATE_REVIEW_TEMPLATE_v1.md) | Biên bản gate G1/G2/G3 và họp nhóm |

## 3. Thư mục làm việc

| Thư mục / file | Nội dung |
|---|---|
| `plans/` | Desc từng mã việc: `<mã>_<tên>_vN.md` (người phụ trách viết) |
| `reviews/` | Biên bản gate, biên bản họp, file bàn giao |
| [experiments/experiment_log.md](experiments/experiment_log.md) | Sổ ghi mọi lần normal run; `EXP_<NN>_*.md` cho từng so sánh |
| [bugs/README.md](bugs/README.md) | Chỉ mục báo cáo lỗi |
| [REPORT_CHECKLIST.md](REPORT_CHECKLIST.md) | Yêu cầu nộp và chỉ tiêu đăng ký → bằng chứng → trạng thái |
| [references.md](references.md) | Tài liệu tham khảo |
