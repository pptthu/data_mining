# Prompt mẫu cho từng cổng

Công thức chung: **context rõ + phạm vi nhỏ + cách kiểm**. Mỗi prompt một việc.
Khi người dùng dán một prompt ngắn kiểu "làm bước 3", AI tự áp khung tương ứng dưới đây.

## Mục lục
- [Discussion (cổng 2)](#discussion-cổng-2)
- [Detail plan (cổng 3)](#detail-plan-cổng-3)
- [Implement (cổng 5)](#implement-cổng-5)
- [Review code](#review-code)
- [Debug](#debug)
- [Audit (cổng 8)](#audit-cổng-8)
- [Handoff](#handoff)
- [Research có nguồn](#research-có-nguồn)
- [Viết / cập nhật file md](#viết--cập-nhật-file-md)
- [Interview để viết spec khi chưa rõ ý](#interview-để-viết-spec-khi-chưa-rõ-ý)

---

### Discussion (cổng 2)
```
Đọc <desc_vN.md>. Hỏi lại tối đa 5 câu về chỗ chưa rõ hoặc mâu thuẫn
(Input/Output, Success criteria, Đánh giá, phạm vi "Không làm").
Chưa viết thêm gì vào file.
```

### Detail plan (cổng 3)
```
Chi tiết hoá mục Detailed plan và Input/Output của <desc_vN.md> theo ĐÚNG dàn ý.
Mỗi bước ghi: hàm/cell, chữ ký, tham số + lý do, file ra, cách kiểm (assert / lệnh).
Gotcha phải có nguồn (file:dòng hoặc link). Ý tự thêm đánh [đề xuất]; chỗ cần chọn đánh [cần chốt].
Đối chiếu với code hiện có ở <file>; chỗ khác nhau thì liệt kê, không tự chọn.
```

### Implement (cổng 5)
```
Bước <k> của <desc_vN.md>: <tên bước>.
Module/file: <path>. Input: <type, shape>. Output: <type, shape, file>.
Interface: <chữ ký hàm>.
Chỉ sửa file này. Viết smoke-run command. Chạy và cho output thật.
Giải thích 3–5 dòng tiếng Việt, rồi hỏi mình 1 câu why.
```

### Review code
```
Review <file> theo interface trong <desc>.
Liệt kê theo mức độ (nghiêm trọng → nhỏ): bug, shape/dtype/device, data leakage,
thiếu bước (zero_grad, eval, no_grad, seed), đường dẫn cứng, tên khó hiểu.
Mỗi ý: file:dòng, vì sao sai, cách kiểm. Không viết lại code. Bỏ qua style.
```
Việc quan trọng: dùng một phiên / subagent mới chưa thấy quá trình viết code để review (không bị cuốn theo lập luận cũ).

### Debug
```
Expected: <...>
Actual: <...>
Error (nguyên văn): <...>
Env: <python, torch, OS, CPU/GPU>
Code liên quan: <đoạn hoặc file:dòng>
Vừa thay đổi: <...>
Hỏi mình trước để tìm nguyên nhân; đưa 1–3 giả thuyết và cách thử từng cái. Chưa sửa code.
```

### Audit (cổng 8)
```
Audit <phần> theo <desc_vN.md>.
Với từng dòng Success criteria và Đánh giá: tìm bằng chứng (file, run_id, dòng log, cell),
ghi ✔ / ✘ vào mục "Kết quả audit". Đối chiếu số trong slide/báo cáo với file kết quả normal run.
Không sửa code trong lượt này. ✘ nào thì nêu cách sửa hoặc để mình ghi lý do không sửa.
```

### Handoff
```
Viết docs/shared/HANDOFF_<chủ đề>.md theo khuôn HANDOFF:
git status/branch/HEAD thật, lệnh test đã chạy + output, việc xong/dở,
quyết định đã chốt, chỗ đang chặn, lệnh để tiếp tục ngay.
```

### Research có nguồn
```
Research <câu hỏi>. Ưu tiên nguồn gốc (paper, docs chính thức, model card, mã nguồn).
Mỗi khẳng định: [Nguồn: tên, link, ngày tra] hoặc ghi [cần nguồn].
Tách rõ điều nguồn nói / điều bạn suy luận / điều bạn đoán.
Không đặt tên bài báo, tác giả, năm khi không mở được nguồn.
```

### Viết / cập nhật file md
```
Viết <path> theo khuôn <TÊN> trong templates.md và header chuẩn (md-conventions.md §1).
Đọc code/kết quả thật trước khi viết; số liệu không có thì ghi TBD + lệnh sinh số.
Giờ lấy bằng `python scripts/mdtool.py now`.
File đã duyệt thì tạo _vN+1 (mdtool.py bump), không sửa đè.
```

### Interview để viết spec khi chưa rõ ý
```
Mình muốn <ý tưởng> nhưng chưa nghĩ kỹ. Phỏng vấn mình từng câu một (tối đa ~5–8 câu):
vấn đề/động lực, tiêu chí "xong" đo được, phạm vi ngoài, ràng buộc (compute, thời gian, dữ liệu),
người đọc/người chấm. Sau đó soạn desc_v1 theo khuôn DESC; phần [Người viết] để mình tự điền lại.
```
