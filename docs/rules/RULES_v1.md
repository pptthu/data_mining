# Luật làm việc đồ án KTDL Dry Bean (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Quy trình làm từng việc, phân vai người và AI, 3 gate, luật đánh giá, log và số liệu. Áp dụng cho Thư, Toàn, Tiền và AI agent; luôn bật, đọc trước mọi việc.
- **Dựa trên**: `LLMs_DL/docs/rules/RULES_v3.md` và skill `verify-first-workflow` (môn Deep Learning), bỏ phần LLM và PyTorch.
- **References**: [FOLDER_STRUCTURE_v1.md](FOLDER_STRUCTURE_v1.md), [MD_CONVENTIONS_v1.md](MD_CONVENTIONS_v1.md), [../TASKS.md](../TASKS.md), [../guides/PROMPTS_v1.md](../guides/PROMPTS_v1.md)

---

## Mục lục
- [1. Quy trình một việc](#1-quy-trình-một-việc)
- [2. Gate của cả nhóm](#2-gate-của-cả-nhóm)
- [3. Luật đánh giá và chống rò rỉ](#3-luật-đánh-giá-và-chống-rò-rỉ)
- [4. Code, notebook, log](#4-code-notebook-log)
- [5. Số liệu, nguồn, ngôn ngữ](#5-số-liệu-nguồn-ngôn-ngữ)
- [6. Phân vai người và AI](#6-phân-vai-người-và-ai)

## 1. Quy trình một việc

Chọn cỡ việc trước khi làm (theo skill `verify-first-workflow` §1):

| Cỡ | Ví dụ trong KTDL | Quy trình |
|---|---|---|
| S | sửa tham số, thêm assert, sửa link | Mô tả 1 dòng → làm → chạy kiểm → giải thích 2–3 dòng |
| M | một bước trong một mã việc (ví dụ: hàm rời rạc hóa của B2) | Vòng implement ở §1.2 + smoke run + cập nhật progress |
| L | một mã việc lớn: A2, A3, A4, B1, B2, B3 | Đủ các bước ở §1.1, mỗi bước dừng chờ duyệt |

### 1.1 Các bước của việc cỡ L

| Bước | Ai làm | Làm gì | Ra file gì |
|---|---|---|---|
| 1. **Desc** (dàn ý) | **Người phụ trách** tự viết | Theo khuôn `templates/DESC_TEMPLATE_v1.md`: Purpose, Không làm, Input/Output, Success criteria, Đánh giá (viết **trước** khi chạy), How-to-do. AI không viết thay | `docs/plans/<mã>_<tên>_v1.md` |
| 2. **Discussion** | AI hỏi, người trả lời | AI đọc desc, hỏi tối đa 5 câu mỗi lượt về chỗ chưa rõ | Mục "Quyết định" trong desc |
| 3. **Detail plan** | AI viết, người đọc | AI chi tiết hóa đúng theo dàn ý: hàm, tham số, file vào/ra, cách kiểm; ý tự thêm đánh `[đề xuất]` | Mục "Detailed plan" trong desc |
| 4. **Duyệt** | **Thư** | Đối chiếu với `docs/PURPOSE.md`; giữ hoặc xóa từng `[đề xuất]` | Ghi `Duyệt: Thư, <ngày>` ở header desc |
| 5. **Implement** | Người phụ trách + AI | Mỗi prompt một bước của detail plan (§1.2) | Code trong `src/` hoặc notebook |
| 6. **Smoke run** | Người phụ trách | `SMOKE = True`, dữ liệu nhỏ, ghi vào `outputs/_smoke/`. Số smoke **không** dùng để báo cáo | `outputs/_smoke/logs/<run_id>/` |
| 7. **Normal run** | Người phụ trách | Chạy đầy đủ (CV trên train; test chỉ ở G3) | `outputs/logs/<run_id>/`, `outputs/results/`, 1 dòng trong `experiments/experiment_log.md` |
| 8. **Audit** | Người phụ trách, Thư review | Từng dòng Success criteria và Đánh giá: ✔/✘ kèm bằng chứng. Chỉ đánh dấu xong sau audit | Mục "Kết quả audit" trong desc |

Vì sao người phải tự viết dàn ý: dàn ý chung chung thì AI tự điền theo thói quen của nó, rồi người phải chạy theo kiểm AI. Dàn ý cụ thể thì AI chỉ chi tiết hóa và audit có thước đo.

### 1.2 Vòng implement một bước

1. **Mô tả** 3–5 dòng: mục tiêu, input, output (kiểu, cột, đường dẫn), chữ ký hàm.
2. **Sinh code** đúng bước đó; hàm nhỏ, tham số rõ, không hard-code đường dẫn.
3. **Tự review**: rò rỉ train/test, seed, đường dẫn tuyệt đối, chia cho 0, sai cột.
4. **Chạy**: smoke trước, rồi normal. Ghi lệnh thật và output thật.
5. **Giải thích** 3–5 dòng tiếng Việt, AI hỏi lại một câu what/why để tập vấn đáp.
6. **Ghi lại**: cập nhật `progress_status.md`; ghi prompt và phần tự sửa vào `AI_usage.md`.

## 2. Gate của cả nhóm

Biên bản mỗi gate lưu ở `docs/reviews/` theo `templates/GATE_REVIEW_TEMPLATE_v1.md`. Chỉ Thư đánh dấu gate đạt.

| Gate | Khi nào | Điều kiện đạt | Nếu chưa đạt |
|---|---|---|---|
| **G1** | Cuối ngày 3 | Pipeline và file chia dữ liệu đúng checklist G1 | Toàn và Tiền chưa chạy normal run; Thư cùng Tiền sửa ngay |
| **G2** | Ngày 7 | Có kết quả CV ban đầu của A2 và B2 | Cắt phạm vi theo thứ tự ở `TASKS.md` §6 |
| **G3** | Ngày 11 | Mô hình, bộ đặc trưng, bộ luật đã chốt bằng CV và ghi lại | Chưa mở tập test |

## 3. Luật đánh giá và chống rò rỉ

- Loại 68 dòng trùng **trước khi** chia. Chia phân tầng 80/20, seed cố định, lưu một file dùng chung trong `data/splits/`.
- Chọn mô hình, bộ đặc trưng, bộ luật bằng **stratified 10-fold CV trên 80% train**. Báo cáo CV dạng mean ± std qua 10 fold.
- **Tập test bị khóa:** chỉ mở ở G3, chạy đúng một lần cho mọi thứ đã chốt. Không tinh chỉnh sau khi mở test.
- Mọi bước có học tham số (chuẩn hóa z-score, ngưỡng IQR, ngưỡng phân vị khi rời rạc hóa, lọc tương quan, xếp hạng Information Gain) đặt trong Pipeline hoặc hàm chỉ nhận train của fold.
- Chỉ số chính: Macro-F1. Kèm Accuracy, Precision/Recall/F1 từng giống, confusion matrix.
- Desc mỗi việc phải có mục **Đánh giá** viết trước khi chạy: đánh giá cái gì, đo bằng gì, thế nào là đạt, kết quả ghi vào file nào.
- So sánh hai cấu hình: **một biến thay đổi** mỗi lần, ghi "Changed / Held constant" (khuôn `templates/EXPERIMENT_TEMPLATE_v1.md`). Chênh lệch nhỏ hơn std thì không kết luận "tốt hơn".

## 4. Code, notebook, log

- **Code dùng chung** (tải dữ liệu, loại trùng, chia dữ liệu, pipeline tiền xử lý, hàm đánh giá CV, luật và CBA) nằm trong `src/`, có test trong `tests/`. `[cần chốt]` danh sách file `src/` ở `FOLDER_STRUCTURE_v1.md` §2.
- **Notebook** đặt tên theo mã việc (`A2_phan_lop.ipynb`, `B3_cba.ipynb`), chỉ gọi hàm trong `src/`, phải chạy lại được từ đầu. Notebook trình bày cuối (`00_trinh_bay.ipynb`) chỉ đọc `outputs/`, không train lại.
- **Tham số đặt ở một chỗ** (đầu notebook hoặc `src/config.py`): seed, `SMOKE`, số fold, đường dẫn. Không gõ lại ở nơi khác.
- **Log:** mọi lần chạy (smoke và normal) có thư mục log riêng theo `templates/RUN_LOG_TEMPLATE_v1.md`; chạy lại thì tạo thư mục mới, không ghi đè.

## 5. Số liệu, nguồn, ngôn ngữ

- Số trong báo cáo, slide, README chỉ lấy từ file kết quả của **normal run**, ghi kèm `run_id`. Không chép số từ smoke run, trí nhớ hay output của AI.
- Gắn nhãn bằng chứng cho khẳng định quan trọng: `[Đã chạy]`, `[Đọc: file:dòng]`, `[Nguồn: …]`, `[Slide ChX sN]`, `[Suy luận]`, `[Đoán]` (skill `verify-first-workflow` §4).
- Kỹ thuật chính chỉ lấy từ slide môn học (chương 2–6). Kỹ thuật ngoài slide (SVM, database coverage, …) phải ghi lý do và nguồn trong `docs/references.md`.
- Tài liệu và commit viết tiếng Việt, giữ thuật ngữ tiếng Anh. Tên biến, hàm, file viết tiếng Anh.
- Chỉ ghi tên thành viên (Thư, Toàn, Tiền); không ghi họ, không ghi MSSV trong repo.

## 6. Phân vai người và AI

- **Người** viết dàn ý desc, quyết định, ghi kèm ngày và lý do. **AI** hỏi lại, chi tiết hóa, đề xuất (`[đề xuất]`, `[cần chốt]`).
- **Thư** duyệt desc, duyệt 3 gate, duyệt và merge PR. **Toàn và Tiền** review chéo PR của nhau.
- AI không tự thêm thí nghiệm, không đổi cấu trúc thư mục, không đổi chữ ký hàm trong `src/` ngoài plan đã duyệt.
- AI không khẳng định "chạy được" khi chưa có output thật; chưa chắc thì hỏi, không đoán.
- Người nộp phải giải thích được từng dòng code của mình (what / why / when / where / which / how).
