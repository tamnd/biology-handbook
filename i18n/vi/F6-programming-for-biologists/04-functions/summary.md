---
title: Tóm tắt
source: content/F6-programming-for-biologists/04-functions/summary.md
source_hash: "cc2949bd"
translator: agent:f6-ch04
reviewed_by: ""
---

- Hàm là một phần của chương trình có tên. Bạn viết một quy tắc một lần rồi gọi nó với từng tế bào. Sửa ở một chỗ là sửa cho mọi lời gọi (@sec:say-it-once-in-a-function).
- Khi có lời gọi, máy tạo các ô mới và chép các đầu vào vào đó. `return` gửi bản sao của các kết quả về. Trình biên dịch kiểm tra số lượng và kiểu của đầu vào, nhưng không kiểm tra ý nghĩa hay thứ tự của chúng (@sec:what-goes-in-and-what-comes-out).
- Hãy cho mỗi hàm một việc. Thứ nó in ra là cho mắt bạn, thứ nó trả về là cho chương trình. Chú thích phía trên hàm nói cái gì quay về, theo đơn vị nào, và khi nào thì không có đáp án (@sec:one-job-for-each-function).
- Khi không có đáp án, hãy trả về một giá trị lỗi kèm lí do, chứ đừng trả về 0. Bên gọi hỏi `if err != nil` trước khi dùng kết quả (@sec:when-a-function-cannot-answer).
- Một hàm không thể thay đổi con số bạn đưa cho nó. Hãy đón lấy kết quả: `cells = divide(cells)` (@sec:what-a-function-may-change).
- Công việc lớn được làm từ các hàm nhỏ. Các con số đi lên từ những hàm bên trong, và lỗi cũng đi lên, mỗi bậc thêm vài lời (@sec:functions-made-of-functions).
- Với một khối cầu, diện tích bề mặt cho mỗi mẩu thể tích là $6/d$. Câu hỏi có nghĩa hay không là do bạn quyết định (@sec:functions-across-scales).

@fig:f6-04-summary đặt chương lên một bức tranh.

::: figure fig:f6-04-summary {fig=f6-04-summary width=1 alt="Ở giữa là một chiếc hộp, gcFraction, với một dòng chú thích phía trên. Một bản sao của các chữ GGGCGGCGACCT đi vào, còn bản gốc ở lại trong main. Có hai lối ra: một lối mang 0,83 và nil, lối kia mang dòng chữ N ở vị trí 7. Cả hai dẫn tới câu hỏi err != nil, rồi từ đó tới một dấu kiểm, dùng con số, hoặc tới một phong bì mở, đọc lí do."}
Cả chương trong một bức tranh. Hãy che các chữ và kể lại câu chuyện: cái gì đi vào, cái gì ở lại, và hai lối ra.
:::

Bây giờ bạn có thể thêm vào chương trình của tập này một hàm nhận một trình tự và cho tỉ lệ G và C của nó, hoặc cho lí do vì sao không có tỉ lệ. Chương 6 kiểm thử hàm ấy, và Chương 8 cho nó chạy trên cả một virus.

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| hàm của chương trình | @sec:say-it-once-in-a-function |
| giá trị lỗi | @sec:when-a-function-cannot-answer |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị |
| --- | --- | --- |
| $d$ | bề rộng của một khối cầu | $\unit{\micro m}$ |
| $V$ | thể tích của một khối cầu | $\unit{\micro m^3}$ |

## Nhớ lại

Gập sách lại và trả lời trên giấy.

::: check chk:f6-04-recall
1. Sau từ `func`, dòng đầu tiên của một hàm có ba mảnh nào?
2. Các ô của một hàm ra sao khi nó trả kết quả về?
3. Trình biên dịch tìm ra những lỗi nào trong một lời gọi, và không tìm ra những lỗi nào?
4. Một hàm in ra mật độ và một hàm trả về mật độ khác nhau ở điểm nào?
5. Những gì nên có trong chú thích tài liệu của một hàm?
6. `nil` nói gì khi nó đứng ở chỗ của một lỗi?
7. Với một trình tự rỗng, vì sao NaN tốt hơn 0, và vì sao một lỗi tốt hơn NaN?
8. Chương 1, Xin chào, tế bào: trình biên dịch làm gì với một chương trình có một lỗi trái với quy tắc của ngôn ngữ?
9. Chương 3, Rẽ nhánh và vòng lặp: các dòng trong `for i := range 12` chạy mấy lần, và `i` nhận những giá trị nào?
10. Tập F4: vì sao một số đếm 21 tế bào cho biết về chiếc bình ít hơn một số đếm 210?
:::
