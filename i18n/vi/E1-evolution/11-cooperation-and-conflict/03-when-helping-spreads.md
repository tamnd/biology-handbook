---
title: Khi nào giúp đỡ lan rộng
source: content/E1-evolution/11-cooperation-and-conflict/03-when-helping-spreads.md
source_hash: 70b32888
translator: agent:e1-ch11
reviewed_by: ""
---

Hãy trở lại với hai con trống trên đồi. Kẻ phụ giúp từ bỏ 0,9 đứa con của mình. Anh em của nó có thêm 6,1 con. Nếu bạn hỏi ai có nhiều con hơn, kẻ phụ giúp thua, và dường như câu chuyện chấm dứt ở đó. Bây giờ hãy hỏi một câu khác. Allele nào có nhiều *bản sao* hơn ở thế hệ sau: allele làm con trống giúp anh em mình, hay allele làm nó khoe mẽ một mình?

## Phép tính bằng lời

Mỗi đứa con của kẻ phụ giúp mang một bản sao của allele với khả năng một nửa. Mỗi đứa con của người anh em cũng thế, nhưng chỉ khi người anh em có allele ấy. Đây là chỗ hệ số họ hàng bước vào. Người anh em có allele với khả năng 0,42. Vậy một đứa con của người anh em được tính bằng 0,42 lần một đứa con của chính kẻ phụ giúp.

- Phần allele mất: 0,9 con của kẻ phụ giúp.
- Phần nó được: 6,1 con của người anh em, mỗi con tính 0,42, thành ra $0.42 \times 6.1 = 2.6$.

Phần được lớn hơn phần mất khoảng 1,7 con. Allele làm con vật giúp đỡ để lại nhiều bản sao hơn allele làm nó khoe mẽ một mình, dù kẻ phụ giúp không có con nào. Không có gì trong phép tính này là một điều ước. Không con gà tây nào làm tính. Những con trống nhập đội với anh em mình đã để lại nhiều bản sao của các allele của chúng hơn, qua người anh em, và toàn bộ sự việc chỉ có thế.

::: principle prin:e1-11-hamilton (Giúp họ hàng lan rộng khi họ hàng được lợi đủ nhiều) {scope="những hành động có tác động lên số con cộng được với nhau; cái giá và lợi ích tính bằng số con trong cả đời; chọn lọc đủ yếu để hệ số họ hàng giữ nguyên" evidence=ev:e1-11-turkey-test}
Một hành động làm kẻ hành động mất $c$ con, và cho một cá thể khác có hệ số họ hàng $r$ thêm $b$ con, sẽ lan rộng nhờ chọn lọc khi
$$ rb > c. $$
:::

Hãy đọc to các chữ cái: lợi ích, nhân với hệ số họ hàng, lớn hơn cái giá. W. D. Hamilton công bố điều này năm 1964, và phát biểu ấy được gọi là [[hamiltons-rule>|quy tắc Hamilton]] [@hamilton1964]. Sự lan rộng của việc giúp đỡ thông qua họ hàng gọi là [[kin-selection>|chọn lọc họ hàng]]. Tập E8 rút ra quy tắc này một cách cẩn thận đầy đủ, và Tập N9 dùng nó cho tập tính. Ở đây, đếm các bản sao là đủ để thấy nó từ đâu đến.

::: proposition prop:e1-11-copies (Đếm bản sao của một allele giúp đỡ) {lean="none: a sum of expected copies with the assumptions in words; the general form is in Volume E8"}
Một allele hiếm làm thể mang nó thực hiện một hành động. Hành động lấy đi $c$ con của thể mang và cho $b$ con cho một bạn, và bạn ấy mang allele với khả năng $r$. Mỗi thể mang có một bản sao. Khi đó hành động làm thay đổi số bản sao trông đợi ở thế hệ sau một lượng $\frac{1}{2}(rb - c)$.
:::

::: proof
Một thể mang có một bản sao truyền nó cho một đứa con với khả năng một nửa. Vậy mất $c$ con nghĩa là mất $c/2$ bản sao. Bạn của nó mang allele với khả năng $r$, và khi đó mỗi con trong $b$ con thêm nhận allele với khả năng một nửa. Như vậy trung bình được $rb/2$ bản sao. Hiệu là $rb/2 - c/2$. Nó lớn hơn 0 khi $rb$ lớn hơn $c$.
:::

## Quy tắc là một đường bạn vẽ được

Hãy chia cả hai vế cho $b$. Quy tắc khi đó nói $r > c/b$. Vế phải là cái giá cho mỗi đứa con có thêm. Với gà tây, nó là $0.9/6.1 = 0.15$. Vậy việc giúp đỡ sẽ lan rộng ngay cả giữa những con trống có hệ số họ hàng 0,2, và nó không thể lan rộng giữa những kẻ xa lạ. @fig:e1-11-turkey-rule cho thấy các số đếm và đường thẳng.

::: figure fig:e1-11-turkey-rule {fig=e1-11-turkey-rule width=1 alt="Hai phần. Phần a: biểu đồ cột của số con trung bình cho mỗi con trống: trống chính 7,0, đơn lẻ 0,9, phụ giúp 0. Phần b: một đồ thị vuông, trục ngang là cái giá chia cho lợi ích từ 0 đến 1, trục đứng là hệ số họ hàng từ 0 đến 1. Một đường chéo chạy từ góc này sang góc kia. Vùng phía trên được tô và mang chữ giúp đỡ lan rộng; vùng phía dưới mang chữ giúp đỡ mất đi. Một chấm cho gà tây nằm ở 0,15 và 0,42, phía trên đường chéo."}
Quy tắc và gà tây. (a) Số con của mỗi con trống theo vai trò. (b) Mỗi hành động giúp đỡ là một điểm. Phía trên đường thẳng, $rb$ lớn hơn $c$, và giúp đỡ lan rộng. Chấm tròn là đội gà tây, theo các con số của Krakauer [@krakauer2005].
:::

| Bạn được giúp | $r$ | Giúp đỡ lan rộng khi $b$ lớn hơn |
| --- | --- | --- |
| anh chị em ruột | $1/2$ | 2 lần $c$ |
| anh chị em chỉ chung một bên, con của anh chị em ruột, cháu nội ngoại | $1/4$ | 4 lần $c$ |
| anh chị em họ gần nhất | $1/8$ | 8 lần $c$ |
| kẻ xa lạ | 0 | không lợi ích nào là đủ |

Dòng cuối giải thích các con sóc. Một tiếng kêu giữa vòng chị em và con gái cứu được những bản sao của các allele của con kêu. Một tiếng kêu của con đực trẻ giữa những kẻ xa lạ không cứu được bản sao nào. Vì vậy quy tắc chờ đợi đúng hình mẫu của @fig:e1-11-who-calls: con cái kêu, còn con đực phần lớn im lặng. Nó còn chờ đợi nhiều hơn. Một con cái còn mẹ hay chị em sống nhưng không có con gái vẫn phải kêu. Nó có kêu: những con cái như thế đã kêu ở 13 lần, trong khi con số trông đợi là 8 nếu mọi con sóc kêu thường xuyên như nhau [@sherman1977].

## Vì sao ta biết

Kể một câu chuyện trong đó quy tắc đúng thì dễ. Một phép thử phải đo $r$, $b$ và $c$ tách rời nhau, và nó phải có khả năng thất bại.

::: evidence ev:e1-11-turkey-test (Gà tây có thể phá vỡ quy tắc không?)
*Câu hỏi.* Với một con gà tây trống phụ giúp, $rb$ có lớn hơn $c$ không?

*Phương pháp.* Krakauer đo hệ số họ hàng từ DNA, và đếm con của mỗi con trống bằng phép thử tìm bố. Ông lấy hiệu giữa con trống chính và con trống đơn lẻ làm $b$, và số con của một con trống đơn lẻ làm $c$ [@krakauer2005].

*Đối chứng.* Những con trống khoe mẽ một mình cho thấy một con trống được gì khi không có đội, trong cùng những năm và trên cùng những ngọn đồi.

*Kết quả.* $rb - c = 0.42 \times 6.1 - 0.9 = +1.7$. Khi chỉ tính những con trống có ít nhất một con, kết quả nhỏ hơn và vẫn dương, 1,5.

*Loại trừ.* Nó loại trừ ý rằng con trống giúp vì chính nó được lợi hơn, vì các con phụ giúp không có con nào. Nó cũng loại trừ ý rằng hệ số họ hàng quá thấp nên phần được không đáng kể.

*Còn bỏ ngỏ.* Các con trống đơn lẻ có thể là những con yếu hơn. Khi đó một con phụ giúp sống một mình có thể đã được ít hơn 0,9, hoặc một con khoẻ được nhiều hơn, và các con số cho $b$ và $c$ sẽ thay đổi. Krakauer đã bàn điều này và thấy nó khó làm đổi dấu của kết quả. Mẫu thì nhỏ.
:::

Một loài là một trường hợp. Andrew Bourke đã gom các nghiên cứu đặt được con số cho cả hai vế của quy tắc với một hành động xã hội trong tự nhiên. Ông tìm được 12. Ở 10 trong số đó, hành động là hành vi vị tha. Quy tắc đúng ở 5 trong 10 nghiên cứu này, và ở 3 nghiên cứu nữa nó đúng trong một số điều kiện [@bourke2014]. Vậy quy tắc làm khá tốt, và nó chưa được thử nhiều lần. Đếm số con trong cả đời là công việc chậm.

## Điều quy tắc không nói

- Nó không nói rằng con vật biết họ hàng của mình. Sóc không cần danh sách họ hàng. Ở một loài mà con gái ở lại gần mẹ, thói quen "kêu khi có kẻ ở gần" đã giúp phần lớn là họ hàng.
- Nó không nói rằng họ hàng luôn giúp nhau. Khi $b$ nhỏ, một người anh em là một đối thủ như bao đối thủ khác.
- Nó không nói rằng giúp đỡ là vì lợi ích của gia đình. Các allele lan rộng hoặc không, và gia đình không có lá phiếu nào.
- Nó không nói con người nên đối xử với anh em họ của mình thế nào. @sec:cooperation-wrong-ideas nói vì sao.

::: check chk:e1-11-cousin-help
Một hành động làm mất 1 con và cho một anh em họ gần nhất thêm 6 con. Nó có lan rộng không? Nó có lan rộng không khi bạn được giúp là chị em chỉ chung một bên?
:::

::: check chk:e1-11-what-is-c
Một con chim giúp ở tổ của bố mẹ nó một năm. Trong năm đó bố mẹ nuôi thêm được 2 con. Nếu sống riêng, con chim đã nuôi được 1,5 con. Con của bố mẹ là anh chị em ruột của nó. Quy tắc nói gì? Điều gì sẽ thay đổi nếu một nửa số chim không tìm được chỗ trống để làm tổ riêng?
:::
