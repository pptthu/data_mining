# Chia việc và trạng thái

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-17T05:36:55+07:00 (Thư, AI hỗ trợ) — thêm L0b, đường dẫn module mới `src/<module>/<module>.py`
- **Status**: In Progress
- **Purpose**: File sống: việc của từng người theo mã, file và đầu ra, phụ thuộc, trạng thái; file bàn giao giữa các người; lịch; thứ tự cắt khi trễ.
- **Dựa trên**: bản "Phân công chi tiết KTDL – Dry Bean" của nhóm; format `LSTM_PJ/docs/TASKS.md` (môn Deep Learning).
- **References**: [PURPOSE.md](PURPOSE.md), [rules/RULES_v1.md](rules/RULES_v1.md), [rules/FOLDER_STRUCTURE_v1.md](rules/FOLDER_STRUCTURE_v1.md), [rules/INTERFACES_v1.md](rules/INTERFACES_v1.md), [../progress_status.md](../progress_status.md)

**Ngày 0** (Thư dựng repo): __/__/2026 · **Ngày 1** (cả nhóm bắt đầu): __/__/2026 · Tối đa 15 ngày, mỗi người trung bình 2–4 giờ/ngày. Số giờ là **ước tính**, xác nhận lại ở buổi họp ngày 1.

---

## Mục lục
- [1. Nguyên tắc chia việc](#1-nguyên-tắc-chia-việc)
- [2. Tổng quan khối lượng](#2-tổng-quan-khối-lượng)
- [3. Việc của từng người](#3-việc-của-từng-người)
- [4. File bàn giao](#4-file-bàn-giao)
- [5. Lịch tổng hợp](#5-lịch-tổng-hợp)
- [6. Khi trễ tiến độ](#6-khi-trễ-tiến-độ)
- [7. Trình bày khi vấn đáp](#7-trình-bày-khi-vấn-đáp)

## 1. Nguyên tắc chia việc

1. **Thư** không nhận phần lập trình chính, mà nắm toàn bộ bài qua: dựng repo và quy tắc (ngày 0), quản lý tiến độ, duyệt 3 gate, review mọi kết quả, viết các chương nối toàn bài.
2. **Phần bắt buộc chia đều giữa Toàn và Tiền** (khoảng 30 giờ mỗi người); mỗi người trọn vẹn 2 kỹ thuật và tự trình bày phần mình.
3. **Tiền** có nhiều thời gian hơn nên nhận phần đường găng ngày 1–3 (pipeline, file chia dữ liệu) và phần mở rộng tái lập từ ảnh (ghi công riêng, không thay phần bắt buộc).
4. **Toàn** nhận việc gọn, chạy độc lập sau ngày 3.
5. **Tập test bị khóa** đến gate G3 (ngày 11).

## 2. Tổng quan khối lượng

| Thành viên | Vai trò | Bắt buộc | Mở rộng | Tổng |
|---|---|---|---|---|
| Thư | Repo và quy tắc, quản lý, review, báo cáo | ~21,5 giờ | — | ~21,5 giờ |
| Toàn | Phân lớp, chọn đặc trưng, phân cụm | ~30 giờ | Demo Streamlit (~6 giờ, nếu kịp) | 30–36 giờ |
| Tiền | Pipeline, luật kết hợp, phân lớp dựa trên luật | ~30 giờ | Tái lập trích đặc trưng từ ảnh (~9 giờ) | ~39 giờ |

## 3. Việc của từng người

Trạng thái (TT): ⬜ chưa làm · 🟨 đang làm · ✅ xong (ghi bằng chứng vào `progress_status.md`). Việc có dấu ★ cần desc trong `docs/plans/` (khuôn `templates/DESC_TEMPLATE_v1.md`).

### 3.1 Thư — Trưởng nhóm

| Mã | Việc | Đầu ra | Ngày | Giờ | TT |
|---|---|---|---|---|---|
| L0 | Dựng repo GitHub, mời Toàn và Tiền, cấu trúc thư mục, README, CONTRIBUTING, AGENTS, bộ tài liệu `docs/`, bảo vệ nhánh `main`, issue cho các mã việc | Repo chạy được, bảng công việc | 0 | 2 | 🟨 |
| L0b | Dựng khung module trong `src/` theo hợp đồng interface (`rules/INTERFACES_v1.md`): `config.py`, thư mục module, `__init__.py`, chữ ký hàm, test import | Khung `src/` và `tests/`, `python -m pytest` pass | 0 | 1,5 | 🟨 |
| L1 | Họp khởi động: giới thiệu repo và quy tắc, chốt lịch, chốt hợp đồng module `src/` (`rules/INTERFACES_v1.md`), mỗi người clone và chạy thử | `docs/reviews/HOP_<ngày>.md` | 1 | 1,5 | ⬜ |
| L2 | Phân tích chất lượng dữ liệu: đặc trưng dư thừa (10/16 là hàm của 6 số đo gốc), ShapeFactor2 = A/L³ (đối chiếu bài gốc), dòng trùng, đơn vị pixel, mất cân bằng | `notebooks/L2_chat_luong_du_lieu.ipynb`, 1 trang ghi chú | 1–3 | 2 | ⬜ |
| L3 | **Gate G1** | `docs/reviews/G1_<ngày>.md` | 3 | 1,5 | ⬜ |
| L4 | Theo dõi tiến độ qua tóm tắt 5 dòng trên issue và `progress_status.md` | `progress_status.md` | 4–14 | 2 | ⬜ |
| L5 | **Gate G2** (họp giữa kỳ, quyết định cắt nếu trễ) | `docs/reviews/G2_<ngày>.md` | 7 | 1,5 | ⬜ |
| L6 | **Gate G3**: duyệt danh sách đã chốt, giám sát chạy test đúng 1 lần | `docs/reviews/G3_<ngày>.md`, bảng kết quả test | 11 | 1,5 | ⬜ |
| L7 | Review PR và notebook của Toàn, Tiền (rò rỉ dữ liệu, chỉ số, chạy lại được) | Nhận xét trên PR | liên tục | 3 | ⬜ |
| L8 | Viết báo cáo: chương 1 (mở đầu), 2 (dữ liệu, dùng L2), 3 (phương pháp tổng quan, giao thức đánh giá), 6 (kết luận) | Các chương | 4–14 | 3 | ⬜ |
| L9 | Ghép báo cáo, thống nhất định dạng, slide tổng, phân vai thuyết trình | Báo cáo, slide | 13–14 | 1,5 | ⬜ |

### 3.2 Toàn — Phân lớp, chọn đặc trưng, phân cụm

| Mã | Việc | File | Đầu ra | Phụ thuộc | Ngày | Giờ | TT |
|---|---|---|---|---|---|---|---|
| A0 | Đọc slide chương 4–5; khung code phân lớp và phân cụm, chạy thử trên bản chia tạm | `notebooks/A2_…`, `A4_…` | Khung notebook | — | 1–3 | 3 | ⬜ |
| A1 | Hàm CV dùng chung + baseline DummyClassifier, Decision Tree mặc định | `src/evaluate/evaluate.py`, `tests/test_evaluate.py` | `outputs/results/A1_baseline_cv.csv` | G1 | 4 | 1 | ⬜ |
| A2 ★ | Phân lớp: DT, Naive Bayes, kNN, Random Forest, XGBoost; GridSearchCV lưới nhỏ; có/không trọng số lớp | `src/classify/classify.py`, `notebooks/A2_phan_lop.ipynb` | `outputs/results/A2_cv.csv` (Macro-F1 mean ± std), confusion matrix | A1 | 4–7 | 10 | ⬜ |
| A3 ★ | Chọn đặc trưng: lọc tương quan cao, xếp hạng Information Gain, thử top 16/10/5/3, tất cả trong từng fold | `src/feature_select/feature_select.py`, `notebooks/A3_chon_dac_trung.ipynb` | Đồ thị Macro-F1 theo số đặc trưng; danh sách đặc trưng mỗi fold | A2 | 7–9 | 6 | ⬜ |
| A4 ★ | Phân cụm: K-means, Hierarchical (mẫu ~3.000 điểm), DBSCAN (Eps theo k-distance); SSE, Silhouette; Entropy, Purity | `src/cluster/cluster.py`, `notebooks/A4_phan_cum.ipynb` | Bảng chỉ số, hình PCA, cặp giống bị gộp cụm | G1 | 8–10 | 8 | ⬜ |
| A5 | Chạy test 1 lần tại G3 (mô hình đủ đặc trưng và rút gọn) | `notebooks/A2_…`, `A3_…` | `outputs/results/A5_test.csv` | G3 | 11–12 | 1 | ⬜ |
| A6 | Viết chương 4 và slide phần mình | — | Chương, slide | A5 | 13–14 | 1 | ⬜ |
| A-ext | Demo Streamlit + cơ chế từ chối (chỉ nếu A1–A5 xong trước ngày 12) | `app/` | Ứng dụng chạy trên máy | A5 | 12–14 | (6) | ⬜ |

### 3.3 Tiền — Pipeline, luật kết hợp, phân lớp dựa trên luật

| Mã | Việc | File | Đầu ra | Phụ thuộc | Ngày | Giờ | TT |
|---|---|---|---|---|---|---|---|
| B1 ★ | Tải dữ liệu, loại 68 dòng trùng (còn 13.543), pipeline tiền xử lý (IQR chỉ để phát hiện, z-score), chia phân tầng 80/20 seed cố định, chặn đọc test trước G3; unit test | `src/run_log/run_log.py`, `src/data/data.py`, `src/split/split.py`, `src/preprocess/preprocess.py`, `tests/test_<module>.py` | `data/splits/split_v1.json`, test pass | L0 | 1–3 | 8 | ⬜ |
| B2 ★ | Rời rạc hóa phân vị (3 và 5 bin, học trên train); Apriori riêng từng giống; luật {tổ hợp} → giống; support, confidence, lift, Kulczynski + IR | `src/rules/rules.py`, `notebooks/B2_luat_ket_hop.ipynb` | Bảng luật từng giống; giống không đạt ngưỡng | G1 | 4–7 | 9 | ⬜ |
| B3 ★ | Bộ phân lớp dựa trên luật (khung CBA): xếp hạng confidence → support → luật ngắn; database coverage; loại lift < 1; giống mặc định; dự đoán luật đầu tiên khớp và bỏ phiếu đa số | `src/cba/cba.py`, `notebooks/B3_cba.ipynb` | Macro-F1 (CV), số luật, độ dài luật | B2 | 7–10 | 7 | ⬜ |
| B4 | So với Decision Tree có số lá tương đương số luật | `notebooks/B3_cba.ipynb` | Bảng so sánh | B3 | 10 | 1 | ⬜ |
| B5 | Đối chiếu bài gốc: SVM, 10-fold CV trên toàn bộ 13.543 dòng, báo cáo tách riêng | `notebooks/B5_doi_chieu_bai_goc.ipynb` | Accuracy, Macro-F1 | G1 | 5 hoặc 10 | 2 | ⬜ |
| B6 | Chạy test 1 lần tại G3 (luật và bộ phân lớp dựa trên luật) | `notebooks/B3_cba.ipynb` | `outputs/results/B6_test.csv` | G3 | 11–12 | 1 | ⬜ |
| B7 | Viết chương 5 và slide phần mình | — | Chương, slide | B6 | 13–14 | 2 | ⬜ |
| B-ext | Tái lập trích đặc trưng từ ảnh: chụp hạt đậu nền trắng kèm thước; Otsu; regionprops 6 số đo gốc; tính 10 đặc trưng còn lại; so đặc trưng không đơn vị với bộ dữ liệu | `notebooks/EXT_tai_lap_anh.ipynb`, `images/` | Notebook, ảnh minh họa, bảng đặc trưng | B1 | 11–14 | (9) | ⬜ |

## 4. File bàn giao

| Từ → đến | File | Nội dung | Hạn |
|---|---|---|---|
| Tiền → cả nhóm | `data/splits/split_v1.json` + hàm đọc trong `src/split/split.py` | Chỉ số dòng train/test của 13.543 dòng đã loại trùng, seed | Ngày 3 (G1) |
| Tiền → cả nhóm | `src/preprocess/preprocess.py` | Pipeline tiền xử lý dùng trong CV | Ngày 3 (G1) |
| Toàn → Tiền | `src/evaluate/evaluate.py` | Hàm CV 10 fold dùng chung (B3 dùng để đánh giá bộ phân lớp dựa trên luật) | Ngày 4 |
| Toàn, Tiền → Thư | `outputs/results/*`, `outputs/figures/*` | Kết quả normal run kèm `run_id` | Ngày 12 |

## 5. Lịch tổng hợp

| Ngày | Thư | Toàn | Tiền |
|---|---|---|---|
| 0 | **L0 dựng repo, tài liệu, bảng công việc; L0b khung `src/`** | — | — |
| 1–3 | L1 họp khởi động, L2 chất lượng dữ liệu, **G1** cuối ngày 3 | A0 khung code | **B1 pipeline, file chia dữ liệu** |
| 4–7 | L4 theo dõi, L7 review, L8 viết chương 1–3; **G2** ngày 7 | A1 baseline, A2 phân lớp | B2 luật kết hợp, B5 đối chiếu bài gốc |
| 8–10 | L7 review, L8 viết | A3 chọn đặc trưng, A4 phân cụm | B3 CBA, B4 so với DT |
| 11–12 | **G3** mở test, tổng hợp kết quả | A5 chạy test; mở rộng nếu kịp | B6 chạy test; bắt đầu tái lập từ ảnh |
| 13–14 | L8 kết luận, L9 ghép báo cáo và slide | A6 viết chương 4 | B7 viết chương 5; hoàn thiện mở rộng |
| 15 | Dự phòng, tập thuyết trình | Dự phòng | Dự phòng |

## 6. Khi trễ tiến độ

Quyết định tại G2 (ngày 7). Cắt theo thứ tự, phần bắt buộc luôn giữ:
1. Demo Streamlit và cơ chế từ chối.
2. Phần tái lập từ ảnh.
3. Cách dự đoán bỏ phiếu đa số (chỉ giữ luật đầu tiên khớp).
4. Thu nhỏ lưới tinh chỉnh siêu tham số.

Một người trễ quá 2 ngày: Thư điều chỉnh, người còn lại hỗ trợ phần ít phụ thuộc nhất.

## 7. Trình bày khi vấn đáp

| Người | Nội dung |
|---|---|
| Thư | Đề tài, dữ liệu và các vấn đề của dữ liệu, giao thức đánh giá, kết luận |
| Toàn | Phân lớp, chọn đặc trưng, phân cụm |
| Tiền | Luật kết hợp, phân lớp dựa trên luật; tái lập từ ảnh (nếu có) |

Mỗi người trả lời được phần của người khác ở mức tổng quan; Thư trả lời được chi tiết cả bài.
