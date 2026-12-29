---
title: Cái giá của đường về
source: content/M2-metabolism/09-making-and-storing-glucose/03-the-price-of-the-way-back.md
source_hash: "271d0242"
translator: agent:m2-ch09
reviewed_by: ""
---

Hãy đặt những đồng xu lên bàn, mỗi đồng là một ATP hoặc GTP. Cho một glucose đi xuống thành hai pyruvate, và lấy một đồng hoặc đặt một đồng xuống ở mỗi bước đòi hỏi điều đó. Rồi cho hai pyruvate đi ngược lên. Lúc kết thúc, túi tiền của bạn không giống lúc bắt đầu.

## Đếm các đồng xu

Một GTP tính ngang một ATP. Một enzyme chuyển phosphate cuối từ chất này sang chất kia, và bước này nằm gần cân bằng. Mọi con số đều tính cho một glucose, nên mỗi bước với ba carbon được tính hai lần.

| Chỗ trên con đường | Đi xuống, với đường phân | Đi lên, với tân tạo glucose |
| --- | --- | --- |
| glucose và glucose 6-phosphate | trả 1 | 0 |
| fructose 6-phosphate và fructose 1,6-bisphosphate | trả 1 | 0 |
| 1,3-bisphosphoglycerate và 3-phosphoglycerate | kiếm 2 | trả 2 |
| phosphoenolpyruvate và pyruvate | kiếm 2 | trả 4 |
| *Tổng* | kiếm 2 | trả 6 |

Một cặp electron trong NADH đi vào hai lần trên đường lên, và đi ra hai lần trên đường xuống, nên với NADH thì sổ sách cân bằng. Với đường lên từ pyruvate, tổng của mọi bước là

$$\begin{aligned} & 2\,\text{pyruvate} + 4\,\text{ATP} + 2\,\text{GTP} + 2\,\text{NADH} + 6\,\mathrm{H_2O} \\ & \quad \rightarrow \text{glucose} + 4\,\text{ADP} + 2\,\text{GDP} + 6\,\mathrm{P_i} + 2\,\text{NAD}^+ + 2\,\mathrm{H^+} \end{aligned}$$

Chúng tôi đã kiểm tra số nguyên tử và điện tích của từng bước và của tổng bằng một chương trình ngắn, từ các công thức trong Rhea ở pH 7,3 [@bansal2022].

Bây giờ hãy cộng thêm đường xuống. Glucose và pyruvate triệt tiêu, và NADH cũng vậy. Còn lại là

$$4\,\text{ATP} + 4\,\mathrm{H_2O} \rightarrow 4\,\text{ADP} + 4\,\mathrm{P_i} + 4\,\mathrm{H^+}$$

Một glucose đi xuống rồi trở về, và bốn ATP đã bị nước cắt. Không có gì khác thay đổi.

## Có thể không tốn gì không?

Đây có phải là một lỗi của tế bào không? Một tế bào khác có thể đi xuống rồi đi lên mà không mất gì không? Vài dòng đại số trả lời câu hỏi này cho mọi cặp con đường, đã biết hay chưa biết. Năng lượng tự do cộng được: $\Delta G$ của một đường đi là tổng $\Delta G$ của các bước ([[gibbs-free-energy|năng lượng tự do]], Tập F2).

::: proposition prop:m2-09-both-ways-cost (Đi cả hai chiều thì tốn)
Cho một đường đi biến A thành B và dùng những chất khác trên đường, và một đường đi thứ hai biến B trở lại thành A. Nếu cả hai đường đều có $\Delta G < 0$ ở cùng những nồng độ, thì thay đổi thực của cả vòng, vốn là một phản ứng chỉ gồm những chất khác ấy, có $\Delta G < 0$. Vậy có một thứ khác đã bị dùng hết.
:::

::: proof
Viết đường thứ nhất là A + X → B + Y, trong đó X thay cho mọi chất khác đi vào và Y thay cho mọi chất khác đi ra. Độ thay đổi năng lượng tự do của nó là $\Delta G_1$. Viết đường thứ hai là B + U → A + V, với $\Delta G_2$.

Cộng hai đường. A và B mỗi chất đứng một lần ở mỗi vế, và chúng triệt tiêu. Còn lại là X + U → Y + V.

Ở những nồng độ cố định, mỗi chất có một năng lượng tự do cố định cho mỗi mol. $\Delta G$ của một phản ứng là tổng của các sản phẩm trừ tổng của các cơ chất. Trong tổng của hai đường, các số hạng của A và của B cũng triệt tiêu, nên phản ứng thực có

$$\Delta G = \Delta G_1 + \Delta G_2$$

Cả hai số hạng ở vế phải đều nhỏ hơn không, nên tổng của chúng nhỏ hơn không.

Bây giờ giả sử không có gì khác bị dùng hết. Khi đó X và U gộp lại giống hệt Y và V gộp lại, mỗi số hạng ở vế này cũng đứng ở vế kia, và $\Delta G = 0$. Điều này mâu thuẫn với $\Delta G < 0$. Vậy những chất khác đã thay đổi.
:::

Chứng minh này không nói phải trả *bao nhiêu*. Nó nói rằng cái giá lớn hơn không, và cái giá là tổng của hai lần xuôi dốc. Một con đường chạy gần cân bằng theo cả hai chiều sẽ gần như không tốn gì, và cũng gần như không chạy. Chứng minh giả định rằng các nồng độ là như nhau cho cả hai đường. Nếu glucose bị phân giải trong cơ lúc này và được làm lại trong gan về sau, mỗi nơi có nồng độ riêng, và một bước gần cân bằng có thể đi xuống ở đây và đi lên ở kia.

::: check chk:m2-09-free-return
Một người bạn vẽ ra một enzyme mới biến fructose 1,6-bisphosphate và ADP thành fructose 6-phosphate và ATP. Cùng với phosphofructokinase, nó sẽ tạo thành một vòng không dùng gì cả. Mệnh đề nói gì về hai chiều ấy?
:::

## Khi cả hai chiều chạy cùng lúc

::: definition def:m2-09-substrate-cycle (Chu trình cơ chất) {lean="none: a name for a pattern of reactions in a cell"}
Một **chu trình cơ chất** là một cặp bước ngược chiều nhau chạy cùng lúc trong một tế bào, mỗi bước đều xuôi dốc và có enzyme riêng. Các chất đi vòng tròn, và thay đổi thực là việc cắt ATP.
:::

Các sách cũ hơn gọi nó là chu trình vô ích. Trong tế bào gan của chuột cống đang làm glucose từ alanine, Cohen và cộng sự đi theo carbon-13 và thấy rằng cứ bốn phân tử đi tiếp về phía glucose thì có một phân tử trượt trở lại thành pyruvate [@cohen1981].

Phần lớn thời gian, hai chiều không chạy hết tốc độ cùng nhau. Tế bào làm chậm chiều này trong khi làm nhanh chiều kia, bằng những chất điều hoà ở chỗ thứ hai và bằng các công tắc phosphate ([[allosteric-regulation|điều hoà dị lập thể]] và [[protein-phosphorylation|phosphoryl hoá protein]], Tập M1). Một phân tử nhỏ, fructose 2,6-bisphosphate, làm cả hai việc cùng lúc ở đường vòng thứ hai: nó làm phosphofructokinase nhanh lên và kìm fructose 1,6-bisphosphatase lại [@chandel2021]. Các hormone quyết định có bao nhiêu chất này, và Chương 15 kể phần còn lại.

Một chỗ rò chậm theo chiều kia làm được gì? Đã có hai câu trả lời được đưa ra: sự điều khiển và nhiệt.

::: example ex:m2-09-small-push (Một cú đẩy nhỏ với tác động lớn)
Các con số tự đặt. Trong một tế bào, 100 phân tử đi tới trong một giây và 90 phân tử đi lui, nên thực ra 10 phân tử đi tới. Một tín hiệu nâng số thứ nhất lên một phần mười và hạ số thứ hai xuống một phần mười.

$$110 - 81 = 29$$

Dòng thực đã tăng từ 10 lên 29, gần gấp ba, dù mỗi enzyme chỉ thay đổi một phần mười. Không có đường lui, tăng thêm một phần mười sẽ cho 11 thay vì 10. Cái giá của tay nắm tinh tế này là 90 ATP trong một giây.
:::

Nhiệt là điều người ta từng nói về ong nghệ. Những côn trùng này bay trong thời tiết mát, và cơ bay của chúng phải ấm trước khi làm việc. Chúng có sưởi ấm cơ bằng một chu trình cơ chất không?

::: evidence ev:m2-09-bee-cycle (Một chu trình có sưởi ấm con ong nghệ không?)
*Câu hỏi.* Vòng giữa fructose 6-phosphate và fructose 1,6-bisphosphate có phải là một lò sưởi không?

*Phương pháp.* Eric Newsholme và cộng sự đã thấy rằng cơ bay của ong nghệ chứa fructose 1,6-bisphosphatase nhiều gấp ít nhất 30 lần so với các mô khác [@newsholme1972]. Sau đó Michael Clark và cộng sự đo vòng này trong ong sống, bằng một dấu phóng xạ bị mất đi trong vòng và một dấu ở lại [@clark1973].

*Quan sát.* Khi bay thì không có vòng nào. Ở ong đang nghỉ, không thấy vòng nào ở 27 °C, thấy một ít ở 21 °C, và 10,4 micromol trong một phút cho mỗi gam ở 5 °C.

*Kết quả.* Lấy 50 đến 65 kilôjun cho một mol ATP, thì vòng này ở 5 °C cho khoảng 10 milioát cho mỗi gam. Việc đốt đường khi bay, với tốc độ nêu trong cùng bài báo, cho khoảng 950. Con số ấy lớn gấp khoảng một trăm lần.

*Loại trừ.* Rằng chu trình này là lò sưởi chính của một con ong sẵn sàng bay. Công trình về sau thấy rằng phần lớn các loài ong nghệ ở Bắc Mỹ có ít enzyme này, quá ít để cho nhiều nhiệt [@staples2004].

*Còn bỏ ngỏ.* Nó có giúp một con ong nhỏ đang nghỉ hay không.
:::

::: check chk:m2-09-net-flow
Trong một tế bào, 40 phân tử đi tới và 30 phân tử đi lui trong một giây. (a) Dòng thực là bao nhiêu, và vòng này dùng bao nhiêu ATP? (b) Đường lui dừng hẳn. Bây giờ dòng thực là bao nhiêu, và tiết kiệm được bao nhiêu ATP?
:::
