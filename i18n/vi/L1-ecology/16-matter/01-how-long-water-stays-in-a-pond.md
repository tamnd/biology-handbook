---
title: Nước ở lại trong ao bao lâu
source: content/L1-ecology/16-matter/01-how-long-water-stays-in-a-pond.md
source_hash: "5939fe7e"
translator: agent:l1-ch16
reviewed_by: ""
---

Cái ao làng mà bạn đã biết từ Chương 1 nằm giữa một ruộng lúa và một dãy nhà. Ở một đầu, một con mương chảy vào ao. Ở đầu kia, nước ra đi qua một cái cống. Ngày này qua ngày khác, cái ao trông vẫn thế. Nhưng nước trong ao có còn là nước cũ không?

Giả sử bạn nhuộm đỏ được toàn bộ nước của ngày hôm nay. Ngày mai, sau một tuần, sau một tháng, còn lại bao nhiêu nước đỏ? Để trả lời, bạn chỉ cần hai con số. Ao chứa 200 tấn nước. Con mương đem đến 10 tấn mỗi ngày, và mỗi ngày 10 tấn ra đi. Đây là những con số đặt ra cho ví dụ, và chúng hợp với một cái ao rộng bằng sân quần vợt.

Ngày đầu tiên, 10 trong 200 tấn ra đi, và tất cả đều đỏ. Đó là một phần hai mươi của ao. Vào chỗ của chúng là 10 tấn nước trong, và nước trong ao trộn đều. Ngày hôm sau lại một phần hai mươi ra đi, nhưng bây giờ chỉ còn 190 trong 200 tấn là đỏ. Vậy 9,5 tấn nước đỏ ra đi cùng với 0,5 tấn nước trong. Hãy điền các chỗ trống của bảng trước khi nhìn @fig:l1-16-pond-pool.

| Ngày | Nước đỏ lúc đầu ngày, tấn | Nước đỏ ra đi trong ngày, tấn |
| --- | --- | --- |
| 0 | 200,0 | 10,0 |
| 1 | 190,0 | 9,5 |
| 2 | 180,5 | 9,0 |
| 3 | 171,5 | 8,6 |
| 4 | ? | ? |
| 5 | ? | 7,7 |

::: figure fig:l1-16-pond-pool {fig=l1-16-pond-pool width=1 alt="Ô a, lát cắt của một cái ao: một con mương đem đến 10 tấn mỗi ngày, một cái cống đưa 10 tấn đi, và ao chứa 200 tấn. Ô b, lượng nước đỏ còn lại theo ngày, từ ngày 0 đến ngày 80: các chấm giảm từ 200 xuống khoảng 100 ở gần ngày 14 và 72 ở ngày 20. Một đường đứt nét đánh dấu 20 ngày."}
(a) Một cái ao như một cái bể có một dòng vào và một dòng ra, vẽ với những con số đặt ra. (b) Lượng nước đỏ còn lại, cứ hai ngày một chấm, tính từng dòng như trong bảng. Sau hai tuần một nửa đã đi, và thời gian ở lại trung bình là 20 ngày.
:::

Các con số còn thiếu là 162,9 và 8,1 cho ngày 4, và 154,8 cho ngày 5. Nước đỏ lúc đầu đi nhanh, rồi mỗi lúc một chậm. Sau 14 ngày còn một nửa, và sau 60 ngày vẫn còn 9 tấn. Có những phần nước ra đi trong vòng một giờ, có những phần quẩn ở một góc hàng tháng.

Trung bình của tất cả những lần ở lại ấy là bao nhiêu? Có một con đường ngắn. Trong 20 ngày, 200 tấn chảy qua cống, bằng đúng lượng nước mà ao chứa. Vậy trung bình mỗi tấn ở lại 20 ngày. Nếu bạn cộng mọi lần ở lại trong bảng cho đến hết, bạn cũng được con số đó.

## Công cụ

Ba từ là đủ cho phần còn lại của chương. *Bể* là một nơi chứa một lượng chất nào đó, chẳng hạn nước trong một cái ao hay carbon trong một con trâu. *Dòng* là lượng chất đi vào hay đi ra khỏi bể trong một thời gian cho trước. Còn thời gian trung bình ở trong bể thì có tên riêng.

::: definition def:l1-16-residence-time (Thời gian lưu) {lean="none: a definition of bookkeeping; the mean over all stays needs a model of the mixing"}
**Thời gian lưu** là thời gian trung bình mà một nguyên tử hay một phân tử ở trong một bể. Trong một bể ổn định, nơi lượng vào bằng lượng ra, nó là lượng chất $M$ trong bể chia cho dòng $F$ đi qua bể:
$$ \tau = \frac{M}{F}. $$ {#eq:l1-16-tau}
:::

::: example ex:l1-16-pond (Cái ao của làng)
Ao chứa $M = \qty{2.0e5}{kg}$ nước, và dòng là $F = \qty{1.0e4}{kg/d}$. Vậy $\tau = M/F = \qty{20}{d}$. Hai trường hợp giới hạn để kiểm tra. Nếu dòng tăng gấp đôi mà ao vẫn như cũ, nước ở lại chỉ còn một nửa thời gian. Nếu hầu như không có gì chảy, $F$ gần bằng không và $\tau$ lớn lên mãi: một cái ao không có lối ra thì giữ nước của nó.
:::

Công thức đòi hỏi một bể ổn định, còn bể trộn đều đến đâu thì nó không quan tâm. Đường cong trong ô (b) thì có. Nó chỉ đúng nếu mỗi tấn nước có cùng cơ hội ra đi, dù mới đến hôm nay hay đã đến từ tháng trước. Trong một con mương dài và hẹp, nước di chuyển như người xếp hàng, và gần như giọt nào cũng ở lại lâu như nhau.

Bạn có thể thử điều này mà không cần nhuộm. Hãy cho một khối lượng muối đã biết vào một bể nhỏ có dòng chảy đều, và đo nó mỗi ngày. Nếu lượng muối không giảm như trong ô (b) thì bể không trộn đều, hoặc không ổn định, hoặc bạn đã quên một dòng.

## Năm ngoái, carbon của bạn ở đâu?

Bây giờ bạn có thể ước lượng lần đầu cho câu hỏi của chương này. Bạn cũng là một bể carbon. Carbon vào dưới dạng thức ăn và phần lớn ra đi dưới dạng hơi thở.

::: estimate est:l1-16-your-carbon (Carbon của một người)
Một cơ thể 70 kg chứa khoảng $M = \qty{16}{kg}$ carbon [@crcbody]. Tất cả mọi người cùng nhau thở ra khoảng 0,6 tỉ tấn carbon mỗi năm [@prairie2007]. Vào lúc có phép tính ấy, thế giới có 6,7 tỉ người [@worldbankpop]. Với mỗi người, đó là
$$ F = \frac{\qty{6.0e11}{kg/a}}{6.7 \times 10^{9}} = \qty{90}{kg/a}, $$
hay 0,25 kg mỗi ngày. Thời gian lưu là $\tau = M/F = \qty{0.18}{a}$, tức khoảng hai tháng.
:::

Hai tháng! Theo ước lượng này, một năm trước phần lớn carbon trong bạn chưa ở trong bạn. Nó ở trong gạo, trong đậu hay trong một con cá. Trước đó một hai năm nữa, gần như toàn bộ là carbon dioxide trong không khí.

Nhưng ước lượng này coi bạn là một cái ao trộn đều, mà bạn không phải thế. Đường trong máu được dùng hết trong vài giờ. Còn tế bào mỡ của một người lớn thì mỗi năm chỉ khoảng một phần mười được thay mới [@spalding2008]. Một trung bình tính chung cho những phần khác nhau như vậy cho biết rất ít về từng phần. Chúng ta cần thận trọng như thế với mỗi cái bể tiếp theo.

::: check chk:l1-16-two-tanks
Một bể 1 000 lít và một bể 50 lít, mỗi bể nhận 25 lít một giờ và mất cũng bấy nhiêu. Nước ở lại trong mỗi bể bao lâu? Nếu có người nhỏ mực vào cả hai, bể nào trong trở lại sớm hơn?
:::

Một cái ao thì nhỏ, và bạn đo được cống của nó. Cái bể tiếp theo treo trên cả hành tinh, thế mà vẫn dùng được cùng một phép chia.
