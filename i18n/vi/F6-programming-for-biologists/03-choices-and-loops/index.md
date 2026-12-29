---
title: Rẽ nhánh và vòng lặp
source: content/F6-programming-for-biologists/03-choices-and-loops/index.md
source_hash: "bf72ed4d"
translator: agent:f6-ch03
reviewed_by: ""
---

::: figure fig:f6-03-opening-plate {fig=f6-03-opening-plate width=1 alt="Một quả đậu Hà Lan mở ra với năm hạt trơn và hai hạt nhăn. Một mũi tên dẫn tới một hạt được giơ lên, bên cạnh là câu hỏi nhăn không? Đường ghi không đi lên một bát hạt trơn với con số 5 474. Đường ghi có đi xuống một bát hạt nhăn với con số 1 850. Một mũi tên mảnh, ghi hạt tiếp theo, dẫn trở về quả đậu."}
Một câu hỏi, hỏi 7 324 hạt đậu. Gregor Mendel chia hạt của 253 cây đậu thành hạt trơn và hạt nhăn [@mendel1866]. Quả đậu được vẽ làm ví dụ.
:::

Trong khu vườn của một tu viện ở Brünn, Gregor Mendel mở quả của 253 cây đậu Hà Lan và nhìn từng hạt. Hạt này trơn hay nhăn? Phần lớn các quả có cả hai loại, nên liếc qua cái cây thì chưa trả lời được. Mỗi hạt cần được nhìn riêng. Cuối cùng có 5 474 hạt trơn và 1 850 hạt nhăn, tổng cộng 7 324 hạt [@mendel1866].

Hãy nghĩ xem công việc ấy diễn ra thế nào, như trong @fig:f6-03-opening-plate. Nhặt một hạt lên. Đặt câu hỏi. Để hạt sang bên này hoặc bên kia. Nhặt hạt tiếp theo. Câu hỏi giữ nguyên, hạt đậu thay đổi, và hai đống hạt lớn dần. Cả công việc chỉ có hai phần: một chỗ rẽ, và một cách quay lại để làm lần nữa.

Một chương trình có thể có cả hai. Cho tới giờ, các chương trình của bạn chạy từ dòng trên cùng xuống dòng dưới cùng, một lần, và lần chạy nào cũng làm cùng một việc. Trong chương này, chương trình học cách hỏi "có đúng thế không?" rồi đi theo một trong hai đường. Sau đó nó học cách quay lại.

Bạn cũng gặp những lỗi đi kèm với chúng. Vòng lặp lặp lại điều bạn đã viết, và nó lặp lại một lỗi cũng kiên nhẫn như thế. Làm sao để xử lí mười nghìn hạt theo cùng một cách, và làm sao để biết mình đã làm được điều đó hay chưa?

## Mục tiêu

Sau chương này bạn có thể:

- viết một câu hỏi về một giá trị thành một phép so sánh, và cho chương trình đi theo một trong hai hay nhiều đường bằng `if`, `else` và `switch`;
- lặp lại một bước với số lần định trước, một lần cho mỗi chữ cái của một văn bản, hoặc cho tới khi đạt được điều gì đó, bằng ba dạng của `for`;
- đi theo một vòng lặp bằng bút chì, và viết ra mỗi ô trong bộ nhớ chứa gì sau mỗi vòng;
- đếm, cộng dồn và lấy trung bình trong một vòng lặp, rồi đối chiếu kết quả với một giá trị tính bằng tay;
- tìm ra các lỗi thường gặp: các trường hợp xếp sai thứ tự, một ô bị làm rỗng trong mỗi vòng, một vòng lặp không bao giờ dừng, và thừa hoặc thiếu một bước.

## Bạn đã sẵn sàng chưa?

Các câu hỏi này lấy từ hai chương đầu của tập này và từ tập F4. Đáp án ở phần đầu của lời giải.

::: check chk:f6-03-ready
1. `massMilligrams := 420` làm gì? (Chương 2.)
2. Trong Go, `7 / 2` bằng bao nhiêu khi cả hai là số nguyên, và `7 % 2` bằng bao nhiêu? (Chương 2.)
3. Máy thực hiện các dòng bên trong `func main` theo thứ tự nào? (Chương 1.)
4. Bạn có khối lượng của bốn hạt đậu. Bạn tính trung bình của chúng thế nào? (Tập F4, Chương 7.)
5. Một chương trình chạy và không báo lỗi gì. Bạn biết gì về kết quả của nó, và chưa biết gì? (Chương 1.)
:::

## Bản đồ của chương

@fig:f6-03-chapter-map cho thấy đường đi. Con đường bắt đầu với một hạt đậu trong lòng bàn tay bạn, và kết thúc ở mép của một hàng chữ cái.

::: figure fig:f6-03-chapter-map {fig=f6-03-chapter-map width=1 alt="Một con đường từ trái sang phải với sáu hình vẽ được đánh số. Một, một hạt đậu với hai mũi tên tách ra. Hai, một ngăn kéo mở đựng hạt đậu và một mũi tên quay lại. Ba, một hàng ô chữ cái với một con trỏ. Bốn, một ô có hạt đậu rơi vào. Năm, một hạt đậu trong đĩa nước. Sáu, một hàng ô với một ô đứt nét sau ô cuối."}
Sáu trạm, mỗi trạm là một trong sáu mục đầu của chương.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Một ngăn kéo chứa 10 000 hạt đậu có khối lượng từ 200 đến 500 mg, trải đều. Khoảng bao nhiêu hạt nặng hơn 350 mg?
2. Một hạt đậu nằm trong nước. Mỗi giờ nó hút một phần mười lượng nước mà nó còn thiếu. Một chương trình chờ cho tới khi hạt no nước hoàn toàn. Sau bao nhiêu giờ thì chương trình dừng?

Chương này trả lời cả hai, và câu trả lời thứ hai có thể làm bạn ngạc nhiên.
