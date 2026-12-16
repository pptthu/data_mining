# Checklist nộp bài

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: To Do
- **Purpose**: Ánh xạ yêu cầu nộp bài và các chỉ tiêu ở mục 4 bản đăng ký → file bằng chứng → người phụ trách → trạng thái. Chỉ ghi "Đạt" khi mở file thấy nội dung thật.
- **Dựa trên**: `LSTM_PJ/docs/REPORT_CHECKLIST.md` (môn Deep Learning).
- **References**: [PURPOSE.md](PURPOSE.md) §4, §8, §9

---

## 1. Yêu cầu nộp bài `[cần chốt theo yêu cầu của thầy]`

| # | Yêu cầu | Bằng chứng | Người | Trạng thái |
|---|---|---|---|---|
| 1 | Báo cáo | TBD | Thư | Chưa |
| 2 | Slide | TBD | Thư | Chưa |
| 3 | Mã nguồn chạy được | `src/`, `notebooks/`, `tests/` | Toàn, Tiền | Chưa |
| 4 | Hướng dẫn cài đặt và chạy | `README.md` | Thư | Chưa |
| 5 | Khai báo dùng AI | `AI_usage.md` | Cả nhóm | Chưa |

## 2. Chỉ tiêu trong bản đăng ký (PURPOSE §4)

Ghi số thật và file nguồn; trượt chỉ tiêu vẫn báo cáo trung thực.

| Đầu ra | Chỉ tiêu | Kết quả | Nguồn (`run_id`, file) | Đạt? |
|---|---|---|---|---|
| Mô hình phân lớp tốt nhất | Vượt baseline; Macro-F1 test ≥ 0,90 | TBD | | |
| Đối chiếu bài gốc | Báo cáo tách riêng, Accuracy và Macro-F1 | TBD | | |
| Mô hình rút gọn | ≤ 5 đặc trưng, Macro-F1 (CV) giảm ≤ 0,02 | TBD | | |
| Bộ luật nhận diện giống | Mỗi giống ≥ 1 luật đạt support ≥ 5%, confidence ≥ 0,8 (train) và ≥ 0,7 (test) | TBD | | |
| Phân lớp dựa trên luật | Macro-F1, số luật; so với Decision Tree cùng mức phức tạp | TBD | | |
| Phân cụm | SSE, Silhouette; Entropy, Purity; cặp giống bị gộp cụm | TBD | | |

## 3. Kiểm tra trước khi nộp

- [ ] Mọi số trong báo cáo và slide khớp file trong `outputs/results/`, có `run_id`.
- [ ] Tập test chỉ dùng một lần (có biên bản G3).
- [ ] Clone repo mới, làm theo README, chạy được `python -m pytest` và notebook trình bày.
- [ ] Không commit `data/raw/`, `outputs/_smoke/`, `.venv/`, token; không có họ và MSSV trong repo.
- [ ] Trích dẫn đủ: bài gốc, dataset UCI, tài liệu tổng quan thầy gửi (xem `references.md`).
