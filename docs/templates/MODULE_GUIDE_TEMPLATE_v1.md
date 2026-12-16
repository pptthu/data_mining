# Khuôn hướng dẫn module cho AI (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Bảng "Dành cho AI" đặt ở đầu desc của mỗi mã việc có code trong `src/`, để AI agent biết file nào được sửa, file nào cấm sửa, chữ ký hàm đã chốt và lệnh kiểm.
- **Dựa trên**: `Lab-DL/docs/templates/module_guide.md` (môn Deep Learning), rút gọn và Việt hóa.

---

## Khuôn

    ## Dành cho AI (đọc trước)

    | Mục | Giá trị |
    |---|---|
    | Module | `src/<file>.py` |
    | Người phụ trách | <tên>, mã việc <mã> |
    | Trạng thái | <từ progress_status.md> |
    | File được sửa | `src/<file>.py`, `tests/test_<file>.py`, `notebooks/<mã>_<tên>.ipynb`, desc này |
    | File cấm sửa | module của người khác, `data/splits/` (sau G1), `data/raw/`, notebook của người khác |
    | Chữ ký hàm đã chốt | `<hàm(tham số) -> kiểu>` (đổi phải báo Thư) |
    | Phụ thuộc / được dùng bởi | <module phía trước> / <module phía sau> |
    | Cấm | đọc tập test trước G3; học tham số trên dữ liệu ngoài train của fold; chạy lâu hoặc tải dữ liệu mà chưa hỏi; kỹ thuật ngoài slide khi chưa ghi lý do |
    | Lệnh kiểm | Unit: `python -m pytest tests/test_<file>.py -q`. Smoke: `<lệnh nhỏ nhất + output mong đợi>` |
    | Xong khi | test pass; smoke đạt; lệnh và output ghi vào progress_status.md |
