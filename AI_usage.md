# Khai báo sử dụng AI

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: In Progress
- **Purpose**: File sống, là một phần bài nộp. Mỗi người tự ghi cột của mình, cụ thể và trung thực.
- **Dựa trên**: khuôn AI_USAGE của skill `verify-first-workflow` và mẫu AI_usage của môn Deep Learning.

---

## 1. Tổng hợp

| Mục | Thư | Toàn | Tiền |
|---|---|---|---|
| Công cụ (tên, model, ngày) | | | |
| Mục đích chính (lập kế hoạch / nháp code / debug / tài liệu) | | | |
| Phần sinh viên đóng góp (thiết kế, quyết định, tự viết) | | | |
| Thành phần quan trọng do AI sinh (file, hàm, cell) | | | |
| Mục đích các prompt quan trọng (1 dòng / prompt) | | | |
| Phần sinh viên sửa sau output AI, và vì sao | | | |
| Cách kiểm chứng (smoke run, test, đọc lại, đối chiếu nguồn) | | | |

## 2. Nhật ký theo việc

| Ngày | Người | Mã việc | Prompt dùng để làm gì | Sửa gì sau output AI | Kiểm chứng bằng gì |
|---|---|---|---|---|---|
| 2026-12-18 | Toàn | A0 | Claude Code (Claude Opus 5.5): đọc tài liệu repo, issue, slide Ch4–5; lập kế hoạch A0–A6; dựng venv, tạo nhánh, chép dữ liệu; viết file bàn giao | Toàn chọn nested CV cho A2, chia tạm trong notebook, làm `evaluate.py` sớm | `python -m pytest` (34 passed); đọc lại file xlsx bằng pandas; đối chiếu slide |
