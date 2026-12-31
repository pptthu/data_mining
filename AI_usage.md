# Khai báo sử dụng AI

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-31T08:17:53+07:00 (Toàn, AI hỗ trợ) — thêm dòng desc A2
- **Status**: In Progress
- **Purpose**: File sống, là một phần bài nộp. Mỗi người tự ghi cột của mình, cụ thể và trung thực.
- **Dựa trên**: khuôn AI_USAGE của skill verify-first-workflow và mẫu AI_usage của môn Deep Learning.

## 1. Tổng hợp

| Mục | Thư | Toàn | Tiền |
|---|---|---|---|
| Công cụ (tên, model, ngày) | | | ChatGPT (GPT-6), sử dụng trong quá trình thực hiện B1, 2026-12-18 |
| Mục đích chính (lập kế hoạch / nháp code / debug / tài liệu) | | | Phân tích yêu cầu, hỗ trợ triển khai code, debug, viết unit test và tài liệu |
| Phần sinh viên đóng góp (thiết kế, quyết định, tự viết) | | | Phụ trách triển khai pipeline dữ liệu, loại bỏ dữ liệu trùng, chia train/test, tiền xử lý và quản lý run log; kiểm tra và điều chỉnh kết quả theo yêu cầu nhóm |
| Thành phần quan trọng do AI sinh (file, hàm, cell) | | | Có hỗ trợ đề xuất và chỉnh sửa code trong các module `data`, `split`, `preprocess`, `run_log` và unit test tương ứng |
| Mục đích các prompt quan trọng (1 dòng / prompt) | | | Phân tích interface B1; hỗ trợ triển khai module; giải thích và sửa lỗi; rà soát logic chia dữ liệu, tiền xử lý và unit test |
| Phần sinh viên sửa sau output AI, và vì sao | | | Rà soát và điều chỉnh code theo interface, quy tắc nhóm; xử lý lỗi import đường dẫn và kiểm tra tính nhất quán giữa các module |
| Cách kiểm chứng (smoke run, test, đọc lại, đối chiếu nguồn) | | | Chạy `python -m pytest -q` đạt 54 passed; kiểm tra code và Git diff. Smoke run và Normal run chưa có bằng chứng xác nhận |

## 2. Nhật ký theo việc

| Ngày | Người | Mã việc | Prompt dùng để làm gì | Sửa gì sau output AI | Kiểm chứng bằng gì |
|---|---|---|---|---|---|
| 2026-12-18 | Tiền | B1 | Hỗ trợ phân tích yêu cầu và triển khai pipeline dữ liệu, chia tập, tiền xử lý, run log và unit test | Rà soát, điều chỉnh code theo interface và quy tắc nhóm; xử lý lỗi phát sinh trong quá trình triển khai | `python -m pytest -q`: 54 passed; kiểm tra code và Git diff |
| 2026-12-18 | Toàn | A0 | Claude Code (Claude Opus 5.5): đọc tài liệu repo, issue, slide Ch4–5; lập kế hoạch A0–A6; dựng venv, tạo nhánh, chép dữ liệu; viết file bàn giao | Toàn chọn nested CV cho A2, chia tạm trong notebook, làm `evaluate.py` sớm | `python -m pytest` (34 passed); đọc lại file xlsx bằng pandas; đối chiếu slide |
| 2026-12-18 | Toàn | A1 | Claude Code: viết test trước rồi điền 4 hàm `src/evaluate/evaluate.py` theo kế hoạch Toàn duyệt (ghi `folds.csv`, `oof_pred.csv` khi có `run_dir`) | Sửa 1 phép so sánh sai thứ tự index trong test (code không đổi) | Test thấy đỏ trước (10 failed), sau đó `python -m pytest` 44 passed; đáp án lấy từ slide Ch4 s59 |
| 2026-12-18 | Toàn | A0 | Claude Code: sinh khung `notebooks/A2_phan_lop.ipynb` bằng `nbformat`, điền `classify.make_baselines` (test viết trước) | — | `python -m pytest` 46 passed; smoke run qua `jupyter nbconvert --execute`; tự tính lại Macro-F1 của Dummy |
| 2026-12-18 | Toàn | A0 | Claude Code: sinh khung `notebooks/A4_phan_cum.ipynb` bằng `nbformat`; tra text slide Ch2–3, Ch5 về đổi thang đo và PCA | Cách đổi thang đo và hình 2D để `[cần chốt]`, không tự chọn | Smoke `20261218_101924_smoke_A4` qua `jupyter nbconvert --execute`; `python -m pytest` 46 passed |
| 2026-12-31 | Toàn | A1 | Claude Code (Claude Opus 5.6): nối `data`, `split`, `run_log` vào phần baseline của `notebooks/A2_phan_lop.ipynb` | Chưa có (chờ Toàn đọc lại) | Smoke `20261231_010916_228087_A1`, normal `20261231_011408_530321_A1` qua `jupyter nbconvert --execute`; tính lại Macro-F1 từ `oof_pred.csv`; `python -m pytest` 66 passed |
| 2026-12-31 | Toàn | A2 | Claude Code (Claude Opus 5.6): soạn nháp toàn bộ `docs/plans/A2_phan_lop_v1.md`, gồm cả các mục `[Người viết]`, theo yêu cầu của Toàn, từ issue #13 và PURPOSE | Chưa sửa nội dung; Toàn chốt 3 quyết định theo đề xuất | Đối chiếu PURPOSE, TASKS, text slide Ch4; thử `GridSearchCV` + XGBoost + `sample_weight` trên `load_iris` |
