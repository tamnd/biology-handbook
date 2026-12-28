---
title: Thời gian là khoảng cách bình phương chia D
source: content/F1-biology-by-the-numbers/08-the-slow-walk/04-time-is-distance-squared-over-d.md
source_hash: 17c6f815
translator: agent:f1-ch08
reviewed_by: ""
---

Định luật $\langle x^2\rangle = 2Dt$ nhìn về phía trước: cho nó một thời gian, và nó trả lại đám đông đã lan ra bao xa. Xoay nó lại thì nó nhìn về phía sau. Hỏi một phân tử cần bao lâu để lang thang một khoảng cách định sẵn $x$, đặt $x^2$ vào chỗ của $\langle x^2\rangle$, và giải ra thời gian:

$$ t = \frac{x^2}{2D}. $$

Đây là [[diffusion-time>]] của khoảng cách $x$, và nó là kết quả duy nhất cần mang ra khỏi chương này. Thời gian tăng theo *bình phương* của khoảng cách. Làm khoảng cách lớn gấp mười lần thì thời gian tăng gấp một trăm lần. Khoảng cách vào theo luỹ thừa hai vì cuộc đi giẫm lại cùng chỗ hết lần này đến lần khác, và cuộc đi càng dài thì càng nhiều công sức của nó bị phí vào việc đi lại lối cũ.

::: principle prin:f1-08-square-law (Thời gian khuếch tán tăng theo bình phương của khoảng cách) {scope="một phân tử lan ra bằng khuếch tán qua một môi trường tĩnh, với hệ số D đo được cho phân tử và môi trường đó; nó sai ở nơi một dòng chảy hay một động cơ mang phân tử đi" evidence=ev:f1-08-perrin}
Thời gian để một phân tử lang thang một khoảng cách $x$ bằng khuếch tán là khoảng $t \approx x^2/(2D)$, với $D$ là hệ số khuếch tán của nó. Thời gian tăng theo bình phương của khoảng cách: xa gấp mười lần thì lâu gấp một trăm lần. Vậy khuếch tán thì nhanh qua khoảng cách ngắn và vô vọng qua khoảng cách dài, không có ranh giới sắc nét nào ở giữa.
:::

Quy tắc này đáng đồng tiền qua mọi cỡ của sự sống. Lấy một phân tử nhỏ, với $D \approx \qty{1000}{\micro m^2/s}$, và gửi nó qua ba khoảng cách: một vi khuẩn, một trong các tế bào cơ thể bạn, và chiều dài một dây thần kinh. Mỗi cái là một [[fermi-estimate]] nhanh, đúng tới một hệ số vài lần.

::: estimate est:f1-08-cross-coli (Qua một vi khuẩn mất bao lâu?)
Một phân tử nhỏ đi qua một tế bào *Escherichia coli*, rộng khoảng \qty{1}{\micro m}, với $D \approx \qty{1000}{\micro m^2/s}$. Thời gian khuếch tán là
$$ t = \frac{(\qty{1}{\micro m})^2}{2 \times \qty{1000}{\micro m^2/s}} \approx \qty{5e-4}{s}. $$
Khoảng nửa phần nghìn của một giây. Một tín hiệu hay một phân tử nhiên liệu đi qua cả tế bào trong chưa đầy một mili giây, nhanh hơn nhiều so với bất kỳ phản ứng nào tế bào chạy. Ở cỡ này khuếch tán là một dịch vụ giao hàng miễn phí và tức thì, và vi khuẩn có thể tin nó để mang đồ từ bên này sang bên kia.
:::

::: estimate est:f1-08-cross-human (Qua một trong các tế bào của bạn mất bao lâu?)
Một trong các tế bào cơ thể bạn rộng khoảng \qty{20}{\micro m}, rộng gấp hai mươi lần vi khuẩn. Với cùng phân tử nhỏ và cùng $D \approx \qty{1000}{\micro m^2/s}$,
$$ t = \frac{(\qty{20}{\micro m})^2}{2 \times \qty{1000}{\micro m^2/s}} \approx \qty{0.2}{s}. $$
Khoảng một phần năm của một giây. Hai mươi lần khoảng cách cho $20^2 = 400$ lần thời gian, nên việc đi qua nhảy từ nửa mili giây lên một phần đáng kể của một giây. Khuếch tán vẫn hoạt động qua một tế bào cơ thể, nhưng giờ nó đủ chậm để tế bào phải tính toán quanh nó, chứ không xem nó là chuyện nghiễm nhiên.
:::

::: estimate est:f1-08-down-nerve (Đi hết chiều dài một dây thần kinh mất bao lâu?)
Một tế bào thần kinh có thể dài \qty{1}{m}, từ cột sống tới ngón chân bạn. Gửi cùng phân tử nhỏ đi hết chiều dài bằng khuếch tán, với $D = \qty{1e-9}{m^2/s}$, tức là cùng \qty{1000}{\micro m^2/s} viết theo mét:
$$ t = \frac{(\qty{1}{m})^2}{2 \times \qty{1e-9}{m^2/s}} \approx \qty{5e8}{s}. $$
Đó là khoảng mười sáu năm. Với một protein, chậm hơn một trăm lần, nó kéo dài quá một nghìn năm, lâu hơn bất kỳ tế bào nào sống và lâu hơn lịch sử ghi chép. Khuếch tán không thể giao hàng dọc một dây thần kinh. Phân tử sẽ chết già trên đường.
:::

Vậy cùng một phân tử, dưới cùng một định luật, là nhanh, rồi chậm, rồi vô vọng, khi khoảng cách leo từ một micrômét lên một mét. @fig:f1-08-time-vs-distance vẽ cả dải trên một biểu đồ. Đọc ra thời gian cho bất kỳ khoảng cách nào bạn thích, và xem đường leo hai bước cho mỗi một bước ngang, đó là định luật bình phương vẽ thành thẳng.

::: figure fig:f1-08-time-vs-distance {fig=f1-08-time-vs-distance width=0.9 alt="Một biểu đồ với các luỹ thừa của mười trên cả hai trục. Trục ngang là khoảng cách, từ một micrômét tới một mét. Trục dọc là thời gian khuếch tán, từ một phần mười nghìn của một giây lên tới hơn một nghìn năm. Một đường thẳng duy nhất đi lên hai bước cho mỗi một bước ngang, định luật bình phương. Ba điểm được đánh dấu trên đường: một vi khuẩn ở một micrômét và khoảng nửa mili giây; một tế bào cơ thể ở hai mươi micrômét và khoảng một phần năm giây; và một dây thần kinh ở một mét và khoảng mười sáu năm. Một góc vuông nhỏ dưới đường cho thấy một bậc sang ngang và hai bậc lên. Các mốc trên trục thời gian ghi một mili giây, một giây, một giờ, một ngày, một năm và một nghìn năm. Một đường gạch nối trên cao đánh dấu vùng mà khuếch tán quá chậm và một tế bào phải bơm hay đẩy một dòng chảy thay vào đó."}
Thời gian để khuếch tán một khoảng cách cho một phân tử nhỏ trong nước, $t = x^2/(2D)$ với $D = \qty{1000}{\micro m^2/s}$. Mỗi bước sang phải tốn hai bước lên. Một vi khuẩn, một tế bào cơ thể và một dây thần kinh được đánh dấu. Trên đường gạch nối khuếch tán quá chậm để có ích, và một tế bào phải bơm hay đẩy dòng thay vào đó. Số liệu từ @est:f1-08-cross-coli, @est:f1-08-cross-human và @est:f1-08-down-nerve.
:::

Biểu đồ không có vách đứng và không có bức tường. Đường thì mượt, và cùng phân tử tuân theo cùng quy tắc ở mọi cỡ. Thứ thay đổi chỉ là khoảng cách, và khoảng cách thì được bình phương. Một sự thật đó, đọc từ trái sang phải, là lý do một vi khuẩn có thể lười trong việc di chuyển đồ đạc còn một dây thần kinh thì không. Mục tiếp theo đọc biểu đồ qua toàn bộ sự sống.

::: check chk:f1-08-five-times-wider
Một phân tử đi qua một tế bào trong \qty{0.2}{s}. Một tế bào thứ hai rộng gấp năm lần. Dùng định luật bình phương, phân tử cần bao lâu để đi qua tế bào thứ hai?
:::

::: check chk:f1-08-same-law
Vi khuẩn, tế bào cơ thể và dây thần kinh đều tuân theo cùng quy tắc, $t \approx x^2/(2D)$, với cùng phân tử. Vậy tại sao khuếch tán là một cược hay trong vi khuẩn và một cược vô vọng trong dây thần kinh?
:::
