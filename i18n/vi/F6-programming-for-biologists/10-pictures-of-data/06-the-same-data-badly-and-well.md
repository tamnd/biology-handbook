---
title: Cùng một dữ liệu, vẽ dở và vẽ khéo
source: content/F6-programming-for-biologists/10-pictures-of-data/06-the-same-data-badly-and-well.md
source_hash: "6c0d7680"
translator: agent:f6-ch10
reviewed_by: ""
---

Một tờ báo muốn có một hình nhỏ: "Chim cánh cụt Gentoo nặng hơn chim cánh cụt Adélie." Bạn đã biết các số trung bình từ Chương 7: 3 700,7 g và 5 076,0 g. Phòng đồ hoạ gửi cho bạn hai cột, và cột của chim Gentoo là một toà tháp bên cạnh một bậc thềm. Chuyện gì đã xảy ra? Trục bắt đầu ở 3 600 g.

Chương trình nhỏ này tính cả hai phiên bản, trên tờ giấy mà 100 g chiếm 1 mm. Mỗi dòng cho biết trục bắt đầu từ đâu, hai cột dài bao nhiêu, và cột này gấp mấy lần cột kia:

```text file=examples/F6/c10cutaxis/session.txt region=run
$ go run .
axis from    0 g: bars of 37.0 and 50.8 mm,  1.4 times
axis from 3600 g: bars of  1.0 and 14.8 mm, 14.7 times
```

Chim Gentoo nặng gấp 1,4 lần, còn trục bắt đầu từ 3 600 g làm cho cột của nó dài gấp 14,7 lần. Mọi con số ở vạch chia đều đúng, vậy mà bức hình vẫn đánh lừa. Ở một cột, mắt so sánh *chiều dài*, và chiều dài chỉ có ý nghĩa khi nó bắt đầu từ số 0.

Một cột nói "nhiều chừng này", và nó phải bắt đầu từ số 0. Một điểm nói "ở đây", và trục của nó có thể bắt đầu gần dữ liệu. @fig:f6-10-badly-and-well cho thấy cả hai.

::: figure fig:f6-10-badly-and-well {fig=f6-10-badly-and-well width=1 alt="Khối lượng cơ thể của chim cánh cụt Adélie và Gentoo trong ba ô hình. Ô a: hai cột trên một trục bắt đầu từ 3 600 g, một mẩu cụt và một toà tháp. Ô b: hai cột trên một trục từ 0, cột này dài hơn cột kia một chút. Ô c: 151 con Adélie và 123 con Gentoo là các điểm trong hai cột chồng lấn nhau, mỗi cột có một vạch ngắn ở số trung bình."}
Một bộ dữ liệu, ba thông điệp. Ô (a) sai, ô (b) đúng và nói được ít, còn ô (c) cho thấy các con chim. Chỉ ở (c) bạn mới thấy được rằng vài con Adélie nặng hơn vài con Gentoo.
:::

Ô (b) của @fig:f6-10-badly-and-well thì trung thực, nhưng hãy xem nó giấu điều gì. Sau mỗi cột có bao nhiêu con chim? Chúng trải rộng đến đâu? Hai cột giữ hai con số, mà ta có 274 con chim. Khi có chỗ cho từng điểm, hãy vẽ từng điểm, và đánh dấu số trung bình bằng một vạch ngắn.

Tracey Weissgerber và các cộng sự đã xem 703 bài báo nghiên cứu trong các tạp chí hàng đầu về sinh lí học. Trong 85,6 phần trăm số bài, họ gặp biểu đồ cột cho các lượng đo được, và trong 13,4 phần trăm là một đồ thị cho thấy từng giá trị [@weissgerber2015]. Đằng sau cùng một cột có thể là một đám đều, hai nhóm tách biệt, hoặc một con vật lạ thường.

Trước khi một hình vẽ của dữ liệu rời bàn bạn, hãy đi qua danh sách này.

1. Mỗi trục có nói rõ đã đo gì, và theo đơn vị nào không?
2. Các cột có bắt đầu từ số 0 không? Nếu trục của các điểm không như vậy, các số ở vạch chia có dễ thấy không?
3. Tôi có thấy từng sinh vật không? Nếu không, bức hình có nói là có bao nhiêu không?
4. Có hai dấu nào che nhau không?
5. Bỏ màu đi thì bức hình có còn dùng được không?
6. Hai bức hình đặt cạnh nhau để so sánh có cùng một trục không?
7. Lời chú bên dưới có nói dữ liệu từ đâu đến, và đã bỏ ra những gì không?
