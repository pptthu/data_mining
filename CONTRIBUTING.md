# Quy tắc làm việc

Áp dụng cho cả 3 thành viên: Thư, Toàn, Tiền.

## 1. Nhánh và pull request

- **Không push thẳng lên `main`.**
- Mỗi việc một nhánh, đặt tên theo mã việc + mô tả ngắn không dấu, ví dụ: `A2-phan-lop`, `B3-cba`.
- Làm xong thì mở **pull request** vào `main` để Thư review. Chỉ merge sau khi được duyệt.

```powershell
git checkout main
git pull
git checkout -b A2-phan-lop
# ... làm việc, commit ...
git push -u origin A2-phan-lop
# rồi mở pull request trên GitHub
```

## 2. Commit message

Bắt đầu bằng mã việc, ví dụ:

```
B1: thêm unit test chia dữ liệu
A2: thêm baseline Random Forest
```

## 3. Dữ liệu

- Chỉ đọc dữ liệu qua hàm trong `src/`. Không tự viết code đọc/chia dữ liệu riêng trong notebook.
- **Không tự chia lại dữ liệu.** Mọi người dùng chung file trong `data/splits/`.
- File trong `data/splits/` sau **gate G1** không ai được sửa.
- **Không đọc tập test trước gate G3.**
- `data/raw/` chỉ đọc, không commit (dữ liệu tải bằng script).

## 4. Chống rò rỉ dữ liệu (data leakage)

Mọi bước có học tham số chỉ được học (`fit`) trên **train của từng fold**, sau đó mới áp dụng (`transform`) lên phần validation/test. Bao gồm:

- chuẩn hóa (scaling),
- ngưỡng IQR khi xử lý outlier,
- ngưỡng rời rạc hóa (discretization),
- chọn đặc trưng (feature selection).

Cách an toàn: đặt các bước này trong `sklearn.pipeline.Pipeline` rồi mới đưa vào cross-validation.

## 5. Notebook

- Đặt tên theo mã việc, ví dụ `notebooks/A2_phan_lop.ipynb`.
- Phải chạy lại được từ đầu (*Restart Kernel and Run All*) mà không lỗi.
- Xóa output thừa trước khi commit (giữ lại bảng/hình cần thiết cho báo cáo; hình nên lưu thêm vào `results/`).

## 6. Thư viện

Thêm thư viện mới thì cập nhật `requirements.txt` (hoặc `requirements-ext.txt` nếu chỉ dùng cho phần mở rộng) trong cùng pull request.

## 7. Nhật ký tiến độ

Sau mỗi buổi làm, ghi tóm tắt khoảng 5 dòng vào `docs/nhat_ky_tien_do.md`: đã làm gì, kết quả, vướng gì.

## 8. Thông tin cá nhân

Trong mọi file chỉ ghi tên (Thư, Toàn, Tiền). Không ghi họ, không ghi MSSV, không commit file nào có chứa MSSV.

## 9. Mã việc và gate

| Người | Mã việc |
|---|---|
| Thư | L0–L9 |
| Toàn | A0–A6 |
| Tiền | B1–B7 |

| Gate | Thời điểm | Nội dung |
|---|---|---|
| G1 | Ngày 3 | Duyệt pipeline và file chia dữ liệu |
| G2 | Ngày 7 | Họp giữa kỳ |
| G3 | Ngày 11 | Chốt mô hình/đặc trưng/luật trước khi mở tập test |

Checklist chi tiết của từng gate: xem `docs/checklist_gate.md`.
