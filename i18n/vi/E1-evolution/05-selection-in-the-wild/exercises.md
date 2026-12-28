---
title: Bài tập
source: content/E1-evolution/05-selection-in-the-wild/exercises.md
source_hash: b60e5d2b
translator: agent:e1-ch05
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Khi một bài cho các số đếm, hãy viết tỉ lệ trước rồi mới so sánh. Khi bài nói về giá trị thích nghi, hãy hỏi ngay: của kiểu nào, so với kiểu nào, và ở đâu?

::: exercise exr:e1-05-three-conditions {level=1 kind=context}
Trong một thung lũng, các cây của một loài có hoa với ống ngắn hoặc ống dài. Cây ống dài được một loài bướm nhân sư ghé thăm nhiều hơn và kết nhiều hạt hơn. Cây con của những cây ống dài mọc ra hoa ống dài ngay cả trong vườn của một nhà thực vật học.

1. Hãy nêu ba điều kiện của chọn lọc tự nhiên, và ghép mỗi điều kiện với một câu trong đoạn văn.
2. Bạn chờ đợi gì ở thế hệ sau?
3. Loài bướm biến mất khỏi thung lũng. Điều kiện nào trong ba điều kiện bây giờ đáng ngờ?
:::

::: exercise exr:e1-05-choose-words {level=1 kind=context}
Hãy viết lại mỗi câu để nó không còn nói rằng một sinh vật muốn hay cần một thay đổi.

1. Chim sẻ phát triển mỏ dày để ăn được hạt cứng.
2. Bướm hoá sẫm để trốn chim.
3. Vi khuẩn đã học cách chống lại thuốc.
:::

::: exercise exr:e1-05-survivor-share {level=1 kind=computation}
Trong một ví dụ với những con số được đặt ra, 400 con chim sẻ nhà đeo vòng có chiều dài cánh trung bình 76,0 mm. Sau một mùa đông khắc nghiệt, người ta tìm lại được 120 con, với trung bình 77,2 mm. Độ lệch chuẩn trước mùa đông là 2,4 mm.

1. Tỉ lệ chim sống sót là bao nhiêu?
2. Độ dịch của trung bình lớn bao nhiêu, tính bằng milimét và bằng độ lệch chuẩn?
3. Độ dịch này, tính bằng độ lệch chuẩn, lớn hơn hay nhỏ hơn độ dịch của mỏ chim sẻ năm 1977?
:::

::: exercise exr:e1-05-relative-fitness {level=1 kind=computation}
Trong một ví dụ với những con số được đặt ra, 200 con bọ sẫm và 300 con bọ nhạt được đánh dấu vào mùa xuân. Đến mùa thu, 90 con sẫm và 180 con nhạt còn sống. Những con còn sống sinh sản tốt như nhau.

1. Hãy cho tỉ lệ sống sót của mỗi dạng.
2. Hãy cho giá trị thích nghi tương đối của dạng sẫm so với dạng nhạt.
3. Bất lợi của dạng sẫm lớn bao nhiêu phần trăm?
:::

::: exercise exr:e1-05-live-or-breed {level=2 kind=computation}
Trong một ví dụ với những con số được đặt ra, 100 con chim mỏ dày và 100 con chim mỏ mỏng được đeo vòng trong một năm. Đến năm sau, 40 con mỏ dày và 20 con mỏ mỏng còn sống. Sau đó mỗi con mỏ dày còn sống để lại trung bình 1,5 con sống được đến lúc sinh sản, và mỗi con mỏ mỏng còn sống để lại 4 con như thế.

1. Dạng nào sống sót tốt hơn, và hơn bao nhiêu lần?
2. Hãy đếm từ con chim được đeo vòng đến con non sống được đến lúc sinh sản. Giá trị thích nghi của mỗi dạng là bao nhiêu?
3. Hãy cho giá trị thích nghi tương đối của dạng mỏ dày so với dạng mỏ mỏng. Dạng nào tăng tỉ lệ?
4. Một sinh viên chỉ đếm số con sống sót. Sinh viên ấy đã kết luận gì, và phần nào của @def:e1-05-fitness bị bỏ quên?
:::

::: exercise exr:e1-05-one-clone-many-steps {level=2 kind=computation}
Một dòng vi khuẩn bắt đầu với 1 tế bào trong 1000 và có giá trị thích nghi tương đối 1,1 so với phần còn lại.

1. Hãy viết tỉ số lúc đầu dưới dạng phân số.
2. Bao nhiêu thế hệ trôi qua cho đến khi tỉ số bằng 1?
3. Bao nhiêu thế hệ nữa trôi qua cho đến khi dòng này có 999 tế bào trong 1000? Hãy so với phần 2, và giải thích điều bạn thấy.
:::

::: exercise exr:e1-05-read-the-lines {level=2 kind=data}
Hãy nhìn ô (b) của @fig:e1-05-clone-ratio.

1. Bạn có thể làm đường của $w = 1.05$ thay đổi theo hai cách nào, nếu đổi tỉ lệ lúc đầu hoặc đổi giá trị thích nghi tương đối?
2. Một dòng vô tính mới có đường đi từ $10^{-2}$ lên $10^{2}$ trong 100 thế hệ. Giá trị thích nghi tương đối của nó là bao nhiêu?
3. Trong một thí nghiệm, đường đi lên trong 100 thế hệ rồi nằm ngang. Giả thiết nào của @prop:e1-05-odds-multiply có thể đã sai?
:::

::: exercise exr:e1-05-several-days {level=2 kind=computation}
Một con bướm sẫm có tỉ lệ sống sót hằng ngày bằng 0,91 lần của một con bướm nhạt.

1. Tỉ lệ sống sót tương đối của nó sau 3 ngày, và sau 7 ngày, là bao nhiêu, nếu rủi ro mỗi ngày như nhau?
2. Sau bao nhiêu ngày thì tỉ lệ sống sót tương đối xuống dưới một nửa?
3. Giả sử phần lớn con cái đẻ trứng trong những đêm đầu tiên của đời chúng. Vì sao điều này làm cho tác động lên giá trị thích nghi nhỏ hơn tác động lên sự sống sót trong 7 ngày?
:::

::: exercise exr:e1-05-parents-1978 {level=2 kind=data}
Đây là độ dày mỏ trung bình, tính bằng milimét, của 17 gia đình năm 1978, xếp theo thứ tự của bố mẹ [@boag1983; @stratton2011].

| Gia đình | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bố mẹ | 8,9 | 9,0 | 9,1 | 9,5 | 9,5 | 9,6 | 9,6 | 9,8 | 9,9 |
| Con | 8,9 | 9,4 | 9,5 | 9,5 | 10,0 | 9,2 | 9,9 | 9,5 | 9,8 |

| Gia đình | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bố mẹ | 10,0 | 10,1 | 10,1 | 10,2 | 10,3 | 10,4 | 10,6 | 10,6 |
| Con | 10,0 | 9,6 | 10,4 | 10,2 | 10,9 | 10,2 | 10,4 | 10,5 |

1. Bỏ gia đình thứ chín ra. Hãy tính trung bình của bố mẹ và của các con cho tám gia đình đầu và cho tám gia đình cuối.
2. Chia hiệu của các con cho hiệu của bố mẹ.
3. Đường thẳng qua cả 17 gia đình có độ dốc 0,80. Giá trị của bạn có khớp không? Hãy nêu một lý do cho sự khác nhau.
:::

::: exercise exr:e1-05-predict-rain {level=2 kind=context}
Với mỗi trường hợp, hãy tiên đoán kiểu mỏ nào của chim sẻ đất cỡ trung sẽ có lợi nhất trên Daphne Major, và cho lý do bằng một câu.

1. Một đợt khô hạn đến sau ba năm bình thường, và không có chim sẻ đất cỡ lớn trên đảo.
2. Một đợt khô hạn đến sau một năm mưa to.
3. Một đợt khô hạn đến sau ba năm bình thường, và có nhiều chim sẻ đất cỡ lớn trên đảo.
4. Mưa và hạt dồi dào trong năm năm.
:::

::: exercise exr:e1-05-judge-headline {level=2 kind=context}
Một tít báo viết: "Chim trên đảo tiến hoá mỏ to hơn trong một năm để sống sót qua đợt khô hạn."

1. Phần nào của tít báo được các phép đo ủng hộ?
2. Hãy tìm trong đó ba lỗi hoặc ba chỗ dùng từ cẩu thả.
3. Hãy viết một tít báo tốt hơn, dài nhất là 20 chữ.
:::

::: exercise exr:e1-05-snails-design {level=3 kind=context}
Trong một khu rừng có ốc vàng và ốc nâu của cùng một loài. Chim hoét ăn chúng và để lại vỏ vỡ bên cạnh một hòn đá. Bạn muốn biết chim hoét có bắt nhiều ốc vàng hơn vào mùa xuân, khi mặt đất màu nâu, hay không.

1. Hãy thiết kế một nghiên cứu với ốc sống được đánh dấu. Hãy nói bạn đếm gì, so sánh gì, và đối chứng của bạn là gì.
2. Có người đề nghị chỉ đếm vỏ vỡ. Phép đếm này thiếu điều gì?
3. Hãy nêu hai lỗi của các thí nghiệm bướm cũ mà bạn sẽ tránh, và nói tránh bằng cách nào.
4. Kết quả của bạn khớp với ý tưởng. Bạn còn cần gì trước khi có thể nói đến tiến hoá?
:::

::: exercise exr:e1-05-turning-seasons {level=3 kind=derivation}
Hai dòng vô tính sống trong một bình mà điều kiện thay đổi. Ở những thế hệ ấm, dòng thứ nhất có giá trị thích nghi tương đối $u$, và ở những thế hệ lạnh nó có giá trị thích nghi tương đối $v$.

1. Hãy chỉ ra rằng sau một thế hệ ấm và một thế hệ lạnh, tỉ số của hai dòng đã được nhân với $uv$, dù theo thứ tự nào.
2. Lấy $u = 1.25$ và $v = 0.80$. Về lâu dài điều gì xảy ra nếu thế hệ ấm và thế hệ lạnh luân phiên nhau?
3. Lấy $u = 1.25$ và $v = 0.78$. Trung bình của hai số lớn hơn 1. Dòng nào thắng?
4. Điều này nói gì về chim sẻ trong những năm mưa và những năm khô, và giả thiết nào về dòng vô tính là sai với chim sẻ?
:::

::: exercise exr:e1-05-how-fast-down {level=3 kind=data}
Ở Madingley, bướm sẫm chiếm 12 phần trăm năm 2001 và 1 phần trăm năm 2007 [@cook2012].

1. Hãy xem hai dạng như hai dòng vô tính có một thế hệ mỗi năm. Đổi các tỉ lệ thành tỉ số, và tìm giá trị thích nghi tương đối $w$ của dạng sẫm đưa tỉ số thứ nhất đến tỉ số thứ hai trong sáu thế hệ.
2. Sự suy giảm lâu dài của dạng sẫm gợi ý một bất lợi từ 10 đến 20 phần trăm mỗi thế hệ. Hãy so với giá trị của bạn.
3. Hãy nêu ít nhất ba lý do khiến giá trị của bạn có thể sai. Hãy nghĩ về việc làm tròn, về số bướm, về bướm bay và về gene.
4. Bạn sẽ bổ sung phép đo nào trước tiên?
:::

::: exercise exr:e1-05-two-suspects {level=3 kind=context}
Chim lớn có mỏ lớn. Năm 1977 cả cỡ thân lẫn độ dày mỏ đều dịch chuyển. Một người phê bình nói: "Chỉ cỡ thân được chọn lọc. Cái mỏ đi theo thôi."

1. Hãy giải thích vì sao người phê bình có thể đúng, dù độ dày mỏ trung bình đã tăng.
2. Bạn sẽ so sánh những con chim nào để tách hai điều ấy ra? Hãy mô tả phép so sánh bằng lời.
3. Giả sử trong những con chim có cùng cỡ thân, những con mỏ dày hơn sống sót nhiều hơn. Bạn sẽ kết luận gì?
4. Một độ dịch cũng có thể đến từ một tính trạng mà không ai đo. Có bao giờ bạn loại trừ được điều này bằng một nghiên cứu thực địa không? Bạn có thể làm gì thay vào đó?
:::
