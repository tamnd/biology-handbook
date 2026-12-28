---
title: Nhánh tiến hoá và nhóm chị em
source: content/E1-evolution/13-trees-of-relationship/03-clades-and-sister-groups.md
source_hash: 2bf4645f
translator: agent:e1-ch13
reviewed_by: ""
---

Ít lâu trước khi nở, cá sấu sông Nile con kêu từ bên trong quả trứng. Khi một chiếc loa phát những tiếng kêu này cho cá sấu mẹ nghe, các con mẹ đáp lại bằng cách đào bới ở ổ trứng [@vergne2008]. Bây giờ hãy đến một trang trại. Vào ngày trước khi nở, gà con cũng kêu bên trong quả trứng, và gà mẹ đáp lại [@edgar2016]. Ở thằn lằn, người ta không biết có tiếng kêu như thế.

Vậy họ hàng gần nhất còn sống của cá sấu là ai? Nó có vảy, bò trên bốn cái chân ngắn và nằm phơi nắng như thằn lằn. Nhưng cây trả lời: là chim. Cá sấu và chim là những thành viên đang sống của một nhánh, và khủng long đã tuyệt chủng cũng thuộc nhánh ấy [@green2014].

Có thể bạn thấy điều này làm tan vỡ một nhóm mà bạn biết từ hồi đi học: "bò sát". Đúng là thế, và sau đây là lí do các nhà sinh học chấp nhận sự mất mát ấy.

## Một nhát kéo

Hãy tưởng tượng cây làm bằng dây và nằm trên bàn. Lấy một cái kéo và cắt *một* nhát, ở bất cứ đâu. Một mảnh rơi ra. Nó chứa một tổ tiên và mọi thứ là con cháu của tổ tiên ấy, như trong hình (a) của @fig:e1-13-scissors.

::: figure fig:e1-13-scissors {fig=e1-13-scissors width=1 alt="Hai hình có cùng một cây của cá hồi, cá phổi, ếch, chuột, thằn lằn, cá sấu và gà. Trong hình a, một cái kéo cắt đường ở dưới nút của cá sấu và gà, và một vùng tô đậm chứa hai ngọn này: một nhánh tiến hoá. Trong hình b, một vùng tô đậm chứa thằn lằn và cá sấu nhưng không chứa gà. Cần hai dấu cắt để có nhóm này: một ở dưới nút của thằn lằn, cá sấu và gà, và một trên đường đi đến gà."}
Một nhát cắt cho một nhánh tiến hoá. (a) Nhát cắt dưới nút của cá sấu và gà tách rời cả hai, và không thiếu gì. (b) Để có thằn lằn và cá sấu mà không có gà, bạn phải cắt hai lần. Nhóm này bỏ sót một con cháu.
:::

::: definition def:e1-13-clade (Nhánh tiến hoá) {lean="none: a term of biology; the matching statement on trees with a root suits the Lean partner of Volume E3"}
Một **nhánh tiến hoá** là một tổ tiên cùng với tất cả con cháu của nó, và không có gì khác. Trên một cây, đó là phần rơi ra sau một nhát cắt.
:::

Trong cây này, cá sấu và gà tạo thành một nhánh tiến hoá. Thằn lằn, cá sấu và gà cũng thế. Cả bảy con vật cũng thế. Mỗi ngọn riêng rẽ cũng là một nhánh tiến hoá, vì một nhát cắt sát ngọn tách rời một loài. Sách khác gọi cùng điều này là [[monophyletic-group>|nhóm đơn ngành]].

Thằn lằn và cá sấu mà không có gà thì không phải là một nhánh tiến hoá. Tổ tiên gần đây nhất của thằn lằn và cá sấu cũng là tổ tiên của gà. Nếu muốn có nhóm ấy mà không có gà, bạn phải cắt lần thứ hai để lấy nó ra.

::: definition def:e1-13-sister-group (Nhóm chị em) {lean="none: a term of biology, read from a tree with a root"}
Hai nhánh tiến hoá tách nhau ở một nút là **nhóm chị em** của nhau. Nhóm chị em của một nhánh tiến hoá là họ hàng gần nhất của nó trên cây.
:::

Hà mã và cá voi là hai nhóm chị em. Chim là nhóm chị em của cá sấu trong số các động vật đang sống. Từ này có một điều kiện kèm theo: nó tuỳ thuộc vào các loài có mặt trong cây. Nếu ta thêm một hoá thạch đã tách khỏi dòng chim muộn hơn cá sấu, thì hoá thạch ấy gần với chim hơn. Khủng long là những hoá thạch như thế.

## Các nhánh tiến hoá không bao giờ cắt nhau dở dang

Các nhánh tiến hoá của một cây có quan hệ gọn gàng với nhau. Bạn đã thấy điều này từ phía bên kia ở Chương 3, dưới dạng những nhóm nằm trong nhóm.

::: proposition prop:e1-13-clades-nest (Hai nhánh tiến hoá của một cây) {lean="none: a statement on finite rooted trees that the text proves in words; the Lean partner of Volume E3 may take it up"}
Lấy hai nhánh tiến hoá của cùng một cây có gốc. Hoặc chúng không có thành viên chung nào, hoặc nhánh này nằm trọn trong nhánh kia.
:::

::: proof
Gọi nhánh tiến hoá thứ nhất là mọi thứ sinh ra từ tổ tiên $P$, và nhánh thứ hai là mọi thứ sinh ra từ tổ tiên $Q$. Giả sử chúng có một thành viên chung $x$. Khi đó $P$ và $Q$ đều nằm trên đường đi từ gốc đến $x$. Trên một cây chỉ có một đường như thế, nên một trong hai gặp trước trên đường ấy, chẳng hạn $P$. Vậy $Q$ là con cháu của $P$, và mọi con cháu của $Q$ đều là con cháu của $P$. Vì thế nhánh thứ hai nằm trong nhánh thứ nhất. Nếu không có thành viên chung $x$ nào thì ta ở trường hợp đầu.
:::

Chứng minh này dùng một điều: từ gốc đến một ngọn có đúng một đường. Ở nơi các dòng nhập lại với nhau, như khi hai loài thực vật tạo ra một loài lai, điều đó không còn đúng, và mệnh đề cũng vậy.

## Những nhóm bỏ sót ai đó

"Bò sát" theo nghĩa cũ là thằn lằn, rắn, rùa, cá sấu và tuatara, không kể chim. "Cá" theo nghĩa hằng ngày là cá hồi, cá mập, cá phổi và nhiều con khác, không kể động vật bốn chi. Mỗi nhóm này đều cần một nhát cắt thứ hai.

Chỗ rắc rối của nhóm cá lớn hơn phần lớn mọi người nghĩ.

::: evidence ev:e1-13-lungfish (Loài cá đang sống nào là họ hàng gần nhất của chúng ta?)
*Câu hỏi.* Hai loại cá đang sống có vây nhiều thịt với một xương ở gốc vây: cá phổi và cá vây tay. Loại nào gần với động vật bốn chi hơn?

*Phương pháp.* Một nhóm lớn đọc hệ gene của cá vây tay châu Phi [@amemiya2013]. Họ xếp thẳng hàng 251 gene, mỗi gene có đúng một bản ở từng loài trong 22 loài động vật có xương sống, tổng cộng 100 583 vị trí trong các protein, rồi tìm cây giải thích các chữ cái tốt nhất.

*Đối chứng.* Cá mập và họ hàng của chúng. Người ta biết dòng này đã rời đi trước tất cả các dòng kia, nên chúng cho thấy những chữ cái nào là cũ.

*Kết quả.* Cá phổi nhập vào với động vật bốn chi trước. Cá vây tay nhập vào ở thấp hơn.

*Loại trừ.* Ý tưởng mà nhiều người giữ từ lâu, rằng cá vây tay là họ hàng gần nhất còn sống của chúng ta trong số các loài cá. Từng gene riêng rẽ đã cho những câu trả lời khác nhau. Nhiều gene cùng nhau cho một câu trả lời.

*Còn bỏ ngỏ.* Những dòng tách nhau trong một thời gian ngắn để lại ít thay đổi giữa hai nút. Ở những chỗ như thế trên cây, ngay cả nhiều gene cũng có thể chưa phải là lời cuối cùng.
:::

Vậy cá phổi là họ hàng gần của bạn hơn là của cá hồi. Từ "cá" xếp cá phổi với cá hồi và bỏ bạn ra ngoài. Từ ấy mô tả một lối sống và một hình dạng. Nó là một từ tốt trong bếp và bên bờ sông, và nó không phải là tên của một nhánh.

Vì sao các nhà sinh học quan tâm đến chuyện này? Một nhánh tiến hoá cho phép bạn *tiên đoán*, còn một nhóm có lỗ hổng thì tiên đoán kém. Đây là một phép thử. Chưa ai nghe tiếng một con khủng long nở. Những họ hàng gần nhất còn sống của nó đứng ở hai phía của nó: một phía là cá sấu, phía kia là chim. Cả hai đều kêu trong trứng. Một đặc điểm có ở cả hai phía thì có lẽ đã có ở tổ tiên chung của chúng. Vậy phỏng đoán tốt nhất là khủng long cũng kêu trong trứng. Nếu bạn xếp khủng long vào ô "bò sát, không kể chim", bạn đã nhìn sang thằn lằn và bỏ lỡ điều đó.

Một phỏng đoán kiểu này có thể sai, và đó chính là giá trị của nó. Cá sấu và chim đều đẻ trứng vỏ cứng, nên người ta suy ra rằng mọi khủng long có trứng vỏ cứng. Năm 2020, một nhóm xem trứng của hai loài khủng long sớm, *Protoceratops* và *Mussaurus*, và thấy rằng vỏ trứng đã từng mềm [@norell2020]. Có vẻ vỏ cứng đã xuất hiện hơn một lần. Cây cho nhóm biết phải kiểm tra điều gì, và đá đưa ra câu trả lời.

Quy tắc đặt tên nhóm suy ra từ đó. Ngày nay các nhà sinh học đặt tên cho các nhánh tiến hoá. Theo cách dùng ấy, bò sát bao gồm cả chim, hoặc người ta không dùng cái tên này nữa. Bạn vẫn sẽ gặp cách dùng cũ, ở vườn thú và trong sách cũ. Khi đó hãy hỏi những con cháu nào đã bị bỏ sót.

::: check chk:e1-13-one-cut
Hãy dùng cây ở @fig:e1-13-scissors. Nhóm nào sau đây là nhánh tiến hoá: ếch, chuột, thằn lằn, cá sấu và gà; cá hồi và cá phổi; chuột và thằn lằn; gà? Với mỗi nhóm không phải là nhánh tiến hoá, hãy nêu tên kẻ bị thiếu.
:::

::: check chk:e1-13-sister-of-mouse
Trong cùng cây ấy, nhóm chị em của chuột là gì? Còn của ếch?
:::

::: check chk:e1-13-warm-animals
Một người bạn xếp chim và thú vào một nhóm, "động vật có thân ấm". Đây có phải là một nhánh tiến hoá không? Cây nói gì về cái thân ấm?
:::
