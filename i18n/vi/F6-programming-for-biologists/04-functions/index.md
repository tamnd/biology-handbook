---
title: Hàm
source: content/F6-programming-for-biologists/04-functions/index.md
source_hash: "5b147851"
translator: agent:f6-ch04
reviewed_by: ""
---

::: figure fig:f6-04-opening-plate {fig=f6-04-opening-plate width=1 alt="Năm tờ dữ liệu bên trái dẫn vào một chiếc hộp, một bước của chương trình, nơi dấu cộng biến thành dấu trừ. Năm hình xoắn đi ra bên phải, tất cả đều xoắn sai chiều. Phía dưới, một hình xoắn đứng cạnh ảnh gương của nó."}
Một bước của một chương trình, dùng cho năm bộ số đo. Bước ấy biến dấu cộng thành dấu trừ, và năm hình dạng protein đều ra sai. Các hình xoắn chỉ là kí hiệu cho hình dạng, không phải hình vẽ của protein thật.
:::

Một tế bào sống giữ những chiếc bơm trên màng của nó. Chúng là protein, và một số trong đó đẩy các chất có hại ra khỏi tế bào. Muốn hiểu một chiếc bơm như thế hoạt động ra sao, bạn cần biết hình dạng của nó. Từ năm 2001, một nhóm nghiên cứu công bố hình dạng các bơm của vi khuẩn, và những phòng thí nghiệm khác dựa vào các hình dạng này để giải thích kết quả của mình.

Năm 2006, một phòng thí nghiệm khác tìm ra hình dạng của một chiếc bơm họ hàng, và nó không khớp. Nhóm nghiên cứu đi tìm nguyên nhân. Nguyên nhân không nằm ở tế bào, cũng không nằm ở số đo. Một chương trình máy tính mà nhóm dùng đã đổi một dấu: cộng thành trừ. Hình dạng thu được xoay sai chiều, giống như chiếc găng trái không vừa bàn tay phải, và chuỗi protein bị đặt sai đường bên trong hình dạng ấy. Năm bài báo bị rút lại [@petsko2007; @changretraction2006].

Hãy nhìn @fig:f6-04-opening-plate và đếm số lỗi. Có năm kết quả sai, nhưng chỉ có một bước sai. Bộ số đo nào cũng đi qua cùng một chương trình, nên một lỗi chạm tới tất cả. Suốt năm năm, những người khác đem công trình của mình so với các hình dạng sai đó [@petsko2007].

Vậy có nên sợ những bước được dùng đi dùng lại không? Thật ra thì ngược lại. Một bước nằm ở một chỗ thì chỉ có một chỗ để kiểm tra và một chỗ để sửa. Một bước được chép năm lần thì có năm chỗ. Go có một công cụ cho một bước mang tên riêng: hàm. Trong chương này bạn viết những hàm đầu tiên của mình, cho các tế bào lớn nhỏ khác nhau, cho nấm men trong bình và cho các chữ cái của một virus. Làm sao để viết một bước một lần mà dùng được ở mọi nơi, và nó nên nói gì khi nó không có đáp án?

## Mục tiêu

Sau chương này bạn có thể:

- viết một hàm có đầu vào, đơn vị và kết quả, rồi gọi nó với những sinh vật khác nhau;
- đi theo một lần gọi hàm qua từng ô nhớ;
- cắt một công việc thành những hàm mỗi hàm một việc, và viết chú thích cho chúng;
- viết một hàm biết báo lỗi khi không có đáp án;
- giải thích vì sao một hàm không thể thay đổi con số bạn đưa cho nó;
- ghép các hàm nhỏ thành hàm lớn hơn, và so kết quả với một giá trị bạn đã biết.

## Bạn đã sẵn sàng chưa?

Câu hỏi lấy từ Chương 2, Chương 3 và Tập F4. Đáp án ở phần đầu của lời giải.

::: check chk:f6-04-ready
1. `width := 5.0` làm gì, và ở một dòng sau đó `width = 6.0` làm gì?
2. Trong Go, `7 / 2` bằng bao nhiêu khi cả hai là số nguyên?
3. Trong một văn bản `s` có bốn chữ cái, `s[0]` và `s[3]` là những chữ nào?
4. Khi nào thì các dòng trong cặp ngoặc nhọn của một `if` được chạy?
5. Bạn đếm được 21 tế bào trong một giọt nhỏ. Giọt tiếp theo lấy từ cùng bình có 21 tế bào không? (Tập F4.)
:::

## Bản đồ của chương

@fig:f6-04-chapter-map vẽ đường đi.

::: figure fig:f6-04-chapter-map {fig=f6-04-chapter-map width=1 alt="Một con đường uốn lượn với sáu trạm có đánh số: ba tế bào tròn, một chiếc hộp có mũi tên vào và ra, một lưới có các chấm, một dải chữ cái với dấu hỏi, hai chiếc hộp chứa số, và ba chiếc hộp nối với nhau."}
Sáu trạm. Một quy tắc cho ba tế bào (@sec:say-it-once-in-a-function), cái gì vào và cái gì ra (@sec:what-goes-in-and-what-comes-out), mỗi hàm một việc (@sec:one-job-for-each-function). Rồi đến một chữ lạ (@sec:when-a-function-cannot-answer), một đĩa nuôi mãi không tăng (@sec:what-a-function-may-change), và một bình nấm men (@sec:functions-made-of-functions).
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Một tế bào rộng gấp đôi một tế bào khác, và cả hai đều tròn. Nó chứa được gấp mấy lần?
2. `cells` bằng 100. Bạn đưa nó cho một hàm nhân đôi đầu vào rồi in kết quả. Sau đó `cells` bằng bao nhiêu?
3. Một hàm cho biết tỉ lệ các chữ G và C trong một văn bản. Nó nên nói gì về một văn bản không có chữ nào?

Câu trả lời nằm ở @sec:say-it-once-in-a-function, @sec:what-a-function-may-change và @sec:when-a-function-cannot-answer.
