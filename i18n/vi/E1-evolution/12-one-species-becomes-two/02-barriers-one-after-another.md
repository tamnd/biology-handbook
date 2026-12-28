---
title: Rào cản này sau rào cản kia
source: content/E1-evolution/12-one-species-becomes-two/02-barriers-one-after-another.md
source_hash: 08cf8b33
translator: agent:e1-ch12
reviewed_by: ""
---

Hãy trở lại với hai loài hoa khỉ, và với hai cây lai trong số 2336 cây. Điều gì đã chặn những cây lai khác? Nhóm nghiên cứu không đi tìm *một* rào cản duy nhất. Họ theo cuộc đời của một cây lai có thể có từ đầu, và ở mỗi bước lại hỏi có bao nhiêu cây bị mất [@ramsey2003].

## Trước khi có hạt

**Nơi sống.** *Mimulus cardinalis* sống chủ yếu từ mực nước biển đến 2000 mét, còn *M. lewisii* từ 1600 đến 3000 mét. Phần lớn cây của loài này không có cây nào của loài kia trong tầm bay của một con ong. Nhóm nghiên cứu so sánh nơi thu các mẫu cây cũ trong bảo tàng và tính xem hai loài có thể gặp nhau thường xuyên đến đâu. Khác biệt về nơi sống chặn 58,7 phần trăm sự trộn lẫn lẽ ra xảy ra nếu tất cả sống chung một chỗ.

**Khách thăm.** Ở những nơi hai loài gặp nhau, trên các độ cao trung bình, nhóm đã quan sát hoa trong 86 giờ. Họ thấy 259 lượt thăm *M. lewisii*, và lượt nào cũng là của ong. Họ thấy 141 lượt thăm *M. cardinalis*, và 138 lượt là của chim ruồi. Muốn mang hạt phấn sang loài kia, một con vật phải đi từ loài này sang loài kia. Nhóm thấy 42 chuyến đi ghé hơn một bông hoa. Trong 42 chuyến đó, có một chuyến con vật đổi loài hoa. Từ đó họ tính rào cản này là 97,6 phần trăm.

**Hạt phấn.** Giả sử hạt phấn của cả hai loài cùng rơi lên một bông hoa. Hạt phấn cùng loài với hoa thắng thế trong cuộc đua đến tế bào trứng. Trên *M. lewisii*, điều này chặn 70,8 phần trăm số lần lai còn lại, và trên *M. cardinalis* là 95,8 phần trăm.

Ba rào cản này tác động trước khi có con lai. Tế bào đầu tiên của một cơ thể mới, hình thành khi tinh trùng và trứng kết hợp, là *hợp tử*. Vì thế các rào cản loại này được đặt tên theo nó.

::: definition def:e1-12-prezygotic (Cách li trước hợp tử) {lean="none: a term of biology, not a statement of mathematics"}
Một rào cản **cách li trước hợp tử** tác động trước thụ tinh. Nó ngăn hai loại gặp nhau, giao phối với nhau, hoặc kết hợp các tế bào sinh dục. Ví dụ là nơi sống, mùa sinh sản, khách thăm và tiếng kêu khác nhau, và hạt phấn thua cuộc đua.
:::

## Sau khi có hạt

Nếu hạt lai vẫn được tạo ra thì sao? Nhóm nghiên cứu trồng cây lai trong nhà kính bên cạnh cây của cả hai loài bố mẹ. Cây lai sống tốt như bố mẹ, và ra hoa cũng thường xuyên như thế. Nhưng hạt phấn của chúng kém. Chỉ khoảng một phần ba lượng hạt phấn còn sống, so với hạt phấn của bố mẹ. Chúng cũng kết ít hạt hơn. Cây lai là những cây khoẻ mạnh có ít cháu.

::: definition def:e1-12-postzygotic (Cách li sau hợp tử) {lean="none: a term of biology, not a statement of mathematics"}
Một rào cản **cách li sau hợp tử** tác động sau thụ tinh. Con lai chết sớm, lớn kém, bất thụ hoặc có con yếu. Con la, con của ngựa và lừa, thì khoẻ và hầu như luôn bất thụ.
:::

## Còn lại bao nhiêu

Bây giờ hãy đặt các hàng rào thành một dãy. Ở bước này trực giác thường sai, nên hãy làm bằng cách đếm. Hãy hình dung 10 000 cơ hội cho một hạt lai trên *M. lewisii*, trong một thế giới không có rào cản.

- Khác biệt về nơi sống chặn 58,7 phần trăm. Còn lại 4130 cơ hội.
- Khách thăm chặn 97,6 phần trăm trong số đó. Còn lại 99.
- Cuộc đua của hạt phấn chặn 70,8 phần trăm của 99. Còn lại khoảng 29.

Một rào cản đến sau chỉ tác động được lên những gì các rào cản trước để lọt. Vì vậy các phần *lọt qua* được nhân với nhau, không cộng.

::: proposition prop:e1-12-shares-multiply (Phần lọt qua vài rào cản) {lean="none: one line of arithmetic with shares, written out in the proof"}
Giả sử mỗi rào cản chặn một phần cố định của các cơ hội đến được nó: $b_1$ với rào cản thứ nhất, $b_2$ với rào cản thứ hai và $b_3$ với rào cản thứ ba. Phần còn lại sau cả ba là
$$ L = (1 - b_1)(1 - b_2)(1 - b_3). $$ {#eq:e1-12-what-is-left}
:::

::: proof
Hãy bắt đầu với mọi cơ hội, tức phần bằng 1. Rào cản thứ nhất chặn phần $b_1$, nên $1 - b_1$ đi tiếp. Rào cản thứ hai chặn phần $b_2$ của những gì đến được nó, nên phần $1 - b_2$ của $1 - b_1$ đi tiếp, tức là tích của hai số. Rào cản thứ ba làm như vậy với tích đó.
:::

::: example ex:e1-12-monkeyflower-left (Còn lại bao nhiêu trên *M. lewisii*?)
Với $b_1 = 0.587$, $b_2 = 0.976$ và $b_3 = 0.708$,
$$ L = (1 - b_1)(1 - b_2)(1 - b_3) = 0.00289. $$
Còn lại khoảng 3 cơ hội trong 1000. Trên *M. cardinalis*, cuộc đua của hạt phấn chặn 95,8 phần trăm, và chỉ còn 4 trong 10 000.
:::

@fig:e1-12-barriers vẽ cùng những bước ấy. Hãy để ý thang đo: mỗi vạch xuống thấp hơn là mười lần nhỏ hơn.

::: figure fig:e1-12-barriers {fig=e1-12-barriers width=1 alt="Một đồ thị bậc thang. Trục đứng cho biết phần trộn lẫn còn lại, từ 1 xuống 0,0001, với một vạch cho mỗi mười lần. Từ trái sang phải: chưa có rào cản, 1; khác độ cao, 0,41; khác khách thăm, 0,0099; cuộc đua của hạt phấn, 0,0029 với hạt trên Mimulus lewisii, điểm tô đặc, và 0,00042 với hạt trên Mimulus cardinalis, điểm rỗng. Bậc xuống lớn nhất là ở khách thăm."}
Phần trộn lẫn còn lại sau mỗi rào cản trước khi có hạt, với hai loài hoa khỉ. Mỗi vạch trên trục đứng bằng một phần mười vạch phía trên. Hai loài khác nhau ở bước cuối, vì cuộc đua của hạt phấn trên *M. cardinalis* khó thắng hơn. Số liệu từ [@ramsey2003].
:::

Nhóm nghiên cứu làm tiếp với các rào cản sau khi có hạt và được tổng cộng 99,7 phần trăm với *M. lewisii* và 99,99 phần trăm với *M. cardinalis*. Các rào cản *trước* khi có hạt cho hơn 99 phần trăm của tổng đó. Hạt phấn yếu của cây lai không quan trọng mấy, dù xét riêng thì nó là một rào cản mạnh. Còn lại quá ít cơ hội để nó chặn.

::: evidence ev:e1-12-monkeyflowers (Điều gì giữ hai loài hoa khỉ tách nhau?)
*Câu hỏi.* Những rào cản nào giữ *M. lewisii* và *M. cardinalis* tách nhau, và mỗi rào cản mạnh đến đâu?

*Phương pháp.* Nhóm nghiên cứu lập bản đồ các mẫu cây cũ trong bảo tàng, quan sát khách thăm trong 86 giờ ở một nơi có cả hai loài, đặt hạt phấn trộn lên hoa, và trồng cây lai cạnh cây bố mẹ [@ramsey2003].

*Đối chứng.* Mỗi phép lai giữa hai loài được so với một phép lai trong cùng loài, làm trong cùng nhà kính. Không có điều này, hạt kém có thể là lỗi của nhà kính. Số cây lai đếm ngoài thực địa là phép kiểm tra thứ hai, vì các con số của từng phần không dùng đến chúng.

*Kết quả.* Nơi sống, khách thăm và hạt phấn chặn hầu như tất cả. Các phần gộp lại tiên đoán rằng ít hơn nhiều so với một phần trăm số hạt là hạt lai. Ngoài thực địa có hai cây lai trong 2336 cây, khoảng 0,09 phần trăm.

*Loại trừ.* Kết quả loại trừ khả năng hai loài tách nhau vì cây lai không sống được, vì cây lai sống tốt. Nó cũng loại trừ khả năng chỉ một rào cản làm toàn bộ công việc.

*Còn bỏ ngỏ.* Các rào cản được đo vào thời nay. Chúng không cho biết rào cản nào đến trước, khi hai loài bắt đầu tách ra.
:::

## Tìm một rào cản gần bạn

Bạn có thể tìm rào cản do khách thăm trong bất cứ khu vườn nào, vào một ngày ấm không có gió.

::: field field:e1-12-shared-visitors (Hai loài hoa có chung khách thăm không?) {hazard=1 minutes=60 season=spring replicates=10 people=none}
*Câu hỏi.* Khi hai loài hoa mọc gần nhau, có phải cùng những con vật ấy thăm cả hai không?

*Cách làm.* Hãy tìm hai loài hoa đang nở, cách nhau không quá khoảng hai mét. Nếu được, hãy chọn một loài hoa rộng và mở, và một loài hoa hình ống. Ngồi trên ghế quan sát mười lượt, mỗi lượt năm phút, và nghỉ giữa các lượt. Với mỗi vị khách, hãy ghi nó đậu vào loài nào trước và sau đó đi đến loài nào. Đừng bắt hay hái thứ gì. Khi ra về, hãy mang theo ghế, sổ ghi và mọi rác thải, và để nơi ấy như ban đầu.

*Đếm.* Hãy lập một bảng có hai hàng, bông hoa thứ nhất, và hai cột, bông hoa tiếp theo. Nếu các con vật không phân biệt, thì việc đổi loài hoa xảy ra thường xuyên đúng như bạn chờ đợi từ số hoa đang nở. Hãy so điều bạn thấy với điều đó.

*Đối chứng.* Trước khi bắt đầu, hãy đếm số hoa đang nở của mỗi loài. Loài có số hoa gấp mười sẽ có nhiều khách hơn mà không cần con vật nào lựa chọn.

::: safety
Ong và ong bắp cày có thể đốt. Hãy ngồi yên, giữ khoảng cách chừng một mét, và đừng vung tay hay chạm vào hoa. Đừng làm hoạt động này nếu bạn dị ứng với nọc ong. Đừng nếm bất kì cây nào. Hãy tránh xa đường xe và nước sâu, báo cho ai đó biết bạn ở đâu, và mang theo nước và mũ.
:::
:::

::: check chk:e1-12-order-of-barriers
Ở hoa khỉ, hạt phấn của cây lai chỉ có khoảng một phần ba số hạt còn sống, một rào cản mạnh. Vì sao nó hầu như không góp thêm gì vào tổng?
:::

::: check chk:e1-12-sort-barriers
Hãy xếp các trường hợp sau vào loại trước hợp tử và sau hợp tử. (a) Hai loài dế hát những bài khác nhau. (b) Nòng nọc lai chết trước khi mọc chân. (c) Một loài cây ra hoa vào tháng Tư và loài kia vào tháng Tám. (d) Chim lai sống lâu và đẻ những quả trứng không bao giờ nở.
:::

::: check chk:e1-12-two-half-barriers
Hai rào cản, mỗi cái chặn một nửa số cơ hội đến được nó. Tổng cộng bao nhiêu phần trộn lẫn bị chặn?
:::
