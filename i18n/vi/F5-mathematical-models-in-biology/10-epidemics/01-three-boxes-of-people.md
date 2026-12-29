---
title: Ba chiếc ô chứa người
source: content/F5-mathematical-models-in-biology/10-epidemics/01-three-boxes-of-people.md
source_hash: "d3b5b24c"
translator: agent:f5-ch10
reviewed_by: ""
---

Hãy hình dung nhà ăn của một trường nội trú vào bữa sáng. Đây là một ngôi trường bịa ra, có 1 000 người, và tất cả ngủ dưới cùng một mái nhà. Mười người trong đó mắc một bệnh mới, và chưa ai từng mắc bệnh này. Bạn muốn biết một tháng sau nhà ăn sẽ ra sao. Bạn cần biết gì về mỗi người?

Bạn có thể hỏi tên, tuổi, bạn bè và chỗ ngủ. Hãy thử xoay xở với một câu hỏi thôi: *người này đang đứng ở đâu so với căn bệnh?* Có ba câu trả lời. "Tôi còn có thể mắc." "Tôi đang mắc." "Tôi đã khỏi." Vậy hãy chia nhà ăn thành ba nhóm rồi đếm. Số người *cảm nhiễm*, tức những người còn có thể mắc bệnh, là $S$. Số người nhiễm, tức những người đang mắc và có thể truyền bệnh, là $I$. Số người đã khỏi, tức những người đã qua bệnh và an toàn, là $R$. Sáng đầu tiên, $S = 990$, $I = 10$ và $R = 0$.

## Hai mũi tên

Người ta chỉ đi theo một chiều, và có hai bước đi. Bạn có thể mắc bệnh, từ $S$ sang $I$. Bạn có thể khỏi bệnh, từ $I$ sang $R$. Mỗi ngày có bao nhiêu người đi mỗi bước?

*Khỏi bệnh* là bước dễ hơn. Giả sử bệnh kéo dài trung bình bốn ngày. Khi ấy mỗi ngày có khoảng một phần tư số người bệnh khỏi. Phần khỏi mỗi ngày ấy là tốc độ khỏi bệnh, $\gamma$ (gamma), ở đây là \qty{0.25}{d^{-1}}. Số người khỏi trong một ngày là $\gamma I$.

*Mắc bệnh* thì cần tới hai người. Hãy đi theo một người bệnh suốt một ngày ăn uống, học hành và chơi đùa. Lúc đầu gần như ai ở quanh cũng còn có thể mắc bệnh, và giả sử cứ hai ngày thì người này lây cho một người khác. Đó là \qty{0.5}{d^{-1}}: tốc độ lây, $\beta$ (beta). Về sau, vẫn người ấy có một ngày như thế và cơn ho như thế, nhưng một số người ngồi cùng bàn đã qua bệnh rồi. Ho về phía họ thì chẳng gây ra gì. Chỉ phần $S/N$ của bàn ăn còn có thể mắc, với $N$ là tổng số người. Vậy bây giờ một người bệnh tạo ra $\beta S/N$ ca mới mỗi ngày, và tất cả người bệnh cùng tạo ra $\beta S I/N$. @fig:f5-10-three-boxes cho thấy hai bước đi ấy.

::: figure fig:f5-10-three-boxes {fig=f5-10-three-boxes width=1 alt="Phần a: ba ô bo góc xếp thành hàng, S còn có thể mắc, I đang mắc, R đã khỏi. Một mũi tên liền từ S sang I ghi beta S I trên N và một mũi tên liền từ I sang R ghi gamma I. Một mũi tên đứt nét có dấu cộng chạy từ ô I ngược về mũi tên thứ nhất. Phần b: một người bệnh ngồi ở bàn cùng mười người khác. Tám hình để trống, hai hình bị gạch chéo. Trong mười người, chỉ tám người có thể mắc bệnh."}
Mô hình. (a) Mũi tên liền là những người di chuyển. Mũi tên đứt nét là một ảnh hưởng: càng nhiều người bệnh thì những người khác mắc bệnh càng nhanh. (b) Vì sao có phần $S/N$. Người bệnh gặp mười người, và chỉ tám người trong đó còn có thể mắc bệnh.
:::

## Năm ngày tính bằng tay

Bạn đã có đủ mọi thứ để chạy đợt dịch bằng một cây bút chì. Vào ngày 0, số ca mới là $0.5 \times 990 \times 10/1000 = 4.95$, và có $0.25 \times 10 = 2.5$ người khỏi. Vậy ngày mai $S$ là $990 - 4.95 = 985.05$, $I$ là $10 + 4.95 - 2.5 = 12.45$ và $R$ là 2,5. Từ đó hãy làm lại lần nữa. Được phép có những phần lẻ của người: mô hình đếm một số trung bình, không đếm từng khuôn mặt.

| Ngày | $S$ | $I$ | $R$ | Ca mới trong ngày | Khỏi trong ngày |
| --- | --- | --- | --- | --- | --- |
| 0 | 990,0 | 10,0 | 0,0 | 4,95 | 2,50 |
| 1 | 985,0 | 12,4 | 2,5 | 6,13 | 3,11 |
| 2 | 978,9 | 15,5 | 5,6 | 7,57 | 3,87 |
| 3 | 971,3 | 19,2 | 9,5 | 9,31 | 4,79 |
| 4 | 962,0 | 23,7 | 14,3 | 11,4 | 5,92 |
| 5 | 950,6 | 29,2 | 20,2 | | |

Hãy nhìn dọc hai cột cuối. Ngày nào số người mắc cũng nhiều hơn số người khỏi, nên $I$ tăng, và mỗi ngày nó tăng thêm khoảng một phần tư của chính nó. Có mãi như thế không? Cái bảng chưa nói.

Bước một ngày là một bước thô, vì buổi chiều người ta cũng mắc bệnh. Khi bước ngắn dần, cái bảng biến thành ba tốc độ thay đổi. Chương 3, Tốc độ thay đổi, đi chậm rãi qua chỗ này.

::: model mod:f5-10-sir (Mô hình SIR) {lean="none: a model of a population, not a statement of mathematics"}
**Mô hình SIR** chia $N$ người thành người cảm nhiễm, người nhiễm và người đã khỏi, rồi di chuyển họ bằng hai dòng:

$$ \frac{\mathrm{d}S}{\mathrm{d}t} = -\beta \frac{S I}{N}, \qquad \frac{\mathrm{d}I}{\mathrm{d}t} = \beta \frac{S I}{N} - \gamma I, \qquad \frac{\mathrm{d}R}{\mathrm{d}t} = \gamma I. $$

Mô hình giả định rằng ai cũng gặp mọi người khác thường xuyên như nhau, và ai cũng có thể lây cho người khác ngay từ lúc bị nhiễm. Trong mỗi khoảng thời gian ngắn, một phần cố định của số người bệnh khỏi, và người đã khỏi thì an toàn mãi. Không ai tới, đi, sinh ra hay chết.
:::

Hãy đọc to các phương trình lên. Nhóm cảm nhiễm mất đi các ca mới. Nhóm nhiễm nhận các ca mới và mất đi những người khỏi. Nhóm đã khỏi nhận những người ấy. Ô này mất bao nhiêu thì ô sau được bấy nhiêu, nên ba vế phải cộng lại bằng không:

$$ -\beta \frac{S I}{N} + \beta \frac{S I}{N} - \gamma I + \gamma I = 0. $$

Tổng $S + I + R$ luôn bằng $N$. Đây là một phép thử tốt cho một bảng tính bằng tay.

Đơn vị cũng khớp: số người nhân với một tốc độ mỗi ngày thì cho số người mỗi ngày.

Một lời nghiêm trang. Với một căn bệnh gây chết người, ô $R$ chứa cả những người đã mất, vì họ không còn mắc bệnh hay truyền bệnh được nữa. Phương trình không thấy sự khác nhau đó. Chúng ta thì thấy.

::: check chk:f5-10-next-row
Hãy tính hàng của ngày 6 từ hàng của ngày 5. Rồi thử lại: ba số của bạn cộng lại có bằng 1 000 không?
:::

::: check chk:f5-10-missing-arrow
Bạn sẽ thêm mũi tên nào vào hình vẽ cho một căn bệnh mà người ta có thể mắc lại sau một năm? Nó rời ô nào và đi vào ô nào?
:::
