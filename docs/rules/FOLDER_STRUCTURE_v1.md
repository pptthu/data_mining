# Cấu trúc thư mục đồ án KTDL Dry Bean (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-17T05:36:55+07:00 (Thư, AI hỗ trợ) — `src/` theo dạng `<module>/<module>.py`, §2 trỏ sang INTERFACES_v1.md
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Cây thư mục của repo, input lấy từ đâu, output lưu ở đâu, đặt tên log, sản phẩm nộp nằm ở đâu.
- **Dựa trên**: `LLMs_DL/docs/rules/FOLDER_STRUCTURE_v3.md`, `md-conventions.md` §5 (môn Deep Learning).
- **References**: [RULES_v1.md](RULES_v1.md), [INTERFACES_v1.md](INTERFACES_v1.md), [../TASKS.md](../TASKS.md)

Ký hiệu: **(không commit)** = `.gitignore` chặn.

---

## 1. Cây thư mục

    data_mining/
    ├── README.md                 Người ngoài nhóm chạy được chỉ bằng file này
    ├── AGENTS.md                 Luật cho AI agent (ngắn)
    ├── CLAUDE.md                 Chỉ có dòng @AGENTS.md, để Claude Code đọc
    ├── CONTRIBUTING.md           Quy tắc Git
    ├── progress_status.md        File sống: tiến độ, gate, nhật ký
    ├── AI_usage.md               File sống: khai báo dùng AI (bài nộp)
    ├── requirements.txt          Thư viện phần bắt buộc
    ├── requirements-ext.txt      Thư viện phần mở rộng (scikit-image, opencv-python, streamlit)
    ├── .gitignore
    ├── .github/                  Mẫu PR, mẫu issue
    ├── .claude/skills/verify-first-workflow/   Skill quy trình (chép từ môn Deep Learning)
    ├── data/
    │   ├── raw/                  (không commit) Dữ liệu gốc UCI, chỉ đọc
    │   └── splits/               File chia train/test dùng chung (chỉ số dòng + seed); sau G1 không ai sửa
    ├── src/                      Code dùng chung, có test
    │   ├── config.py             Hằng số, đường dẫn, SMOKE (Thư)
    │   └── <module>/<module>.py  Mỗi module một thư mục con, một người sở hữu (INTERFACES_v1.md)
    ├── notebooks/                Mỗi mã việc một notebook + notebook trình bày
    ├── tests/                    Unit test (pytest)
    ├── outputs/
    │   ├── results/              CSV/JSON của normal run
    │   ├── figures/              Hình PNG của normal run
    │   ├── logs/                 Mỗi lần normal run một thư mục (§4)
    │   └── _smoke/               (không commit) Đầu ra của smoke run
    ├── app/                      Phần mở rộng: demo Streamlit (tạo khi làm A-ext)
    ├── images/                   Phần mở rộng: vài ảnh hạt đậu tự chụp, ảnh nhỏ (tạo khi làm B-ext)
    └── docs/                     Xem §3

## 2. `src/` và `notebooks/`

Danh sách module, người sở hữu và chữ ký hàm: xem [INTERFACES_v1.md](INTERFACES_v1.md).

| Notebook | Người phụ trách |
|---|---|
| `notebooks/A2_phan_lop.ipynb`, `A3_chon_dac_trung.ipynb`, `A4_phan_cum.ipynb` | Toàn |
| `notebooks/B2_luat_ket_hop.ipynb`, `B3_cba.ipynb`, `B5_doi_chieu_bai_goc.ipynb` | Tiền |
| `notebooks/L2_chat_luong_du_lieu.ipynb` | Thư |
| `notebooks/00_trinh_bay.ipynb` | Thư ghép, chỉ đọc `outputs/` |
| `notebooks/EXT_tai_lap_anh.ipynb` (mở rộng) | Tiền |

## 3. Thư mục `docs/`

    docs/
    ├── 00_README.md          Mục lục tài liệu
    ├── PURPOSE.md            Bản đăng ký đề tài (nguồn sự thật)
    ├── TASKS.md              Chia việc, file bàn giao, mốc kiểm tra (file sống)
    ├── REPORT_CHECKLIST.md   Yêu cầu nộp → bằng chứng → trạng thái
    ├── references.md         Tài liệu tham khảo, kèm ngày tra
    ├── rules/                RULES, FOLDER_STRUCTURE, MD_CONVENTIONS (luôn bật, có version)
    ├── guides/               PROMPTS (prompt mẫu cho từng bước)
    ├── templates/            Khuôn rỗng, không có số thật
    ├── plans/                Desc từng mã việc: <mã>_<tên>_vN.md
    ├── reviews/              Biên bản gate G1/G2/G3 và biên bản họp
    ├── experiments/          experiment_log.md + EXP_<NN>_<tên>.md
    └── bugs/                 README.md (chỉ mục) + BUG_<NN>_<tên>.md

## 4. Input lấy từ đâu, output lưu ở đâu

### 4.1 Input
| Input | Lấy từ đâu | Lấy bằng cách nào | Lưu ở đâu | Commit? |
|---|---|---|---|---|
| Dry Bean (13.611 dòng) | UCI ID 602 | Hàm tải trong `src/data/data.py` (B1) | `data/raw/` | Không |
| File chia dữ liệu | Sinh từ dữ liệu đã loại trùng (13.543 dòng) | `src/split/split.py` (B1) | `data/splits/split_v1.json` | Có |
| Tham số chạy | `src/config.py` hoặc cell đầu notebook | — | Ghi lại vào `config.json` của lần chạy | — |
| Ảnh tự chụp (mở rộng) | Nhóm tự chụp | — | `images/` | Có (ảnh nhỏ) |

### 4.2 Output
| Output | Normal run | Smoke run | Commit? |
|---|---|---|---|
| Bảng kết quả (CSV/JSON) | `outputs/results/<mã>_<tên>.csv` | `outputs/_smoke/results/` | Có / Không |
| Hình | `outputs/figures/<mã>_<tên>.png` | `outputs/_smoke/figures/` | Có / Không |
| Log | `outputs/logs/<run_id>/` | `outputs/_smoke/logs/<run_id>/` | Có / Không |
| Tóm tắt lần chạy | 1 dòng trong `docs/experiments/experiment_log.md` | Ghi rõ "smoke" | Có |

## 5. Đặt tên log

- `run_id = <YYYYMMDD_HHMMSS>_<smoke|normal>_<mã việc>`, giờ Việt Nam. Ví dụ `20261220_201500_normal_A2`.
- Mỗi lần chạy một thư mục; chạy lại thì tạo thư mục mới, không ghi đè. Nội dung thư mục: `templates/RUN_LOG_TEMPLATE_v1.md`.

## 6. Sản phẩm nộp → đường dẫn `[cần chốt theo yêu cầu của thầy]`

| Sản phẩm | Đường dẫn |
|---|---|
| Báo cáo | TBD (ngoài repo hoặc `report/`) |
| Slide | TBD |
| Mã nguồn + hướng dẫn chạy | `src/`, `notebooks/`, `README.md`, `requirements.txt` |
| Kết quả, hình, log | `outputs/` |
| Khai báo dùng AI | `AI_usage.md` |
