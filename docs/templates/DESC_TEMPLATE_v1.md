# Khuôn desc một mã việc (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Khuôn cho `docs/plans/<mã>_<tên>_vN.md` (desc của việc cỡ L: A2, A3, A4, B1, B2, B3). Copy khối "Khuôn", thay `<...>`.
- **Dựa trên**: khuôn DESC của skill `verify-first-workflow`, `LLMs_DL/docs/templates/PART_TEMPLATE_v2.md`.

---

## Cách dùng
- **[Người viết]**: người phụ trách tự viết. AI không viết thay.
- **[AI chi tiết hóa]**: AI viết sau bước Discussion, chỉ dựa trên dàn ý; ý tự thêm đánh `[đề xuất]`.
- Purpose: mỗi dòng là một **kết quả kiểm được** (file nào, hàm trả gì, bảng nào). Viết "`cv_evaluate` trả bảng Macro-F1 10 fold, lưu `outputs/results/A2_cv.csv`", không viết "đánh giá mô hình".
- Đánh giá: viết **trước** khi chạy.

## Khuôn

    # <Mã> — <tên ngắn> (v<N>)

    - **Created**: YYYY-MM-DDTHH:MM:SS+07:00 (<người phụ trách>)
    - **Last Updated**: YYYY-MM-DDTHH:MM:SS+07:00 (<người>, AI hỗ trợ) — <đổi gì>
    - **Status**: To Do | In Progress | Review | Done
    - **Duyệt**: <Thư, ngày> | chưa
    - **Người phụ trách**: <tên> | **Mã việc**: <mã> trong docs/TASKS.md
    - **References**: docs/PURPOSE.md §<mục>, slide <ChX>

    ---

    ## Background  [Người viết]
    <1–3 câu: phần này trả lời câu hỏi gì trong bản đăng ký, dùng output của ai, ai dùng output của mình>

    ## Purpose  [Người viết]
    - <kết quả kiểm được>
    - Không làm:
      - <việc dễ tưởng thuộc phần này> — <thuộc mã việc nào / vì sao ngoài phạm vi>

    ## Input / Output  [Người viết dàn ý, AI chi tiết hóa]
    - Input: <tên> — lấy từ <data/splits/split_v1.json, src/...> — bằng <hàm>
    - Output: <tên> — lưu ở <outputs/results/<mã>_<tên>.csv> — cột <...>
    - Code: <src/<file>.py | notebooks/<mã>_<tên>.ipynb>

    ## Kỹ thuật và nguồn  [Người viết]
    | Kỹ thuật | Slide | Tham số chính |
    |---|---|---|

    ## Success criteria  [Người viết]
    - Test / assert: <lệnh> → <kết quả mong đợi>
    - Smoke run: <lệnh> → chạy hết, đủ file <...>, log đủ 3 phần
    - Normal run: <bảng / số / hình phải có>

    ## Đánh giá  [Người viết dàn ý, AI chi tiết hóa]  (viết TRƯỚC khi chạy)
    | Đánh giá cái gì | Đo bằng gì | Thế nào là đạt | Output |
    |---|---|---|---|

    ## How-to-do  [Người viết dàn ý, AI chi tiết hóa]
    1. <bước = 1 small prompt: làm gì, input, output>
    2. ...
    n. Smoke run → kiểm <file, log>
    n+1. Normal run → outputs/logs/<run_id>/
    n+2. Audit theo Success criteria + Đánh giá

    ## Detailed plan  [AI chi tiết hóa]
    - Bước 1: hàm `<tên>(<tham số>) -> <kiểu>` ở `<file>`; tham số <...> vì <lý do>; kiểm bằng <assert / lệnh>
    - Gotcha: <...> — nguồn <file:dòng | slide | link>

    ## Quyết định  (người ghi)
    - YYYY-MM-DD: <quyết định> — <lý do>

    ## Kết quả audit
    | Tiêu chí | ✔ / ✘ | Bằng chứng (file, run_id, dòng log) | Ghi chú / lý do không sửa |
    |---|---|---|---|

    ## Q&A dự kiến khi vấn đáp (khoảng 5 câu)
    | Câu hỏi | Ý trả lời | Nguồn |
    |---|---|---|
