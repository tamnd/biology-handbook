---
title: Trình tự
source: content/F6-programming-for-biologists/08-sequences/index.md
source_hash: "7f1bec95"
translator: agent:f6-ch08
reviewed_by: ""
---

::: figure fig:f6-08-opening-plate {fig=f6-08-opening-plate width=1 alt="Một hạt phage lambda đứng trên thành của một vi khuẩn. Cái đầu được cắt mở để thấy DNA cuộn bên trong, và dưới nó là một cái đuôi dài, mảnh. Một sợi DNA đi từ cái đầu sang bên phải, và ở đó nó trở thành một tờ giấy với những hàng chữ cái A, C, G và T, đứng đầu là từ lambda."}
Một virus và văn bản của nó. Viết ra thành chữ cái, DNA trong đầu của phage lambda là một tệp mà bạn có thể đọc bằng một chương trình ngắn. Các chữ cái trên tờ giấy là những chữ đầu tiên của tệp thật.
:::

Trong một giọt nước bẩn, một hạt có cái đầu trông tròn tròn và cái đuôi dài, mảnh chạm vào thành của một vi khuẩn, như trong @fig:f6-08-opening-plate. Đầu mút của đuôi bám vào một protein trên thành, và sợi dây được nén trong đầu trượt vào trong tế bào. Vi khuẩn ấy là *Escherichia coli*, còn hạt kia là *Escherichia phage lambda*, một virus của vi khuẩn. Về sau tế bào có thể vỡ ra, và các hạt mới thoát ra ngoài.

Thứ đã đi vào là một phân tử DNA dài. Năm 1982, Frederick Sanger và các cộng sự công bố thứ tự của cả 48 502 đơn vị cấu tạo của nó [@sanger1982]. Viết bằng bốn chữ cái, cả con virus nằm gọn trong một tệp nhỏ hơn một bức ảnh trên điện thoại của bạn.

Tệp hiện ra `GGGCGGCGACCTCGCGGG` và cứ thế kéo dài 809 dòng. Không có gì trên đó nói một gene bắt đầu ở đâu. Đâu đó trong ấy là bản kế hoạch của đầu mút của đuôi. Một chương trình do chính bạn viết có tìm ra nó được không?

## Mục tiêu

Sau chương này bạn có thể:

- đọc một tệp ở định dạng FASTA thành một văn bản, và kiểm tra rằng bạn có đủ mọi chữ cái và không có gì khác;
- đếm các chữ cái của một hệ gene theo từng cửa sổ, và nói các số đếm cho thấy điều gì;
- viết mạch kia của một đoạn DNA bằng một chương trình, và kiểm thử chương trình theo hai cách khác nhau;
- cắt một trình tự thành các nhóm ba chữ trong từng khung đọc, và chuyển các nhóm thành các chữ cái của một protein;
- tìm các khung đọc mở của một hệ gene, và nói khung nào có thể có mặt ở đó do ngẫu nhiên;
- giải thích vì sao một khung đọc mở dài là một phỏng đoán tốt mà chưa phải là một gene.

## Bạn đã sẵn sàng chưa?

Bạn không cần biết gì về DNA. Đáp án cho các câu hỏi này ở phần đầu của lời giải.

::: check chk:f6-08-ready
1. Ô `s` chứa văn bản `"PETAL"`. `s[0]` là gì, và `s[1:3]` là gì? (Chương 3 và 5.)
2. Map `count` không có mục nào cho từ `"owl"`. Bạn nhận được gì từ `n, ok := count["owl"]`? (Chương 5.)
3. Một hàm trả về một giá trị lỗi. Chương trình phải làm gì trước khi dùng kết quả còn lại? (Chương 4.)
4. Một bài kiểm thử với đáp án biết trước so sánh cái gì? (Chương 6.)
5. Bạn xáo trộn các nhãn của một thí nghiệm một nghìn lần và mỗi lần tính lại hiệu số. Các hiệu số ấy cho thấy điều gì? (Tập F4, Chương 9.)
:::

## Bản đồ của chương

@fig:f6-08-chapter-map cho thấy đường đi, từ tệp đến một danh sách những chỗ có thể là gene.

::: figure fig:f6-08-chapter-map {fig=f6-08-chapter-map width=1 alt="Một con đường uốn khúc với sáu trạm có đánh số và một hình nhỏ ở mỗi trạm: một tệp, một hàng cột, hai hàng chữ cái với hai mũi tên ngược chiều nhau, các chữ cái dưới ba dấu ngoặc, một đường kẻ với các thanh có màu, và một con xúc xắc."}
Sáu trạm, mỗi trạm cho một trong sáu mục tiếp theo.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Bạn xáo trộn cả 48 502 chữ cái của virus, để không còn thông điệp nào. Chương trình có còn tìm thấy thứ gì trông giống một gene không?
2. Một chương trình viết ra mạch kia vượt qua bài kiểm thử này: khi dùng nó hai lần, mạch ban đầu trở lại. Chương trình ấy có còn sai được không?
