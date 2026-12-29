---
title: Bàn tay vừa một hình
source: content/F7-laboratory-methods/13-antibodies/01-a-hand-that-fits-one-shape.md
source_hash: "10992815"
translator: agent:f7-ch13
reviewed_by: ""
---

Hãy giơ hai tay lên sao cho thân bạn thành chữ Y. Giờ bạn là một kháng thể. Hai bàn tay của bạn giống nhau, và mỗi bàn tay khép quanh một hình. Đôi chân không tham gia vào việc nắm. Chúng là đầu mà kẻ khác có thể nắm lấy bạn.

[[antibody>|Kháng thể]] là một protein có dạng ấy. Máu động vật đầy kháng thể, và Tập H1 kể chúng làm gì ở đó. Với ta nó là một công cụ. Nó nặng khoảng 150 kDa, gấp rưỡi protein X với 102 kDa. @fig:f7-13-true-size vẽ chúng cạnh nhau.

::: figure fig:f7-13-true-size {fig=f7-13-true-size width=1 alt="Theo đúng tỉ lệ: một kháng thể hình chữ Y có hai cánh tay, rộng khoảng 15 nanômét, cạnh protein X là một quả cầu 6 nanômét và Pgk1 là một quả cầu 5 nanômét. Bên phải là X với một kháng thể thứ nhất và một kháng thể thứ hai ngồi trên kháng thể thứ nhất; cả chồng lớn gấp nhiều lần X."}
Công cụ lớn hơn thứ nó đi tìm. Mọi phân tử được vẽ theo cùng một tỉ lệ. Quả cầu của X và của Pgk1 có kích thước nhỏ nhất mà một protein nặng chừng ấy có thể có [@erickson2009].
:::

Vì vậy một bức hình có hai kháng thể trên X cho thấy phần lớn là kháng thể.

## Một mảng, không phải cả protein

Bàn tay ở đầu cánh tay thì nhỏ. Nó không ôm được cả một protein. Nó áp vào một mảng.

::: definition def:f7-13-epitope (Epitope) {lean="none: a term of laboratory practice"}
**Epitope** là mảng của một phân tử mà kháng thể bám vào.
:::

Mảng ấy nhỏ đến đâu? Năm 1986, A. G. Amit và cộng sự công bố bức hình đầu tiên, đến từng nguyên tử, của một kháng thể trên một protein. Protein ấy là lysozyme từ lòng trắng trứng gà. Trên nó có 16 gốc amino acid chạm vào kháng thể, và trên kháng thể có 17 gốc chạm vào lysozyme [@amit1986].

::: example ex:f7-13-small-patch (Bàn tay chạm vào bao nhiêu phần của protein?)
Lysozyme có 129 gốc, và 16 gốc trong đó chạm vào kháng thể. Đó là $16/129 = 0.124$ của chuỗi, khoảng một gốc trong tám.

Protein X có 908 gốc. Nếu một mảng trên nó cũng có khoảng 16 gốc, bàn tay chạm vào $16/908 = 0.018$ của chuỗi, chưa đến 2 phần trăm. Phần còn lại có thể là bất cứ thứ gì, và kháng thể vẫn bám như trước.
:::

Vậy một kháng thể không biết một protein. Nó biết một mảng. Từ đó suy ra ba điều, và chúng giải thích phần lớn rắc rối trong chương này.

- *Một protein khác có thể có một mảng tương tự.* Khi ấy bàn tay cũng khép ở đó.
- *Mảng có thể mất đi.* Khi chuỗi bị duỗi ra, một mảng do hai vòng nằm cạnh nhau tạo thành sẽ bị xé rời. Cùng một kháng thể khi ấy có thể mù trên bản thấm và tốt với protein còn cuộn, hoặc ngược lại.
- *Mảng có thể bị che*, bởi một bạn gắn hay bởi hoá chất giữ cho lát mô chắc lại.

## Chặt với một, lỏng với nhiều

Một protein sai không cần phải khít. Chỉ cần nó có thật nhiều.

::: example ex:f7-13-loose-grip (Một cái nắm lỏng trên cả đám đông)
*Ví dụ với số liệu tự đặt.* Một kháng thể được cho vào ở $\qty{10}{nM}$. Nó giữ X với hằng số phân li $\qty{1}{nM}$ và giữ một protein Z khác với $\qty{100}{nM}$, lỏng hơn một trăm lần. Như ở Tập M1, phần bị chiếm là nồng độ chia cho tổng của nồng độ và hằng số ấy:
$$ 10/(10 + 1) = 0.91, \quad 10/(10 + 100) = 0.09 $$
Tính trên mỗi phân tử, X nhận kháng thể nhiều gấp mười lần Z. Trông có vẻ an toàn.

Giờ hãy cho tế bào chứa 1 000 phân tử X và 10 000 phân tử Z. Khi ấy $1000 \times 0.91 = 910$ kháng thể ngồi trên X và $10000 \times 0.09 = 900$ ngồi trên Z. Hai tín hiệu gần bằng nhau, và một nửa những gì bạn thấy không phải là X.
:::

Vì thế cùng một lọ có thể tốt ở mô này và xấu ở mô khác. Bàn tay không đổi. Đám đông đã đổi. Cũng vì thế "kháng thể này bám vào X" và "thứ bạn thấy là X" là hai câu khác nhau.

*Cái gì được đo?* Trong mọi cách dùng, là lượng kháng thể ở lại sau khi rửa. *Cái gì được giả định?* Rằng nó ở lại vì có X.

## Chúng đến từ đâu

Có hai cách cũ và một cách mới.

*Từ máu của một con vật.* Khi một protein lạ được đưa vào một con thỏ, cơ thể nó làm ra kháng thể chống lại protein ấy. Người ta lấy một ít máu, và trong đó có một hỗn hợp. Có những bàn tay cho nhiều mảng của protein, và cả mọi kháng thể khác của con thỏ này. Một hỗn hợp như thế gọi là *đa dòng*. Khi con thỏ chết, hỗn hợp ấy hết. Con thỏ tiếp theo làm ra một hỗn hợp khác, dưới cùng một nhãn.

*Từ một dòng tế bào, mãi mãi.* Mỗi tế bào làm kháng thể chỉ làm một loại. Nhưng trong đĩa nuôi nó sớm chết. Ở Cambridge, Georges Köhler và César Milstein ghép những tế bào như thế của chuột với tế bào của một khối u chuột có thể phân chia không ngừng [@kohler1975].

::: evidence ev:f7-13-fused-cells (Có thể làm ra mãi một kháng thể không?)
*Câu hỏi.* Một dòng tế bào trong đĩa có thể tiếp tục làm ra một kháng thể mà đích của nó đã được chọn từ trước không?

*Phương pháp.* Một con chuột đã gặp hồng cầu cừu. Köhler và Milstein dung hợp tế bào lá lách của nó, nơi làm ra kháng thể, với tế bào khối u, rồi để từng tế bào dung hợp mọc thành khuẩn lạc.

*Đối chứng.* Đích đã được chọn trước, và tế bào khối u chưa từng gặp nó. Vậy một khuẩn lạc tác động lên hồng cầu cừu hẳn đã nhận kháng thể từ lá lách.

*Kết quả.* Một số khuẩn lạc làm ra kháng thể chống hồng cầu cừu, và tiếp tục làm ra chúng [@kohler1975].

*Loại trừ.* Rằng một tế bào mất đi loại kháng thể duy nhất của nó khi trở nên bất tử.

*Còn bỏ ngỏ.* Kháng thể ấy có bám vào thứ gì khác nữa không. Dòng tế bào lặp lại một kháng thể tốt hay một kháng thể xấu với cùng một sự trung thành.
:::

::: definition def:f7-13-monoclonal (Kháng thể đơn dòng) {lean="none: a term of laboratory practice"}
**Kháng thể đơn dòng** là kháng thể mà mọi phân tử đều giống nhau, vì tất cả đến từ một dòng tế bào hay từ một gene đã biết.
:::

Về sau Milstein viết rằng ông vốn theo đuổi chuyện khác, câu hỏi vì sao có nhiều loại kháng thể đến thế. Dòng tế bào là một sản phẩm phụ, và nó không được làm ra để ứng dụng [@milstein1999].

*Từ một gene.* Phần biết nắm của kháng thể cũng có thể được làm ra mà không cần con vật nào. Năm 1990, John McCafferty và cộng sự đặt nó lên vỏ của một virus vô hại sống nhờ vi khuẩn. Từ một đám đông virus như thế, họ dùng đích để câu ra một con trong một triệu [@mccafferty1990]. Gene nằm trong virus, nên các chữ của nó đọc được. Một kháng thể đã biết các chữ thì năm nào cũng làm lại được, và nó vẫn là nó.

## Cái giá mà kẻ khác trả

Ở đây phải có một câu trung thực: con thỏ bị tiêm và bị lấy máu, còn con chuột bị giết để lấy lá lách. Các chuyên gia của Liên minh châu Âu ước tính mỗi năm khoảng một triệu con vật được dùng để làm kháng thể ở EU, và họ nói thêm rằng không ai đếm được chính xác [@ecvam2020]. Năm 2020, cơ quan khoa học của EU khuyến nghị dừng lại, vì kháng thể không cần động vật làm được cùng công việc ấy trong hầu hết các cách dùng. Tuy vậy số loại đang được bán còn ít hơn nhiều. Tập F11 nói về [[three-rs>|ba chữ R]], các quy tắc khi làm việc với động vật.

Bạn có thể góp phần mà không cần phòng thí nghiệm. Một kháng thể xấu lấy đi một con vật và không trả lại gì. Mỗi đối chứng phát hiện ra nó sớm sẽ cứu con vật tiếp theo.

::: check chk:f7-13-lost-patch
Một kháng thể được làm ra để chống protein X còn cuộn. Nó bám vào X trong một giọt dịch tế bào. Trên bản thấm, nơi mọi chuỗi đều đã duỗi, nó không cho thấy gì. Một đồng nghiệp nói: "Vậy nó chưa bao giờ là kháng thể kháng X." Bạn trả lời thế nào?
:::

::: check chk:f7-13-new-rabbit
Một bài báo năm 2004 dùng "kháng thể thỏ kháng X". Hôm nay bạn mua "kháng thể thỏ kháng X" của cùng công ty ấy. Vì sao bạn không được chờ đợi cùng một bức hình? Loại kháng thể nào đã tránh cho bạn câu hỏi này?
:::
