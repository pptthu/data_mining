# Nguồn của từng quy tắc

Để kiểm chứng skill này lấy quy tắc từ đâu. "File người dùng" = trong thư mục `DL/` của người dùng (đọc ngày 2026-12-07).
Nguồn ngoài: mở và đọc ngày 2026-12-07.

| Quy tắc trong skill | Lấy từ |
|---|---|
| 6 nguyên tắc (hiểu bài toán, plan, small prompt, verify, AI untrusted, explain) | File người dùng: `Tài liệu/Lab 1 MD/vibe_coding_notes_2026-10-10.md` §2 (ghi chép buổi học) |
| Define → Design → … → Document; Describe → Generate → Review → Run → Explain → Record | `Tài liệu/Lab 1 MD/SKILL.md` (skill `dl-lab-workflow` cũ) |
| Desc → Discussion (≤ 5 câu) → Detail plan → Duyệt → small prompt → smoke → normal → audit; người viết dàn ý, AI chi tiết hoá | `Lab-DL/labs/lab1/docs/rules/RULES_v1.md`; `LLMs_DL/docs/rules/RULES_v3.md` §1, §3 |
| `[đề xuất]`, `[cần chốt]`, "Duyệt: tên, ngày", 4 cổng duyệt | `RULES_v1.md` §3; `RULES_v3.md` §3 |
| Success criteria 3 tầng; Goals là kết quả kiểm được; "Không làm" | `Lab-DL/labs/lab1/docs/templates/DESC_TEMPLATE_v3.md` |
| Đánh giá viết trước khi chạy; số chỉ lấy từ normal run kèm run_id | `RULES_v3.md` §2.4, §2.5 |
| Log 3 phần, thư mục `<YYYYMMDD_HHMMSS>_<mode>`, không ghi đè | `LLMs_DL/docs/templates/RUN_LOG_TEMPLATE_v3.md` §1, §5 |
| Version `_vN`, bản cũ giữ nguyên, "Thay đổi so với" | `RULES_v1.md` §1.5; `RULES_v3.md` §1.2; header của `DESC_TEMPLATE_v2.md` |
| Header Created / Last Updated ISO-8601 +07:00 | `M/.../docs/shared/MD_CREATION_GUIDE.md`; `LSTM_PJ/docs/MD_PROMPTS.md` §0 |
| Single-variable experiment, Changed / Held constant, cột Δ, TOC | `MD_CREATION_GUIDE.md` (Conventions); `LSTM_PJ/docs/experiments/EXPERIMENT_TEMPLATE.md` |
| 3 seed, mean ± std; test set dùng một lần | `LSTM_PJ/docs/MD_PROMPTS.md` §0 |
| Debug 6 thứ | `vibe_coding_notes_2026-10-10.md` §6 |
| Handoff | `M/.../docs/shared/HANDOFF_TEMPLATE.md` |
| Audit trước khi đánh dấu Done; ghi lý do "won't fix" | `M/.../docs/shared/HOW_TO_SETUP_AI_AGENT.md` Step 10 |
| Commit `<type>(<scope>): ...`, add từng file | `Lab-DL/CONTRIBUTING.md` |
| Ký hiệu bằng chứng `file:dòng`, [Nguồn], [Tự tính], [Đoán] | `Discussion/present/gop_y_repo_LLMs_DL_cho_Toan.md` (header) |
| AI_usage 7 mục | `vibe_coding_notes_2026-10-10.md` §9; `LLMs_DL/AI_usage.md` |
| Trực giác → công thức → ví dụ số; trích nguyên văn trước khi phân tích; không khen xã giao | Preferences người dùng đặt cho Claude |

## Nguồn ngoài

| Ý | Nguồn |
|---|---|
| SKILL.md: `name` ≤ 64 ký tự, chữ thường/số/gạch nối; description ngôi thứ 3, nói cả "làm gì" và "khi nào dùng"; thân < 500 dòng; reference chỉ sâu 1 cấp; file > 100 dòng có mục lục; tránh hướng dẫn phụ thuộc ngày; dùng một thuật ngữ cho một khái niệm | Anthropic, *Skill authoring best practices*, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices |
| Progressive disclosure: metadata luôn nạp, thân SKILL.md nạp khi kích hoạt, file phụ nạp khi cần | Anthropic Engineering, *Equipping agents for the real world with Agent Skills*, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills |
| Cho agent một check pass/fail để tự kiểm; đòi bằng chứng (lệnh + output) thay vì lời "done"; CLAUDE.md ngắn, chỉ ghi điều không đọc được từ repo; quy tắc không có ngoại lệ nên đưa vào hook; reviewer phiên mới, "skip style"; sau 2 lần sửa không được thì `/clear` và viết prompt tốt hơn; interview để viết SPEC | Claude Code docs, *Best practices*, https://code.claude.com/docs/en/best-practices |
| Spec → plan → tasks; mỗi task implement và test độc lập được | GitHub Blog, *Spec-driven development with AI* (Spec Kit), https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/ |
| AGENTS.md: file Markdown "README cho agent", không có schema bắt buộc | https://agents.md/ |
| Trường `created` không đổi, `updated` đổi mỗi lần sửa | Quy ước frontmatter phổ biến, ví dụ plugin Obsidian *Frontmatter Timestamps* (community.obsidian.md). Đây là quy ước cộng đồng, không phải chuẩn chính thức |

## Điểm skill này cố ý khác file cũ
- Thêm **phân cỡ S/M/L** (§1 SKILL.md): file cũ bắt mọi việc qua đủ cổng, quá nặng cho sửa nhỏ. [Suy luận từ việc đọc các plan/progress cũ]
- **Một khuôn header** thay cho 3 kiểu đang tồn tại (5 trường Motivation…; bảng Field/Value; dòng "Tác giả | Tạo | Cập nhật").
- `MD_CREATION_GUIDE.md` ghi "Date format YYYY-MM-DD" nhưng header lại dùng ISO datetime: skill tách rõ khi nào dùng loại nào (md-conventions §2).
- Bỏ phần "Project context" gắn cứng Lab 1 trong skill cũ: thông tin dự án để ở `project_description.md` / `AGENTS.md` của từng repo.
