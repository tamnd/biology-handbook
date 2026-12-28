---
title: Bài tập
source: content/E1-evolution/11-cooperation-and-conflict/exercises.md
source_hash: ccfe2d40
translator: agent:e1-ch11
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy viết ra ai hành động và ai được giúp trước khi dùng công thức, và kết thúc mỗi câu trả lời bằng một câu về các sinh vật ấy. Những con số không có nguồn là tự đặt ra cho bài tập.

::: exercise exr:e1-11-tree-with-fingers {level=1 kind=computation}
Hãy dùng một phần hai cho mỗi bước trong một phả hệ, và tìm hệ số họ hàng giữa

1. một bà cố và chắt của bà;
2. một người cậu và cháu gái, khi người cậu là em trai ruột của mẹ cô bé;
3. hai anh em cùng bố, có mẹ là hai chị em ruột.
:::

::: exercise exr:e1-11-loud-bird {level=1 kind=computation}
Một con chim kêu báo động. Trung bình tiếng kêu làm con kêu mất 0,2 con và cứu 0,7 con của con chim bên cạnh. Thói quen này có lan rộng không khi con bên cạnh là anh chị em ruột, anh chị em chỉ chung một bên, hoặc anh chị em họ? Ở hệ số họ hàng nào thì phần được và cái giá bằng nhau?
:::

::: exercise exr:e1-11-chased {level=1 kind=data}
Kẻ săn mồi nhắm vào 14 trong 107 con sóc đã kêu và vào 8 trong 168 con không kêu [@sherman1977].

1. Hãy tìm hai tỉ lệ theo phần trăm, và thương của tỉ lệ này chia cho tỉ lệ kia.
2. Nếu con kêu bị săn thường xuyên như con im lặng, bạn trông đợi bao nhiêu trong 107 con bị đuổi?
3. Hãy nói trong một câu các con số cho thấy điều gì, và trong một câu nữa chúng không cho thấy điều gì.
:::

::: exercise exr:e1-11-name-the-act {level=1 kind=context}
Theo định nghĩa của chương, hành động nào sau đây là hành vi vị tha? Hãy nêu lí do cho từng hành động.

1. Một con hải cẩu mẹ cho con bú và gầy đi.
2. Một con ong bắp cày thợ nuôi con của con chúa và không đẻ trứng.
3. Một con khỉ đầu chó chải lông cho con khác, và một giờ sau được chải lại lâu bằng thế.
4. Một tế bào trong cuống của amip chết đi, và bào tử của chính dòng nó nằm trên đỉnh.
:::

::: exercise exr:e1-11-hive-without-queen {level=1 kind=estimation}
Một tổ ong có 20 000 ong thợ. Khi có chúa, khoảng 1 trong 1000 con thợ đẻ trứng. Khi không có chúa và không có ấu trùng nào có thể thành chúa, khoảng 40 trên một trăm con đẻ [@ratnieks2008]. Hãy lấy con số tròn là mỗi con thợ đẻ một trứng mỗi ngày. Ước lượng số trứng của ong thợ trong một ngày ở cả hai trường hợp. Một con chúa vào mùa hè đẻ chừng 1500 trứng mỗi ngày. Hãy so sánh.
:::

::: exercise exr:e1-11-turkeys-again {level=2 kind=computation}
Krakauer cũng làm phép tính chỉ với những con trống có ít nhất một con. Khi đó $b = 9.0$ và $c = 2.3$ [@krakauer2005].

1. Tìm $rb - c$ với $r = 0.42$.
2. $r$ phải lớn ít nhất bao nhiêu thì giúp đỡ mới lan rộng?
3. Giúp đỡ có lan rộng không nếu mọi đội đều là anh em chỉ chung một bên? Hãy so với phép tính đầu, trong đó $b = 6.1$ và $c = 0.9$.
:::

::: exercise exr:e1-11-more-and-more-mates {level=2 kind=computation}
Hãy dùng @prop:e1-11-mates.

1. Tìm hệ số họ hàng trung bình của hai con thợ khi con chúa có 1, 2, 5 và 20 bạn đời với các phần bằng nhau.
2. Nó tiến về con số nào khi $m$ tăng không ngừng? Hãy nói bằng lời con số đó nghĩa là gì.
3. Một con chúa có trung bình 12 bạn đời. Một học sinh nói: "Vậy các con thợ cũng như kẻ xa lạ." Hãy đánh giá câu này bằng một con số.
:::

::: exercise exr:e1-11-call-table {level=2 kind=data}
Sherman so sánh số con sóc của một nhóm đã kêu với số trông đợi nếu mọi con sóc trong tầm mắt kêu thường xuyên như nhau [@sherman1977]. "Có mặt" đếm mỗi con sóc ở mỗi lần kẻ săn mồi ghé đến.

| Nhóm con cái | Có mặt | Đã kêu | Trông đợi |
| --- | --- | --- | --- |
| còn mẹ hoặc chị em sống, không có con | 18 | 13 | 8 |
| không có con và không còn mẹ hay chị em sống | 17 | 3 | 8 |
| sống tại chỗ | 168 | 64 | 56 |
| kẻ lạ đi ngang qua | 49 | 9 | 17 |

1. Với mỗi nhóm, hãy chia số lần kêu cho số có mặt.
2. Hai dòng nào thử tốt nhất xem họ hàng không phải là con có quan trọng không? Vì sao việc cả hai nhóm đều không có con lại là điều tốt?
3. Khác biệt nào khác giữa con sống tại chỗ và kẻ lạ có thể giải thích hai dòng cuối?
:::

::: exercise exr:e1-11-chicks-that-beg {level=2 kind=data}
Một học sinh làm lại phép thử của Kilner với sáu cặp chim non. Bảng cho biết khối lượng tăng trong một ngày, tính bằng gam, với những con số tự đặt.

| Cặp | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| xin ăn 10 s | 2,1 | 1,8 | 2,4 | 2,0 | 1,6 | 2,2 |
| xin ăn 60 s | 1,9 | 1,7 | 2,0 | 2,1 | 1,3 | 1,9 |

1. Tìm hiệu ở mỗi cặp và hiệu trung bình.
2. Ở bao nhiêu cặp, con xin ăn lâu hơn tăng ít hơn? Nếu mỗi cặp là một lần tung đồng xu, khả năng có một kết quả lệch ít nhất đến thế về cùng phía ấy là bao nhiêu?
3. Vì sao so sánh trong từng cặp tốt hơn so sánh hai trung bình của những chim non không có họ hàng?
:::

::: exercise exr:e1-11-equal-groups {level=2 kind=computation}
Hãy làm lại @ex:e1-11-two-groups với 50 kẻ giúp trong mỗi nhóm 100 con. Mọi con số khác giữ nguyên.

1. Tìm số con của một kẻ giúp và của một kẻ chỉ nhận.
2. Tìm tỉ lệ kẻ giúp trong cả hai nhóm gộp lại sau một thế hệ.
3. Điều gì có trong ví dụ đầu mà ở đây không có?
:::

::: exercise exr:e1-11-ants-on-trees {level=2 kind=context}
Một số loài kiến sống trong gai rỗng của một loài cây, ăn đường mà cây tiết ra, và tấn công những con vật ăn lá cây. Hãy lập kế hoạch cho một thí nghiệm hỏi xem cây có cho ít đường hơn với những con kiến không bảo vệ nó hay không. Hãy nêu bạn thay đổi gì, so sánh gì, đối chứng của bạn, và một kết quả sẽ chống lại ý ấy.
:::

::: exercise exr:e1-11-dead-embryos {level=2 kind=estimation}
Trong phép tính của @ex:e1-11-t-count, thể mang ổn định ở hai phần ba số con trưởng thành. Hãy ước lượng khi đó bao nhiêu trong mỗi trăm phôi chết vì có hai bản sao t. Con số đó nói gì về câu "chọn lọc làm cho một quần thể khoẻ mạnh hết mức có thể"?
:::

::: exercise exr:e1-11-unequal-fathers {level=3 kind=derivation}
Các con đực mà con chúa giao phối không có phần bằng nhau. Gọi phần của các bố trong số con thợ là $p_1, p_2, \dots$, cộng lại bằng 1.

1. Hãy chứng tỏ khả năng hai con thợ có cùng bố là tổng bình phương của các phần.
2. Viết hệ số họ hàng trung bình của hai con thợ.
3. Tìm nó cho ba con đực có các phần 0,5, 0,3 và 0,2, và so với ba phần bằng nhau. Khi nào công thức của @prop:e1-11-mates cho giá trị quá thấp?
:::

::: exercise exr:e1-11-two-thirds {level=3 kind=derivation}
Gọi $x$ là tỉ lệ chuột trưởng thành có một t. Bố mang t trao t cho 0,9 số con của mình, mẹ mang t cho 0,5.

1. Hãy chứng tỏ tỉ lệ phôi có một t là $1.4x - 0.9x^2$, và có hai t là $0.45x^2$.
2. Viết tỉ lệ thể mang trong số con sống.
3. Hãy chứng tỏ tỉ lệ ấy không thay đổi khi $0.45x^2 - 0.9x + 0.4 = 0$, và tìm $x$.
:::

::: exercise exr:e1-11-when-to-police {level=3 kind=derivation}
Một con thợ có thể dọn bỏ một trứng của con thợ khác và nhường chỗ cho một con đực của con chúa.

1. Viết hệ số họ hàng của con thợ với cả hai loại con đực khi có $m$ bạn đời với phần bằng nhau.
2. Với $m$ nào thì một con đực của con chúa đáng giá với nó hơn một con đực của con thợ khác?
3. Ở một số loài mà mỗi con chúa chỉ có một bạn đời, các con thợ cũng giám sát nhau. Hãy nêu một lí do không liên quan gì đến hệ số họ hàng với các con đực.
:::

::: exercise exr:e1-11-kin-or-return {level=3 kind=context}
Trong một đàn khỉ, các con cái thường giúp nhau khi đánh nhau. Một nhà nghiên cứu nói "họ hàng", và một người khác nói "sự giúp đỡ được trả lại". Mẹ, con gái và chị em ngồi cùng nhau phần lớn thời gian, nên cả hai đều có thể đúng. Hãy lập kế hoạch cho một nghiên cứu có thể phân biệt hai điều đó. Hãy nói bạn đo gì cho mỗi cặp, những cặp nào quan trọng nhất, và mỗi nhà nghiên cứu chờ đợi điều gì. Hãy nêu một nguyên nhân khác mà bạn phải loại trừ.
:::

::: exercise exr:e1-11-judge-the-film {level=3 kind=context}
Một bộ phim về chuột lemming, voi hay hươu nói: "Những con già rời đàn để có đủ thức ăn cho con non. Bằng cách đó thiên nhiên giữ cho loài khoẻ mạnh." Hãy viết một trang đánh giá câu này.

1. Hãy nói một tính trạng "rời đi khi già" cần có điều gì thì mới lan rộng được, bằng lời của $r$, $b$ và $c$.
2. Hãy đưa ra hai lời giải thích trong đó không con nào rời đi vì lợi ích của con khác.
3. Hãy nói quan sát nào sẽ làm bạn đổi ý.
:::
