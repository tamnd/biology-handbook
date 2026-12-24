---
title: Bề mặt trên thể tích
source: content/F1-biology-by-the-numbers/07-surface-to-volume/02-surface-over-volume.md
source_hash: 8226e679
translator: agent:f1-ch07
reviewed_by: ""
---

Con số duy nhất đo tất cả những điều này là [[surface-to-volume-ratio>|tỉ lệ diện tích bề mặt trên thể tích]]: bề mặt của một vật chia cho thể tích của nó. Tập C1 gặp nó cho một tế bào. Ở đây ta xem nó làm gì khi một vật thay đổi kích thước. Với khối lập phương của @eq:f1-07-cube, tỉ lệ là
$$ \frac{S}{V} = \frac{6a^2}{a^3} = \frac{6}{a}. $$ {#eq:f1-07-cube-ratio}

Cạnh $a$ nằm ở dưới. Vậy khối lập phương càng lớn thì tỉ lệ càng nhỏ. Một khối lập phương cạnh một đơn vị có tỉ lệ bằng sáu; một khối lập phương cạnh mười đơn vị có tỉ lệ bằng sáu phần mười, nhỏ hơn mười lần. Bề mặt cho mỗi đơn vị bên trong giảm theo một trên cạnh.

Ít sinh vật sống có dạng khối lập phương, và nhiều tế bào rời gần với hình cầu, nên hãy lấy cả một hình cầu. Một hình cầu bán kính $r$ có bề mặt $4\pi r^2$ và thể tích $\frac{4}{3}\pi r^3$. Chia cái này cho cái kia thì các thừa số $\pi$ và các số bốn triệt tiêu:
$$ \frac{S}{V} = \frac{4\pi r^2}{\frac{4}{3}\pi r^3} = \frac{3}{r}. $$ {#eq:f1-07-ball-ratio}

Dạng thức giống như của khối lập phương: một con số trên một chiều dài. Con số thay đổi theo hình dạng, sáu cho khối lập phương theo cạnh, ba cho hình cầu theo bán kính, nhưng chiều dài luôn ở dưới. Đây là mẫu hình đúng cho mọi hình dạng.

::: definition def:f1-07-scaling (Sự thay đổi tỉ lệ bề mặt trên thể tích theo kích thước)
**Sự thay đổi tỉ lệ bề mặt trên thể tích theo kích thước** là quy tắc cho biết tỉ lệ diện tích bề mặt trên thể tích của một vật thay đổi ra sao khi vật thay đổi kích thước mà giữ nguyên hình dạng. Vì bề mặt tăng theo bình phương của chiều dài còn thể tích theo lập phương, tỉ lệ giảm theo một trên chiều dài:
$$ \frac{S}{V} \propto \frac{1}{L}, $$ {#eq:f1-07-scaling}
trong đó $L$ là một chiều dài bất kì ấn định kích thước, chẳng hạn cạnh của một khối lập phương hoặc bán kính của một hình cầu. Làm một vật dài gấp mười lần, và bề mặt cho mỗi đơn vị bên trong của nó giảm còn một phần mười.
:::

Hình dạng không cần đơn giản, và quy tắc không bận tâm. Lấy một vật bất kì, với mọi chỗ lồi và mọi nếp gấp nó có. Vẽ lại nó với mọi chiều dài dài gấp $L$ lần. Mỗi mảng nhỏ trên da của nó lớn lên theo hai hướng, nên nó thành lớn gấp $L^2$ lần. Mỗi khối nhỏ bên trong lớn lên theo ba hướng, nên nó thành lớn gấp $L^3$ lần. Bề mặt trên thể tích do đó thay đổi theo $L^2/L^3 = 1/L$. Hình dạng đã rơi khỏi phép tính. Điều quan trọng chỉ là hình dạng được giữ nguyên.

Hãy đọc kĩ mấy chữ "giữ nguyên hình dạng". Chúng là lối thoát. Một vật lớn lên mà đồng thời trở nên dẹt, hoặc dài, hoặc gấp nếp, thì đã thay đổi hình dạng và không nằm trong @eq:f1-07-scaling chút nào. @sec:fold-branch-and-flatten là câu chuyện về các sinh vật sống chọn lối thoát. Trước hết, hãy xem tỉ lệ giảm bao xa khắp sự sống.

## Từ một vi khuẩn đến một cơ thể

Đặt ba kích thước cạnh nhau: một vi khuẩn rộng khoảng một micromet, một tế bào của chính bạn rộng khoảng hai mươi micromet, và cả cơ thể bạn cao khoảng một mét. Xem mỗi vật như một khối lập phương hoặc hình cầu thô và đọc tỉ lệ diện tích bề mặt trên thể tích của nó. Ba vật nằm cách nhau rất xa.

::: estimate est:f1-07-three-ratios (Tỉ lệ cho một vi khuẩn, một tế bào và một cơ thể)
Xem mỗi vật như một khối lập phương thô cạnh $L$ và dùng $S/V = 6/L$ từ @eq:f1-07-cube-ratio. Một vi khuẩn $L = \qty{1}{\micro m}$ có
$$ \frac{S}{V} \approx \frac{6}{\qty{1}{\micro m}} = \qty{6}{\micro m^{-1}} = \qty{6e6}{m^{-1}}. $$
Một tế bào của bạn, ở $L = \qty{20}{\micro m}$, có $S/V \approx 6/20 = \qty{0.3}{\micro m^{-1}} = \qty{3e5}{m^{-1}}$. Cả cơ thể bạn, ở $L = \qty{1}{m}$, có $S/V \approx \qty{6}{m^{-1}}$. Từ vi khuẩn đến cơ thể, tỉ lệ giảm từ khoảng $\qty{6e6}{m^{-1}}$ xuống khoảng $\qty{6}{m^{-1}}$, một lần giảm triệu lần. Mỗi con số này chỉ đúng tới khoảng một thừa số mười, vì một tế bào và một cơ thể không phải là khối lập phương thật, nhưng khoảng cách triệu lần quá rộng để hình dạng khép lại được.
:::

Vậy phần da phục vụ mỗi đơn vị bên trong bạn ít hơn khoảng một triệu lần so với phần da phục vụ mỗi đơn vị của một vi khuẩn. Điều này trả lời câu Dự đoán thứ nhất: thừa số là một triệu, không phải một nghìn và không phải mười. @fig:f1-07-ratio-falls vẽ ba vật trên một đường đi xuống, với chiều rộng của cơ thể ở dưới và tỉ lệ ở bên.

::: figure fig:f1-07-ratio-falls {fig=f1-07-ratio-falls width=0.85 alt="Một biểu đồ với lũy thừa của mười trên cả hai trục. Dọc dưới đáy, chiều rộng của một cơ thể từ một micromet đến mười mét. Dọc bên cạnh, tỉ lệ diện tích bề mặt trên thể tích theo đơn vị một trên mét, từ một đến mười triệu. Một đường thẳng đi xuống từ trên trái tới dưới phải, từ khoảng sáu triệu ở một micromet xuống còn vài đơn vị ở một mét. Ba điểm nằm trên đường: một vi khuẩn ở một micromet với tỉ lệ gần sáu triệu, một tế bào người ở hai mươi micromet với tỉ lệ gần ba trăm nghìn, và cả một người ở một mét với tỉ lệ gần sáu. Mỗi bước dọc một trục là một thừa số mười, và đường đi xuống một bước cho mỗi bước đi ngang, cho thấy tỉ lệ giảm theo một trên chiều dài."}
Tỉ lệ diện tích bề mặt trên thể tích theo chiều rộng của một cơ thể, mỗi trục theo lũy thừa của mười. Đường đi xuống một bước cho mỗi bước đi ngang: tỉ lệ giảm theo một trên chiều dài. Một vi khuẩn, một tế bào người và một người nằm cách nhau một triệu lần từ đầu này sang đầu kia.
:::

Lần giảm đó là toàn bộ bài toán của việc lớn. Một vi khuẩn có nhiều da so với khối lượng của nó đến mức nó có thể lấy vào toàn bộ thức ăn và thở ra toàn bộ chất thải qua lớp da ấy, mà vẫn dư. Cơ thể bạn có ít da đến mức làn da trần của nó không bao giờ có thể nuôi phần bên trong. Mục sau đo vì sao, bằng cách biến lớp da mỏng của một cơ thể lớn thành một khoảng thời gian: thời gian thức ăn cần để đến được giữa.

::: check chk:f1-07-ratio-of-a-ball
Trứng cầu gai là một hình cầu rộng khoảng \qty{100}{\micro m}. Dùng @eq:f1-07-ball-ratio để tìm tỉ lệ diện tích bề mặt trên thể tích của nó. Nó lớn hơn hay nhỏ hơn tỉ lệ của một tế bào của bạn, rộng khoảng \qty{20}{\micro m}?
:::

::: check chk:f1-07-same-shape
Hai con vật có cùng hình dạng, nhưng một con cao gấp đôi con kia. Tỉ lệ diện tích bề mặt trên thể tích của con nào lớn hơn, và lớn hơn theo thừa số nào? Con nào trong hai con mất nhiệt nhanh hơn so với trọng lượng của nó?
:::

::: check chk:f1-07-why-six
Con số trên tử của tỉ lệ là sáu cho một khối lập phương và ba cho một hình cầu. Hãy giải thích trong một câu vì sao con số thay đổi theo hình dạng nhưng chiều dài luôn ở dưới mẫu.
:::
