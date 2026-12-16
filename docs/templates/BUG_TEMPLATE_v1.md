# Khuôn báo lỗi (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Khuôn cho `docs/bugs/BUG_<NN>_<tên>.md` khi gặp lỗi không tầm thường. Mục 1 là 6 thông tin bắt buộc khi báo lỗi.
- **Dựa trên**: khuôn BUG của skill `verify-first-workflow`, `LLMs_DL/docs/templates/BUG_REPORT_TEMPLATE_v1.md`.

---

## Khuôn

    # BUG-<NN> — <tiêu đề ngắn>

    - **Created**: YYYY-MM-DDTHH:MM:SS+07:00 (<người báo>)
    - **Severity**: Low | Medium | High | Critical   **Status**: Open | In Progress | Resolved | Won't Fix
    - **Mã việc**: <...>   **File**: <src/... hoặc notebook>

    ## 1. Triệu chứng (đủ 6 thông tin)
    1. Mong đợi:
    2. Thực tế:
    3. Thông báo lỗi (chép nguyên văn):
    4. Môi trường: <Windows, Python, pandas, scikit-learn, mlxtend>
    5. Code liên quan: <file:dòng>
    6. Thay đổi gần nhất:

    ## 2. Tái hiện tối thiểu
    1. <...>

    ## 3. Nguyên nhân gốc
    - <file:dòng> — <vì sao>
    - Giả thuyết đã loại: <...> (thử bằng <...>)

    ## 4. Sửa
    <diff ngắn + lý do>

    ## 5. Kiểm chứng
    - `<lệnh test>` → <output>
    - Phòng ngừa: <test thêm vào tests/>

Thêm 1 dòng vào `docs/bugs/README.md`.
