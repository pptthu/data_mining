# Khuôn tài liệu

Copy khối cần dùng, thay `<...>`. Header luôn theo `md-conventions.md` §1 (dưới đây viết gọn là `<HEADER>`).
Khuôn chỉ có placeholder, không có số liệu thật.

## Mục lục
1. [DESC: desc project / phase / module](#1-desc)
2. [PROGRESS: progress_status.md](#2-progress)
3. [EXPERIMENT: một thí nghiệm](#3-experiment)
4. [BUG: báo cáo lỗi](#4-bug)
5. [RUN LOG: log mỗi lần chạy](#5-run-log)
6. [HANDOFF: bàn giao giữa phiên / người](#6-handoff)
7. [AI_USAGE](#7-ai_usage)
8. [README](#8-readme)
9. [GÓP Ý / REVIEW repo của người khác](#9-góp-ý)
10. [AGENTS.md / CLAUDE.md](#10-agentsmd)
11. [Commit và PR](#11-commit-và-pr)

---

## 1. DESC

Nhãn: **[Người viết]** = người dùng tự viết; **[AI chi tiết hoá]** = AI viết theo dàn ý, ý tự thêm đánh `[đề xuất]`.

```markdown
<HEADER>

## Background  [Người viết]
<1–3 câu: đề / yêu cầu mentor, phần này dùng cho ai, bản cũ thiếu gì>

## Purpose  [Người viết]
- <kết quả kiểm được: file nào, hàm trả gì, số nào. Viết "train_model trả best_epoch, stop_reason", không viết "huấn luyện model">
- Không làm:
  - <việc dễ tưởng thuộc phần này> — <thuộc phần nào / vì sao ngoài đề>

## Backbone  [Người viết]
| Model / thư viện | Nguồn (HF id, version) | Dùng ở bước | Model card |
|---|---|---|---|

## Input / Output  [Người viết dàn ý, AI chi tiết hoá]
- Input: <tên> — lấy từ <HF / data/... / phần trước> — bằng <lệnh / hàm>
- Output: <tên> — lưu ở <outputs/...> — cột / shape <...>
- Code: <src/.../file.py | notebook, phần N>

## Success criteria  [Người viết]
- Test / assert: <lệnh> → <kết quả mong đợi>
- Smoke run: <lệnh> → chạy hết, đủ file <...>, log đủ 3 phần
- Normal run: <metric> ≥ <ngưỡng> trên <tập> (ngưỡng chỉ đặt ở desc cấp lab/project)

## Đánh giá  [Người viết dàn ý, AI chi tiết hoá]  (viết TRƯỚC khi chạy)
| Đánh giá cái gì | Đo bằng gì (metric / tiêu chí chấm tay) | Thế nào là đạt | Output |
|---|---|---|---|

## How-to-do  [Người viết dàn ý, AI chi tiết hoá]
1. <bước = 1 small prompt: làm gì, input, output>
2. ...
n. Smoke run → kiểm <file, log>
n+1. Normal run → outputs/logs/<ts>_normal/
n+2. Audit theo mục Success criteria + Đánh giá

## Detailed plan  [AI chi tiết hoá]
- Bước 1: hàm `<name>(<args>) -> <type>` ở `<file>`; tham số <...> vì <lý do>; kiểm bằng <assert / lệnh>
- Gotcha: <...> — nguồn <file:dòng | link>

## Quyết định  (người ghi)
- YYYY-MM-DD: <quyết định> — <lý do>

## Kết quả audit
| Tiêu chí | ✔ / ✘ | Bằng chứng (file, run_id, dòng log) | Ghi chú / lý do không sửa |
|---|---|---|---|
```

## 2. PROGRESS

```markdown
<HEADER>   (file sống: không version, Status theo cả project)

## Bảng tiến độ
| Module / phase | Người phụ trách | Status | Smoke run | Normal run | Tests | Audit | Ghi chú |
|---|---|---|---|---|---|---|---|

## Audit nhanh (cái gì chạy thật)
- `<lệnh>` → <pass/fail + output chính> (YYYY-MM-DD)

## Log
- YYYY-MM-DD <người>: <module> <đổi gì> → <kiểm bằng gì>

## Blockers
- <cái gì chặn> — cần <ai / cái gì> để gỡ

## Bước tiếp theo
- <MỘT việc cụ thể, có người làm>
```

## 3. EXPERIMENT

```markdown
<HEADER>  Experiment ID: EXP-<NN>

## Giả thuyết
<nếu đổi X thì metric Y thay đổi thế nào, vì sao>. Đạt khi: <số cụ thể>.

> **Changed**: <một biến>
> **Held constant**: data/split, seed list, loss, optimizer, lr, epochs tối đa, max_len, ...

## Setup
- Data / split: <nguồn, kích thước train/val/test>
- Model: <kiến trúc, số tham số đếm bằng code>
- Hyperparameters: <...>
- Lệnh: `<lệnh chính xác>`   (thời gian chạy ước tính: <...>)

## Kết quả  (từ `<đường dẫn summary.json>`, run_id <...>)
| Metric (val) | Trước (EXP-<NN-1>) | Sau | Δ |
|---|---|---|---|
| <metric> | <mean ± std, n seed> | ... | ... |

## Phân tích
- Giả thuyết đúng / sai / chưa kết luận được (Δ < std?)
- Hạn chế, điều bất ngờ

## Bước tiếp theo
- <...>
```

Đồng thời thêm 1 dòng vào `docs/experiments/experiment_log.md` (run_id, ngày, lệnh, kết quả chính, đường dẫn).

## 4. BUG

```markdown
<HEADER>  Bug ID: BUG-<NN> | Severity: Low/Medium/High/Critical | Status: Open/In Progress/Resolved/Won't Fix

## 1. Triệu chứng
- Expected: <...>
- Actual: <...>
- Error (nguyên văn, dòng quyết định):
  ```
  <traceback>
  ```
- Env: <OS, Python, torch, CUDA/CPU, phiên bản thư viện liên quan>
- Thay đổi gần nhất: <commit / sửa gì>

## 2. Tái hiện tối thiểu
1. <...>

## 3. Nguyên nhân gốc
- <file:dòng> — <vì sao>
- Giả thuyết đã loại: <...> (thử bằng <...>)

## 4. Sửa
<diff ngắn + lý do>

## 5. Kiểm chứng
- `<lệnh test>` → <output>
- Phòng ngừa: <test thêm vào tests/>
```

## 5. RUN LOG

Thư mục: `outputs/logs/<YYYYMMDD_HHMMSS>_<smoke|normal>/` (smoke ghi vào `outputs/_smoke/logs/`). Chạy lại thì tạo thư mục mới, không ghi đè.
File: `run.log`, `config.json`, `env.json`, `<phần>_records.csv`.

```
=== RUN START <ISO time +07:00> ===
run_id: <...> | mode: <smoke|normal> | người chạy: <...> | commit: <hash>
nơi chạy: <máy / Kaggle / Colab>, GPU <...> | Python <...> | torch <...> | <thư viện chính> <...>
seed: <...> | model: <id + revision> | số tham số (đếm bằng code): <...>
data: <file, split, số mẫu> | tham số chính: <...>
--- mỗi epoch / mỗi mẫu ---
<epoch>,<train_loss>,<val_loss>,<val_metric>,<lr>,<time_s>
=== RUN END <ISO time> ===
tổng thời gian: <...> | lỗi: <...> | file ghi: <...> | kết quả chính: <số thật từ file kết quả>
```

## 6. HANDOFF

Tạo khi dừng giữa chừng, hết phiên, hoặc chuyển việc cho người/agent khác.

```markdown
<HEADER>

## 1. Trạng thái
- Nhánh: `<branch>` | HEAD: `<hash>` | Working tree: clean / <N file đổi>

## 2. Bảng việc
| Việc | Status | File | Bằng chứng |
|---|---|---|---|

## 3. Kiểm chứng hiện tại
- `<lệnh test>` → <N passed, M failed>
- Lỗi / cảnh báo đã biết: <...>

## 4. Quyết định đã chốt
1. <...> — <lý do>

## 5. Đang chặn / cần người quyết
- <...>

## 6. Tiếp tục ngay
```bash
git status
<lệnh bước tiếp theo>
```
```

## 7. AI_USAGE

```markdown
# AI usage
| Mục | <Người 1> | <Người 2> |
|---|---|---|
| Công cụ (tên, model, ngày) | | |
| Mục đích chính (plan / research / nháp code / debug / tài liệu) | | |
| Phần sinh viên đóng góp (thiết kế, quyết định, tự viết) | | |
| Thành phần quan trọng do AI sinh (file, hàm, cell) | | |
| Mục đích các prompt quan trọng (1 dòng / prompt) | | |
| Phần sinh viên sửa sau output AI, và vì sao | | |
| Cách kiểm chứng (smoke run, test, đọc lại, đối chiếu nguồn) | | |
```

Ghi cụ thể, trung thực: file này là một phần bài nộp.

## 8. README

```markdown
# <Tên project>
## 1. Tổng quan          (1 đoạn, link project_description / PURPOSE)
## 2. Bài toán           (input → output, metric)
## 3. Tính năng chính
## 4. Cấu trúc thư mục   (cây thư mục KHỚP repo thật; kiểm bằng `tree -L 2` hoặc `find`)
## 5. Cài đặt và chạy    (venv, requirements, tải dữ liệu, lệnh theo thứ tự, smoke run)
## 6. Kết quả chính      (bảng lấy từ experiment log, kèm run_id)
## 7. Tài liệu           (link docs/)
```

## 9. GÓP Ý

Dùng khi review repo / plan / notebook của bạn cùng nhóm.

```markdown
<HEADER>
- **Đã đọc**: <nhánh, commit, file, output run nào>
- **Plan đối chiếu**: <file>
- **Ký hiệu bằng chứng**: `file:dòng` | [Nguồn] | [Tự tính] | [Đoán]

## Cách đọc
| Phần | Nội dung | Người nhận cần làm |
|---|---|---|
| §0 | Điểm tốt (giữ nguyên) | — |
| §1 | Đã chốt | Cập nhật theo |
| §2 | Cần bàn (có ý kiến, chưa chốt) | Trả lời đồng ý hay không |
| §3 | Đối chiếu yêu cầu từng mục | Sửa mục chưa đạt |
| §4 | Câu hỏi | Trả lời từng câu |

Mỗi ý: vấn đề → bằng chứng → mức độ (nghiêm trọng / nhỏ) → đề xuất.
```

## 10. AGENTS.md

Ngắn (dưới ~40 dòng). Chỉ ghi điều agent **không tự đọc ra được từ repo**: lệnh kiểm, quyết định của nhóm, bẫy.
Claude Code đọc `CLAUDE.md`: tạo `CLAUDE.md` chỉ có dòng `@AGENTS.md`, hoặc copy nội dung.

```markdown
# Hướng dẫn cho AI agent
1. Đọc `docs/rules/RULES_v<N>.md` và `docs/rules/FOLDER_STRUCTURE_v<N>.md` trước mọi việc.
2. Đọc `project_description.md`, `progress_status.md`, desc của phần đang làm.
3. Mỗi lần làm một bước; chạy và kiểm; giải thích để người làm giải thích lại được.
4. Lệnh kiểm: `<pytest ...>` | smoke: `<python -m ... --smoke>` | lint: `<ruff check>`
5. Không bao giờ nói "chạy được" khi chưa chạy. Không bịa số liệu, API, tham số.
6. Ý tự thêm đánh `[đề xuất]`; không tự thêm thí nghiệm, không đổi cấu trúc thư mục.
7. Quyết định riêng của nhóm: <...> (ngày, ai quyết)
8. Bẫy đã gặp: <...>
9. Cập nhật `progress_status.md` sau mỗi bước; ghi việc dùng AI vào `AI_usage.md`.
```

## 11. Commit và PR

- Nhánh: `<lab|project>/<module>` hoặc `<type>/<chủ đề>`. Không commit thẳng `main`.
- Commit (Conventional Commits): `<type>(<scope>): <what changed>`; type ∈ `feat | fix | test | docs | refactor | chore`; mô tả tiếng Anh, mệnh lệnh, chữ thường, ≤ 72 ký tự, không dấu chấm cuối.
- `git add <file>` từng file; xem `git status` và `git diff --staged` trước khi commit.
- PR:

```markdown
## What
<module và thay đổi>
## Why
<task / issue, Closes #<số>>
## How verified
<lệnh + tóm tắt output thật>
## Risks / follow-up
<...>
```
