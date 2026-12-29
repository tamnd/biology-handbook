---
title: Những màu lẫn sang nhau
source: content/F7-laboratory-methods/15-one-cell-at-a-time/04-colours-that-spill-over.md
source_hash: "c08fdaac"
translator: agent:f7-ch15
reviewed_by: ""
---

Hãy giơ một chiếc lá trước ngọn đèn và nhìn nó qua một tấm nhựa vàng. Chiếc lá xanh, vậy mà bạn vẫn thấy nó, vì lá xanh cũng cho một ít ánh sáng vàng. Một đầu dò đứng sau cửa sổ vàng gặp đúng chuyện rắc rối ấy. Nó thấy mọi ánh sáng lọt qua cửa sổ, và nó không có cách nào biết thuốc nhuộm nào đã gửi ánh sáng đến.

Với hai thuốc nhuộm, bạn muốn hỏi hai câu về một tế bào. Nó có mang protein thứ nhất không? Nó có mang protein thứ hai không? Bạn đánh dấu một protein bằng màu lục và một protein bằng màu vàng. Rồi bạn thấy những tế bào chỉ có thuốc lục dường như cũng hơi vàng.

## Một thuốc nhuộm, hai cửa sổ

Một thuốc nhuộm phát sáng cho ánh sáng trải trên một dải màu, có một đỉnh và một cái đuôi dài về phía đỏ. Một cửa sổ cho một khoảng màu đi qua. Cái đuôi của thuốc lục với sang cửa sổ vàng.

::: definition def:f7-15-spillover (Sự lẫn màu của một thuốc nhuộm) {lean="none: a measured property of a dye and a detector"}
**Sự lẫn màu của một thuốc nhuộm** là phần ánh sáng của nó rơi vào cửa sổ của một thuốc nhuộm khác. Nó thuộc về thuốc nhuộm cùng với các cửa sổ, các đầu dò và cách chỉnh chúng.
:::

Phần ấy lớn bao nhiêu? Hãy đo những tế bào mang một thuốc nhuộm và không có thuốc nào khác. Trong 100 đơn vị ánh sáng của thuốc lục, 80 rơi vào cửa sổ lục và 20 rơi vào cửa sổ vàng. Trong 100 đơn vị của thuốc vàng, 90 rơi vào cửa sổ vàng và 10 vào cửa sổ lục. Đây là số liệu tự đặt, chọn sao cho bạn tính được với chúng. @fig:f7-15-spillover vẽ chúng ra.

| Trong 100 đơn vị từ | cửa sổ lục | cửa sổ vàng |
| --- | --- | --- |
| thuốc nhuộm lục | 80 | 20 |
| thuốc nhuộm vàng | 10 | 90 |

Hãy đọc bảng theo hàng. Mỗi hàng là một mẫu có một thuốc nhuộm. Không hàng nào đo được bằng một tế bào mang cả hai. Vì thế các đối chứng một màu không phải là thủ tục cho có: chúng *chính là* cái bảng.

::: figure fig:f7-15-spillover {fig=f7-15-spillover width=1 alt="Phía trên là hai đường cong theo màu của ánh sáng: một thuốc nhuộm lục và một thuốc nhuộm vàng. Một vạch ngăn cửa sổ lục với cửa sổ vàng. Của thuốc lục, 80 trong 100 đơn vị rơi vào cửa sổ lục và 20 vào cửa sổ vàng; của thuốc vàng là 10 và 90. Phía dưới là hai biểu đồ chấm có bốn nhóm. Trước khi sửa, các nhóm nghiêng về phía nhau; sau khi sửa, chúng đứng ở bốn góc của một hình vuông."}
Hai thuốc nhuộm có ánh sáng chồng lên nhau. Ở trên là ánh sáng của mỗi thuốc và hai cửa sổ. Ở dưới là bốn nhóm tế bào trước và sau khi sửa: không thuốc, lục, vàng, và cả hai. Số liệu tự đặt.
:::

## Hai phương trình cho hai ẩn

Một tế bào phát ra $g$ đơn vị ánh sáng từ thuốc lục và $y$ đơn vị từ thuốc vàng. Hai cửa sổ đọc được
$$ G = 0.8\,g + 0.1\,y, \qquad Y = 0.2\,g + 0.9\,y. $$ {#eq:f7-15-windows}
Nói bằng lời: cửa sổ lục thấy phần lớn ánh sáng của thuốc lục và một ít của thuốc vàng, còn cửa sổ vàng thì ngược lại. Bạn có $G$ và $Y$. Bạn muốn có $g$ và $y$.

::: derivation der:f7-15-unmix (Lấy phần lẫn ra) {lean="none: two linear equations with numbers of an example"}
Trước hết khử $y$. Lấy chín lần phương trình thứ nhất rồi trừ đi phương trình thứ hai:
$$ 9G - Y = 7.2\,g - 0.2\,g + 0.9\,y - 0.9\,y = 7\,g. $$
Bây giờ khử $g$. Lấy bốn lần phương trình thứ hai rồi trừ đi phương trình thứ nhất:
$$ 4Y - G = 0.8\,g - 0.8\,g + 3.6\,y - 0.1\,y = 3.5\,y. $$
Vậy ánh sáng của mỗi thuốc nhuộm là
$$ g = \frac{9G - Y}{7}, \qquad y = \frac{2\,(4Y - G)}{7}. $$ {#eq:f7-15-unmix}
:::

Trong các bài báo, bước này có tên là *bù màu* (compensation). Năm 1977 Michael Loken, David Parks và Leonard Herzenberg đã làm việc này với hai thuốc nhuộm trên tế bào chuột nhắt [@loken1977].

::: example ex:f7-15-one-cell-corrected (Một tế bào, đã sửa)
Một tế bào cho số đọc 850 ở cửa sổ lục và 650 ở cửa sổ vàng. Khi đó
$$ g = \frac{9 \times 850 - 650}{7} = \frac{7000}{7} = 1000 $$
và
$$ y = \frac{2 \times (4 \times 650 - 850)}{7} = \frac{3500}{7} = 500. $$
Hãy đặt chúng trở lại để thử. Cửa sổ lục phải đọc $0.8 \times 1000 + 0.1 \times 500 = 850$, và cửa sổ vàng $0.2 \times 1000 + 0.9 \times 500 = 650$. Khớp. Trước khi sửa, hai màu trông gần bằng nhau. Thật ra tế bào có ánh sáng từ thuốc lục nhiều gấp đôi.
:::

Bây giờ lấy một tế bào chỉ có thuốc lục, $g = 1000$. Nó cho số đọc 800 và 200. Nếu không sửa thì số 200 trông như một màu vàng yếu. Nếu sửa thì $y = 2 \times (4 \times 200 - 800)/7 = 0$.

## Điều mà phép sửa không trả lại được

Chấm của các tế bào một màu không rơi hết vào số không. Chúng rải quanh số không, có chấm nằm dưới nó. Đó có phải là lỗi không?

Không. Ánh sáng đến thành từng phần nhỏ, và đầu dò đếm các phần ấy. Giả sử đơn vị của chúng ta là số phần đếm được. Khi đó một số đếm 800 dao động khoảng $\sqrt{800} = 28$ từ tế bào này sang tế bào khác, và một số đếm 200 dao động khoảng 14. Phép sửa trừ đi các giá trị ở giữa, còn dao động thì ở lại.

::: estimate est:f7-15-noise-after (Số không rộng bao nhiêu?)
Với tế bào lục, ánh sáng vàng là $y = (8Y - 2G)/7$. Các dao động cộng lại theo bình phương, như Tập F4 đã cho thấy với một hiệu:
$$ \frac{\sqrt{(8 \times 14)^2 + (2 \times 28)^2}}{7} = \frac{125}{7} = 18. $$
Một tế bào không có thuốc vàng cho số đọc 0, cộng trừ 18. Một tế bào không có thuốc nào cho số đọc 0 mà hầu như không dao động. Vậy một vạch cho "vàng" lấy từ các tế bào không nhuộm thì quá thấp đối với những tế bào lục rực sáng.
:::

Vì thế đám mây của các tế bào lục rộng hơn theo chiều vàng, ngay cả sau một phép sửa hoàn hảo. Mario Roederer đã chỉ ra bề rộng này từ đâu mà có, và nó không phải là dấu hiệu của một phép sửa sai [@roederer2001]. Lối thoát là thêm một đối chứng nữa: những tế bào có mọi thuốc nhuộm trừ một. Với hai thuốc, đó là các tế bào chỉ có thuốc lục.

Ở đây cái gì được đo, và cái gì là giả định? Cái được đo là ánh sáng trong hai cửa sổ. Cái được giả định là bảng tỉ lệ giống nhau ở mọi tế bào, và ánh sáng của hai thuốc cộng vào nhau. Điều này hỏng khi có người chỉnh lại một đầu dò sau khi đã đo các đối chứng. Nó hỏng khi một đầu dò nhận nhiều ánh sáng đến mức không đếm thêm được nữa. Và nó hỏng khi một thuốc nhuộm bị phân huỷ trong khoảng giữa lúc đo đối chứng và lúc đo mẫu.

::: check chk:f7-15-both-or-one
Một tế bào cho số đọc 820 ở cửa sổ lục và 380 ở cửa sổ vàng. Hãy dùng @eq:f7-15-unmix. Nó mang những thuốc nhuộm nào, và mỗi thuốc bao nhiêu?
:::

::: check chk:f7-15-wrong-control
Một nhóm dùng hai thuốc nhuộm. Làm đối chứng, họ đã đo các tế bào không nhuộm và các tế bào mang cả hai thuốc. Họ không thể biết con số nào trong bảng?
:::
