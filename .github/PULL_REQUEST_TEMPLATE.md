## Việc đã làm
<mã việc (A2, B3, …), thay đổi gì>
<!-- Tiêu đề PR: <type>(<scope>): <việc đã làm>, ví dụ feat(cba): tỉa luật bằng database coverage -->

Closes #<số issue>

## Vì sao
<mục tiêu, trỏ tới desc trong docs/plans/ nếu có>

## Kiểm chứng thế nào
<lệnh đã chạy + tóm tắt output thật, ví dụ: python -m pytest → 12 passed; smoke run outputs/_smoke/logs/<run_id>/>

## Checklist
- [ ] Chỉ sửa file thuộc mã việc này (theo `docs/TASKS.md`)
- [ ] `python -m pytest` pass; smoke run đạt
- [ ] Không đọc tập test trước G3; mọi bước học tham số chỉ học trên train của từng fold
- [ ] Notebook chạy lại được từ đầu, đã xóa output thừa
- [ ] Không commit `data/raw/`, `outputs/_smoke/`, `.venv/`, token, đường dẫn tuyệt đối
- [ ] `progress_status.md` và `AI_usage.md` đã cập nhật
- [ ] Tôi giải thích được từng dòng code trong PR này
