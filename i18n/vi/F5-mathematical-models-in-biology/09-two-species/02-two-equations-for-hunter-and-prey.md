---
title: Hai phương trình cho kẻ săn và con mồi
source: content/F5-mathematical-models-in-biology/09-two-species/02-two-equations-for-hunter-and-prey.md
source_hash: "bee0bf33"
translator: agent:f5-ch09
reviewed_by: ""
---

Một con linh miêu đi săn để lại trên tuyết một dấu vết, cuối dấu vết là một dãy bước nhảy dài. Có dãy kết thúc ở một nhúm lông trắng, có dãy kết thúc ở chỗ không có gì. Bây giờ ta gộp những cuộc săn như thế, hàng nghìn cuộc, vào bốn con số.

Gọi $x$ là số con mồi và $y$ là số kẻ săn mồi. Ta đếm thỏ trên mỗi kilômét vuông và linh miêu trên mỗi 100 kilômét vuông, để cả hai con số đều dễ nói. Từ Chương 3, Tốc độ thay đổi, ta lấy [[rate-equation|phương trình tốc độ]]: một phương trình nói một con số thay đổi nhanh bao nhiêu, khi biết giá trị của nó lúc này. Câu chuyện của mục trước có bốn dòng chảy, nên có bốn số hạng.

$$ \frac{dx}{dt} = a x - b x y $$ {#eq:f5-09-prey}

$$ \frac{dy}{dt} = d x y - c y $$ {#eq:f5-09-hunter}

Nói bằng lời: con mồi được thêm số sinh ra và mất số bị ăn. Kẻ săn mồi được thêm nhờ ăn và mất số chết đi.

::: model mod:f5-09-lotka-volterra (Kẻ săn và con mồi của Lotka và Volterra) {lean="none: a set of assumptions and a pair of equations, with no statement to prove"}
**Giả định:** hai loại, trộn đều, không có tuổi, không có mùa, không có chỗ trốn và không có loại thứ ba. Con mồi có thức ăn vô hạn. Kẻ săn mồi không bao giờ no. Một bữa ăn lập tức biến thành con non.

**Tham số:** cả bốn đều lớn hơn không. Với con mồi, $a$ là số sinh trừ số chết vì nguyên nhân khác, tính trên mỗi con và mỗi năm. Số $b$ nói một kẻ săn mồi dọn sạch con mồi trên đồng nhanh đến đâu. Với kẻ săn mồi, $c$ là số chết trên mỗi con và mỗi năm. Còn $d$ là số con non trên mỗi kẻ săn mồi và mỗi năm cho mỗi đơn vị con mồi.

**Hỏng khi:** một trong những điều này có ảnh hưởng. Ta sẽ thấy là có.
:::

Cặp này được gọi là các phương trình [[lotka-volterra-predation>|Lotka và Volterra về vật ăn thịt và con mồi]], và Tập L2 dùng nó ngoài thực địa. Có một trường hợp giới hạn kiểm tra rất nhanh. Khi không có kẻ săn mồi, $y = 0$ và @eq:f5-09-prey nói $dx/dt = ax$: con mồi tăng không dừng, như trong [[exponential-growth>|tăng trưởng theo tiềm năng sinh học]], nơi mỗi năm nhân với cùng một hệ số. Khi không có con mồi, @eq:f5-09-hunter nói $dy/dt = -cy$, và kẻ săn mồi tàn dần.

## Theo dõi chúng bằng tay

Hãy lấy những con số bịa ra cho dễ tính: $a = 0.8$ và $c = 0.5$ mỗi năm, $b = 0.04$ và $d = 0.01$ theo đơn vị của chúng. Bắt đầu với 100 thỏ và 20 linh miêu, và đi từng bước nửa năm. Ở mỗi bước, tính bốn dòng chảy và nhân mỗi dòng với một phần hai.

| Năm | Thỏ $x$ | Linh miêu $y$ | Thỏ sinh ra | Thỏ bị ăn | Linh miêu sinh ra | Linh miêu chết |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 100 | 20 | 40 | 40 | 10 | 5 |
| 0,5 | 100 | 25 | 40 | 50 | 12,5 | 6,2 |
| 1 | 90 | 31,2 | 36 | 56,2 | 14,1 | 7,8 |
| 1,5 | 69,8 | 37,5 | 27,9 | 52,3 | 13,1 | 9,4 |
| 2 | 45,3 | 41,2 | | | | |

Hãy tự làm dòng thứ ba: 90 thỏ cộng 36 con sinh ra trừ 56,2 con bị ăn còn 69,8. Linh miêu vẫn tăng trong khi thỏ đã giảm. Rồi thức ăn thiếu dần. Đi tiếp thì linh miêu cũng giảm, thỏ trở lại, và mọi chuyện bắt đầu lần nữa.

Không có gì bên ngoài thúc đẩy điều này. Trong các phương trình không có mùa đông, không có bệnh tật và không có kế hoạch nào.

## Bốn phần của một vòng

Khi nào mỗi con số đứng yên? Hãy viết phương trình đầu thành $x(a - by)$. Khi có con mồi, nó bằng không khi $y = a/b$. Viết phương trình thứ hai thành $y(dx - c)$: nó bằng không khi $x = c/d$. Hai đường này là các [[nullcline|nullcline]] của Chương 5, Đường pha và mặt phẳng pha: những đường mà trên đó một trong hai con số không thay đổi. Ở nơi chúng cắt nhau, cả hai đứng yên:

$$ x^* = \frac{c}{d}, \qquad y^* = \frac{a}{b}. $$ {#eq:f5-09-rest}

Số con mồi khi đứng yên chỉ chứa các tốc độ của kẻ săn mồi, và số kẻ săn mồi khi đứng yên chỉ chứa các tốc độ của con mồi.

::: example ex:f5-09-rest-point (Thỏ và linh miêu sẽ đứng yên ở đâu)
Với $c$ bằng 0,5 và $d$ bằng 0,01, thỏ đứng yên ở $x^* = 0.5/0.01 = 50$ con trên mỗi kilômét vuông. Với $a$ bằng 0,8 và $b$ bằng 0,04, linh miêu đứng yên ở $y^* = 0.8/0.04 = 20$ con trên mỗi 100 kilômét vuông.

Hãy kiểm tra bằng các dòng chảy. Thỏ sinh ra: $0.8 \times 50 = 40$ mỗi năm. Thỏ bị ăn: $0.04 \times 50 \times 20 = 40$ mỗi năm. Linh miêu chết: $0.5 \times 20 = 10$. Linh miêu sinh ra: $0.01 \times 50 \times 20 = 10$.
:::

Hai đường này cắt [[phase-plane|mặt phẳng pha]], mặt phẳng có mỗi con số trên một trục, thành bốn phần. Trong mỗi phần, dấu của hai tốc độ là cố định. @fig:f5-09-four-quarters đi qua cả bốn.

::: mechanism mech:f5-09-four-quarters (Một lần đi quanh vòng)
1. **Nhiều thỏ, ít linh miêu.** Thức ăn dồi dào và linh miêu sinh ra nhanh hơn chết đi. Số thỏ sinh ra vẫn nhiều hơn số bị ăn. Cả hai tăng.
2. **Nhiều thỏ, nhiều linh miêu.** Số thỏ bị ăn nhiều hơn số sinh ra. Thỏ giảm, trong khi linh miêu còn tăng.
3. **Ít thỏ, nhiều linh miêu.** Có quá ít cái ăn. Cả hai giảm.
4. **Ít thỏ, ít linh miêu.** Thỏ được yên và tăng lên. Linh miêu còn giảm, cho đến khi lại có thức ăn.

::: figure fig:f5-09-four-quarters {fig=f5-09-four-quarters width=1 alt="Bốn phần hình, mỗi phần có một mặt phẳng pha nhỏ với một góc tô xám và một mũi tên trong đó, bên dưới là một con thỏ và một con linh miêu, mỗi con kèm một mũi tên lên hoặc xuống. Phần 1, góc dưới bên phải: cả hai lên. Phần 2, góc trên bên phải: thỏ xuống, linh miêu lên. Phần 3, góc trên bên trái: cả hai xuống. Phần 4, góc dưới bên trái: thỏ lên, linh miêu xuống."}
Thỏ đi sang phải và linh miêu đi lên. Mũi tên trong góc tô xám chỉ chiều của thời gian.
:::
:::

Vậy vòng đi chỉ theo một chiều: ngược chiều kim đồng hồ, khi con mồi nằm trên trục ngang. Con mồi có thời tốt nhất trước, và kẻ săn mồi theo sau. @fig:f5-09-loop-and-waves cho thấy cùng một lượt chạy theo hai cách.

::: figure fig:f5-09-loop-and-waves {fig=f5-09-loop-and-waves width=1 alt="Phần a: trong 25 năm, một đường cong liền cho thỏ dao động giữa 20 và 100, một đường đứt nét cho linh miêu dao động giữa 10 và 35, với các đỉnh muộn hơn khoảng hai năm. Phần b: cùng lượt chạy ấy trong mặt phẳng thỏ và linh miêu là một vòng kín, đi ngược chiều kim đồng hồ quanh một điểm ở 50 thỏ và 20 linh miêu."}
Một lượt chạy từ 100 thỏ và 20 linh miêu. (a) Theo thời gian: đỉnh của linh miêu đến sau đỉnh của thỏ 1,9 năm. (b) Trong mặt phẳng pha, lượt chạy là một vòng, và một vòng mất 10,4 năm. Các con số là bịa ra.
:::

::: check chk:f5-09-which-quarter
Có 30 thỏ và 35 linh miêu, với các con số của ví dụ. Đây là phần nào? Hãy tính cả hai tốc độ thay đổi và kiểm tra dấu của chúng.
:::

::: check chk:f5-09-better-hares
Thức ăn tốt hơn nâng $a$ từ 0,8 lên 1,0 mỗi năm. Con số nào trong hai con số đứng yên thay đổi, và thành bao nhiêu?
:::
