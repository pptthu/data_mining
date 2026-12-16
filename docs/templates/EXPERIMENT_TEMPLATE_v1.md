# Khuôn ghi thí nghiệm so sánh (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Khuôn cho `docs/experiments/EXP_<NN>_<tên>.md`, dùng khi so sánh hai cấu hình (ví dụ: có/không trọng số lớp; 3 vs 5 bin; luật đầu tiên khớp vs bỏ phiếu đa số).
- **Dựa trên**: khuôn EXPERIMENT của skill `verify-first-workflow`, `LSTM_PJ/docs/experiments/EXPERIMENT_TEMPLATE.md`.

---

## Khuôn

    # EXP-<NN> — <tên ngắn>

    - **Created**: YYYY-MM-DDTHH:MM:SS+07:00 (<người>)
    - **Last Updated**: YYYY-MM-DDTHH:MM:SS+07:00 (<người>) — <đổi gì>
    - **Status**: To Do | In Progress | Done
    - **Mã việc**: <A2 / A3 / B2 / B3 …>

    ## Giả thuyết
    <nếu đổi X thì Macro-F1 (hoặc số luật, …) thay đổi thế nào, vì sao>. Đạt khi: <số cụ thể>.

    > **Changed**: <một biến>
    > **Held constant**: file chia dữ liệu split_v1, 10 fold, seed, pipeline tiền xử lý, bộ đặc trưng, tham số khác

    ## Setup
    - Dữ liệu: 80% train (10.834 dòng) [cập nhật đúng số từ file chia]
    - Mô hình / thuật toán: <...>
    - Lệnh / notebook: <...>   (thời gian chạy ước tính: <...>)

    ## Kết quả  (từ `<outputs/results/...>`, run_id <...>)
    | Chỉ số (CV, 10 fold) | Cấu hình A | Cấu hình B | Δ |
    |---|---|---|---|
    | Macro-F1 | mean ± std | mean ± std | |

    ## Phân tích
    - Giả thuyết đúng / sai / chưa kết luận được (Δ nhỏ hơn std thì chưa kết luận)
    - Hạn chế, điều bất ngờ

    ## Bước tiếp theo
    - <...>

Đồng thời thêm 1 dòng vào `docs/experiments/experiment_log.md`.
