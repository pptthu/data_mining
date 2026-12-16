# Quy tắc Git

Dựa trên `Lab-DL/CONTRIBUTING.md` và `LSTM_PJ/docs/references/GIT_WORKFLOW.md` (môn Deep Learning), sửa cho đồ án KTDL.

## 1. Nhánh

- `main` luôn chạy được. **Không push thẳng lên `main`**; mọi thay đổi vào `main` qua pull request (PR). Ngoại lệ duy nhất: commit khung ban đầu của Thư (L0).
- Trước khi tạo nhánh: `git checkout main` rồi `git pull`.
- Một nhánh cho một mã việc, đặt tên `<mã việc>-<tên ngắn không dấu>`:

| Loại việc | Tên nhánh | Ví dụ |
|---|---|---|
| Việc trong `docs/TASKS.md` | `<mã>-<tên>` | `B1-pipeline`, `A2-phan-lop`, `B3-cba` |
| Sửa lỗi | `fix/<lỗi>` | `fix/iqr-hoc-tren-test` |
| Chỉ tài liệu | `docs/<tài liệu>` | `docs/purpose-v2` |

## 2. Commit

Định dạng (Conventional Commits): `<type>(<scope>): <việc đã làm>`, **bắt buộc có scope**.

- Mô tả viết **tiếng Việt**, ngắn, nói việc đã làm, không chấm cuối, khoảng 72 ký tự trở xuống.
- Mỗi bước logic một commit. `git add <file>` từng file; xem `git status` và `git diff --staged` trước khi commit.
- Không thêm dòng `Co-Authored-By` của công cụ AI; việc dùng AI khai trong `AI_usage.md`.

| Type | Dùng khi | Ví dụ |
|---|---|---|
| `feat` | thêm hàm, bước pipeline, phân tích mới | `feat(rules): khai phá Apriori riêng theo từng giống` |
| `fix` | sửa lỗi (kết quả đang sai) | `fix(data): học ngưỡng IQR chỉ trên train` |
| `test` | chỉ thêm hoặc sửa test | `test(data): kiểm tra train và test không trùng dòng` |
| `exp` | chạy thí nghiệm, lưu log và kết quả | `exp(clf): chạy 5 mô hình có và không trọng số lớp` |
| `docs` | chỉ tài liệu: `*.md`, chữ markdown trong notebook | `docs(docs): điền desc B3` |
| `refactor` | sắp xếp lại code, kết quả không đổi | `refactor(eval): gộp vòng CV dùng chung` |
| `chore` | cấu hình, `.gitignore`, requirements, khung | `chore(repo): dựng cấu trúc thư mục` |

Scope: `data` (tải, loại trùng, chia dữ liệu, tiền xử lý), `clf` (phân lớp), `fs` (chọn đặc trưng), `cluster` (phân cụm), `rules` (luật kết hợp), `cba` (phân lớp dựa trên luật), `eval` (đánh giá dùng chung), `img` (tái lập từ ảnh), `docs`, `repo`.

## 3. Pull request

- Chạy `python -m pytest` trước khi mở PR; ghi kết quả vào mô tả PR.
- Tiêu đề PR cùng định dạng commit. Mô tả theo mẫu `.github/PULL_REQUEST_TEMPLATE.md`, ghi `Closes #<số issue>`.
- PR nhỏ, một việc; không gộp nhiều mã việc vào một PR.
- **Review:** Toàn và Tiền review chéo PR của nhau; **Thư duyệt và merge** mọi PR vào `main`. Mỗi người phải tự giải thích được code mình nộp.
- `main` yêu cầu 1 lượt Approve. PR của Toàn hoặc Tiền: Thư Approve rồi merge. PR của Thư: Thư được tự merge (quyền bypass của admin, chỉ áp dụng khi merge PR; vẫn không push thẳng lên `main` được); khuyến khích nhờ Toàn hoặc Tiền xem qua trước khi merge.

## 4. Điều cấm

- Commit `data/raw/`, `outputs/_smoke/`, `.venv/`, file mô hình lớn, token, `.env`, đường dẫn tuyệt đối (`D:\...`, `C:\Users\...`).
  - Được commit: `data/splits/` (chỉ chứa chỉ số dòng và seed, không chứa dữ liệu), `outputs/results/`, `outputs/figures/`, `outputs/logs/` của normal run.
- Sửa file trong `data/splits/` sau gate G1. Đọc tập test trước gate G3.
- Sửa số trong tài liệu mà không có file kết quả đi kèm.
- Push thẳng lên `main`; force push lên nhánh người khác đang dùng.
- Đổi tên hàm hoặc chữ ký hàm trong `src/` khi chưa báo Thư.

## 5. Các bước làm một việc

1. Nhận việc trong `docs/TASKS.md`, đổi trạng thái sang 🟨.
2. `git checkout main && git pull` → `git checkout -b <mã>-<tên>`.
3. Viết desc (nếu việc cần desc) → Thư duyệt → code từng bước nhỏ, commit nhỏ.
4. Smoke run đạt; `python -m pytest` pass.
5. `git push -u origin <nhánh>` → mở PR theo mẫu.
6. Ghi bằng chứng vào `progress_status.md`, đổi trạng thái việc sang ✅ trong cùng PR.
7. Sau khi merge: quay lại bước 2 cho việc tiếp theo.
