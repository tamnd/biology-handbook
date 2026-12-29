---
title: Xin chào, tế bào qua các thang kích thước
source: content/F6-programming-for-biologists/01-hello-cell/06-hello-cell-across-scales.md
source_hash: "9a4f5150"
translator: agent:f6-ch01
reviewed_by: ""
---

Một chỗ sai ở một kí hiệu thì nhỏ. Nó gây được chuyện gì còn tuỳ nó đi xa đến đâu. Hãy theo một tên gene đi ra ngoài, từ nơi nó được gõ vào.

**Một ô của bảng.** Một người gõ SEPT1, hoặc mở một tệp có chứa nó. Bảng tính hiện 1-Sep và cất một con số chỉ ngày. Từ con số ấy, không ai nói chắc được trong ô từng là SEPT1 hay là một ngày thật.

**Một bảng.** Danh sách có hàng trăm tên, và hai ba tên nay đã là ngày tháng. Không ai đọc từng tên trong hàng trăm tên. Nhưng hãy sắp xếp cột, và các ngày tháng dồn về một đầu, nơi bạn nhìn thấy chúng. Các tác giả của nghiên cứu khuyên làm thế [@abeysooriya2021].

**Một bài báo.** Bảng đến tạp chí dưới dạng một tệp đi kèm. Người đọc đưa danh sách ấy vào phân tích tiếp theo, và gene kia vắng mặt mà không có thông báo nào.

**Một ngành.** Trong 11 117 bài báo có danh sách gene trong tệp bảng tính, 3 436 bài có lỗi như thế. Đó là 30,9 %, gần ba trong mỗi mười bài. @fig:f6-01-articles vẽ chúng thành các chấm. Hãy đọc câu ấy cẩn thận như Tập F4 đã dạy: con số đếm các bài báo có ít nhất một tên sai. Nó không nói rằng 30,9 % số tên bị sai, và nó không nói gì về những bài báo không có tệp như thế.

::: figure fig:f6-01-articles {fig=f6-01-articles width=0.95 alt="Một vùng gồm 111 chấm xếp thành hàng. Mỗi chấm ứng với khoảng 100 bài báo có kèm danh sách gene trong tệp bảng tính. 34 chấm đầu sẫm màu và mang nhãn ít nhất một tên gene bị đổi, 3 436 bài báo. 77 chấm còn lại nhạt màu và mang nhãn không thấy lỗi như thế, 7 681 bài báo."}
11 117 bài báo của nghiên cứu, mỗi chấm ứng với khoảng 100 bài. Ở 34 trong 111 chấm, ít nhất một tên gene đã thành ngày tháng hoặc thành số. Dữ liệu của Abeysooriya và các cộng sự [@abeysooriya2021].
:::

**Qua các năm.** Vấn đề này được mô tả từ năm 2004 [@zeeberg2004]. Năm 2016, một cuộc khảo sát tìm thấy nó trong khoảng một phần năm số bài báo có danh sách như thế [@ziemann2016]. Rồi những cái tên phải nhường. Uỷ ban đặt tên gene người đã đổi các kí hiệu hay biến thành ngày tháng: SEPT1 nay là *SEPTIN1*, và MARCH1 nay là *MARCHF1* [@bruford2020]. Bảng cũ và bài báo cũ vẫn giữ tên cũ, nên bạn sẽ gặp cả hai.

::: check chk:f6-01-what-is-counted
Một tờ báo viết: "Trong khoa học, cứ mười tên gene thì ba tên sai." Nghiên cứu đã đếm cái gì, và câu ấy sai ở đâu?
:::

Chiều ngược lại cũng đúng. Một thói quen tốt cũng đi xa. Chương trình bảy dòng và chương trình bảy nghìn dòng được đọc theo cùng một cách, từ trên xuống, hết chỉ dẫn này đến chỉ dẫn khác. Vòng đổi, dự đoán, chạy, so sánh thì như nhau cho cả hai. Khi một bảng có kèm một văn bản ghi các bước, người đọc của mười năm sau thấy được mỗi tên đã trải qua những gì, và có thể làm lại. Vì vậy các tác giả của nghiên cứu chuộng một phân tích viết thành chương trình hơn một phân tích làm tay trong bảng tính, và cũng vì vậy mà có tập sách này.
