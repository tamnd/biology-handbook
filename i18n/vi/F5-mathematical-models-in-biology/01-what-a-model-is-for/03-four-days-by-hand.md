---
title: Bốn ngày tính tay
source: content/F5-mathematical-models-in-biology/01-what-a-model-is-for/03-four-days-by-hand.md
source_hash: "d93fcd96"
translator: agent:f5-ch01
reviewed_by: ""
---

Sáng nay năm người trên tàu bị bệnh. Ngày mai sẽ có bao nhiêu? Hình vẽ nói có hai dòng, nên hãy hỏi hai lần: hôm nay bao nhiêu người khỏi, và bao nhiêu người bị lây?

*Khỏi.* Giả sử người mắc bệnh cảm này ốm trung bình hai ngày rưỡi. Vậy mỗi ngày có một phần $1/2.5 = 0.4$ số người bệnh khỏi. Trong 5 người bệnh, đó là $0.4 \times 5 = 2$.

*Lây.* Giả sử mỗi người bệnh, trên một con tàu mà mọi người khác đều khoẻ, sẽ lây cho 0,8 người khác trong một ngày: bốn người trong năm ngày. Nhưng cơn ho cũng gặp cả những người đang bệnh hay đã khỏi, và ở đó nó chẳng làm gì. Trong 100 người, 95 người còn có thể lây, nên mỗi người bệnh lây cho $0.8 \times 95/100 = 0.76$ người khác. Năm người bệnh lây cho $5 \times 0.76 = 3.8$.

Vậy ngày mai $S = 95 - 3.8 = 91.2$, $I = 5 + 3.8 - 2 = 6.8$, và $R = 0 + 2 = 2$.

Bạn có khựng lại ở 3,8 người không? Tốt. Con số ấy là điều bạn sẽ thấy tính trung bình, nếu cùng một câu chuyện diễn ra trên một nghìn con tàu như thế. Trên một con tàu, đó có thể là 3, 4 hay 6. Chương 12, Những con số nhỏ, nói về sự khác nhau ấy.

## Điền vào bảng

Hãy làm như thế với ngày 1, và dòng của ngày 2 hiện ra. Hãy lấy một tờ giấy che ba dòng cuối của @tbl:f5-01-four-days và tự tính lấy.

| Ngày | Số người mới mắc hôm đó | Số người khỏi hôm đó | $S$ | $I$ | $R$ |
| --- | --- | --- | --- | --- | --- |
| 0 | | | 95 | 5 | 0 |
| 1 | $0.8 \times 95 \times 5/100 = 3.8$ | $0.4 \times 5 = 2.0$ | 91,2 | 6,8 | 2,0 |
| 2 | $0.8 \times 91.2 \times 6.8/100 = 5.0$ | $0.4 \times 6.8 = 2.7$ | 86,2 | 9,0 | 4,7 |
| 3 | $0.8 \times 86.2 \times 9.0/100 = 6.2$ | $0.4 \times 9.0 = 3.6$ | 80,0 | 11,7 | 8,3 |
| 4 | $0.8 \times 80.0 \times 11.7/100 = 7.5$ | $0.4 \times 11.7 = 4.7$ | 72,5 | 14,5 | 13,0 |

: Bốn ngày trên tàu. Các con số là bịa ra. Chúng chỉ được làm tròn khi in, nên chữ số cuối của bạn có thể lệch một đơn vị. {#tbl:f5-01-four-days}

Bạn đã làm cùng một việc bốn lần, và điều bạn làm đi làm lại thì viết được thành một quy tắc. Chữ Hi Lạp $\beta$ (bê-ta) thay cho 0,8, và $\gamma$ (gam-ma) thay cho 0,4. Gọi $N = S + I + R$ là tất cả mọi người trên tàu, và gọi $\Delta t$ (đen-ta $t$) là độ dài của một bước, ở đây là một ngày.

::: model mod:f5-01-ship (Bệnh cảm trên tàu) {lean="none: a model is a set of assumptions about the world; the statements that follow from it are derived below"}
*Giả định.* Không ai lên hay rời tàu. Mọi người gặp nhau với cơ hội như nhau. Ai đang cảm thì có thể lây cho người khác, mạnh như nhau trong mỗi ngày. Ai đã khỏi thì không mắc lại.

*Quy tắc cho một bước.* Mỗi ô thay đổi bằng phần đi vào trừ phần đi ra:
$$ \Delta S = -\beta \, \frac{S I}{N} \, \Delta t, \qquad \Delta I = \beta \, \frac{S I}{N} \, \Delta t - \gamma I \, \Delta t, \qquad \Delta R = \gamma I \, \Delta t. $$ {#eq:f5-01-ship-step}
Ở đây $\Delta S$ là thay đổi của $S$ trong một bước: giá trị mới trừ giá trị cũ.

*Chỗ mô hình hỏng.* Khi ít người bệnh, may rủi quyết định chứ không phải con số trung bình. Trên một con tàu thật, những người cùng phòng gặp nhau nhiều hơn hẳn những người khác.
:::

Số hạng $\gamma I$ là mũi tên *khỏi*, và $\beta S I/N$ là mũi tên *lây*. Hãy đọc to số hạng này theo từng phần. $\beta I$ là số người mà các bệnh nhân sẽ lây trong một ngày nếu mọi người khác đều khoẻ. $S/N$ là phần những cuộc gặp trúng một người còn có thể lây.

## Hai con số không nhúc nhích

Trong bảng, $S$, $I$ và $R$ thay đổi mỗi ngày. Các con số $\beta$ và $\gamma$ thì không: chúng nói đây là loại cảm nào và loại tàu nào.

::: definition def:f5-01-model-parameter (Tham số của mô hình) {lean="none: this is a definition in words of a part of a model; there is no statement to prove"}
**Tham số của mô hình** là một đại lượng trong các quy tắc của mô hình, giữ nguyên trong khi mô hình chạy. Bạn chọn nó trước khi bắt đầu, từ một phép đo hoặc bằng một giả định.
:::

Con số có thay đổi khi bạn đi từ dòng này sang dòng khác không? Vậy nó là biến trạng thái. Bạn đặt nó một lần rồi để yên? Vậy nó là tham số. Nó là loại nào thì tuỳ bạn chọn: số cây trong một khu rừng là tham số trong một mô hình về một tuần, và là biến trạng thái trong một mô hình về một thế kỉ.

::: example ex:f5-01-units (Đơn vị của β)
Trong quy tắc, $\beta S I \Delta t / N$ phải đếm số người. $S$, $I$ và $N$ đếm số người, nên $SI/N$ cũng thế. Vậy $\beta \, \Delta t$ phải không có đơn vị, và $\beta$ là một con số *trên mỗi ngày*. Với con tàu, vào ngày 0:
$$ \beta \, \frac{S I}{N} \, \Delta t = \qty{0.8}{d^{-1}} \times \frac{95 \times 5}{100} \times \qty{1}{d} = 3.8. $$
Cũng như thế, $\gamma$ là \qty{0.4}{d^{-1}}, và $1/\gamma$ là \qty{2.5}{d}, thời gian trung bình một người bị bệnh.
:::

## Cho nó chạy đến cùng

Một chiếc máy tính, hay một người kiên nhẫn với máy tính bỏ túi, làm nốt các ngày còn lại. @fig:f5-01-ship-run cho thấy 30 ngày.

::: figure fig:f5-01-ship-run {fig=f5-01-ship-run width=1 alt="Số người từ 0 đến 100 theo ngày từ 0 đến 30. Đường liền S, chưa mắc, giảm từ 95 xuống 16, dốc nhất giữa ngày 4 và ngày 10. Đường đứt nét I, đang bệnh, tăng từ 5 lên đỉnh 20 vào ngày 7 rồi giảm về gần 0. Đường chấm R, đã khỏi, tăng từ 0 lên 84. Các dấu ở ngày 0 đến ngày 4 cho thấy bảng tính bằng tay. Một ghi chú viết 16 người không hề mắc."}
Cả trận dịch, tính với bước một ngày. Các dấu trên đường là những ngày bạn đã tính tay. Các con số là bịa ra.
:::

Bây giờ con tàu nói với bạn một điều mà bạn không hề đưa vào. Số người bệnh lên đến đỉnh 20 vào ngày 7 rồi giảm. Đến ngày 30 hầu như không còn ai bệnh, và 16 người chưa hề mắc. Không quy tắc nào nói "hãy dừng ở 16".

Đó là một kết quả hay một lỗi tính? Hãy luôn thử quy tắc ở chỗ bạn đã biết câu trả lời:

- *Không ai bệnh.* Với $I = 0$ cả hai dòng đều bằng 0, và mãi chẳng có gì xảy ra. Bệnh cảm không tự dưng mà có. Đúng.
- *Hầu như mọi người còn có thể lây.* Khi ấy $S/N$ gần bằng 1, và trong một ngày $I$ tăng theo hệ số $1 + \beta \Delta t - \gamma \Delta t = 1 + 0.8 - 0.4 = 1.4$. Đây là sự tăng theo một hệ số cố định mà Tập F1 đã gặp ở vi khuẩn. Từ 5 lên 6,8 thì hệ số là 1,36, vì $S/N$ là 0,95 chứ không phải 1.

::: check chk:f5-01-shorter-illness
Có người thấy rằng người mắc bệnh cảm này ốm chưa đến hai ngày, nên $\gamma$ là \qty{0.6}{d^{-1}} và mọi thứ khác như cũ. Hãy tính ngày 1. Số người bệnh có còn tăng không? Bạn đoán số người không hề mắc sẽ thế nào?
:::

## Từ bước đến tốc độ

Bệnh cảm không đợi đến nửa đêm mới lây. Hãy lấy bước một giờ, rồi một phút. Chia mỗi dòng của @eq:f5-01-ship-step cho $\Delta t$. Bên trái là thay đổi của $S$ mỗi ngày, và khi bước nhỏ dần thì nó thành tốc độ thay đổi mà giải tích viết là $\mathrm{d}S/\mathrm{d}t$. Bên phải không có gì mới:

$$ \frac{\mathrm{d}S}{\mathrm{d}t} = -\beta \, \frac{S I}{N}, \qquad \frac{\mathrm{d}I}{\mathrm{d}t} = \beta \, \frac{S I}{N} - \gamma I, \qquad \frac{\mathrm{d}R}{\mathrm{d}t} = \gamma I. $$ {#eq:f5-01-ship-rates}

Đây là bức cuối cùng của hình mở đầu. Mỗi số hạng thay cho một mũi tên, và một dòng rời ô này với dấu trừ thì vào ô khác với dấu cộng. Nếu bạn đi được từ hình vẽ đến phương trình và quay lại, bạn đọc được phần lớn các mô hình trong tập sách này.

Lúc này bạn chưa cần giải các phương trình ấy. Chương 2, Những bước rời rạc, ở lại với các quy tắc đi từng bước, và Chương 3, Tốc độ thay đổi, cho các bước nhỏ dần.

Quy tắc cho ta một đợt tăng, một đỉnh và 16 người thoát bệnh. Bao nhiêu phần trong đó là do bệnh cảm, và bao nhiêu là do những gì bạn đã giả định?
