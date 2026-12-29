---
title: Ruồi trong lồng
source: content/F5-mathematical-models-in-biology/08-rhythms/03-blowflies-in-a-cage.md
source_hash: "edf1947a"
translator: agent:f5-ch08
reviewed_by: ""
---

Vào những năm 1950, Alexander Nicholson nuôi ruồi trong lồng ở Úc. Loài ấy là *Lucilia cuprina*, có ấu trùng lớn lên được trong da của cừu sống. Nicholson hỏi điều gì ấn định số con vật trong một quần thể. Vì thế ruồi sống, đẻ trứng và chết trong lồng suốt một năm, và cứ cách một ngày người ta lại đếm số con trưởng thành.

Trong cái lồng mà ta theo dõi, ấu trùng được ăn thoải mái. Con trưởng thành được 0,4 g gan xay mỗi ngày, dù chúng đông bao nhiêu [@nicholson1957; @pompblowflies]. Ruồi cần loại thức ăn này để tạo trứng. Vậy thứ duy nhất bị thiếu là thức ăn dành cho trứng.

## Một năm đếm ruồi

@fig:f5-08-blowfly-counts có 180 số đếm ở phần trên. Trong cách chăm cái lồng không có gì mang nhịp năm tuần. Số ruồi thì có.

::: figure fig:f5-08-blowfly-counts {fig=f5-08-blowfly-counts width=1 alt="Hai đồ thị đặt chồng lên nhau, với ngày từ 0 đến 360. Ở trên, các chấm của số đếm lên khoảng chín đỉnh, từ khoảng 4 000 đến 9 000 con ruồi, và giữa các đỉnh thì xuống còn vài trăm. Ở dưới, đường của mô hình có các sóng đều đặn giữa 600 và 4 500 con ruồi."}
Số ruồi đếm được ở trên, và đường của một mô hình ở dưới, theo hai thang khác nhau. Số đếm là của Nicholson; đường được tính từ @eq:f5-08-blowfly.
:::

Hãy đọc đoạn đầu của bảng. Ngày 0 có 948 con trưởng thành. Rồi cứ cách một ngày là 942, 911, 858, 801, 676, 504, 397, 248 và 146. Trong 18 ngày ruồi chết đi và gần như không có con nào mới. Sau đó số đếm là 1 801 ở ngày 20, 6 235 ở ngày 22, và 8 921 ở ngày 26. Trong tám ngày cái lồng đầy lên gấp sáu mươi lần.

Các đỉnh đếm được nằm ở ngày 26, 66, 96, 144, 188, 220, 254, 288 và 334. Từ đỉnh đầu đến đỉnh cuối là 308 ngày với tám khoảng, tức là 38,5 ngày cho một vòng. Từng khoảng riêng lẻ chạy từ 30 đến 48 ngày, nên cái đồng hồ này không tốt lắm.

## Độ trễ nằm ở đâu

Quả trứng đẻ hôm nay thành ruồi trưởng thành sau hai tuần: trước hết nó phải là ấu trùng rồi là nhộng. Ít ruồi thì chia nhau miếng gan thoải mái và đẻ nhiều trứng. Một đám đông thì mỗi con được ít gan và đẻ ít. Nhưng những con ruồi ra đời hôm nay là trứng của đàn ruồi hai tuần trước.

::: model mod:f5-08-blowfly (Ruồi có thời niên thiếu) {lean="none: a set of assumptions about a population, written as an equation"}
*Giả định.* Sự đông đúc của một ngày chỉ tác động lên trứng của ngày đó. Con trưởng thành mới ra đời một độ trễ $\tau$ sau khi trứng được đẻ. Con trưởng thành càng đông thì số ruồi mới từ mỗi con càng ít, theo thừa số $e^{-N/N_\mathrm{m}}$. Con trưởng thành chết với cùng một tốc độ $g$ ở mọi tuổi và trong mọi đám đông.

*Phương trình.*
$$ \frac{dN}{dt} = P\, N(t-\tau)\, e^{-N(t-\tau)/N_\mathrm{m}} - g\, N(t) $$ {#eq:f5-08-blowfly}

*Mô hình hỏng ở đâu.* Ruồi thật khác nhau về tuổi, và con già có thể chết sớm hơn. Ngẫu nhiên bị bỏ qua, và mọi thay đổi của đàn ruồi trong một năm sống trong lồng cũng vậy.
:::

William Gurney và cộng sự đưa ra phương trình này cho đàn ruồi của Nicholson năm 1980 [@gurney1980]. Số hạng đầu là ruồi mới ra, số hạng sau là ruồi chết. Các con số của nó lấy từ chính các số đếm. Một bộ giá trị khớp được công bố có $P = \qty{3.28}{d^{-1}}$, $N_\mathrm{m} = 680$ con ruồi, $g = \qty{0.161}{d^{-1}}$ và $\tau = \qty{14}{d}$ [@pompblowflies]. Độ trễ được đặt vào bằng tay, còn các số kia được khớp, với ngẫu nhiên là một phần của mô hình. Ở đây tôi bỏ phần ngẫu nhiên.

Bây giờ hãy lập một bảng bằng tay. Hai tuần sau một đám đông $N$ con, mỗi ngày có bao nhiêu ruồi mới ra, và trong đám đông ấy mỗi ngày có bao nhiêu con chết?

| Số ruồi trong lồng | 170 | 340 | 680 | 1 360 | 2 040 | 4 000 |
| --- | --- | --- | --- | --- | --- | --- |
| Ruồi trưởng thành mới mỗi ngày, hai tuần sau | 435 | 677 | 821 | 604 | 333 | 37 |
| Ruồi chết mỗi ngày, bây giờ | 27 | 55 | 109 | 219 | 328 | 643 |

Một đám đông 4 000 con để lại ít ruồi con hơn 170 con. Nhiều ruồi con nhất là từ 680 con ruồi, và đó là ý nghĩa của $N_\mathrm{m}$. Ở gần 2 040 con, số sinh ra và số chết đi bằng nhau.

::: example ex:f5-08-resting-flies (Cái lồng sẽ đứng yên ở đâu)
Khi đứng yên, con số bây giờ và con số một độ trễ trước là như nhau, nên $P e^{-N^*/N_\mathrm{m}} = g$, và $N^* = N_\mathrm{m} \ln(P/g)$. Với $P/g = 3.28/0.161 = 20.4$ và $\ln 20.4 = 3.02$,
$$ N^* = 680 \times 3.02 = 2050 $$
con ruồi, lấy ba chữ số. Trung bình của các số đếm là 2 480. Gần nhau, vậy mà trong cả năm không ngày nào cái lồng đứng yên.
:::

## Đi hết một vòng

Hãy cho cái bảng chuyển động, và cái lồng đi hết một vòng trong bốn bước, như @fig:f5-08-blowfly-turn cho thấy.

::: mechanism mech:f5-08-blowfly-turn (Một vòng của cái lồng)
1. **Ít ruồi, nhiều trứng.** Vài trăm con trưởng thành chia nhau miếng gan, và con nào cũng đẻ tốt. Số đếm chưa cho thấy gì, vì con non còn là ấu trùng.
2. **Đám đông ra đời.** Hai tuần sau, con trưởng thành từ những quả trứng ấy xuất hiện, ngày này qua ngày khác, và số ruồi vọt qua con số đứng yên.
3. **Đông ruồi, ít trứng.** Hàng nghìn con chia nhau cũng miếng gan ấy, và mỗi con được quá ít để đẻ. Vậy mà ruồi mới vẫn ra tiếp, từ trứng của những ngày trước khi đông.
4. **Ruồi chết, không có ruồi mới.** Trứng của đám đông vắng mặt vào hai tuần sau. Ruồi cứ chết với tốc độ 0,161 mỗi ngày, cho đến khi còn ít tới mức chúng lại đẻ tốt.

::: figure fig:f5-08-blowfly-turn {fig=f5-08-blowfly-turn width=1 alt="Bốn hình vẽ một cái lồng với cùng một miếng gan. Phần a: hai con ruồi, và chín con nhộng trong khay ở dưới. Phần b: mười con ruồi, và các mũi tên đi từ khay lên lồng. Phần c: mười con ruồi và khay trống. Phần d: ba con ruồi và khay trống."}
Một vòng của cái lồng trong bốn bước. Miếng gan ở bước nào cũng như nhau.
:::
:::

Một vòng phải dài bao lâu? Mô hình đứng yên nếu $\tau$ dưới 7,4 ngày. Với 8 ngày, nó dao động 24 ngày một lần, và với 14 ngày là 37,6 ngày một lần. Con số này gần với 38,5 của các số đếm, và dài 2,7 độ trễ.

Nó không phải là bốn độ trễ, vì ở đây một con số không được ai bù thêm sẽ tự giảm, với tốc độ $g$. Một phần tư vòng của @prop:f5-08-quarter-turn chỉ đúng cho quy tắc đơn sơ của @eq:f5-08-small-gap.

## Có phải do độ trễ không?

::: evidence ev:f5-08-blowflies (Đàn ruồi có tự tạo ra nhịp của mình không?)
*Câu hỏi.* Nhịp đến từ bên ngoài, hay từ đàn ruồi và phản ứng đến trễ của chúng?

*Phương pháp.* Nicholson cho cái lồng cùng một lượng thức ăn mỗi ngày trong một năm, và số con trưởng thành được đếm cách một ngày một lần [@nicholson1957; @pompblowflies].

*Đối chứng.* Thức ăn cả năm như nhau và không có nhịp năm tuần nào. Bản thân cái lồng này là đối chứng cho những lồng khác, nơi có điều gì đó bị thay đổi [@pompblowflies].

*Kết quả.* Chín đỉnh, trung bình cách nhau 38,5 ngày. Các số đếm cách nhau 38 ngày thì đi cùng nhau (tương quan 0,57), còn các số đếm cách nhau một nửa khoảng ấy thì đi ngược nhau ($-0.69$).

*Loại trừ.* Một nhịp từ bên ngoài có chu kì này, trong chừng mực người ta biết về cách chăm cái lồng.

*Còn bỏ ngỏ.* Đây là một cái lồng không có lồng song sinh. Một năm ấy không nói chắc được một nhịp như thế xuất hiện thường xuyên đến đâu.
:::

Mô hình làm tốt ở một mặt: một độ trễ thuộc về con ruồi cho ra một chu kì đã thấy trong số đếm. Các chỗ yếu của nó cũng đọc được từ hình. Đỉnh đếm được lên tới 8 921 con, còn đỉnh tính được là 4 471. Số đếm thấp xuống tới 60, còn số tính được dừng ở 579. Nhiều đỉnh thật là đỉnh kép, và phần sau của năm trông khác phần đầu.

Và chu kì chỉ là một con số. Một cơ chế khác có độ trễ dài như thế cũng có thể cho ra nó. Ruồi chen chúc đẻ ít hơn là một giả định của mô hình, và dãy số đếm này không có trứng. Đếm trứng sẽ thử mô hình gắt hơn là đếm ruồi thêm một lần nữa.

Điều gì sẽ cho thấy nó sai? Mỗi ngày hãy lấy một phần ba số con trưởng thành ra khỏi lồng. Khi đó đám đông không bao giờ hình thành, và nếu mô hình đúng thì dao động tắt đi. Nếu nó vẫn tiếp tục, nguyên nhân nằm ở chỗ khác.

::: check chk:f5-08-nobody-new
Lúc bắt đầu một đợt giảm có 5 000 con ruồi, và trong 14 ngày không có con mới nào ra. Ruồi vẫn chết với tốc độ $g = \qty{0.161}{d^{-1}}$, nên tỉ lệ còn lại sau $t$ ngày là $e^{-gt}$. Còn lại bao nhiêu con?
:::

::: check chk:f5-08-other-larvae
Trong một cái lồng khác, con trưởng thành được ăn no còn *ấu trùng* thì thiếu. Hãy nói trong hai câu bây giờ cái phanh nằm ở đâu, và nó còn đến trễ không.
:::
