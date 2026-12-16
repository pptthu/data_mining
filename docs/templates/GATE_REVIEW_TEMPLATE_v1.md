# Khuôn biên bản gate và họp (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Khuôn cho biên bản gate G1/G2/G3 và họp nhóm, lưu ở `docs/reviews/`. Thư điền và ký duyệt.
- **Dựa trên**: checklist gate trong bản phân công chi tiết của nhóm; khuôn biên bản họp của môn Deep Learning.

---

## 1. Khuôn biên bản gate (`docs/reviews/G<số>_<YYYYMMDD>.md`)

    # Gate G<số> — <YYYY-MM-DD>

    - **Created**: YYYY-MM-DDTHH:MM:SS+07:00 (Thư)
    - **Người dự**: Thư, Toàn, Tiền
    - **Kết luận**: Đạt | Chưa đạt (lý do) | Đạt có điều kiện (điều kiện, hạn)

    ## Checklist
    <chép checklist của gate tương ứng ở mục 2, đánh [x] kèm bằng chứng: file, lệnh, output>

    ## Quyết định
    - <quyết định> — <lý do>

    ## Việc tiếp theo
    | Việc | Người | Hạn |
    |---|---|---|

## 2. Checklist từng gate

**G1 – pipeline và file chia dữ liệu (cuối ngày 3)**
- [ ] Đã loại 68 dòng trùng **trước khi** chia; còn 13.543 dòng
- [ ] Chia phân tầng 80/20, seed cố định; tỉ lệ từng giống ở train và test gần bằng nhau
- [ ] Không dòng nào xuất hiện ở cả train và test
- [ ] Chuẩn hóa, ngưỡng IQR, ngưỡng rời rạc hóa chỉ học trên train (unit test chạy qua)
- [ ] Giữ nguyên tên cột gốc `AspectRation`, `roundness`
- [ ] Hàm đọc tập test bị chặn trước G3

**G2 – họp giữa kỳ (ngày 7)**
- [ ] A2 có bảng CV ban đầu (Macro-F1 mean ± std) của các mô hình
- [ ] B2 đã khai phá được luật trên train; biết giống nào chưa có luật đạt ngưỡng
- [ ] Mỗi người đúng tiến độ theo `docs/TASKS.md` §5; nếu trễ thì chọn mục cắt theo `TASKS.md` §6

**G3 – trước khi mở tập test (ngày 11)**
- [ ] Danh sách mô hình, bộ đặc trưng, bộ luật đã chốt bằng CV, ghi trong biên bản này
- [ ] Không còn tinh chỉnh gì sau khi mở test
- [ ] Kết quả test ghi một lần, có `run_id` và `test_evaluated: true`; không chạy lại để "chọn lại"

## 3. Khuôn biên bản họp (`docs/reviews/HOP_<YYYYMMDD>.md`)

    # Họp nhóm — <YYYY-MM-DD>
    - **Người dự**: <...>   **Thời lượng**: <...>
    ## Đã bàn
    - <...>
    ## Quyết định
    - <quyết định> — <lý do>
    ## Việc tiếp theo
    | Việc | Người | Hạn |
    |---|---|---|
