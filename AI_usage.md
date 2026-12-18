# Khai báo sử dụng AI

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-18T12:00:00+07:00 (Tiền, AI hỗ trợ) — bổ sung khai báo sử dụng AI cho B1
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