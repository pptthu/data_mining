# Hướng dẫn cho AI agent

1. Đọc `docs/rules/RULES_v1.md`, `docs/rules/FOLDER_STRUCTURE_v1.md` và skill `.claude/skills/verify-first-workflow/SKILL.md` trước mọi việc, rồi làm theo.
2. Đọc `docs/PURPOSE.md`, `docs/TASKS.md`, `progress_status.md` và file desc của việc đang làm trong `docs/plans/`.
3. Mỗi lần chỉ làm **một bước** của **một mã việc** (A0–A6, B1–B7, L0–L9) mà người dùng nêu. Chạy và kiểm, rồi giải thích ngắn và hỏi lại một câu what/why.
4. Lệnh kiểm: `python -m pytest`. Smoke run: chạy notebook hoặc script với `SMOKE = True` (dữ liệu nhỏ, ghi vào `outputs/_smoke/`).
5. Không bao giờ nói "chạy được", "pass" khi chưa có output thật. Không bịa số liệu, API, tham số.
6. Chỉ sửa file thuộc việc đang làm (xem cột "File" trong `docs/TASKS.md`). Không đổi chữ ký hàm trong `src/` khi chưa báo Thư. Xem `docs/rules/INTERFACES_v1.md`: chỉ sửa module của người đang làm, các module khác chỉ import.
7. Ý tự thêm đánh `[đề xuất]`; chỗ cần người chọn đánh `[cần chốt]`. Không tự viết dàn ý desc thay người, không tự thêm thí nghiệm, không đổi cấu trúc thư mục.
8. Cập nhật `progress_status.md` sau mỗi bước; ghi việc dùng AI vào `AI_usage.md`.

## Quyết định riêng của nhóm

- **Tập test bị khóa:** không đọc tập test trước gate G3. File chia dữ liệu trong `data/splits/` sau gate G1 không ai được sửa.
- Mọi bước có học tham số (chuẩn hóa, ngưỡng IQR, ngưỡng rời rạc hóa, chọn đặc trưng) chỉ học trên phần train của từng fold.
- Đánh giá bằng stratified 10-fold CV, báo cáo **mean ± std qua 10 fold** (thay cho quy tắc "≥ 3 seed" trong skill). Chỉ số chính: Macro-F1.
- Chỉ dùng kỹ thuật có trong slide môn học (chương 2–6); SVM chỉ dùng để đối chiếu với bài gốc.
- Tài liệu và commit message viết tiếng Việt, giữ thuật ngữ tiếng Anh. Không thêm dòng `Co-Authored-By` của công cụ AI vào commit.
- Trong mọi file chỉ ghi tên thành viên (Thư, Toàn, Tiền), không ghi họ, không ghi MSSV.

## Bẫy đã biết

- Tên cột gốc có `AspectRation` (sai chính tả) và `roundness` (chữ thường): giữ nguyên khi đọc.
- 68 cặp dòng trùng (đều HOROZ): phải loại trước khi chia.
- 10/16 đặc trưng là hàm chính xác của 6 số đo gốc; kiểm tra lại trước khi kết luận về chọn đặc trưng.
