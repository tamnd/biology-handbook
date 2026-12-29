---
title: Vì sao mã khó thay đổi
source: content/G2-molecular-biology/15-molecules-and-evolution/02-why-the-code-is-hard-to-change.md
source_hash: "e8d3acbe"
translator: agent:g2-ch15
reviewed_by: ""
---

Hãy đọc chuỗi beta-globin của người từ gốc amino acid đầu tới gốc cuối, và đánh dấu mỗi leucine. Có 18 leucine. Bây giờ hãy nhìn vào bản tin để xem những codon nào gọi chúng. Ba là CUC, và 15 là CUG. Không codon nào khác xuất hiện nhiều như thế trong bản tin này.

Hãy nhớ 15 chỗ ấy. Chúng cho thấy sự khác nhau giữa một thay đổi trong gene và một thay đổi trong mã.

## Một chỗ hay mọi chỗ

Một [[mutation>|đột biến]] trong gene globin đổi một codon ở một chỗ. Thay đổi gây bệnh hồng cầu hình liềm thuộc loại này: một base, một amino acid, ở một trong rất nhiều protein của cơ thể. Chương 9, Đột biến ở mức phân tử, đầy những trường hợp như thế.

Một đột biến trong gene của một RNA vận chuyển là chuyện khác. Giả sử từ nay RNA vận chuyển cho CUG được gắn serine. Khi đó mỗi CUG trong tế bào sẽ gọi serine. Ở beta-globin điều đó đánh vào 15 chỗ cùng một lúc, như @fig:g2-15-one-word-changed cho thấy. Và nó cũng đánh vào mọi protein khác của tế bào, trong cùng một ngày.

::: figure fig:g2-15-one-word-changed {fig=g2-15-one-word-changed width=1 alt="Hai hàng, mỗi hàng có chuỗi beta-globin vẽ thành một dây uốn lượn gồm 147 hạt. Hàng trên, một thay đổi trong một gene: một hạt được đánh dấu, vị trí 7. Hàng dưới, một thay đổi trong một RNA vận chuyển: mười lăm hạt được đánh dấu, ở các vị trí 4, 15, 29, 32, 33, 49, 76, 79, 89, 92, 97, 107, 111, 115 và 142. Cạnh mỗi hàng có một hình nhỏ: một gene có một chữ cái bị đổi, và một RNA vận chuyển có một amino acid khác ở đầu trên."}
Một thay đổi trong gene đánh vào một chỗ của một protein. Một thay đổi trong một RNA vận chuyển đánh vào mọi chỗ có codon ấy, ở đây là 15 leucine được viết là CUG, và trong mọi protein của tế bào. Methionine đầu tiên cũng được đếm. Bộ dữ liệu `beta-globin` [@ensembl2026].
:::

::: example ex:g2-15-all-fine (Mười lăm chỗ đều phải chịu được)
Giả sử mỗi chỗ trong 15 chỗ có thể nhận serine thay cho leucine với cơ hội 9 trên 10, và các chỗ không ảnh hưởng tới nhau. Cả hai điều đều là đặt ra cho ví dụ này, và điều thứ nhất là rộng rãi. Cơ hội để chuỗi vẫn hoạt động là bao nhiêu?

Cả 15 chỗ đều phải ổn, nên $0.9^{15} = 0.206$: khoảng một trên năm.

Bây giờ hãy lấy một tế bào trong đó 1 000 loại protein cũng quan trọng như thế, mỗi loại có 15 codon như vậy. Cả 15 000 chỗ đều phải ổn. Logarit của $0.9$ là $-0.0458$, và $15000 \times (-0.0458) = -687$. Vậy cơ hội là khoảng $10^{-687}$.

Số mũ chính xác không có nghĩa gì, vì con số 9 trên 10 là đặt ra. Điều cần thấy là cách các cơ hội nhân với nhau. Một thay đổi nhẹ ở từng chỗ trở thành tai hoạ khi nó đến ở mọi chỗ cùng lúc.
:::

Năm 1968 Francis Crick rút ra kết luận. Ông viết rằng một khi tế bào có nhiều protein hoạt động được, mọi thay đổi của mã "sẽ gây chết", hoặc gần như vậy [@crick1968]. Vì thế mã giữ nguyên như nó đang có, dù lúc nó đông cứng lại nó ra sao đi nữa. Từ bài báo ấy ý tưởng này mang tên *tai nạn đông cứng*.

## Dù vậy nó đã đổi như thế nào

Thế nhưng vẫn có 26 bảng kia. Làm sao một dòng tế bào nào đó sang được bờ bên kia? Hãy nhìn lại xem những codon nào đã đổi. Một codon gây hại ít hơn nếu nó hiếm, và càng ít protein thì càng ít chỗ bị đánh vào. Người ta đã đề xuất hai lối đi, và chúng không loại trừ nhau.

*Trước hết làm trống từ ấy, rồi mới cho nó đi.* Nhiều hệ gene trôi chậm về phía nhiều A và T hơn, hoặc về phía nhiều G và C hơn. Trong một cuộc trôi như thế, các codon lần lượt nhường chỗ cho một codon láng giềng có cùng nghĩa, cho tới khi codon hiếm nhất biến khỏi hệ gene. Khi đó RNA vận chuyển của nó có thể mất đi mà không gây hại. Nếu về sau codon ấy trở lại, do những đột biến mới, thì một RNA vận chuyển khác có thể đọc nó, và nó có nghĩa mới. Trên đường đi không protein nào bị hại. Syozo Osawa và Thomas Jukes gọi việc này là *codon capture*, "bắt lấy codon" [@osawa1989].

*Trong một thời gian đọc một từ theo hai cách.* Có thể xuất hiện một RNA vận chuyển cũng khớp với một codon vốn đã có nghĩa. Khi đó trong một thời gian, mỗi chỗ như thế nhận amino acid này ở vài chuỗi và amino acid kia ở những chuỗi còn lại. Nếu tế bào chịu được, cuối cùng nghĩa mới có thể thắng. Nấm men *Candida albicans* cho thấy một tế bào sống được với hai nghĩa. Ở đó CUG chỉ serine. RNA vận chuyển kì lạ của nó mang serine, nhưng cũng có những nét của một RNA vận chuyển cho leucine [@santos1996], và thỉnh thoảng leucine vẫn lọt vào.

Cả hai lối đều dễ hơn cho một hệ gene nhỏ. Điều này khớp với danh sách: phần lớn các thay đổi nằm ở ti thể, nơi DNA chỉ còn ít gene, và ở những vi khuẩn có hệ gene nhỏ [@koonin2017]. Ba codon dừng cũng khớp. Một codon dừng có mặt một lần trong mỗi gene, ở cuối gene, còn một codon leucine có thể có mặt 15 lần.

## Một phép thử trong phòng thí nghiệm

Có đúng là một từ đã làm trống thì được tự do không? Nếu đúng, người ta phải có thể cố ý làm điều mà ý tưởng thứ nhất nói là xảy ra do trôi. Hai nhóm đã làm việc ấy với những chủng *Escherichia coli* vô hại của phòng thí nghiệm.

::: evidence ev:g2-15-emptied-word (Tế bào có thể thiếu một từ của mã không?)
*Câu hỏi.* Một vi khuẩn có sống được không khi một codon đã bị lấy khỏi toàn bộ hệ gene của nó?

*Phương pháp.* Năm 2013 một nhóm đổi từng codon trong 321 codon dừng UAG đã biết của một *Escherichia coli* thành UAA. Rồi nhóm xoá protein kết thúc chuỗi ở UAG [@lajoie2013]. Năm 2019 một nhóm khác thay toàn bộ hệ gene bằng một hệ gene tổng hợp khoảng 4 triệu cặp base. Trong đó hai codon của serine, và UAG, đã được đổi thành những từ cùng nghĩa, ở hơn 18 000 chỗ [@fredens2019].

*Đối chứng.* Chủng bố mẹ mọc bên cạnh chủng đã đổi trong cùng loại môi trường.

*Kết quả.* Cả hai chủng đều sống. Chủng thứ nhất cần thời gian dài hơn bố mẹ nó khoảng 60 phần trăm để tăng gấp đôi. Chủng thứ hai cần 90 phút, còn bố mẹ nó cần 58. Ở chủng thứ hai, một RNA vận chuyển cho serine mà mọi *Escherichia coli* đều cần đã có thể bị lấy đi, vì các codon của nó không còn nữa.

*Loại trừ.* Rằng sự sống cần đủ cả 64 từ, và rằng một tế bào sẽ chết khi cách nó dùng mã bị thay đổi từng bước một.

*Còn bỏ ngỏ.* Trong tự nhiên một thay đổi như thế mất bao lâu, và mỗi dòng trong danh sách đã đi lối nào trong hai lối.
:::

Hãy nhìn thứ tự các bước. Từ ấy được làm trống trước, và người đọc nó bị lấy đi sau. Thứ tự ngược lại sẽ là tai nạn hàng loạt trong ví dụ của chúng ta.

## Có phải thuần tuý ngẫu nhiên không?

Ý tưởng của Crick giải thích vì sao mã giữ nguyên. Nó không nói gì về việc vì sao lại là chính bộ mã này. Về câu hỏi ấy có ba ý tưởng trên bàn.

::: compare cmp:g2-15-why-this-code (Ba ý tưởng về việc vì sao mã lại như thế)
| | Một tai nạn đông cứng | Một bảng làm dịu lỗi | Một sự ăn khớp giữa từ và amino acid |
| --- | --- | --- | --- |
| Nó nói gì | bảng đầu tiên hoạt động được đã được giữ lại | trong các bảng thời đầu, những bảng mà một lỗi gây ít hại đã thành công hơn | vài amino acid dính vào codon hoặc anticodon của chính mình |
| Điều gì ủng hộ nó | hoá học đã biết không bắt buộc một bảng nào | các ô láng giềng trong bảng thường giống nhau; theo một phép đếm, chỉ khoảng một bảng ngẫu nhiên trong một triệu là tốt hơn [@freeland1998] | vài RNA được chọn trong phòng thí nghiệm giữ một amino acid ở gần những bộ ba như thế |
| Điều gì chống lại nó | bảng có trật tự hơn một lần gieo xúc xắc | có thể có những bảng tốt hơn nhiều, "hàng tỉ biến thể" [@koonin2017] | kết quả ấy nhiều nhất cũng chỉ đúng cho vài amino acid |
:::

Các ý tưởng này có thể cùng đúng, mỗi ý tưởng cho một phần của bảng. Không có hoá thạch nào của một bộ mã thời đầu, nên câu hỏi vẫn mở, và có lẽ nó sẽ còn mở.

::: pitfall pit:g2-15-frozen-is-not-perfect (Đông cứng không có nghĩa là hoàn hảo)
Một thứ không bao giờ đổi không cho thấy rằng nó là thứ tốt nhất có thể có. Đường ray giữ nguyên bề rộng vì mọi con tàu đều vừa với nó. Mã được giữ lại vì mọi gene đều được viết bằng nó.
:::

::: check chk:g2-15-wrong-order
Một sinh viên làm lại công việc năm 2013, nhưng xoá protein đọc UAG trước rồi mới đổi 321 codon dừng sau. Điều gì xảy ra với các tế bào, và vì sao?
:::
