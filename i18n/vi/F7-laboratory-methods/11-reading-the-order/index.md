---
title: Đọc trình tự DNA
source: content/F7-laboratory-methods/11-reading-the-order/index.md
source_hash: "e25fa00e"
translator: agent:f7-ch11
reviewed_by: ""
---

::: figure fig:f7-11-opening-plate {fig=f7-11-opening-plate width=1 alt="Năm hàng, mỗi hàng ba mươi chữ, tất cả là A, C, G hay T, trừ một chỗ: ở hàng cuối, đoạn đọc 12 935, chữ của vòng 123 là N. Bên dưới, bảy chữ của hàng ấy được vẽ to, T, T, N, A, A, G, A. Dưới mỗi chữ có một kí hiệu, chữ I hoa dưới sáu chữ đã biết và dấu thăng dưới chữ N."}
Năm hàng từ một tệp đoạn đọc thô của nấm men bánh mì [@enaf7ch11]. Mỗi hàng là một mảnh DNA. Các hàng dài 151 chữ, và bạn thấy các chữ từ 106 đến 135. Kí hiệu dưới mỗi chữ cho biết máy chắc đến đâu: I nghĩa là chắc, còn dấu thăng nghĩa là máy không biết.
:::

Một phòng thí nghiệm ở Bỉ cho DNA của nấm men bánh mì vào một cái máy. Máy viết ra một tệp, và tệp ấy nay mở cho mọi người [@enaf7ch11]. Nó có 17 756 670 hàng. Mỗi hàng có 151 chữ, và chỉ có thế: A, C, G và T, không dấu cách, không dấu phẩy, không tiêu đề. Một hệ gene trông như thế khi nó vừa ra khỏi máy.

Bạn đưa mắt dọc theo trang. Ở hàng 12 935 có một chữ không thuộc về đó. Nó là chữ N. Không có viên gạch nào của DNA mang tên này. N là viết tắt của *any*, nghĩa là chữ nào cũng được. Máy đã nhìn, và nó không nói được nó thấy gì.

Một chữ đáng ngờ giữa hàng nghìn chữ thì có vẻ không đáng kể. Nhưng hãy nhìn hàng tiếp theo của tệp, hàng không có trong hình. Nó cũng có một chữ N, và ở đúng chỗ ấy, chữ thứ 123. Hàng sau nó cũng vậy, và ba hàng nữa cũng vậy. Sáu hàng này là sáu mảnh DNA khác nhau của nấm men. Vì sao với cả sáu mảnh, máy lại mù ở cùng một chữ?

Một cái máy viết N là một cái máy trung thực. Đáng lo hơn là một chữ trông như mọi chữ khác mà lại sai. Tệp này cũng có những chữ như thế. Theo cách đếm của chúng tôi, cứ 10 000 chữ có khoảng 13 chữ sai, và không dấu hiệu nào trên trang cho biết đó là những chữ nào.

**Làm sao đọc từng chữ của một phân tử mà không ai nhìn thấy, và làm sao biết nên tin những chữ nào?**

Trong chương này bạn gặp ba cách đọc DNA. Mỗi cách biến thứ tự của các chữ thành một thứ nhìn được hay đo được: một độ dài, một màu, một dòng điện. Mỗi cách cũng có kiểu sai riêng của nó.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một trình tự từ bản gel có bốn làn, và nói vì sao người đọc bắt đầu từ dưới;
- giải thích một đỉnh màu, một đốm sáng và một bậc của dòng điện cho biết gì về một chữ;
- nói vì sao các chữ cuối của một đoạn đọc ngắn kém hơn các chữ ở giữa;
- gọi tên kiểu lỗi mà mỗi cách đọc mắc phải, và nói nó mắc ở chỗ nào trên DNA;
- tính xem đa số của các đoạn đọc trên một chữ sai thường xuyên đến đâu;
- tính xem ở một độ sâu cho trước, phần nào của hệ gene không có đoạn đọc nào;
- nêu hai lỗi mà thêm đoạn đọc cũng không sửa được.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại chỗ được nêu sau câu hỏi. Các đáp án ở đầu phần lời giải.

::: check chk:f7-11-ready
1. Ba mảnh DNA nhỏ có 100, 200 và 400 cặp chạy trong một làn của bản gel. Cuối cùng mảnh nào ở gần chỗ xuất phát nhất? (Chương 7.)
2. Trong huỳnh quang, ánh sáng đi vào và ánh sáng đi ra. Ánh sáng nào có bước sóng dài hơn? (Chương 8.)
3. Một mạch DNA đọc là A, C, G, T, T theo chiều 5' đến 3'. Mạch kia đọc là gì, cũng theo chiều 5' đến 3'? (Chương 9.)
4. Mẫu nào cho biết một phương pháp có khả năng tìm thấy thứ nó đi tìm? (Chương 2.)
5. Một con xúc xắc cân đối được gieo hai lần. Khả năng được hai mặt sáu là bao nhiêu? (Tập F4.)
:::

## Bản đồ của chương

@fig:f7-11-chapter-map chỉ đường. Mục 1 và 2 đọc các chuỗi theo độ dài. Mục 3 đọc hàng triệu đốm sáng cùng lúc, và Mục 4 đọc từng phân tử một. Mục 5 đặt lỗi của tất cả lên một bản đồ. Mục 6 hỏi bao nhiêu đoạn đọc thì đủ.

::: figure fig:f7-11-chapter-map {fig=f7-11-chapter-map width=1 alt="Bảy ô đánh số nối với nhau bằng mũi tên, mỗi ô có một hình nhỏ: 1 chuỗi dừng sớm, 2 bốn màu, 3 triệu đốm sáng, 4 một sợi dài, 5 các kiểu lỗi, 6 ba mươi đoạn, 7 qua các thang."}
Đường đi qua chương. Các con số là các mục. Ba câu hỏi ở dưới cùng đi với bạn qua từng mục.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Cứ 100 chữ thì một cái máy sai một chữ. Bạn đọc cùng một chỗ 30 lần và để đa số quyết định. Đa số sai thường xuyên đến đâu: một lần trong 100 chỗ, một lần trong 3 000 chỗ, hay chưa đến một lần trong cả hệ gene?
2. Số đoạn đọc trong một tệp vừa đủ để phủ hệ gene một lần từ đầu đến cuối. Phần nào của hệ gene không có đoạn đọc nào?

@sec:thirty-reads-over-one-letter trả lời cả hai.
