# Checklist gate

Thư kiểm tra từng mục, ghi ngày duyệt và ghi chú. Gate chỉ được thông qua khi mọi mục đã đánh dấu.

## G1 – Ngày 3: duyệt pipeline và file chia dữ liệu

- **Ngày duyệt:** 
- **Người duyệt:** Thư
- **Kết quả:** Đạt / Chưa đạt

- [ ] Đã loại 68 dòng trùng trước khi chia (còn 13.543 dòng)
- [ ] Chia phân tầng (stratified) 80/20, seed cố định
- [ ] Không dòng nào nằm ở cả train và test
- [ ] Chuẩn hóa, IQR, rời rạc hóa chỉ học trên train
- [ ] Giữ nguyên tên cột gốc `AspectRation` và `roundness`

**Ghi chú:** 

## G2 – Ngày 7: họp giữa kỳ

Ghi nội dung vào `docs/bien_ban_hop.md`.

## G3 – Ngày 11: chốt trước khi mở tập test

- **Ngày duyệt:** 
- **Người duyệt:** Thư
- **Kết quả:** Đạt / Chưa đạt

- [ ] Mô hình, bộ đặc trưng, bộ luật đã chốt bằng cross-validation và ghi lại
- [ ] Không tinh chỉnh sau khi mở tập test
- [ ] Kết quả test chỉ ghi một lần

**Ghi chú:** 
