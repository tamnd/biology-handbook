---
title: Thợ và chúa
source: content/E1-evolution/11-cooperation-and-conflict/04-workers-and-queens.md
source_hash: 89be7bea
translator: agent:e1-ch11
reviewed_by: ""
---

Hãy mở một tổ ong vào tháng Sáu. Một con ong dài giữa nhiều nghìn con là ong chúa, và nó đẻ gần như toàn bộ số trứng. Những con còn lại là ong thợ. Chúng là con cái, chúng có buồng trứng, và chúng có thể đẻ trứng. Khi ong chúa còn đó, chưa đến một trong một nghìn ong thợ làm vậy [@ratnieks2008]. Chúng dọn tổ, xây tổ, nuôi ấu trùng và canh cửa, và những con đốt một con thú thì chết vì cú đốt đó. Đây là khó khăn của Darwin, và nó có mặt trong mọi khu vườn.

Câu trả lời của chính ông là chọn lọc "có thể áp dụng cho gia đình, cũng như cho cá thể" [@darwin1859]. Một người làm vườn ăn một cây bắp cải ngon thì gieo hạt của cùng dòng giống ấy. Với quy tắc của mục trước, bây giờ bạn có thể hỏi một con thợ có chung bao nhiêu với gia đình.

## Ong có một phả hệ khác

Ở ong mật, *Apis mellifera*, một con cái nở từ một trứng đã gặp tinh trùng. Nó là thể lưỡng bội, có hai bộ nhiễm sắc thể, như bạn. Một con đực nở từ một trứng không gặp tinh trùng nào. Nó là thể đơn bội và có một bộ, đến từ mẹ. Kiến và ong bắp cày có cùng hệ thống này.

Điều đó làm đồng xu thay đổi. Con đực có một bộ, nên nó không có gì để tung: mọi tinh trùng của nó đều giống nhau. Hãy lấy hai chị em ruột.

1. Một nửa số gene của mỗi con đến từ bố. Ở phần này hai chị em luôn trùng nhau. Phần đó cho $\frac{1}{2} \times 1$.
2. Nửa kia đến từ mẹ, và mẹ có tung đồng xu. Ở phần này chúng trùng nhau trong một nửa số trường hợp. Phần đó cho $\frac{1}{2} \times \frac{1}{2}$.
3. Cộng lại $r = \frac{1}{2} + \frac{1}{4} = \frac{3}{4}$.

Một con thợ có hệ số họ hàng ba phần tư với chị em ruột, và một nửa với con gái của chính nó. @fig:e1-11-bee-family vẽ điều này. Năm 1964 Hamilton thấy rằng điều đó có thể làm cuộc đời của một con thợ thành một cuộc đổi chác có lợi: một chị em đáng giá nhiều bản sao hơn một con gái.

::: figure fig:e1-11-bee-family {fig=e1-11-bee-family width=0.95 alt="Một gia đình ong được vẽ bằng các thanh thay cho bộ nhiễm sắc thể. Hàng trên: một ong chúa có hai thanh, một sẫm và một gạch chéo, và một con đực có một thanh nhạt. Các đường dẫn xuống một hàng có ba con. Hai chị em mỗi con có hai thanh: cả hai có cùng thanh nhạt từ bố, và một con có thanh sẫm, con kia có thanh gạch chéo của mẹ. Một anh em trai có một thanh, chỉ từ mẹ. Dưới hai chị em có chữ: nửa của bố, luôn giống nhau; nửa của mẹ, giống nhau trong một nửa số trường hợp."}
Vì sao chị em ruột ở ong có chung ba phần tư. Mỗi thanh là một bộ nhiễm sắc thể. Tinh trùng của một con đực đều giống nhau. Ong chúa truyền đi một trong hai bản sao ở mỗi gene, và ở đây hai chị em nhận hai bản khác nhau.
:::

## Hai sự thật làm hỏng câu chuyện đơn giản

Con số ba phần tư rất nổi tiếng, và một mình nó không giải thích được tổ ong. Thứ nhất, một con thợ còn có anh em trai. Anh em trai không có gì từ bố của nó. Vì vậy một bản sao mà nó nhận từ bố không bao giờ có ở anh em trai, còn một bản sao từ mẹ thì có trong một nửa số trường hợp. Như vậy $r = \frac{1}{2} \times 0 + \frac{1}{2} \times \frac{1}{2} = \frac{1}{4}$. Khi ong chúa đẻ số con đực bằng số con cái, trung bình của một con thợ là $\frac{1}{2}(\frac{3}{4} + \frac{1}{4}) = \frac{1}{2}$. Con số ấy không hơn gì so với con của chính nó.

Thứ hai, ong mật chúa bay ra ngoài và giao phối với khoảng mười con đực [@ratnieks2008]. Khi đó phần lớn chị em trong tổ chỉ chung mẹ. Chúng chỉ có chung phần đi qua mẹ.

::: proposition prop:e1-11-mates (Hệ số họ hàng của các con thợ khi con chúa có nhiều bạn đời) {lean="none: two cases weighted by their shares, with the biology in the assumptions"}
Một con chúa giao phối với $m$ con đực, và mỗi con đực là bố của một phần bằng nhau trong số con thợ. Khi đó hệ số họ hàng trung bình của hai con thợ là
$$ r = \frac{1}{4} + \frac{1}{2m}. $$
:::

::: proof
Phần đi qua mẹ là $\frac{1}{4}$ cho mọi cặp chị em. Phần đi qua bố là $\frac{1}{2}$ khi cả hai có cùng bố và 0 khi không. Hai con thợ có cùng bố với khả năng $1/m$. Vậy phần của bố trung bình là $\frac{1}{2m}$.
:::

Với một con đực công thức cho $0.75$, với hai con $0.50$ và với mười con $0.30$. Trong một tổ ong mật, một chị em trung bình đáng giá ít hơn một con gái. Vậy mà ong mật thợ vẫn không đẻ. Vì vậy một mình hệ số họ hàng không phải là câu trả lời *ngày nay*.

## Hai phần của một câu trả lời tốt hơn

*Điểm khởi đầu.* William Hughes và cộng sự đặt 267 loài ong, ong bắp cày và kiến sống thành xã hội lên một cây phát sinh, và đánh dấu con chúa giao phối với bao nhiêu con đực. Ở mỗi dòng trong tám dòng mà con thợ đã xuất hiện, những con chúa đầu tiên chỉ giao phối một lần [@hughes2008]. Khi đó các con cùng tổ của con thợ, tính chung chị em và anh em trai, trung bình đáng giá một nửa, bằng con của chính nó. Một tổ nuôi được thêm dù chỉ một chút con cho mỗi kẻ giúp, so với số mà kẻ ấy tự nuôi được một mình, thì đủ làm cán cân nghiêng. Những con chúa có nhiều bạn đời đến sau này, khi con thợ không còn rời đi được nữa.

*Sự giám sát.* Bây giờ giả sử một con thợ đẻ một trứng. Trứng chưa gặp tinh trùng, nên đó là một con đực. Các chị em của con thợ có quan hệ thế nào với nó?

| Một trứng trong bánh tổ | Hệ số họ hàng của nó với một con thợ | Với $m = 10$ |
| --- | --- | --- |
| con đực của chính nó | $\frac{1}{2}$ | 0,50 |
| con đực của con chúa, tức anh em trai của nó | $\frac{1}{4}$ | 0,25 |
| con đực của một con thợ khác | $\frac{1}{2}r = \frac{1}{8} + \frac{1}{4m}$ | 0,15 |

Tính theo bản sao, mỗi con thợ "được nhiều nhất" với con đực của chính mình. Nhưng mỗi con cũng được nhiều hơn với con đực của con chúa so với con đực của một con thợ khác, ngay khi con chúa có hơn hai bạn đời. Vậy quy tắc chờ đợi một điều lạ: những con thợ đẻ trứng khi có thể, và những con thợ dọn bỏ trứng của nhau. @fig:e1-11-mates cho thấy các đường cắt nhau ở đâu.

::: figure fig:e1-11-mates {fig=e1-11-mates width=0.95 alt="Một đồ thị có trục ngang là số bạn đời của con chúa từ 1 đến 12 và trục đứng là hệ số họ hàng với một con thợ từ 0 đến 0,8. Một hàng chấm đặc giảm từ 0,75 ở một bạn đời xuống 0,5 ở hai và 0,29 ở mười hai; nó mang chữ chị em. Một hàng chấm rỗng giảm từ 0,375 ở một bạn đời xuống 0,25 ở hai và 0,15 ở mười hai; nó mang chữ con đực của thợ khác. Hai đường gạch nằm ngang đánh dấu con của chính mình ở một nửa và anh em trai ở một phần tư. Một dải đứng đánh dấu khoảng mười bạn đời, ong mật."}
Phần mà một con thợ có chung với những kẻ khác trong tổ, theo công thức của @prop:e1-11-mates. Khi con chúa có hơn hai bạn đời, một anh em trai (đường gạch bên dưới) đáng giá với con thợ hơn con đực của một con thợ khác (chấm rỗng).
:::

::: evidence ev:e1-11-policing (Con thợ có dọn bỏ trứng của con thợ khác không?)
*Câu hỏi.* Điều gì xảy ra với trứng của một con thợ trong tổ có ong chúa?

*Phương pháp.* Francis Ratnieks và Kirk Visscher chuyển trứng vào bánh tổ của các đàn ong mật. Một số trứng do ong chúa đẻ, và một số do ong thợ của những đàn không có chúa đẻ. Mọi trứng đều sẽ nở thành con đực. Họ xem lại sau một ngày [@ratnieks1989].

*Đối chứng.* Trứng đực của ong chúa cũng được chuyển như thế, bởi cùng những bàn tay ấy. Vì vậy nếu trứng mất đi do cách làm, nó sẽ mất ở cả hai nhóm.

*Kết quả.* Sau 24 giờ, còn lại khoảng 1 trên 100 trứng của ong thợ. Hầu hết trứng của ong chúa vẫn còn đó [@visscher1998].

*Loại trừ.* Nó loại trừ ý rằng trứng của ong thợ hiếm chỉ vì ong thợ không đẻ được. Trứng có được đẻ ra, và những con thợ khác ăn chúng.

*Còn bỏ ngỏ.* Ong dường như phân biệt các trứng bằng một dấu mà ong chúa đặt lên trứng của mình. Dấu ấy là gì thì chưa ngã ngũ.
:::

Đầu cuối của chuỗi này cũng đếm được. Trong các tổ bình thường, ong thợ đẻ khoảng 7 trên một trăm trứng đực, nhưng chỉ khoảng 1 trong 1000 con đực trưởng thành là con của ong thợ [@visscher1998]. Đẻ trứng gần như vô ích, nên một con thợ làm việc để lại nhiều bản sao hơn một con thợ đẻ trứng.

## Không có giám sát, ong có ngoan không?

Tom Wenseleers và Francis Ratnieks so sánh mười loài, chín loài ong bắp cày và ong mật. Nơi nào trứng của con thợ bị dọn bỏ chắc chắn hơn, nơi đó ít con thợ đẻ hơn. Mối liên hệ này chặt, với hệ số tương quan $-0.94$ [@wenseleers2006]. Trong tổ có chúa, hệ số họ hàng không làm giảm việc đẻ trứng. Ở những loài có hệ số họ hàng *cao hơn*, nhiều con thợ đẻ hơn, vì ở đó ít giám sát hơn.

Rồi hãy nhìn các tổ đã mất chúa, nơi không ai giám sát. Ở đó hệ số họ hàng cao hơn đi cùng *ít* con thợ đẻ hơn, với hệ số tương quan $-0.79$. Vậy cả hai lực đều có thật. Riêng hệ số họ hàng giữ lại được một số con thợ, còn sự giám sát giữ lại nhiều hơn hẳn. Khi một đàn ong mật mất chúa và không nuôi được chúa mới, khoảng 40 trên một trăm con thợ đẻ trứng [@ratnieks2008]. Một tổ ong là một gia đình trong đó các lợi ích khác nhau, và hoà bình được canh giữ.

::: check chk:e1-11-wasp-two
Một con ong bắp cày chúa giao phối với hai con đực, và hai con này có phần bằng nhau trong số con thợ. Hệ số họ hàng trung bình của hai con thợ là bao nhiêu? Một con thợ có được lợi không khi nó thay con đực của một con thợ khác bằng con đực của con chúa?
:::

::: check chk:e1-11-termites
Mối có thợ thuộc cả hai giới, và ở mối cả hai giới đều có hai bộ nhiễm sắc thể. Điều này nói gì về khẳng định "có con thợ là vì chị em có chung ba phần tư"?
:::
