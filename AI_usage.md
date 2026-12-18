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
| 2026-12-18 | Toàn | A1 | Claude Code: viết test trước rồi điền 4 hàm `src/evaluate/evaluate.py` theo kế hoạch Toàn duyệt (ghi `folds.csv`, `oof_pred.csv` khi có `run_dir`) | Sửa 1 phép so sánh sai thứ tự index trong test (code không đổi) | Test thấy đỏ trước (10 failed), sau đó `python -m pytest` 44 passed; đáp án lấy từ slide Ch4 s59 |
| 2026-12-18 | Toàn | A0 | Claude Code: sinh khung `notebooks/A2_phan_lop.ipynb` bằng `nbformat`, điền `classify.make_baselines` (test viết trước) | — | `python -m pytest` 46 passed; smoke run qua `jupyter nbconvert --execute`; tự tính lại Macro-F1 của Dummy |
