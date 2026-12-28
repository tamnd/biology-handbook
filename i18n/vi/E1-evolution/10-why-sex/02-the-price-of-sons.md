---
title: Cái giá của con đực
source: content/E1-evolution/10-why-sex/02-the-price-of-sons.md
source_hash: 34c5cd6e
translator: agent:e1-ch10
reviewed_by: ""
---

Hồ Alexandrina nằm giữa những ngọn đồi trọc trên Đảo Nam của New Zealand. Trong vùng nước nông của hồ có một loài ốc nâu dài vài milimét. Một số con cái giao phối và có cả con cái lẫn con đực. Những con khác, trên cùng những hòn đá ấy, chỉ sinh con cái và không cần con đực. Giả sử cả hai kiểu bà mẹ có số con bằng nhau. Kiểu nào sẽ chiếm đầy hồ?

Hãy đếm với những số nhỏ. @fig:e1-10-cost-of-males bắt đầu với một bà mẹ của mỗi kiểu và cho mỗi bà mẹ hai đứa con sống đến lúc sinh sản.

::: figure fig:e1-10-cost-of-males {fig=e1-10-cost-of-males width=0.95 alt="Hai ô cạnh nhau, mỗi ô có bốn hàng cho các thế hệ từ 0 đến 3. Ô a, dòng vô tính: một chấm đặc, rồi hai, rồi bốn, rồi tám, mỗi chấm nối bằng đường thẳng với hai chấm bên dưới. Ô b, hữu tính: ở mỗi hàng có một chấm đặc và một ô vuông rỗng; chấm được nối với chấm và ô vuông ở hàng dưới, còn ô vuông không có đường nào xuống hàng dưới. Bên phải mỗi hàng là số con cái: 1, 2, 4, 8 trong ô a, và 1, 1, 1, 1 trong ô b."}
Mỗi bà mẹ có hai đứa con. Chấm là con cái và ô vuông là con đực. (a) Trong dòng vô tính cả hai con đều là con cái, nên số con cái tăng gấp đôi. (b) Khi sinh sản hữu tính, một con là cái và con kia là đực. Con đực góp phần tạo ra lứa con ở hàng sau, nhưng nó không sinh con, nên số con cái giữ nguyên.
:::

Trong dòng vô tính, mỗi bà mẹ được thay bằng hai bà mẹ. Trong dòng hữu tính, mỗi bà mẹ được thay bằng một bà mẹ và một con đực. Con đực là cần thiết, vì thiếu nó thì trứng của bạn tình không lớn lên. Nhưng nó không thêm quả trứng nào của mình. Số trứng ở thế hệ sau phụ thuộc vào số con cái, và một nửa số con của dòng hữu tính không phải là con cái.

Sự thua thiệt này có một cái tên. Nó là một phần của [[cost-of-sex|cái giá của sinh sản hữu tính]], và người ta thường nghĩ đến chính phần này khi dùng cụm từ ấy.

::: definition def:e1-10-cost-of-sex (Cái giá của sinh sản hữu tính) {lean="none: a definition of life science with no formal content"}
**Cái giá của sinh sản hữu tính** là phần thua thiệt về số con, hoặc về số bản sao các gene của mình, mà một con cái hữu tính phải chịu so với một con cái cùng loại sinh sản vô tính. Phần đến từ việc sinh ra con đực được gọi là cái giá của con đực.
:::

## Phép đếm, từng bước

Bây giờ hãy đếm bằng chữ, để kết quả đúng với mọi con số. Cho mỗi bà mẹ có $n$ đứa con sống đến lúc sinh sản, dù bà mẹ thuộc kiểu nào. Ở thế hệ 0 có $a$ con cái vô tính và $s$ con cái hữu tính. Ta theo dõi tỉ số $r$ của số con cái vô tính trên số con cái hữu tính, vì Chương 5 đã cho thấy tỉ số là thứ dễ theo dõi nhất. Hãy điền cho một thế hệ.

| | Dòng vô tính | Quần thể hữu tính |
| --- | --- | --- |
| Số con cái lúc này | $a$ | $s$ |
| Số con sống đến lúc sinh sản | $n\,a$ | $n\,s$ |
| Trong đó là con đực | 0 | $\frac{1}{2} n s$ |
| Trong đó là con cái | $n\,a$ | $\frac{1}{2} n s$ |
| Số con cái ở thế hệ sau | $n\,a$ | $\frac{1}{2} n s$ |

Hãy chia ô cuối của dòng vô tính cho ô cuối của quần thể hữu tính. Số $n$ có ở cả hai bên và bị triệt tiêu, nên tỉ số đã lớn lên gấp đôi.

::: proposition prop:e1-10-cost-of-sex (Một dòng vô tính toàn con cái nhân đôi phần của mình so với các con cái hữu tính)
Một dòng vô tính gồm những con cái chỉ sinh con cái sống bên cạnh một quần thể hữu tính. Giả sử mỗi bà mẹ, vô tính hay hữu tính, có cùng số con, một nửa số con của quần thể hữu tính là con đực, mọi con non sống sót như nhau, và con đực không chăm sóc con. Khi đó tỉ số của con cái vô tính trên con cái hữu tính tăng gấp đôi ở mỗi thế hệ. Nếu lúc đầu tỉ số là $r_0$ thì sau $t$ thế hệ nó là
$$ r_t = r_0\, 2^t. $$

::: proof
Gọi $a$ và $s$ là số con cái vô tính và số con cái hữu tính ở một thế hệ, với $s > 0$, và gọi $n > 0$ là số con sống đến lúc sinh sản của mỗi bà mẹ. Theo các giả thiết, $n$ như nhau ở cả hai kiểu. Dòng vô tính có $n a$ con, và tất cả là con cái. Các con cái hữu tính có $n s$ con, và một nửa số đó, $\frac{1}{2} n s$, là con cái. Con đực không có con riêng ngoài những con đã đếm, và chúng không làm thay đổi $n$. Vậy tỉ số ở thế hệ sau là
$$ \frac{n a}{\frac{1}{2} n s} = 2\, \frac{a}{s}. $$
Tỉ số được nhân với 2 trong một thế hệ. Sau $t$ thế hệ nó đã được nhân với 2 tổng cộng $t$ lần, cho ta $r_t = r_0\, 2^t$.
:::
:::

::: lean prop:e1-10-cost-of-sex
:::

Nói theo Chương 5, dòng vô tính có giá trị thích nghi tương đối bằng 2 khi ta đếm con cái. Một lợi thế 5 phần trăm đã chiếm cả một bình trong thời gian vài trăm thế hệ. Đây là một lợi thế 100 phần trăm.

::: example ex:e1-10-one-in-half-a-million (Một con cái giữa nửa triệu con)
Giữa 500 000 con cái hữu tính, một con ra đời mà chỉ sinh con cái. Tỉ số lúc đầu là $r_0 = 1/500\,000$. Hai kiểu bằng nhau khi $r_t = 1$, nên $2^t = 500\,000$. Nhân đôi số 1 hết lần này đến lần khác thì được 1024 sau 10 bước và 524 288 sau 19 bước. Vậy sau khoảng 19 thế hệ, số con cái vô tính bằng số con cái hữu tính.

Sau đó thì sao? Thêm 5 thế hệ nữa, tỉ số là khoảng $2^5 = 32$, và cứ 100 con cái thì 97 con thuộc dòng vô tính. Đến 10 thế hệ sau lúc bằng nhau thì nó khoảng 1000. Dòng vô tính không ai nhìn thấy trong một thời gian dài, rồi đột nhiên nó ở khắp nơi. Đó là đáp án cho câu hỏi thứ nhất trong phần tiên đoán ở đầu chương.
:::

Ô (a) của @fig:e1-10-race vẽ ví dụ này. Đường cong không phải là một lời tiên tri. Nó là điều phải xảy ra nếu các giả thiết đúng, và vì thế nó có ích theo một cách thứ hai. Trong tự nhiên, ốc hữu tính đã không biến mất. Vậy ở đó có ít nhất một giả thiết sai, và ta phải tìm ra giả thiết nào. Nhà sinh học người Anh John Maynard Smith làm lập luận này trở nên nổi tiếng trong những năm 1970 [@maynardsmith1971]. Ông dùng phép đếm như một câu hỏi, không phải như một câu trả lời.

::: figure fig:e1-10-race {fig=e1-10-race width=1 alt="Hai đồ thị cạnh nhau. Ô a, phép đếm: tỉ lệ con cái vô tính từ 0 đến 1 theo thế hệ từ 0 đến 30; đường cong nằm sát đáy đến khoảng thế hệ 14, vượt một nửa ở gần thế hệ 19 và gần bằng 1 ở thế hệ 25. Ô b, phép thử: ba cột cho tỉ lệ ốc vô tính; cột thứ nhất, bố mẹ, 29 phần trăm; cột thứ hai, dự đoán nếu cái giá là 2, 45 phần trăm; cột thứ ba, đếm được ở đàn con, 46 phần trăm, có màu nhấn, với một đoạn thẳng cho khoảng từ 43 đến 50 phần trăm."}
(a) Tỉ lệ con cái vô tính trong @ex:e1-10-one-in-half-a-million, tính từ @prop:e1-10-cost-of-sex. Trong 14 thế hệ gần như không có gì để thấy. (b) Phép thử trong các bể ngoài trời với ốc bùn [@gibson2017]. Tỉ lệ ốc vô tính trước và sau một thế hệ, bên cạnh tỉ lệ mà một cái giá bằng 2 dự đoán. Cột cuối là cột đầu nhân với mức tăng đo được 1,60, và đoạn thẳng cho thấy khoảng của mức tăng ấy.
:::

## Cái giá ấy có thật không?

Một phép đếm trên giấy chưa phải là một sự thật về ốc. Có thể các bà mẹ vô tính có ít con hơn, hoặc con của chúng chết nhiều hơn. Khi đó cái giá nhỏ hơn 2, hoặc không có. Hơn bốn mươi năm liền, "cái giá gấp đôi" có mặt trong sách giáo khoa, và ít người đã đo nó ở những con vật sống cạnh nhau.

::: evidence ev:e1-10-tanks (Ốc vô tính có tăng nhanh như phép đếm nói không?)
*Câu hỏi.* Ốc vô tính có lấn ốc hữu tính khi cả hai sống chung ngoài trời không, và mức lấn có khớp với một cái giá bằng 2 không?

*Phương pháp.* Amanda Gibson, Lynda Delph và Curtis Lively lấy ốc bùn non từ hồ Alexandrina. Mỗi năm từ 2012 đến 2015 họ đổ nước hồ vào sáu bể ngoài trời và thả 800 con ốc vào mỗi bể. Họ để ốc lớn lên và sinh sản trong một thế hệ. Đếm số bộ nhiễm sắc thể thì phân biệt được hai kiểu, vì ốc hữu tính có hai bộ còn ốc vô tính ở hồ này có ba bộ trở lên [@gibson2017].

*Đối chứng.* Phép so sánh nằm bên trong từng bể: cả hai kiểu có cùng nước, thức ăn và hàng xóm. Ốc nhiễm bệnh bị loại ra, nên kí sinh trùng không thể quyết định kết quả. Các tác giả cũng so số đếm với ba phép tính: không có cái giá, cái giá đúng bằng 2, và một cái giá do dữ liệu chọn.

*Kết quả.* Cứ 100 con ốc của thế hệ bố mẹ thì khoảng 29 con là vô tính, với con đực cũng được tính trong 100 con ấy. Ở đàn con, tỉ lệ lớn gấp 1,60 lần, với khoảng từ 1,48 đến 1,73, và nó tăng trong cả bốn năm. Cái giá khớp nhất là 2,14, với khoảng từ 1,81 đến 2,55. Phép tính không có cái giá đã thất bại, và phép tính với cái giá bằng 2 khớp tốt nhất [@gibson2017].

*Loại trừ.* Nó loại trừ việc ốc vô tính phải trả cho sự thiếu con đực bằng ít con hơn hay con yếu hơn, ít nhất trong những điều kiện này. Vậy các giả thiết của @prop:e1-10-cost-of-sex đứng vững trong các bể.

*Còn bỏ ngỏ.* Các bể không có ốc nhiễm bệnh, không có vịt và chỉ có một thế hệ. Phép tính coi một nửa số con của ốc hữu tính là con đực, và không ai đếm điều đó lúc chúng sinh ra. Các loài khác có thể khác: trong một bài tổng quan, cái giá của sinh sản hữu tính lớn ở một số loài, và nhỏ hoặc không có ở những loài khác [@meirmans2012].
:::

::: example ex:e1-10-check-the-tanks (Kiểm tra các con số của các bể)
Hãy dùng tỉ số. Tỉ lệ 0,29 là tỉ số $0.29/0.71 = 0.408$. Với cái giá 2,14, tỉ số ở đàn con là $0.408 \times 2.14 = 0.874$. Đổi lại thành tỉ lệ: $0.874/1.874 = 0.466$. So nó với tỉ lệ của bố mẹ: $0.466/0.29 = 1.6$. Vậy hai con số của bài báo, 2,14 và 1,60, nói cùng một điều theo hai cách.

Vì sao tỉ lệ không gấp đôi khi tỉ số gấp đôi? Vì tỉ lệ không thể vượt quá 1. Một dòng vô tính hiếm nhân đôi tỉ lệ của mình, hoặc gần như thế. Một dòng đã có 90 trong mỗi 100 chỗ thì không thể.
:::

## Những khoản khác phải trả

Con đực là khoản lớn nhất, nhưng hoá đơn còn những dòng khác. Một con vật hữu tính phải tìm bạn tình. Trong một quần thể thưa, việc đó mất thời gian, và có con cái không tìm được ai. Một cây bồ công anh cần phấn có thể không có hạt khi không con côn trùng nào bay qua. Giao phối có thể truyền bệnh, và một con vật hót hay khoe màu cũng dễ bị vật ăn thịt tìm thấy (Chương 9). Và trộn gene tháo rời những gì đã chạy tốt: một con cái sống được đến lúc sinh sản có một bộ gene đã qua một kì thi, và nó trộn bộ ấy với một bộ khác. Phần tiếp theo cân nhắc khoản này.

Bạn có thể gặp một cách đếm thứ hai: một bà mẹ vô tính truyền lại tất cả gene của mình, còn một bà mẹ hữu tính chỉ truyền một nửa. Phần lớn đây là cùng một sự thua thiệt, nhìn từ phía gene. Đừng cộng hai cách lại rồi nói đến một cái giá bằng bốn.

Giả thiết về việc chăm sóc con đáng được nhìn lại lần nữa. Ở nhiều loài chim và một số loài cá, con đực nuôi hoặc canh giữ con. Nếu hai bố mẹ nuôi được số con gấp đôi một mình mẹ, thì một bà mẹ hữu tính có $2n$ con còn một bà mẹ không bạn tình có $n$ con, và cái giá của con đực biến mất. Vậy câu đố sắc nhất ở nhiều loài động vật mà con đực cho tinh trùng và không cho gì khác, như ở con ốc.

::: check chk:e1-10-which-assumption
Với mỗi trường hợp, hãy nói giả thiết nào của @prop:e1-10-cost-of-sex không còn đúng, và dòng vô tính tăng nhanh hơn hay chậm hơn.

1. Ba phần tư số con của quần thể hữu tính là con cái.
2. Một nửa số trứng của dòng vô tính không nở.
3. Con đực mang thức ăn về, và cặp bố mẹ nuôi được số con gấp đôi.
:::

::: check chk:e1-10-double-or-not
Một dòng vô tính chiếm 1 phần trăm số con cái trong một cái ao, và sau này một dòng khác chiếm 80 phần trăm trong một cái ao khác. Cả hai đều có lợi thế của mệnh đề. Hai tỉ lệ sau một thế hệ là bao nhiêu? Vì sao chỉ một trong hai gần như tăng gấp đôi?
:::
