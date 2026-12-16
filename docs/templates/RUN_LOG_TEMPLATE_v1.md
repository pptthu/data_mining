# Khuôn log mỗi lần chạy (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Nội dung thư mục log của mỗi lần chạy (smoke và normal). Đồ án dùng scikit-learn, không có epoch: log ghi **mỗi fold một dòng**.
- **Dựa trên**: `LLMs_DL/docs/templates/RUN_LOG_TEMPLATE_v3.md`, khuôn RUN LOG của skill `verify-first-workflow`.

---

## 1. Nơi lưu

- Normal run: `outputs/logs/<run_id>/`; smoke run: `outputs/_smoke/logs/<run_id>/`.
- `run_id = <YYYYMMDD_HHMMSS>_<smoke|normal>_<mã việc>`, giờ Việt Nam. Chạy lại thì tạo thư mục mới.

| File | Nội dung |
|---|---|
| `run.log` | Log đọc bằng mắt: đầu / mỗi fold / cuối (§2) |
| `config.json` | Mọi tham số: seed, số fold, `SMOKE`, đặc trưng dùng, tham số mô hình, đường dẫn file chia |
| `env.json` | Python, pandas, numpy, scikit-learn, xgboost, mlxtend; hệ điều hành |
| `<mã>_folds.csv` | Mỗi fold một dòng, cùng cột với phần "mỗi fold" trong `run.log` |

## 2. Khuôn `run.log`

    === RUN START 2026-12-20T20:15:00+07:00 ===
    run_id: 20261220_201500_normal_A2 | mode: normal | người chạy: Toàn | commit: <hash>
    môi trường: Windows | Python … | pandas … | scikit-learn … | xgboost … | mlxtend …
    seed: 42 | dữ liệu: data/splits/split_v1.json, train <n> dòng (test KHÔNG đọc) | 10 fold phân tầng
    mô hình: <tên + tham số> | đặc trưng: <16 / danh sách> | trọng số lớp: <có / không>
    --- mỗi fold ---
    fold,n_train,n_val,macro_f1,accuracy,time_s
    0,<...>,<...>,<...>,<...>,<...>
    ...
    === RUN END 2026-12-20T20:21:40+07:00 ===
    tổng thời gian: … | lỗi: 0 | file ghi: outputs/results/A2_cv.csv, …
    kết quả chính: Macro-F1 = <mean> ± <std> (10 fold)  ← số thật lấy từ file kết quả

Riêng lần chạy test ở G3: thay phần "mỗi fold" bằng một dòng kết quả test, và ghi `test_evaluated: true` trong `config.json`.

## 3. Quy tắc

1. Số trong báo cáo chỉ lấy từ normal run, kèm `run_id`.
2. Sửa code sau normal run thì chạy lại, tạo thư mục log mới, rồi mới cập nhật số.
3. Smoke run: dữ liệu nhỏ (ví dụ 500 dòng, 3 fold), seed 42. Đạt khi chạy hết không lỗi, đủ file ở §1, log đủ 3 phần. Số smoke không dùng để báo cáo.
4. Sau mỗi normal run, thêm 1 dòng vào `docs/experiments/experiment_log.md`.
