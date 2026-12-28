---
title: Khuếch tán cần thời gian
source: content/C1-cell-biology/02-why-cells-are-small/03-diffusion-takes-time.md
source_hash: 3505bee0
translator: agent:vi-c1-02
reviewed_by: ""
---

Hãy nhỏ một giọt phẩm màu thực phẩm lên một cốc thạch trong suốt. Sau một giờ phẩm màu là một lớp xanh mỏng. Quay lại sau bốn giờ, bạn sẽ chờ một lớp dày gấp bốn lần. Nó chỉ dày khoảng gấp đôi. Phẩm màu không cạn sức, vì nó chưa từng có sức nào. Mỗi phân tử phẩm màu bị nước va đập liên hồi, và nó chẳng biết "phía dưới" là đâu.

Đó là **khuếch tán**: một sự lan ra chỉ sinh từ chuyển động ngẫu nhiên chứ không từ gì khác. Bên trong một tế bào, phần lớn các vật nhỏ di chuyển theo cách này. Để thấy chuyển động ngẫu nhiên đi được xa đến đâu, ta theo dõi một phân tử.

## Bước đi của một phân tử

Hãy chơi bằng một đồng xu. Bắt đầu trên một đường thẳng tại 0. Mặt ngửa là một bước sang phải, mặt sấp là một bước sang trái. Đi mười bước, và ghi lại chỗ bạn dừng. Rồi bắt đầu lại từ 0. Sau vài lượt bạn thấy hai điều: bạn dừng ở bên phải cũng thường như ở bên trái, và bạn hầu như không bao giờ cách xa 10 bước.

@fig:walkers cho thấy cùng trò chơi đó trong một mặt phẳng, do máy tính chơi cho hai mươi phân tử trong một tế bào.

::: figure fig:walkers {fig=c1-02-walkers width=1 alt="Ba tế bào hình tròn cạnh nhau, mỗi tế bào có 20 đường mảnh ngoằn ngoèo xuất phát từ tâm. Sau 1 bước, các đầu mút tạo thành một vòng nhỏ. Sau 10 bước, chúng nằm trong một đám mây nhỏ. Sau 100 bước, đám mây rộng khoảng mười lần vòng đầu tiên, chứ không phải một trăm lần."}
Hai mươi phân tử sau 1, 10 và 100 bước, mô phỏng. Số bước gấp một trăm lần chỉ cho một đám mây rộng khoảng mười lần. Đường có màu là một phân tử: hãy xem nó cắt ngang lối đi của chính mình thường xuyên thế nào.
:::

::: model mod:random-walk (Một bước đi ngẫu nhiên)
Một phân tử đi từ chỗ này sang chỗ khác theo từng bước. Ta giả thiết bốn điều. Các bước có bình phương trung bình hữu hạn, $\ell^2$. Chúng độc lập: một bước không biết các bước trước nó. Mọi bước theo cùng một luật ngẫu nhiên. Và bước trung bình bằng không, nên không có dòng chảy và không có lực kéo. Mô hình bỏ qua các vách, vật cản và những phân tử đối tác giữ lấy phân tử. Nó thất bại ở nơi phân tử bị cuốn đi.
:::

Một đường như vậy là một **bước đi ngẫu nhiên**. Phân tử ở đâu sau $n$ bước? Với một phân tử thì không ai nói được. Nhưng với cả một đám phân tử ta có thể nói chúng ở xa bao nhiêu tính trung bình. Lấy trung bình thường của các vị trí thì vô ích: phải và trái triệt tiêu nhau, nên nó bằng không. Vậy ta bình phương mỗi khoảng cách trước đã, vì một bình phương không bao giờ âm. Trung bình của các bình phương là **độ dịch chuyển bình phương trung bình**, viết là $\langle x^2\rangle$.

Giờ hãy xem điều gì xảy ra sau hai bước, $x_1$ và $x_2$. Khai triển bình phương:

$$ (x_1+x_2)^2 = x_1^2 + x_2^2 + 2x_1x_2. $$

Với một đồng xu, số hạng cuối là $+2$ khi cả hai bước đi cùng chiều và $-2$ khi không cùng chiều. Mỗi trường hợp xảy ra nửa số lần, nên trung bình của nó bằng không. @fig:step-sum cho thấy cả bốn trường hợp. Chỉ còn lại các bình phương, mỗi bước một bình phương.

::: figure fig:step-sum {fig=c1-02-step-sum width=0.85 alt="Một bảng tranh có bốn hàng, mỗi hàng cho một kết quả của hai bước tung xu. Phải phải kết thúc ở 2, phải trái ở 0, trái phải ở 0, trái trái ở trừ 2. Bình phương của các đầu mút là 4, 0, 0 và 4, và trung bình của chúng là 2."}
Cả bốn bước đi hai bước. Lấy trung bình các bình phương ở cột cuối: $(4+0+0+4)/4 = 2$. Hai bước cho 2.
:::

::: theorem thm:random-walk-msd (Các bình phương cộng lại)
Trong mô hình @mod:random-walk, độ dịch chuyển bình phương trung bình sau $n$ bước bằng $n$ lần bình phương trung bình của một bước:
$$ \langle x^2\rangle = n\,\ell^2. $$
:::

::: proof
Viết vị trí sau $n$ bước thành tổng các bước, rồi bình phương nó. Kết quả có bình phương của mỗi bước, và hai lần tích của mỗi cặp bước khác nhau. Hai bước khác nhau thì độc lập và mỗi bước có trung bình bằng không, nên trung bình của tích chúng bằng không. Còn lại $n$ bình phương, và mỗi bình phương có trung bình $\ell^2$.
:::

::: corollary cor:unit-step-walk (Các bước có độ dài một)
Khi mỗi bước có độ dài 1, độ dịch chuyển bình phương trung bình sau $n$ bước bằng $n$.
:::

Vậy một trăm bước đưa bạn đi, theo nghĩa này, chỉ xa bằng mười bước theo đường thẳng: $\sqrt{100} = 10$. @fig:msd-line cho thấy điều đó với một đám người đi.

::: figure fig:msd-line {fig=c1-02-msd-line width=0.75 alt="Độ dịch chuyển bình phương trung bình theo số bước, từ 0 đến 200. Các điểm mô phỏng nằm trên một đường thẳng với độ dốc 1. Một bảng nhỏ thứ hai cho thấy khoảng cách tiêu biểu, nó cong lại như một căn bậc hai."}
Độ dịch chuyển bình phương trung bình cho 4 000 người đi mô phỏng với các bước độ dài 1, cùng đường thẳng của @cor:unit-step-walk. Trong bảng nhỏ là căn bậc hai, khoảng cách tiêu biểu. Nó cong lại: mỗi đơn vị khoảng cách mới tốn nhiều bước hơn đơn vị trước.
:::

::: proposition prop:steps-to-cross (Số bước để đi qua)
Độ dịch chuyển bình phương trung bình của bước đi đạt $L^2$ khi $n \ge (L/\ell)^2$. Vậy một quãng đường dài 100 độ dài bước cần 10 000 bước.
:::

## Từ bước sang giây

Không ai đếm các bước của một phân tử. Ta quan sát một đám mây lan ra, và ta dùng một chiếc đồng hồ. Nếu mỗi bước mất thời gian $\tau$, thì sau thời gian $t$ có $n = t/\tau$ bước. Vậy $\langle x^2\rangle$ tăng cùng nhịp với $t$, và một con số cho biết tăng nhanh thế nào. Con số này là **hệ số khuếch tán** $D$ của phân tử trong môi trường của nó. Đơn vị của nó là một diện tích trên mỗi giây.

::: corollary cor:diffusion-law (Định luật khuếch tán)
Cho mỗi bước mất thời gian $\tau$, trong một không gian có $d$ chiều, và đặt $D = \ell^2/(2d\tau)$. Khi đó sau thời gian $t$
$$ \langle x^2\rangle = 2dDt. $$
:::

Dọc một đường thẳng, $d = 1$. Trong một tế bào, một phân tử di chuyển theo mọi hướng, nên $d = 3$. Thừa số $2d$ có mặt là theo quy ước, để cùng một $D$ dùng được dọc đường thẳng, trong một màng phẳng và trong không gian.

$D$ được đo, không tính từ bước đi. Ba thứ làm nó nhỏ: phân tử lớn, môi trường đặc và môi trường chật. Hãy lấy một protein của sứa phát sáng xanh, gọi là GFP. Trong nước muối nó có $D$ bằng \qty{87}{\micro m^2/s}, và trong tế bào chất của một tế bào chuột hamster khoảng \qty{27}{\micro m^2/s} [@swaminathan1997]. Trong vi khuẩn *Escherichia coli* nó chỉ có \qty{7.7}{\micro m^2/s} [@elowitz1999]. Ta dùng \qty{10}{\micro m^2/s} làm một con số tròn cho một protein trong tế bào [@milo2015]. Oxygen nhỏ hơn nhiều, và trong nước nó có khoảng \qty{2000}{\micro m^2/s} [@kihara2014].

::: derivation der:crossing-time (Thời gian để đi qua một quãng đường)
Khi nào thì đám phân tử đã đi được quãng đường $L$? Đặt $L^2$ vào chỗ $\langle x^2\rangle$ trong @cor:diffusion-law:
$$ L^2 = 2dDt. $$
Chia cho $2dD$:
$$ t = \frac{L^2}{2dD}. $$ {#eq:crossing-time}
:::

Đây là **thời gian khuếch tán** của quãng đường $L$. Từ phía này sang phía kia của một tế bào, chỉ tính một chiều: $t = L^2/(2D)$. Từ tâm của một hình cầu ra tới bề mặt của nó, cả ba chiều đều tính: $t = r^2/(6D)$. Với hình cầu, một phép tính dài hơn cho đúng giá trị này cho thời gian trung bình mà một phân tử lần đầu chạm bề mặt. Đó là một giá trị trung bình. Một số phân tử cần ít thời gian hơn nhiều và một số cần nhiều hơn nhiều.

::: theorem thm:crossing-time-square (Xa gấp mười lần, lâu gấp một trăm lần)
Cho thời gian khuếch tán của độ dài $L$ là $t$. Với cùng $D$ và cùng số chiều, thời gian khuếch tán của độ dài $kL$ là $k^2t$.
:::

## Câu trả lời cho dự đoán của bạn

Hãy lấy ra tờ giấy ghi dự đoán của bạn. Đây là protein ở tâm của hai tế bào.

::: example ex:leave-cell (Nửa giây hay một giờ)
Protein có $D = \qty{10}{\micro m^2/s}$. Trong tế bào nhỏ, $r = \qty{5}{\micro m}$, nên
$$ t = \frac{r^2}{6D} = \qty{0.42}{s}. $$
Trong tế bào lớn, $r = \qty{500}{\micro m}$, nên
$$ t = \frac{r^2}{6D} = \qty{4170}{s}. $$
Đó là 69 phút. Bán kính lớn gấp $100$ lần, và thời gian lâu gấp $100^2 = 10000$ lần.
:::

::: proposition prop:leave-cell-numbers (Hai cỡ tế bào)
Với $D = \qty{10}{\micro m^2/s}$, thời gian $r^2/(6D)$ nằm giữa 0,41 và 0,42 giây với $r = \qty{5}{\micro m}$, và hơn 3 600 giây với $r = \qty{500}{\micro m}$.
:::

Bạn có chọn 50 giây không? Đó là dự đoán tự nhiên: quãng đường gấp một trăm lần, thời gian gấp một trăm lần. Đi bộ là như vậy, lái xe cũng vậy, nhưng đi lang thang thì không. @fig:crossing-times giúp bạn đọc thời gian cho mọi kích thước.

::: figure fig:crossing-times {fig=c1-02-crossing-times width=0.9 alt="Một biểu đồ với lũy thừa của mười trên cả hai trục: quãng đường từ 1 micrômét đến 1 mét, và thời gian từ một phần mười nghìn giây đến mười nghìn năm. Hai đường thẳng song song lên hai bước cho mỗi bước ngang, một đường cho oxygen và một đường cao hơn cho một protein. Các vạch trên trục thời gian ghi một giây, một giờ, một ngày và một năm. Các vạch trên trục quãng đường ghi một vi khuẩn, một tế bào cơ thể, một trứng ếch và một tế bào thần kinh."}
Thời gian để khuếch tán một quãng đường $L$ dọc một chiều, $L^2/(2D)$, cho oxygen trong nước và cho một protein trong tế bào. Mỗi bước sang phải tốn hai bước lên. Hãy đọc thời gian cho protein tại \qty{10}{\micro m} và tại \qty{1}{mm}.
:::

Ở cỡ một vi khuẩn, khuếch tán là một dịch vụ giao hàng nhanh và miễn phí. Ở cỡ một trứng ếch, nó chậm hơn phần lớn những việc mà một tế bào phải làm. Không có vách nào đứng giữa hai cỡ đó. Cùng một định luật, với cùng một phân tử, chuyển từ nhanh sang vô vọng.

::: simulation sim:crossing (Các phân tử đi qua một tế bào) {sim=crossing}
Bốn nghìn phân tử đi ngẫu nhiên cho tới khi chúng đi hết chiều dài của tế bào. Chương trình đếm số bước và đổi chúng thành giây cho oxygen, đường và một protein, trong các tế bào từ *Escherichia coli* đến một trứng ếch. Nó kiểm tra rằng thời gian trung bình khớp với $L^2/(2dD)$. Nó bỏ qua các màng, vật cản, các đối tác gắn kết, các dòng chảy và các động cơ. Hãy thay đổi nó: làm tế bào lớn gấp mười lần, và xem thời gian tăng gấp một trăm lần. Rồi thêm một lực kéo nhỏ về một phía, và xem điều gì xảy ra với bình phương. Hãy xem cả 5 phần trăm phân tử chậm nhất: một tế bào thường phải chờ chúng.
:::

## Làm sao ta biết?

Làm sao đo được bước đi của một protein trong một vi khuẩn dài hai micrômét? Bạn làm cho các protein phát sáng, và bạn tắt ánh sáng ở một nửa tế bào. @fig:elowitz-strip cho thấy các bước.

::: figure fig:elowitz-strip {fig=c1-02-elowitz-strip width=1 alt="Bốn bảng về một tế bào hình que. Thứ nhất, cả cái que phát sáng xanh. Thứ hai, một chấm laser phủ lên một đầu. Thứ ba, đầu đó tối. Thứ tư, ánh sáng lại đều trên cả cái que, nhưng yếu hơn."}
Phương pháp của @ev:protein-in-coli trong bốn bước. Các protein ở một đầu mất ánh sáng vĩnh viễn. Cái làm ánh sáng trở lại là các protein mới đi lang thang vào từ đầu kia.
:::

::: evidence ev:protein-in-coli (Một protein di chuyển nhanh thế nào trong một vi khuẩn sống?)
*Câu hỏi.* Hệ số khuếch tán của một protein bên trong một tế bào sống là bao nhiêu?

*Phương pháp.* Các tế bào *Escherichia coli* tạo ra protein huỳnh quang xanh. Một tia laser phá hủy ánh sáng ở một đầu của tế bào. Một máy ảnh rồi ghi lại cách ánh sáng trở nên đều lại, và một phép khớp với định luật khuếch tán cho $D$ của mỗi tế bào.

*Đối chứng.* Tia laser có thể làm nóng hoặc hại tế bào. Vì vậy các tế bào đó được đo theo cách thứ hai, trong đó một tia chớp bật ánh sáng của protein tại một chỗ. Ở 34 tế bào, hai giá trị của $D$ khớp nhau: tỉ số của chúng là 1,1, với sai số 0,15.

*Kết quả.* Ở 120 tế bào, $D$ là \qty{7.7}{\micro m^2/s}, với độ lệch chuẩn 2,5 giữa các tế bào. Một protein lớn hơn, khối lượng 72 kilodalton thay cho 27, chỉ có \qty{2.5}{\micro m^2/s} [@elowitz1999].

*Loại trừ.* Nó loại trừ khả năng protein di chuyển trong tế bào này tự do như trong nước, nơi $D$ lớn gấp khoảng mười lần.

*Còn bỏ ngỏ.* Một con số cho cả tế bào không nói điều gì làm chậm protein: sự chật chội, những lần dừng ngắn ở các đối tác, hay cả hai. Nó đúng cho một dòng và một loại protein.
:::

::: check chk:sugar-cube
Một phân tử cần \qty{0.1}{s} để khuếch tán qua một tế bào. Nó cần bao lâu để qua một tế bào rộng gấp năm lần?
:::

::: check chk:mean-zero
Vị trí trung bình của một đám người đi ngẫu nhiên vẫn ở mức không. Thế mà đám đó lan ra. Làm sao cả hai điều đều đúng được?
:::

::: check chk:hot-pan
Một người bạn nói: "Khuếch tán chậm, nên tế bào không dùng được nó." Câu này thiếu gì?
:::
