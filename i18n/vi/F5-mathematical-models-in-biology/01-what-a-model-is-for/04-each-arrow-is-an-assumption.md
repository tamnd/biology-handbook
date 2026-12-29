---
title: Mỗi mũi tên là một giả định
source: content/F5-mathematical-models-in-biology/01-what-a-model-is-for/04-each-arrow-is-an-assumption.md
source_hash: "0619fd27"
translator: agent:f5-ch01
reviewed_by: ""
---

Một thuỷ thủ bị cảm trong tuần đầu lại bắt đầu hắt hơi trong tuần thứ tư. Đây là một bệnh cảm khác, hay vẫn bệnh ấy lần thứ hai? Với mô hình của bạn, điều này hệ trọng lắm, vì hình vẽ của bạn không có mũi tên nào từ $R$ trở về $S$. Không ai nói lời nào về mũi tên ấy. Vậy mà hình vẽ nói rất to: *ai đã khỏi thì an toàn*. Một mũi tên vắng mặt cũng là một lời khẳng định, y như một mũi tên có mặt.

::: definition def:f5-01-model-assumption (Giả định của mô hình) {lean="none: this is a definition in words of a part of a model; there is no statement to prove"}
**Giả định của mô hình** là một mệnh đề về thế giới mà mô hình coi là đúng, không kiểm chứng. Nó có thể nằm ở một mũi tên, ở một mũi tên vắng mặt, ở một quy tắc hay ở những gì bị bỏ ra ngoài.
:::

Một giả định không phải là một lỗi. Không có giả định thì không có mô hình. Lỗi là có một giả định mà không biết mình có. Một lời giải thích bằng chữ giấu các giả định của nó rất kĩ. Ô và mũi tên đưa chúng ra ánh sáng, nơi một người bạn có thể chỉ vào và nói "chỗ này sai". Đó là một trong những lí do chính để viết hẳn một mô hình ra [@servedio2014].

## Đi săn giả định

Hãy cầm hình vẽ và hỏi bốn câu. Mỗi ô coi những gì là như nhau? Mỗi mũi tên nói gì? Mũi tên nào còn thiếu? Ai tác động lên nó? Con tàu cho ta những điều sau.

| Nhìn vào đâu | Nó khẳng định gì | Khi nào thì sai |
| --- | --- | --- |
| Ô $I$ | Mọi người bệnh đều như nhau | Có người ho nhiều hơn người khác |
| Mũi tên *lây* | Ai cũng gặp ai nhiều như nhau | Hai kíp làm việc ở hai nửa tàu |
| Mũi tên *khỏi* | Mỗi ngày cùng một phần người bệnh khỏi | Không ai khỏi trong ngày đầu |
| Không có mũi tên từ $R$ về $S$ | Người đã khỏi thì vẫn an toàn | Sức bảo vệ phai đi sau vài tuần |
| Không có mũi tên vào $S$ | Không ai lên tàu | Tàu ghé cảng |
| Không có ô cho thời tiết | Ngày lạnh cũng như ngày ấm | Mọi người chen nhau dưới boong khi trời mưa |

Mỗi dòng của cột cuối đều có thể đúng với một con tàu nào đó. Vậy mô hình sai. Bây giờ là câu hỏi hay, theo lời của Box: trong những điều ấy, đâu là chuột và đâu là hổ?

## Đổi một điều rồi nhìn

Mô hình cho phép bạn làm điều mà bạn không làm được với một con tàu thật. Đổi một giả định, giữ mọi thứ khác, và chạy lại.

*Một con hổ.* Hãy vẽ mũi tên còn thiếu. Cho mỗi người đã khỏi mất sức bảo vệ với tốc độ $\omega$ (ô-mê-ga) bằng \qty{0.1}{d^{-1}}, tức là sức bảo vệ kéo dài trung bình mười ngày. Ở @fig:f5-01-one-more-arrow, trận dịch không kết thúc nữa. Số người bệnh giảm từ đỉnh, quay đầu, dao động một chút, và dừng ở 10.

::: figure fig:f5-01-one-more-arrow {fig=f5-01-one-more-arrow width=1 alt="Khung a: các ô S, I và R xếp hàng với mũi tên liền từ S sang I và từ I sang R, và một mũi tên cong đậm từ R trở về S, tên là mất sức bảo vệ. Khung b: số người bệnh từ ngày 0 đến ngày 60. Đường liền, không có mũi tên thêm, lên đỉnh 20 vào ngày 7 rồi giảm về 0. Đường đứt nét, có mũi tên ấy, lên đỉnh ở độ cao gần bằng thế, giảm xuống 8 vào khoảng ngày 22, tăng lên 11 vào khoảng ngày 40 rồi ở lại gần 10."}
Thêm một mũi tên. (a) Sức bảo vệ mất đi, nên có người từ $R$ trở về $S$. (b) Số người bệnh, tính khi không có mũi tên ấy (đường liền) và khi có (đường đứt nét). Mọi con số đều là bịa ra.
:::

::: example ex:f5-01-where-it-settles (Vì sao là 10 mà không phải một con số khác?)
Khi các con số đã đứng yên, mỗi ô nhận vào bằng lượng nó mất đi. Trước hết hãy nhìn ô $I$. Nó nhận $\beta S I/N$ và mất $\gamma I$. Khi $I$ lớn hơn 0, hai lượng này bằng nhau khi $\beta S/N = \gamma$, nên
$$ S = \frac{\gamma N}{\beta} = \frac{0.4 \times 100}{0.8} = 50. $$
50 người kia ở trong $I$ và $R$. Ô $R$ nhận $0.4 \times I$ và mất $0.1 \times R$, nên $R$ gấp bốn lần $I$. Bốn phần với một phần là 50, và một phần là $I = 10$, với $R = 40$.

*Kiểm tra bằng các dòng.* Mới mắc: $0.8 \times 50 \times 10/100 = 4$ mỗi ngày. Khỏi: $0.4 \times 10 = 4$. Mất sức bảo vệ: $0.1 \times 40 = 4$. Mỗi ngày bốn người đi quanh vòng tròn, và không ô nào thay đổi.
:::

Một mũi tên đã biến một trận dịch biết kết thúc thành một bệnh ở lại mãi. Khi một mô hình hỏng nặng, hãy xem các mũi tên trước và các con số sau.

*Một con chuột, hoặc có lẽ không.* Bây giờ hãy chia tàu thành hai nửa, mỗi nửa 50 người, ít khi gặp nhau: cứ 20 cuộc gặp của một người thì 19 cuộc là với người cùng nửa. Năm người bệnh đầu tiên đều ở một nửa. Hãy chạy nó, với sáu ô thay vì ba. Cuối cùng 16 người không hề mắc, như trước. Với câu hỏi "bao nhiêu người thoát bệnh?", việc chia đôi hầu như không quan trọng. Nhưng số người bệnh cùng một lúc thì ít hơn, 15 ở đỉnh chứ không phải 20, vì một nửa mắc muộn hơn nửa kia. Với câu hỏi "ta cần bao nhiêu giường?", cũng giả định ấy không còn là chuột nữa.

Vậy một giả định tốt hay xấu là với một câu hỏi, chứ không phải tự nó. Đó lại là bài học của tấm bản đồ.

::: check chk:f5-01-find-the-assumption
"Mỗi con gà mái đẻ năm quả trứng một tuần, nên 20 con gà mái đẻ 5 200 quả một năm." Hãy viết ra ba giả định trong mô hình này. Bạn sẽ kiểm tra giả định nào trước?
:::

::: check chk:f5-01-which-one-broke
Một trận dịch trên một con tàu thật có hai đỉnh, cách nhau ba tuần, và không ai mắc hai lần. Những giả định nào của mô hình con tàu có thể đã gãy, và giả định nào thì không?
:::

Bạn có một mô hình và bạn biết nó coi điều gì là hiển nhiên. Bây giờ bạn được phép nhờ nó làm gì?
