---
title: Ghi chú
source: content/F6-programming-for-biologists/03-choices-and-loops/notes.md
source_hash: "c18234f5"
translator: agent:f6-ch03
reviewed_by: ""
---

## Nói về nó

1. Một hạt đậu ở đúng giới hạn phải đi về đâu đó. Ai nên quyết định đi đâu, và khi nào: trước khi đo, hay sau khi đã nhìn kết quả?
2. Một người phân loại hạt đậu thì mệt, nhưng nhận ra một hạt không giống những hạt khác. Vòng lặp thì không mệt và cũng không nhận ra. Việc nào bạn giao cho người, và việc nào cho vòng lặp?
3. Một chương trình dừng với một cú panic, và một chương trình khác in ra một con số sai. Chương trình nào đã giúp bạn nhiều hơn?

## Lịch sử

Ý tưởng về vòng lặp có trước mọi máy tính chạy được một vòng lặp. Năm 1843, Ada Lovelace xuất bản bản dịch một bài viết của Luigi Menabrea về Analytical Engine (Máy Giải tích), một máy tính toán mà Charles Babbage đã lên kế hoạch, và bà thêm vào đó những ghi chú dài của chính mình. Trong Ghi chú E, bà viết rằng một chu trình các phép toán phải được hiểu là bất kì tập hợp phép toán nào được lặp lại nhiều hơn một lần [@lovelace1843]. Điều đó gần với định nghĩa vòng lặp của chúng ta. Cỗ máy ấy không bao giờ được hoàn thành.

Mendel công bố các số đếm của mình năm 1866 [@mendel1866]. Với một tính trạng khác, ông đặt câu hỏi thứ hai, về màu sắc, cho 8 023 hạt của 258 cây, và đếm được 6 022 hạt vàng và 2 001 hạt xanh. Ông cũng ghi rằng các hạt bị côn trùng làm hỏng thường thay đổi về màu và hình dạng, nên ông biết rõ chuyện rắc rối với những trường hợp ở ranh giới.

## Nơi ý tưởng được dùng

- Một chương trình đọc trình tự DNA đi dọc theo các chữ cái như bạn đã làm. Chương 8, Trình tự, đi tiếp từ đó.
- Một mô phỏng là một vòng lặp qua thời gian hoặc qua các cá thể. Chương 12, Một thế giới nhỏ, dựng vài mô phỏng.

Go làm gì với `if`, `switch`, `for`, `range`, `break` và `continue` được quy định trong bản đặc tả của ngôn ngữ [@gospec2026].

## Sách khác

- *The Go Programming Language* là một cuốn sách về toàn bộ ngôn ngữ, cho người đọc muốn nhiều hơn những gì tập này cần [@donovan2015].

## Các bài báo chính

- Bài báo của Mendel về đậu Hà Lan, với các số đếm của câu chuyện mở đầu [@mendel1866].
- Toàn bộ trình tự DNA của phage lambda, 48 502 chữ cái [@sanger1982].
- Trình tự hoàn chỉnh đầu tiên của một hệ gene người [@nurk2022].
- Một bài tổng quan về hạt, trong đó có mô tả hạt khô hút nước thế nào [@waterworth2019].
