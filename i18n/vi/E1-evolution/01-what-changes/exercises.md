---
title: Bài tập
source: content/E1-evolution/01-what-changes/exercises.md
source_hash: 77ddd74b
translator: agent:e1-ch01
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Với trường hợp nào cũng hãy hỏi ba câu trước: đó có phải là một quần thể, khác biệt có di truyền, và các tỉ lệ có thay đổi qua các thế hệ không? Số liệu không do ai đo được gọi là giả định.

::: exercise exr:e1-01-sort-the-cases {level=1 kind=context}
Với mỗi trường hợp, hãy nói đó có phải là tiến hoá không. Nếu không, hãy nói câu nào trong ba câu hỏi nhận câu trả lời không.

1. Một con nòng nọc trở thành con ếch.
2. Trong một cánh đồng, tỉ lệ cây lúa mì mang một allele nào đó giảm từ 0,30 xuống 0,22 sau sáu thế hệ.
3. Một con cá vàng trong bể nhỏ thì nhỏ mãi.
4. Tất cả hoa trong một khu vườn nở trong cùng một tuần ấm.
5. Một allele mà cứ 1 000 con chuột có một con mang bị mất đi, vì những con chuột cuối cùng mang nó không để lại con.
:::

::: exercise exr:e1-01-another-catch {level=1 kind=computation}
Trong một mẻ bắt giả định gồm 200 con bướm hổ đỏ, 140 con là $CC$, 55 con là $Cc$ và 5 con là $cc$.

1. Mẻ bắt có bao nhiêu allele của gene này?
2. Tìm tần số của $c$ và tần số của $C$.
3. Bao nhiêu phần các bản sao của $c$ nằm trong thể dị hợp?
:::

::: exercise exr:e1-01-more-beetles {level=1 kind=computation}
Một quần thể giả định có 10 con bọ đen và 30 con bọ đỏ, và con non có màu của bố mẹ. Tất cả bố mẹ chết sau khi sinh sản.

1. Bọ đen cùng nhau để lại 15 con non và bọ đỏ để lại 45. Thế hệ sau có bao nhiêu con, và tỉ lệ đen là bao nhiêu? Quần thể có tiến hoá về màu không?
2. Bây giờ bọ đen để lại 20 con non và bọ đỏ để lại 40. Tỉ lệ đen là bao nhiêu? Quần thể có tiến hoá không?
:::

::: exercise exr:e1-01-three-towns {level=1 kind=data}
Bảng cho số bọ rùa đen trong mỗi 100 con ở ba nơi của @fig:e1-01-ladybird-years, theo số đếm của Brakefield và de Jong [@brakefield2011].

| Nơi | 1980 | 1991 | 1995 | 1998 | 2004 |
| --- | --- | --- | --- | --- | --- |
| Tilburg, trong đất liền | 56 | 45 | 44 | 36 | 22 |
| Etten-Leur, trong đất liền | 56 | 48 | 35 | 35 | 24 |
| Ouddorp, ven biển | 18 | 18 | 19 | 14 | 22 |

1. Nơi cao nhất và nơi thấp nhất cách nhau bao nhiêu vào năm 1980, và vào năm 2004?
2. Etten-Leur thay đổi nhiều nhất giữa hai lần khảo sát nào?
3. Con số của Ouddorp năm 2004 đến từ 83 con bọ, với sai số chuẩn khoảng 5 trong 100. Bạn có thể nói rằng màu đen trở nên phổ biến hơn ở ven biển không?
:::

::: exercise exr:e1-01-repair-the-sentence {level=1 kind=context}
Hãy viết lại mỗi câu sao cho nó nêu một quần thể và các biến thể di truyền, và không có mong ước nào.

1. "Thỏ chuyển sang màu nâu để diều hâu không thấy chúng."
2. "Cây cải học cách ra hoa sớm."
3. "Bọ rùa đen từ bỏ màu của mình khi mùa hè ấm lên."
:::

::: exercise exr:e1-01-short-season {level=2 kind=data}
Franks và các đồng nghiệp cũng ngừng tưới sớm cho một số chậu, như trong hạn hán. Trong số cây từ nơi ẩm, tỉ lệ sống sót như sau [@franks2007].

| Hạt | Sống sót, trong mỗi 100 |
| --- | --- |
| 1997 với 1997 | 50 |
| 1997 với 2004 | 60 |
| 2004 với 2004 | 75 |

1. Mô tả quy luật bằng một câu.
2. Trong các chậu được tưới suốt mùa dài, gần như mọi cây của mọi nhóm đều sống. Vì sao cần kết quả này để hiểu cái bảng?
3. Bảng có cho thấy cây của năm 2004 là cây tốt hơn không?
4. Bạn dự đoán gì cho tỉ lệ cây ra hoa sớm nếu sau đó là mười năm mưa nhiều?
:::

::: exercise exr:e1-01-hospital-bacteria {level=2 kind=context}
Một bệnh nhân dùng thuốc kháng sinh. Lúc đầu gần như mọi vi khuẩn chết. Vài tuần sau, thuốc không còn tác dụng, và vi khuẩn lấy từ bệnh nhân sống được trong thuốc. Hai sinh viên giải thích.

*Người thứ nhất:* "Mỗi vi khuẩn đã quen với thuốc, như bạn quen với nước lạnh."

*Người thứ hai:* "Một số ít vi khuẩn có một biến thể di truyền cho phép chúng sống trong thuốc, và nay phần lớn vi khuẩn là con cháu của chúng."

1. Câu nào trong hai câu mô tả tiến hoá? Hãy nêu thang của thay đổi trong mỗi câu.
2. Hãy lập kế hoạch cho một phép thử. Bạn có thể nuôi vi khuẩn nhiều thế hệ trong đĩa không có thuốc, rồi mới cho thuốc vào. Mỗi sinh viên chờ đợi điều gì?
3. Đối chứng của bạn là gì?
:::

::: exercise exr:e1-01-two-ponds {level=2 kind=data}
Một lớp học đo vỏ ốc rỗng từ hai cái ao. Các con số là giả định.

| Chiều dài, milimét | 10 đến 14 | 15 đến 19 | 20 đến 24 | 25 đến 29 | 30 đến 34 |
| --- | --- | --- | --- | --- | --- |
| Số vỏ từ ao A | 1 | 6 | 11 | 6 | 1 |
| Số vỏ từ ao B | 0 | 1 | 4 | 12 | 8 |

1. Họ đã đo bao nhiêu vỏ ở mỗi ao?
2. Vỏ đứng giữa của mỗi ao nằm ở lớp nào?
3. Một học sinh viết: "Tiến hoá đã làm cho ốc ở ao B to hơn." Hãy nêu hai cách giải thích khác.
4. Nói xem bạn sẽ làm gì để kiểm tra một trong hai cách ấy.
:::

::: exercise exr:e1-01-watch-a-share {level=2 kind=estimation}
Ở Tilburg, bọ rùa đen giảm từ 56 xuống 22 trong mỗi 100 con sau 24 năm, với khoảng hai thế hệ mỗi năm.

1. Trung bình mỗi thế hệ tỉ lệ giảm bao nhiêu?
2. Mỗi năm bạn đếm 100 con bọ. Sai số chuẩn của số đếm là khoảng 5 trong 100. Bạn phải đếm tiếp bao nhiêu năm thì mức giảm mới được khoảng 10 trong 100, gấp đôi sai số của bạn?
3. Vì sao đếm 400 con bọ, với sai số chuẩn khoảng 2,5 trong 100, cho phép bạn dừng sớm hơn?
:::

::: exercise exr:e1-01-same-share {level=2 kind=computation}
Hai quần thể giả định, mỗi quần thể có 100 con bọ, và ở mỗi quần thể 22 con màu đen. Đen là trội. Allele cho màu đen là $B$ và allele cho màu đỏ là $r$.

- Quần thể 1: 4 con là $BB$, 18 con là $Br$, 78 con là $rr$.
- Quần thể 2: 22 con là $BB$, không con nào là $Br$, 78 con là $rr$.

1. Tìm tần số của $B$ ở mỗi quần thể.
2. Con số nào giống nhau ở hai quần thể, và con số nào không?
3. Bạn có thể làm gì để phân biệt hai quần thể, nếu bạn nuôi được bọ trong hộp và đếm được con của chúng?
:::

::: exercise exr:e1-01-frequency-from-shares {level=2 kind=derivation}
Gọi $D$ là tỉ lệ cá thể $AA$, và $H$ là tỉ lệ cá thể $Aa$, trong một quần thể gồm $N$ cá thể.

1. Từ @def:e1-01-allele-frequency, hãy chứng tỏ rằng tần số của $A$ là $p = D + H/2$.
2. Mỗi cá thể để lại đúng hai bản sao của mình rồi chết. Hãy chứng tỏ rằng $p$ không đổi.
3. Nói bằng lời xem phần 2 cho bạn biết gì về một quần thể đang lớn lên.
:::

::: exercise exr:e1-01-predict-the-line {level=2 kind=context}
Bốn quần thể cải, mỗi quần thể gặp mùa ẩm kết thúc sớm trong mười năm liền. Với mỗi quần thể, hãy dự đoán ngày ra hoa trung bình, thử trong cùng một nhà kính, có thay đổi không, và nói vì sao.

1. Một quần thể lớn trong đó các cây khác nhau về ngày ra hoa, và phần lớn khác biệt là di truyền.
2. Một dòng thuần chủng.
3. Một quần thể lớn trong đó các cây khác nhau chỉ vì một số mọc trong bóng râm.
4. Một dòng thuần chủng, có phấn hoa được gió mang đến mỗi năm từ một cánh đồng ra hoa sớm.
:::

::: exercise exr:e1-01-newcomers {level=3 kind=derivation}
Một quần thể có $N$ cá thể, và một allele có tần số $p$ trong đó. Rồi $M$ cá thể từ nơi khác nhập vào. Ở những cá thể này, allele có tần số $m$.

1. Hãy chứng tỏ rằng tần số mới là $\frac{Np + Mm}{N + M}$.
2. Tính nó cho 90 con thỏ với $p = 0.1$ và 10 con mới đến với $m = 0.6$.
3. Quần thể có tiến hoá không? Có con thỏ nào để lại nhiều con hơn con khác không?
4. Với giá trị nào của $m$ thì không có gì thay đổi, dù bao nhiêu con mới đến?
:::

::: exercise exr:e1-01-model-of-the-hunt {level=3 kind=estimation}
Hãy lập một mô hình của cuộc săn. Bạn bắt đầu với số bướm sáng và bướm sẫm bằng nhau. Mỗi vòng, trung bình một con sáng để lại số bản sao bằng một nửa của một con sẫm.

1. Tỉ số sáng trên sẫm là bao nhiêu sau 1, 2 và 3 vòng?
2. Sau bao nhiêu vòng thì có ít hơn 10 con sáng trong mỗi 100 con bướm?
3. Mô hình có bao giờ xuống đến không con sáng nào không? Còn bài thực hành thật? Hãy giải thích chỗ khác nhau.
:::

::: exercise exr:e1-01-the-headline {level=3 kind=context}
Một tờ báo viết: "Cá trong hồ nhỏ lại! Chỉ trong mười năm, tiến hoá đã làm chúng bé đi, vì lưới bắt những con to." Bài báo nói rằng chiều dài trung bình trong mẻ cá giảm từ 40 xuống 34 xentimét. Câu chuyện này là giả định.

1. Hãy nêu bốn cách giải thích cho việc cá ngắn hơn. Chỉ một trong số đó được là tiến hoá do chọn lọc.
2. Với mỗi cách, nêu một quan sát ủng hộ hoặc chống lại nó.
3. Viết một tiêu đề không nói nhiều hơn điều số liệu nói.
:::
