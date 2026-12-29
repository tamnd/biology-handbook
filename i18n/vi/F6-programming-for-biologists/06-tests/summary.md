---
title: Tóm tắt
source: content/F6-programming-for-biologists/06-tests/summary.md
source_hash: "14fe4aea"
translator: agent:f6-ch06
reviewed_by: ""
---

- [[unit-test|Bài kiểm thử đơn vị]] chạy một phần nhỏ của chương trình và so kết quả với một đáp số đã biết từ nơi khác. Trong Go, nó là một hàm `TestXxx` nằm trong một tệp kết thúc bằng `_test.go`, và `go test` chạy nó. Hãy thấy mỗi bài kiểm thử hỏng một lần (@sec:a-known-answer-first).
- Hãy viết bài kiểm thử trước mã. Đáp số mong muốn buộc bạn nói rõ điều mình muốn nói, như với đêm lạnh của cây ngô, vốn đã cho ra hai đáp số dưới cùng một cái tên (@sec:the-test-before-the-code).
- Hãy đặt các trường hợp vào một bảng: loại thường gặp, các mép, và những gì hàm phải từ chối. Một trường hợp đơn lẻ có thể đúng vì một lí do sai (@sec:a-table-of-test-cases).
- Khi một bài kiểm thử hỏng, hãy đọc con số, thu nhỏ trường hợp, nhìn vào khoảng giữa, sửa một thứ, và giữ trường hợp nhỏ lại làm bài kiểm thử (@sec:when-a-test-fails).
- [[property-test|Bài kiểm thử theo tính chất]] kiểm tra một quy tắc trên rất nhiều đầu vào do máy tạo ra. Khoảng cách Hamming giữ ba quy tắc, và một bài thử với cả 64 codon đã tìm ra một vòng lặp bắt đầu trễ một chỗ (@sec:a-rule-for-every-input).
- Một bài kiểm thử đã đạt chỉ nói về những đầu vào của chính nó. Nó mù trước một chỗ hiểu lầm mà nó cùng mắc với chương trình, và mù trước một câu hỏi sai (@sec:what-tests-cannot-show).
- Nhiều lần kiểm tra yếu nối tiếp nhau làm thành một lần kiểm tra mạnh (@sec:tests-across-scales).

@fig:f6-06-summary đặt cả chương lên một bức tranh.

::: figure fig:f6-06-summary {fig=f6-06-summary width=1 alt="Một vòng gồm bốn trạm nối bằng mũi tên, ở giữa là một cây ngô: tờ giấy với bút chì, đáp số mong muốn tính tay; tờ giấy có các dòng của chương trình; chiếc cân so hai giá trị; kính lúp soi một con bướm đêm, cuộc tìm lỗi. Từ chiếc cân còn có một mũi tên đi ra ngoài, tới tấm lưới dưới sông, nơi một con cá bơi lọt qua."}
Cả chương trong một bức tranh. Che các từ lại rồi kể câu chuyện: đáp số mong muốn đến từ đâu, cái gì được so với cái gì, sau một lần hỏng thì đường đi về đâu, và con cá nào bơi lọt qua tấm lưới.
:::

Giờ đây, về một chương trình của chính mình, bạn không chỉ nói được là nó chạy, mà còn nói được bạn đã so nó với đáp số đã biết nào, trên những đầu vào nào. Từ đây trở đi, mỗi chương trình của tập này đều có một bài kiểm thử như thế đứng cạnh.

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| kiểm thử đơn vị | @sec:a-known-answer-first |
| gỡ lỗi | @sec:when-a-test-fails |
| khoảng cách Hamming | @sec:a-rule-for-every-input |
| kiểm thử theo tính chất | @sec:a-rule-for-every-input |

## Nhớ lại

Gập sách lại và trả lời trên giấy. Các câu hỏi này quay về những chương trước và về Tập F4.

::: check chk:f6-06-recall
1. Trình biên dịch tìm ra gì, và không tìm ra gì? (Chương 1, Xin chào, tế bào.)
2. Vì sao `0.1 + 0.2` không in ra `0.3`, và bạn so sánh những số như thế bằng cách nào? (Chương 2, Tên và số.)
3. Một vòng lặp phải đi qua mọi chữ cái của một văn bản dài 12 chữ. `i` nhận những số nào? (Chương 3, Rẽ nhánh và vòng lặp.)
4. Vì sao `mean` trả về một lỗi với một *slice* rỗng, chứ không trả về 0? (Chương 5, Nhiều thứ cùng lúc.)
5. Vì sao bạn lặp lại một phép đo trên nhiều cây, chứ không phải nhiều lần trên cùng một chiếc lá? (Tập F4.)
:::
