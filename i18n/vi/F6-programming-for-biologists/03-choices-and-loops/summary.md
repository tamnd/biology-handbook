---
title: Tóm tắt
source: content/F6-programming-for-biologists/03-choices-and-loops/summary.md
source_hash: "71d419f1"
translator: agent:f6-ch03
reviewed_by: ""
---

- Với `if` và `else`, chương trình đi theo một trong hai đường, và với `switch` là một trong nhiều đường. Điều kiện là một câu hỏi có câu trả lời `true` hoặc `false`. Trong `switch`, câu trả lời có đầu tiên thắng, nên thứ tự các trường hợp là quan trọng (@sec:one-seed-one-question).
- Một vòng lặp lặp lại những dòng giống nhau, một lần cho mỗi thứ hoặc chừng nào một điều kiện còn đúng. `for seed := range 10000` chạy qua các số từ 0 đến 9 999 (@sec:ten-thousand-seeds-in-a-loop).
- Một văn bản là một hàng chữ cái với các chỉ số 0, 1, 2 và cứ thế. Theo cách đếm của con người, chữ đầu tiên là chữ số 1, còn trong Go nó có chỉ số 0 (@sec:a-walk-along-dna).
- Để đếm hoặc cộng dồn, hãy tạo một ô trước vòng lặp, thay đổi nó trong vòng lặp, và dùng nó sau vòng lặp. Một ô bị làm rỗng trong mỗi vòng quên hết, trừ thứ cuối cùng (@sec:count-and-add-in-a-loop).
- Một vòng lặp biết chờ cần một điều kiện mà có lúc sẽ sai. Hãy hỏi "đủ gần chưa" chứ đừng đòi trúng đúng một giá trị. `continue` bỏ qua phần còn lại của một vòng, và `break` rời khỏi vòng lặp (@sec:a-loop-that-waits).
- Phần lớn lỗi của vòng lặp nằm ở hai đầu của nó. Thừa một bước có thể làm chương trình dừng với một cú panic, còn thiếu một bước thì không báo gì (@sec:one-step-too-many).
- Vẫn vài dòng ấy phục vụ mười hạt và ba tỉ chữ cái, và một lỗi trong đó cũng được lặp lại bấy nhiêu lần (@sec:choices-and-loops-across-scales).

Chương trình cột mốc của phần này trong tập lấy phần giữa của nó từ đây: đi qua mọi hàng, và giữ một số đếm và một tổng.

@fig:f6-03-summary đặt chương lên một bức tranh.

::: figure fig:f6-03-summary {fig=f6-03-summary width=1 alt="Ba phần. Chọn: một hạt đậu ở chỗ rẽ với hai đường true và false. Lặp lại: một vòng tròn sáu hạt đậu với một mũi tên chạy quanh, và một hạt đang được hỏi. Giữ: một ô count và một ô sum được đổ đầy từ vòng tròn. Phía dưới là một hàng sáu ô chữ cái với các chỉ số từ 0 đến 5, hai ô ở hai đầu được ghi kiểm tra cả hai đầu."}
Chọn, lặp lại, giữ. Hãy che các chữ và nói mỗi phần làm gì, và khi một vòng lặp cho một con số lạ thì bạn kiểm tra hai ô nào ở hàng dưới trước tiên.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| câu lệnh rẽ nhánh | @sec:one-seed-one-question |
| vòng lặp của chương trình | @sec:ten-thousand-seeds-in-a-loop |
| vòng | @sec:ten-thousand-seeds-in-a-loop |
| chỉ số | @sec:a-walk-along-dna |

## Nhớ lại

Gập sách lại và trả lời trên giấy.

::: check chk:f6-03-recall
1. `=` và `==` khác nhau thế nào?
2. Trong một `switch`, hai trường hợp đều đúng với cùng một hạt. Trường hợp nào được chọn?
3. Trong `for i := range 4`, ô `i` lần lượt chứa những số nào?
4. Hãy nêu ba phần của `for i := 0; i < len(dna); i++`, và nói máy làm mỗi phần khi nào.
5. Bạn đặt dòng tạo ô cho một tổng ở đâu, và vì sao ở đó?
6. `continue` và `break` làm gì?
7. Một văn bản có 20 chữ cái. Chữ cuối có chỉ số nào, và điều gì xảy ra nếu chương trình đòi `dna[20]`?
8. Vì sao `24 / 48` cho 0 trong Go khi cả hai là số nguyên? (Chương 2.)
9. Một thông báo lỗi của trình biên dịch khác gì với một chương trình dừng lại trong khi chạy? (Chương 1.)
10. Trung bình của một mẫu nhỏ có thể nằm xa trung bình của cả ngăn kéo. Hãy nêu một cách để nó đáng tin hơn. (Tập F4, Chương 7.)
:::
