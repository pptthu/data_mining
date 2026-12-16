# Prompt mẫu cho từng bước (v1)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — tạo file
- **Status**: Review
- **Duyệt**: chưa
- **Purpose**: Prompt dán vào Claude Code cho từng bước của quy trình ở `rules/RULES_v1.md` §1. Mỗi prompt một việc.
- **Dựa trên**: `verify-first-workflow/references/prompts.md` (môn Deep Learning).
- **References**: [../rules/RULES_v1.md](../rules/RULES_v1.md), [../templates/](../templates/)

---

Công thức chung: **context rõ + phạm vi nhỏ + cách kiểm**.

## 1. Discussion (bước 2)
```
Đọc docs/plans/<mã>_<tên>_vN.md. Hỏi lại tối đa 5 câu về chỗ chưa rõ hoặc mâu thuẫn
(Input/Output, Success criteria, Đánh giá, phạm vi "Không làm"). Chưa viết thêm gì vào file.
```

## 2. Detail plan (bước 3)
```
Chi tiết hóa mục Detailed plan của docs/plans/<mã>_<tên>_vN.md theo ĐÚNG dàn ý.
Mỗi bước ghi: hàm/cell, chữ ký, tham số + lý do, file ra, cách kiểm (assert / lệnh).
Ý tự thêm đánh [đề xuất]; chỗ cần chọn đánh [cần chốt]. Chỉ dùng kỹ thuật trong slide môn học.
Đối chiếu với code hiện có ở src/; chỗ khác nhau thì liệt kê, không tự chọn.
```

## 3. Implement một bước (bước 5)
```
Bước <k> của docs/plans/<mã>_<tên>_vN.md: <tên bước>.
File: <path>. Input: <kiểu, cột>. Output: <kiểu, cột, file>. Chữ ký: <hàm(...) -> ...>.
Chỉ sửa file này. Mọi bước học tham số chỉ dùng train của fold. Không đọc tập test.
Viết lệnh smoke run, chạy và cho output thật. Giải thích 3–5 dòng tiếng Việt, rồi hỏi mình 1 câu why.
```

## 4. Review code
```
Review <file> theo desc docs/plans/<mã>_<tên>_vN.md.
Liệt kê theo mức độ (nghiêm trọng → nhỏ): bug, rò rỉ train/test (fit trên test, chuẩn hóa ngoài fold,
ngưỡng phân vị học trên toàn bộ dữ liệu), sai cột, seed, đường dẫn cứng, tên khó hiểu.
Mỗi ý: file:dòng, vì sao sai, cách kiểm. Không viết lại code. Bỏ qua style.
```
Việc quan trọng: dùng một phiên mới chưa thấy quá trình viết code để review.

## 5. Debug
```
Expected: <...>
Actual: <...>
Error (nguyên văn): <...>
Env: <python, pandas, scikit-learn, OS>
Code liên quan: <file:dòng>
Vừa thay đổi: <...>
Hỏi mình trước để tìm nguyên nhân; đưa 1–3 giả thuyết và cách thử từng cái. Chưa sửa code.
```

## 6. Audit (bước 8)
```
Audit <mã việc> theo docs/plans/<mã>_<tên>_vN.md.
Với từng dòng Success criteria và Đánh giá: tìm bằng chứng (file, run_id, dòng log, cell),
ghi ✔ / ✘ vào mục "Kết quả audit". Đối chiếu số trong báo cáo/slide với file kết quả normal run.
Không sửa code trong lượt này.
```

## 7. Bàn giao (khi dừng giữa chừng hoặc chuyển việc)
```
Viết docs/reviews/HANDOFF_<mã>_<YYYYMMDD>.md theo templates/HANDOFF_TEMPLATE_v1.md:
git status/nhánh/HEAD thật, lệnh test đã chạy + output, việc xong/dở, quyết định đã chốt,
chỗ đang chặn, lệnh để tiếp tục ngay.
```

## 8. Viết / cập nhật file md
```
Viết <path> theo khuôn <TÊN> trong docs/templates/ và header ở docs/rules/MD_CONVENTIONS_v1.md §1.
Đọc code/kết quả thật trước khi viết; số liệu chưa có thì ghi TBD + lệnh sinh số.
Giờ lấy bằng: python .claude/skills/verify-first-workflow/scripts/mdtool.py now
File rules/desc đã duyệt thì tạo _vN+1 (mdtool.py bump), không sửa đè.
```

## 9. Research có nguồn
```
Research <câu hỏi>. Ưu tiên slide môn học, rồi nguồn gốc (bài báo, tài liệu chính thức scikit-learn/mlxtend).
Mỗi khẳng định: [Slide ChX sN] / [Nguồn: tên, link, ngày tra] hoặc [cần nguồn].
Tách rõ điều nguồn nói / điều suy luận / điều đoán. Không tự đặt tên bài báo, tác giả, năm.
```

## 10. Phỏng vấn để viết desc khi chưa rõ ý
```
Mình phụ trách <mã việc> nhưng chưa nghĩ kỹ. Phỏng vấn mình từng câu một (tối đa 5–8 câu):
mục tiêu, tiêu chí "xong" đo được, phạm vi không làm, ràng buộc (thời gian, dữ liệu), người chấm.
Sau đó soạn khung desc theo templates/DESC_TEMPLATE_v1.md; phần [Người viết] để mình tự điền lại.
```
