# Bản đăng ký đề tài (nguồn sự thật)

- **Created**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ)
- **Last Updated**: 2026-12-16T10:51:47+07:00 (Thư, AI hỗ trợ) — chép từ bản đăng ký v2 (đã cập nhật theo góp ý của thầy ngày 2026-12-12)
- **Status**: Done
- **Purpose**: Bản chép bản đăng ký đề tài 10 mục. **Không tự đổi nội dung §1–§10**; khi bản đăng ký nộp thầy thay đổi thì chép lại đúng nội dung mới, rồi rà `TASKS.md`, `rules/` cho khớp.
- **References**: [TASKS.md](TASKS.md), [REPORT_CHECKLIST.md](REPORT_CHECKLIST.md)

> Ghi chú:
> - Bản trong repo chỉ ghi tên thành viên, bỏ họ và MSSV.
> - **Phân công thực tế** đã điều chỉnh sau khi nộp: phân cụm chuyển sang Toàn; pipeline, file chia dữ liệu và phần tái lập từ ảnh chuyển sang Tiền; Thư chỉ quản lý, review, báo cáo. Xem [TASKS.md](TASKS.md). Mục 10 bên dưới giữ nguyên như bản đã nộp.

Môn Khai thác dữ liệu · Nhóm 3 thành viên: Thư (trưởng nhóm), Toàn, Tiền.

---

## 1. Tên đề tài

**Khai thác dữ liệu hình thái hạt để phân loại 7 giống đậu khô với ít đặc trưng và quy tắc giải thích được, trên bộ dữ liệu Dry Bean (UCI)**

- Công nghệ/hành động: phân lớp, chọn đặc trưng, phân cụm, khai phá luật kết hợp.
- Bài toán: nhận diện giống đậu từ 16 số đo hình dạng hạt.
- Phạm vi: 13.611 hạt (13.543 hạt sau khi loại dòng trùng), 7 giống đậu khô đã đăng ký tại Thổ Nhĩ Kỳ; dữ liệu dạng bảng, không xử lý ảnh gốc.

## 2. Hướng chính

**AI dự đoán**, định vị là **prototype hỗ trợ phân loại và ra quyết định** cho khâu kiểm tra chất lượng (QC).

Mô hình dự đoán giống đậu từ số đo hạt và trả về độ tin cậy kèm luật giải thích; những hạt có độ tin cậy thấp được chuyển cho nhân viên QC kiểm tra. Đề tài không nhằm xây dựng hệ thống tự động hóa dây chuyền phân loại.

## 3. Người sử dụng và vấn đề

**Người sử dụng:** cơ sở sản xuất, kinh doanh hạt giống và bộ phận kiểm tra chất lượng (QC) hạt đậu.

**Khó khăn hiện tại:**

- Hạt đậu thu mua thường lẫn nhiều giống, trong khi hạt giống cần đồng nhất để được chứng nhận và cho năng suất ổn định.
- Phân loại thủ công bằng mắt chậm, tốn công và phụ thuộc kinh nghiệm người làm.
- Một số giống có hình dạng rất giống nhau nên dễ nhầm lẫn.
- Nhiều đặc trưng hình dạng tương quan rất cao với nhau (ví dụ Area, ConvexArea, EquivDiameter), khiến mô hình dùng đủ đặc trưng khó diễn giải; mô hình kiểu "hộp đen" thì khó được nhân viên QC tin dùng.

## 4. Mục tiêu

Nhóm trả lời câu hỏi: có thể phân loại chính xác 7 giống đậu chỉ với ít đặc trưng và giải thích được bằng quy tắc dễ hiểu không?

| Đầu ra | Chỉ số đo | Mục tiêu dự kiến |
| --- | --- | --- |
| Mô hình phân lớp tốt nhất (đủ 16 đặc trưng) | Macro-F1 (chỉ số chính), Accuracy; chọn mô hình bằng stratified 10-fold CV trên 80% train, báo cáo trên test đúng 1 lần | Vượt cả baseline đoán giống phổ biến nhất và Decision Tree mặc định; Macro-F1 trên test ≥ 0,90 |
| Thí nghiệm đối chiếu với bài báo gốc | Accuracy, Macro-F1 của SVM, 10-fold CV trên toàn bộ dữ liệu đã loại trùng | Báo cáo tách riêng. 93,13% Accuracy của bài gốc chỉ là mốc tham khảo, đối chiếu gần đúng do khác bước tiền xử lý |
| Mô hình rút gọn đặc trưng | Macro-F1 (CV) theo số đặc trưng (16 / 10 / 5 / 3), cùng một thuật toán | Dùng tối đa 5 đặc trưng, Macro-F1 (CV) giảm không quá 0,02 so với bản đủ 16 đặc trưng; sau đó đánh giá 1 lần trên test |
| Bộ luật nhận diện giống | Support (tính trong từng giống), confidence trên train và test, lift, Kulczynski + IR | Mỗi giống có ít nhất 1 luật dạng {khoảng giá trị đặc trưng} → giống với support ≥ 5%, confidence ≥ 0,8 trên train và ≥ 0,7 trên test. Giống không đạt được báo cáo riêng kèm phân tích nguyên nhân |
| Bộ phân lớp dựa trên luật kết hợp (associative classification) | Macro-F1 trên test, số luật, độ dài luật trung bình; so với Decision Tree có số lá tương đương số luật | Lượng hóa được chênh lệch Macro-F1 giữa bộ luật và Decision Tree ở cùng mức phức tạp; so sánh 2 cách dự đoán (luật đầu tiên khớp và bỏ phiếu đa số) |
| Phân tích phân cụm | SSE (phương pháp elbow) và Silhouette để chọn số cụm; Entropy, Purity so với nhãn (tính sau khi đã chốt cụm) | Chỉ ra các giống tách biệt rõ và các cặp giống bị gộp chung cụm; đối chiếu với các cặp hay nhầm trong confusion matrix |

Các ngưỡng trên là mục tiêu dự kiến, sẽ được xác nhận hoặc điều chỉnh sau khi chạy thực nghiệm. Ngưỡng Macro-F1 ≥ 0,90 được đặt thấp hơn mốc 93,13% Accuracy của bài gốc vì khác chỉ số và giao thức đánh giá.

## 5. Dữ liệu

| Mục | Nội dung |
| --- | --- |
| Nguồn | [UCI Machine Learning Repository – Dry Bean Dataset (ID 602)](https://archive.ics.uci.edu/dataset/602/dry+bean+dataset), DOI 10.24432/C50S4B; bộ dữ liệu của bài báo Koklu & Ozkan (2020) |
| Cách tạo | Chụp ảnh từng hạt bằng camera độ phân giải cao, phân đoạn ảnh rồi trích đặc trưng |
| Quy mô | 13.611 dòng (mỗi dòng là một hạt), 16 đặc trưng số + 1 cột nhãn; không có giá trị thiếu. Có 68 cặp dòng trùng hoàn toàn trên cả 17 cột (136 dòng, đều thuộc HOROZ; không có cặp nào trùng đặc trưng mà khác nhãn). Nhóm giữ một bản mỗi cặp, loại 68 dòng trước khi chia dữ liệu, còn 13.543 dòng (HOROZ còn 1.860) |
| Trường dữ liệu | 12 đặc trưng kích thước: Area, Perimeter, MajorAxisLength, MinorAxisLength, AspectRation, Eccentricity, ConvexArea, EquivDiameter, Extent, Solidity, roundness, Compactness. 4 đặc trưng dạng hình: ShapeFactor1–4. Giữ nguyên tên cột gốc khi đọc |
| Nhãn | Class, 7 giống (số liệu gốc): DERMASON 3.546, SIRA 2.636, SEKER 2.027, HOROZ 1.928, CALI 1.630, BARBUNYA 1.322, BOMBAY 522 (mất cân bằng lớp) |
| Quyền sử dụng | Giấy phép CC BY 4.0: được dùng và chỉnh sửa cho mọi mục đích, với điều kiện ghi nguồn |
| Lưu ý chất lượng dữ liệu (nhóm đã kiểm tra trên file) | 10 trong 16 đặc trưng là hàm chính xác của 6 số đo gốc (Area, Perimeter, MajorAxisLength, MinorAxisLength, ConvexArea, Extent), ví dụ AspectRation = MajorAxisLength/MinorAxisLength, Solidity = Area/ConvexArea, ShapeFactor3 = Compactness². ShapeFactor2 trong dữ liệu bằng Area/MajorAxisLength³, cần đối chiếu với công thức trong bài báo gốc. Các đặc trưng kích thước có đơn vị pixel nên phụ thuộc điều kiện chụp |
| Phương án thay thế | Bộ Wine Quality – White (4.898 dòng) hoặc Abalone (4.177 dòng), đều từ UCI và có sẵn trong tài liệu môn học |

## 6. Phạm vi

**Phần bắt buộc** :

1. Khám phá và tiền xử lý dữ liệu: loại dòng trùng trước khi chia; phát hiện ngoại lai theo IQR (chỉ để phát hiện, so sánh kết quả khi giữ và khi xử lý); phân tích tương quan; chuẩn hóa. Ngưỡng IQR và tham số chuẩn hóa chỉ học trên phần train của từng fold. Chia dữ liệu một lần, lưu thành một file dùng chung cho mọi thí nghiệm.
2. Phân lớp: so sánh các thuật toán, so sánh có và không có trọng số lớp.
3. Chọn đặc trưng: tìm bộ đặc trưng nhỏ nhất vẫn giữ được hiệu năng.
4. Phân cụm: kiểm tra dữ liệu có tự tách thành các giống khi không dùng nhãn không; phát hiện hạt bất thường.
5. Luật kết hợp và phân lớp dựa trên luật: rời rạc hóa đặc trưng, khai phá luật dạng {đặc điểm hình dạng} → giống, xếp hạng và tỉa luật để tạo bộ phân lớp, kiểm tra trên test, so sánh với Decision Tree.

**Phần mở rộng** (chỉ làm nếu phần bắt buộc xong trước ngày 12, ưu tiên theo thứ tự dưới đây):

- Tái lập bước trích đặc trưng từ ảnh trên một vài ảnh hạt đậu do nhóm tự chụp: tách hạt khỏi nền, tính 6 số đo gốc và 10 đặc trưng còn lại theo công thức, minh họa trực quan; so sánh các đặc trưng không có đơn vị với bộ dữ liệu.
- Demo Streamlit: nhập số đo hạt, trả về giống dự đoán, độ tin cậy và luật giải thích.
- Cơ chế từ chối: hạt có độ tin cậy thấp (xác suất dự đoán dưới một ngưỡng chọn bằng CV) được chuyển sang kiểm tra thủ công.

**Ngoài phạm vi:** xây dựng hệ thống xử lý ảnh hoàn chỉnh (phần mở rộng chỉ tái lập trên vài ảnh minh họa), huấn luyện CNN, triển khai lên hệ thống thật.

## 7. Phương pháp

**Baseline:** mô hình luôn đoán giống phổ biến nhất (DummyClassifier) và Decision Tree với tham số mặc định, trên đủ 16 đặc trưng. Mốc tham khảo bên ngoài là 93,13% Accuracy của SVM trong bài báo gốc (10-fold CV trên toàn bộ dữ liệu); SVM chỉ được nhóm chạy lại để đối chiếu với mốc này, không nằm trong nhóm mô hình chính.

Các kỹ thuật chính đều bám theo nội dung bài giảng: tiền xử lý (chương 2–3), phân lớp (chương 4), phân cụm (chương 5), khai phá mẫu và luật kết hợp (chương 6).

**Giải pháp dự kiến:**

| Bước | Kỹ thuật |
| --- | --- |
| Tiền xử lý | Loại dòng trùng, IQR theo phương pháp tứ phân vị (phát hiện ngoại lai), hệ số tương quan, chuẩn hóa z-score; mọi bước có học tham số đều đặt trong Pipeline |
| Phân lớp | Decision Tree, Naive Bayes, kNN, Random Forest, XGBoost; tinh chỉnh siêu tham số bằng GridSearchCV với lưới nhỏ; xử lý mất cân bằng lớp bằng điều chỉnh trọng số lớp (class weight; kNN dùng kNN có trọng số theo khoảng cách), so sánh có và không có trọng số |
| Chọn đặc trưng | Loại bớt các đặc trưng tương quan rất cao với nhau (hệ số tương quan), xếp hạng đặc trưng còn lại theo Information Gain, rồi đánh giá các tập top-k (16 / 10 / 5 / 3 đặc trưng) bằng CV. Mọi bước thực hiện bên trong từng fold để tránh rò rỉ dữ liệu |
| Phân cụm | K-means, Hierarchical (agglomerative, chạy trên mẫu phân tầng khoảng 3.000 điểm để giới hạn bộ nhớ), DBSCAN (Eps chọn theo đồ thị khoảng cách đến láng giềng thứ k) trên dữ liệu đã chuẩn hóa, không dùng cột Class. Chọn số cụm bằng SSE (elbow) và Silhouette; Entropy và Purity chỉ dùng để so với nhãn sau khi chốt cụm; PCA chỉ để vẽ. Điểm nhiễu của DBSCAN được xem là "điểm ngoại lai ứng viên" |
| Luật kết hợp | Rời rạc hóa theo phân vị (thử 3 và 5 bin; ngưỡng phân vị học trên train), chạy Apriori riêng trên dữ liệu của từng giống để tìm các tổ hợp đặc trưng phổ biến, rồi tạo luật {tổ hợp} → giống và tính confidence trên toàn bộ train; khai phá trên train, kiểm tra trên test; đánh giá bằng support, confidence, lift và Kulczynski + IR |
| Phân lớp dựa trên luật (theo khung CBA) | Dùng support tối thiểu riêng cho từng giống để không bỏ sót luật của giống ít mẫu; xếp hạng luật theo confidence, rồi support, rồi ưu tiên luật ngắn; tỉa luật bằng database coverage (chỉ giữ luật phân loại đúng ít nhất một mẫu train chưa được luật nào phủ), loại luật có lift < 1; giống mặc định là giống đa số trong phần mẫu còn lại. Dự đoán bằng luật đầu tiên khớp, so sánh với bỏ phiếu đa số giữa các luật khớp |
| Tái lập trích đặc trưng (mở rộng) | Ngưỡng Otsu để tách hạt khỏi nền, tìm từng vùng hạt, đo các số đo gốc bằng regionprops (trục lớn/nhỏ của ellipse cùng moment), tính các đặc trưng còn lại theo công thức |

Công cụ: Python 3.11, pandas, scikit-learn, xgboost, mlxtend, matplotlib/seaborn; scikit-image và streamlit cho phần mở rộng.

## 8. Sản phẩm

- **Ứng dụng:** demo Streamlit chạy trên máy cá nhân (phần mở rộng): nhập số đo hạt, trả về giống dự đoán, độ tin cậy và luật giải thích.
- **Mô hình/API:** mô hình tốt nhất (đủ 16 đặc trưng) và mô hình rút gọn, lưu dạng file `.joblib`; hàm Python `predict` dùng chung cho notebook và demo (không xây dựng REST API).
- **Dữ liệu mẫu:** link nguồn UCI, script tải dữ liệu, file chia dữ liệu cố định, mẫu nhỏ để chạy thử; phần mở rộng: vài ảnh hạt đậu tự chụp kèm bảng đặc trưng tái lập.
- **Tài liệu:** repo GitHub (pipeline tiền xử lý dùng chung, notebook cho từng phần, unit test, file cấu hình), báo cáo, slide thuyết trình, README hướng dẫn chạy, nhật ký sử dụng AI.

## 9. Đánh giá

**Cách chia dữ liệu:** sau khi loại dòng trùng, chia phân tầng theo giống, 80% train/validation và 20% test, cố định random seed. Chọn mô hình và chọn đặc trưng bằng stratified 10-fold CV trên phần 80%. Kết quả CV báo cáo dạng trung bình ± độ lệch chuẩn qua 10 fold. Tập test chỉ dùng một lần để báo cáo kết quả cuối cùng. Thí nghiệm đối chiếu với bài báo gốc (SVM, 10-fold CV trên toàn bộ dữ liệu đã loại trùng) chạy riêng và báo cáo tách khỏi kết quả chính.

**Chỉ số:**

| Phần | Chỉ số |
| --- | --- |
| Phân lớp | Macro-F1, Accuracy, Precision/Recall/F1 từng giống, confusion matrix |
| Chọn đặc trưng | Macro-F1 (CV) theo số đặc trưng (16 / 10 / 5 / 3); các đặc trưng được chọn ở từng fold |
| Phân cụm | SSE, Silhouette (chọn số cụm); Entropy và Purity so với nhãn thật (chỉ tính sau khi chốt cụm) |
| Luật kết hợp | Support, confidence (train và test), lift, Kulczynski + Imbalance Ratio |
| Phân lớp dựa trên luật | Macro-F1 trên test, số luật, độ dài luật trung bình, tỉ lệ mẫu test phải dùng giống mặc định |

**Bộ tình huống kiểm tra:**

- Các cặp giống dễ nhầm (xác định từ confusion matrix): phân tích lỗi và đặc trưng gây nhầm; đối chiếu với các cặp giống bị gộp chung cụm.
- Lớp thiểu số BOMBAY (522 mẫu): kiểm tra Recall riêng.
- Hạt ngoại lai do IQR hoặc DBSCAN phát hiện: so sánh kết quả khi giữ và khi xử lý.
- Giống không có luật đạt ngưỡng: báo cáo riêng, phân tích nguyên nhân (ví dụ do cách chia bin hoặc giống chồng lấn với giống khác).
- Phân lớp dựa trên luật: so sánh luật đầu tiên khớp với bỏ phiếu đa số; so sánh với Decision Tree có số lá tương đương số luật.
- Đặc trưng dư thừa: kiểm tra các đặc trưng là hàm của nhau và ảnh hưởng của chúng đến bước chọn đặc trưng và luật kết hợp.
- Không so sánh trực tiếp với bài báo gốc vì khác giao thức (bài gốc: 10-fold CV trên toàn bộ dữ liệu, đo Accuracy; nhóm: chia 80/20, test một lần, đo Macro-F1). Đối chiếu qua thí nghiệm riêng nêu ở trên.

## 10. Kế hoạch và rủi ro

**Phân công** (mỗi người trung bình 2–4 giờ/ngày, tối đa 15 ngày, tức khoảng 30–60 giờ/người). Trưởng nhóm tập trung quản lý, review và nắm tổng quan; phần lập trình chính do hai thành viên còn lại đảm nhận.

| Thành viên | Phụ trách | Khối lượng (ước tính, nhóm xác nhận lại) |
| --- | --- | --- |
| Thư (trưởng nhóm) | Lập kế hoạch, theo dõi tiến độ, chủ trì các buổi họp kiểm tra; duyệt pipeline và file chia dữ liệu trước khi cả nhóm dùng; review kết quả và notebook của từng phần; phân tích chất lượng dữ liệu (đặc trưng dư thừa, dòng trùng, đơn vị đo); viết khung báo cáo, phần mở đầu, dữ liệu và kết luận; ghép báo cáo và slide | ~17 giờ |
| Toàn | Pipeline tiền xử lý dùng chung, file chia dữ liệu, unit test cho bước chia dữ liệu và chống rò rỉ; phân lớp + chọn đặc trưng; thí nghiệm đối chiếu bài gốc; viết phần của mình. Mở rộng: tái lập trích đặc trưng từ ảnh | ~30 giờ (+ ~9 giờ phần mở rộng) |
| Tiền | Phân cụm; luật kết hợp và bộ phân lớp dựa trên luật; so sánh với Decision Tree; viết phần của mình | ~30 giờ |

**Mốc hoàn thành** (tính theo ngày từ khi đề tài được duyệt, tổng cộng 15 ngày):

| Mốc | Nội dung | Phụ thuộc |
| --- | --- | --- |
| Ngày 1–3 | Toàn: khám phá dữ liệu, loại trùng, pipeline tiền xử lý, file chia dữ liệu và unit test. Tiền: đọc tài liệu tổng quan về phân lớp dựa trên luật, viết sẵn khung code rời rạc hóa và Apriori. Thư: phân tích chất lượng dữ liệu, khung báo cáo. Cuối ngày 3, Thư duyệt pipeline và file chia dữ liệu | Không |
| Ngày 4–10 | Chạy song song: phân lớp và chọn đặc trưng (Toàn); phân cụm, luật kết hợp và bộ phân lớp dựa trên luật (Tiền). Ngày 7 Thư chủ trì họp kiểm tra tiến độ và review kết quả giữa kỳ. Thư viết phần dữ liệu và phương pháp của báo cáo | Mốc ngày 1–3 |
| Ngày 11–12 | Chốt mô hình, bộ đặc trưng và bộ luật; đánh giá trên test đúng 1 lần; chạy thí nghiệm đối chiếu bài gốc; Thư review và tổng hợp kết quả. Nếu đúng tiến độ, Toàn bắt đầu phần tái lập từ ảnh | Mốc ngày 4–10 |
| Ngày 13–14 | Toàn và Tiền viết phần kết quả của mình; Thư ghép và hoàn thiện báo cáo, slide | Mốc ngày 11–12 |
| Ngày 15 | Dự phòng, tập thuyết trình, chuẩn bị vấn đáp | Mốc ngày 13–14 |

**Rủi ro và cách xử lý:**

| Rủi ro | Cách xử lý |
| --- | --- |
| Dữ liệu đã được nghiên cứu, dễ trùng lặp | Không dừng ở so sánh độ chính xác; trọng tâm là rút gọn đặc trưng và luật giải thích |
| Rò rỉ dữ liệu khi chuẩn hóa, xử lý ngoại lai, rời rạc hóa hoặc chọn đặc trưng | Mọi bước đặt trong Pipeline, chỉ học trên train của từng fold |
| Mỗi thành viên tiền xử lý một kiểu | Một pipeline và một file chia dữ liệu chung, có unit test |
| Luật kết hợp ra quá nhiều hoặc vô nghĩa do cách rời rạc hóa | So sánh 2 cách chia bin (3 và 5 bin), lọc theo lift và Kulczynski |
| Thiếu thời gian (mỗi người chỉ 2–4 giờ/ngày, tối đa 15 ngày) | Phần mở rộng chỉ làm khi phần bắt buộc xong trước ngày 12; cắt theo thứ tự: demo Streamlit và cơ chế từ chối, rồi đến phần tái lập từ ảnh. Họp kiểm tra ngày 7: nếu phần luật kết hợp chưa khai phá xong trên train, chỉ giữ cách dự đoán bằng luật đầu tiên khớp; nếu phân lớp trễ, thu nhỏ lưới tinh chỉnh siêu tham số |
| Trưởng nhóm ít trực tiếp viết code nên khó nắm chi tiết kỹ thuật | Mọi kết quả phải qua Thư review trước khi đưa vào báo cáo; mỗi thành viên ghi tóm tắt ngắn kết quả và quyết định sau mỗi mốc |

## Tài liệu tham khảo

1. Koklu, M., & Ozkan, I. A. (2020). Multiclass classification of dry beans using computer vision and machine learning techniques. *Computers and Electronics in Agriculture*, 174, 105507. [DOI 10.1016/j.compag.2020.105507](https://doi.org/10.1016/j.compag.2020.105507) (tạp chí có bình duyệt).
2. Koklu, M., & Ozkan, I. A. (2020). Dry Bean \[Dataset\]. UCI Machine Learning Repository. [DOI 10.24432/C50S4B](https://doi.org/10.24432/C50S4B). Giấy phép CC BY 4.0.
3. Lee, C.-Y., Wang, W., & Huang, J.-Q. (2024). Clustering and classification for dry bean feature imbalanced data. *Scientific Reports*. [DOI 10.1038/s41598-024-82253-6](https://doi.org/10.1038/s41598-024-82253-6) (kết hợp K-means và Decision Tree để sinh luật quyết định trên bộ Dry Bean).
4. Geng, X., Yang, Z., Jiao, L., Zhou, Z.-J., & Ma, Z. (2025). Association rule-based classification: A comprehensive review of methodologies and applications. *Expert Systems With Applications*, 280, 127454. [DOI 10.1016/j.eswa.2025.127454](https://doi.org/10.1016/j.eswa.2025.127454) (tài liệu tổng quan thầy gửi).
5. Liu, B., Hsu, W., & Ma, Y. (1998). Integrating classification and association rule mining. In *Proceedings of the Fourth International Conference on Knowledge Discovery and Data Mining* (pp. 80–86). (thuật toán CBA).
6. Liu, B., Ma, Y., & Wong, C. K. (2000). Improving an association rule based classifier. In *Proceedings of the European Conference on Principles of Data Mining and Knowledge Discovery* (pp. 504–509). Springer. (support tối thiểu riêng cho từng lớp).
