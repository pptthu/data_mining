# Khuôn bàn giao (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Khuôn cho `docs/reviews/HANDOFF_<mã>_<YYYYMMDD>.md`, viết khi dừng giữa chừng, hết phiên làm việc với AI, hoặc chuyển việc cho người khác.
- **Dựa trên**: khuôn HANDOFF của skill `verify-first-workflow`.

---

## Khuôn

    # Bàn giao <mã việc> — <YYYY-MM-DD>

    - **Created**: YYYY-MM-DDTHH:MM:SS+07:00 (<người>)
    - **Từ**: <người> **Sang**: <người / phiên AI sau>

    ## 1. Trạng thái
    - Nhánh: `<branch>` | HEAD: `<hash>` | Working tree: clean / <N file đổi>

    ## 2. Bảng việc
    | Việc | Status | File | Bằng chứng |
    |---|---|---|---|

    ## 3. Kiểm chứng hiện tại
    - `python -m pytest` → <N passed, M failed>
    - Lỗi / cảnh báo đã biết: <...>

    ## 4. Quyết định đã chốt
    1. <...> — <lý do>

    ## 5. Đang chặn / cần người quyết
    - <...>

    ## 6. Tiếp tục ngay
        git status
        <lệnh bước tiếp theo>
