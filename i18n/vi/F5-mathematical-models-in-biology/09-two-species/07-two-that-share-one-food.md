---
title: Hai loài chung một thức ăn
source: content/F5-mathematical-models-in-biology/09-two-species/07-two-that-share-one-food.md
source_hash: "514b6732"
translator: agent:f5-ch09
reviewed_by: ""
---

Hãy lấy một giọt nước từ một bình hoa cũ và nhìn nó dưới kính hiển vi. Một thứ giống như đế giày bơi qua vùng sáng, quay quanh trục dài của nó và va vào mọi thứ. Đó là *Paramecium*, một tế bào, gần giới hạn mà mắt nhìn thấy được. Có nhiều loài. Hai loài trong số đó, *P. caudatum* lớn và *P. aurelia* nhỏ, ăn cùng một loại vi khuẩn.

Không loài nào ăn loài kia. Nhưng cái gì loài này ăn thì loài kia không có được. Gause hỏi từ đó sẽ ra điều gì. @fig:f5-09-paramecium có các số đếm.

::: evidence ev:f5-09-paramecium (Hai loài có thể sống nhờ một thức ăn không?)
*Câu hỏi.* Hai loài sống nhờ cùng một thức ăn chia nhau một ống. Cả hai có ở lại không?

*Phương pháp.* Gause cho cả hai vào những ống chứa 5 xentimét khối nước muối. Mỗi ngày có nước mới với một khẩu phần vi khuẩn cố định. Mỗi ngày một phần mười chất lỏng được lấy ra và các tế bào trong đó được đếm, trong 25 ngày [@gause1934].

*Đối chứng.* Những ống khác, với cùng thức ăn và cùng cách chăm sóc, chỉ chứa một loài.

*Kết quả.* Khi nuôi riêng, mỗi loài tăng lên rồi thoải ra. Trong các ngày 16 đến 25, mẫu chứa trung bình 528 *P. aurelia* hoặc 201 *P. caudatum*. Khi nuôi chung, *P. aurelia* giữ được 341. *P. caudatum* tăng lên 124 vào ngày 8 rồi chìm xuống; trung bình của nó trong các ngày 16 đến 25 là 38 [@muhlbauer2020].

*Loại trừ.* Ý cho rằng hai loài cùng một thức ăn không ảnh hưởng đến nhau miễn là chúng không đánh nhau.

*Còn bỏ ngỏ.* Sau 25 ngày vẫn còn vài *P. caudatum*. Và với vi khuẩn khác và không có chất thải của chúng, *P. caudatum* lại chiếm lợi thế [@gause1934].
:::

::: figure fig:f5-09-paramecium {fig=f5-09-paramecium width=1 alt="Số tế bào trong một mẫu từ ngày 0 đến ngày 25. Phần a, P. aurelia: chấm đặc cho ống nuôi riêng leo lên khoảng 530, vòng tròn rỗng cho ống nuôi chung lên khoảng 340. Phần b, P. caudatum: chấm đặc thoải ra gần 200, vòng tròn rỗng tăng lên 124 vào ngày 8 rồi giảm còn 20 đến 40. Đường cong liền và đứt nét đi theo các chấm và vòng tròn."}
(a) *P. aurelia* và (b) *P. caudatum*, nuôi riêng (chấm đặc) và nuôi chung (vòng tròn rỗng). Các đường là phương trình của mục này với những con số được khớp. Dữ liệu từ [@gause1934].
:::

## Chia sẻ trong một phương trình

Hãy bắt đầu với từng loài một mình. Mỗi loài theo phương trình logistic, với một tốc độ $r$ và một mức $K$. Bây giờ để chúng chia sẻ. Với *P. aurelia*, có số lượng $x$, mỗi *P. caudatum* chiếm chỗ bằng $\alpha$ con cùng loài với nó. Vậy hãy thay đám đông $x$ bằng $x + \alpha y$, và làm như thế ở phía bên kia với $\beta$:

$$ \frac{dx}{dt} = r_1 x \left( 1 - \frac{x + \alpha y}{K_1} \right), \qquad \frac{dy}{dt} = r_2 y \left( 1 - \frac{y + \beta x}{K_2} \right). $$ {#eq:f5-09-competition}

Đây là các phương trình [[lotka-volterra-competition>|Lotka và Volterra về cạnh tranh]]. Hãy thử chúng bằng tay trước khi đi tiếp. Lấy các con số làm tròn: $K_1 = 540$, $K_2 = 200$, $\alpha = 2.4$ và $\beta = 0.40$.

| Số tế bào $x$, $y$ | Đám đông mà $x$ cảm thấy: $x + 2.4 y$ | Chỗ còn cho $x$ | Đám đông mà $y$ cảm thấy: $y + 0.4 x$ | Chỗ còn cho $y$ |
| --- | --- | --- | --- | --- |
| 100, 50 | 220 | 320 | 90 | 110 |
| 300, 100 | 540 | 0 | 220 | $-20$ |
| 340, 40 | 436 | 104 | 176 | 24 |
| 530, 4 | 540 | 0 | 216 | $-16$ |

Khi còn chỗ, một loài tăng; khi chỗ còn lại nhỏ hơn không, nó giảm. Ở dòng thứ hai, $x$ đứng yên trong khi $y$ giảm. Điều đó tạo chỗ cho $x$, và cứ thế, cho đến khi $y$ mất hẳn.

## Loài nào vào được?

Có một con đường ngắn tới đoạn kết của câu chuyện. Hãy để một loài có ống cho riêng nó đến khi nó đứng yên. Rồi thả vào vài tế bào của loài kia. Chúng có tăng được không?

- *P. aurelia* vào một ống có 200 *P. caudatum*. Đám đông mà nó cảm thấy là $2.4 \times 200 = 480$, dưới mức 540 của nó. Nó tăng được.
- *P. caudatum* vào một ống có 540 *P. aurelia*. Đám đông mà nó cảm thấy là $0.4 \times 540 = 216$, trên mức 200 của nó. Nó không tăng được.

Vậy mô hình để *P. aurelia* thắng từ mọi điểm bắt đầu. Viết bằng chữ: $x$ vào được khi $\alpha K_2 < K_1$, và $y$ vào được khi $\beta K_1 < K_2$. Nếu cả hai điều đúng, mỗi loài đều có thể trở lại khi nó hiếm, và cả hai ở lại. Nhân hai điều với nhau: để cả hai cùng đúng cần $\alpha \beta < 1$. Vậy tính gộp cả hai, mỗi loài phải khắt khe với chính nó hơn là với loài kia.

::: example ex:f5-09-exchange (Bao nhiêu tế bào nhỏ thì bằng một tế bào lớn?)
Phép khớp của chúng tôi với số đếm của Gause cho $\alpha = 2.36$ và $\beta = 0.39$. Số thứ nhất nói rằng một *P. caudatum* chiếm chỗ của 2,36 *P. aurelia*. Nếu chỉ có thức ăn là đáng kể, số thứ hai phải là nghịch đảo của số thứ nhất: $1/2.36 = 0.42$. Nó gần với 0,39.

Gause cũng đo các tế bào. Một *P. aurelia* có thể tích bằng 0,39 thể tích của một *P. caudatum* [@gause1934]. Vậy hai loài chia nhau như thể thức ăn đi theo kích thước, và $\alpha \beta = 2.36 \times 0.39 = 0.92$ gần như không để lại chỗ nào cho cả hai cùng ở lại.
:::

Việc hai loài có cùng nhu cầu không thể cùng ở lại mãi thường được gọi là nguyên lí Gause. Chính Gause viết rằng thiên nhiên có nhiều [[ecological-niche>|ổ sinh thái]], những cách sống với điều kiện khác nhau, nơi khi thì loài này, khi thì loài kia có lợi thế [@gause1934]. Tập L2 theo ý nghĩ đó ra thực địa.

Hãy nhìn cả các chỗ sai của phép khớp. Ở ngày 25, các phương trình cho 390 *P. aurelia* và 61 *P. caudatum*, còn Gause đếm được 350 và 20. Độ lệch điển hình là 31 tế bào. Gause đã thấy lí do: $\alpha$ và $\beta$ không cố định.

::: check chk:f5-09-both-stay
Hai loài mọt trong bột có $K_1 = 100$, $K_2 = 80$, $\alpha = 0.5$ và $\beta = 0.5$. Mỗi loài có vào được khi loài kia đang đứng yên không? Chuyện gì xảy ra với cặp này?
:::

::: check chk:f5-09-plus-and-minus
Trong mô hình kẻ săn và con mồi, hai ảnh hưởng có dấu cộng và dấu trừ. Trong @eq:f5-09-competition chúng có những dấu nào? Điều đó nói gì về dao động?
:::
