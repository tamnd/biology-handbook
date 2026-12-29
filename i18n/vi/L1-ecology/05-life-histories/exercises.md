---
title: Bài tập
source: content/L1-ecology/05-life-histories/exercises.md
source_hash: "bcd68db7"
translator: agent:l1-ch05
reviewed_by: ""
---

Một sao là một bài ngắn, và ba sao là một dự án nhỏ. Khi một bài nói đến một cái giá, hãy hỏi: người ta đã thay đổi điều gì, hay chỉ quan sát?

::: exercise exr:l1-05-order-the-lives {level=1 kind=context}
A: một cây thảo một năm ở ven đường. B: một cây sồi. C: một con chim sinh sản từ mùa xuân đầu tiên đến mùa xuân thứ tư. D: một con vật lớn lên trong năm năm, đẻ một lần rồi chết.

1. Hai sinh vật nào sinh sản một lần, và hai sinh vật nào nhiều lần?
2. Với sinh vật nào bạn biết tuổi trưởng thành từ bài học, và với sinh vật nào bạn chỉ biết một phần của lịch sử đời sống?
3. Hãy nêu hai con số trong lịch sử đời sống của D còn thiếu.
:::

::: exercise exr:l1-05-no-plans {level=1 kind=context}
Hãy viết lại mỗi câu sao cho không sinh vật nào trong đó có kế hoạch hay mục đích.

1. Cá hồi hi sinh thân mình để con được sống.
2. Cá bảy màu quyết định sinh sản sớm vì chúng biết mình sẽ bị ăn.
3. Cây sồi để dành sức cho sau này.
:::

::: exercise exr:l1-05-lizard-daughters {level=1 kind=computation}
Trong một ví dụ với số bịa ra, ta theo dõi 500 quả trứng của một loài thằn lằn, chỉ tính con cái.

| Tuổi (năm) | Còn sống | Trứng con gái của mỗi con |
| --- | --- | --- |
| 0 | 500 | 0 |
| 1 | 50 | 4 |
| 2 | 20 | 8 |
| 3 | 10 | 10 |
| 4 | 0 | 0 |

1. Trung bình một quả trứng để lại bao nhiêu trứng con gái?
2. Quần thể này tăng, giảm hay giữ nguyên?
3. Mỗi con cái ba tuổi phải có bao nhiêu trứng con gái để một quả trứng để lại đúng một quả?
:::

::: exercise exr:l1-05-best-seed {level=1 kind=computation}
Trong một ví dụ với số bịa ra, một cây có 600 mg để làm hạt. Xác suất thành cây con là 0,01 với hạt 2 mg, 0,06 với hạt 4 mg, 0,10 với hạt 6 mg và 0,12 với hạt 10 mg.

1. Hãy lập bảng số hạt và số cây con.
2. Cỡ hạt nào cho nhiều cây con nhất?
3. Trong một năm được mùa, cây có 1 200 mg. Bây giờ cỡ nào tốt nhất, và có bao nhiêu cây con?
:::

::: exercise exr:l1-05-once-in-a-stream {level=1 kind=computation}
Trong một con suối bịa ra, một con cá non sống qua năm đầu với xác suất 0,02, và một con trưởng thành sống đến mùa sau với xác suất 0,6. Một con cá sinh sản mỗi năm có 50 con.

1. Bao nhiêu con thêm thì bù được việc chết sau lứa đầu?
2. Một con cá sinh sản một lần phải có bao nhiêu con?
3. Hãy kiểm tra câu trả lời bằng cách đếm xem mỗi loại để lại gì sau một năm.
:::

::: exercise exr:l1-05-odds-to-birds {level=2 kind=data}
Hãy nhìn hình (b) của @fig:l1-05-one-more-egg. Lấy một loài mà 40 trong 100 chim bố mẹ sống đến năm sau.

1. Số chênh sống sót là bao nhiêu?
2. Khi chim tự đẻ hơn một trứng, số chênh tăng 8 phần trăm. Khi đó bao nhiêu trong 100 chim bố mẹ còn sống?
3. Với một trứng được thêm, số chênh giảm 5 phần trăm. Khi đó bao nhiêu trong 100 con còn sống?
4. Một tít báo viết: "Nuôi thêm con giết chết chim bố mẹ." Hãy sửa lại bằng khoảng tin cậy trong hình.
:::

::: exercise exr:l1-05-heavier-guppies {level=2 kind=data}
Bảng cho khối lượng của cá bảy màu trưởng thành ở thế hệ thứ hai trong những bể như nhau, dưới dạng trung bình kèm sai số chuẩn [@reznick1997].

| Phép thử | Ở lại phía dưới (mg) | Được chuyển lên trên (mg) |
| --- | --- | --- |
| Aripo, 11 năm, con đực | 67,5 (1,6) | 76,1 (1,9) |
| El Cedro, 4 năm, con đực | 56,0 (1,4) | 62,4 (1,5) |
| El Cedro, 7,5 năm, con đực | 71,5 (1,1) | 74,4 (0,7) |
| El Cedro, 4 năm, con cái | 116,5 (3,7) | 118,9 (3,7) |

1. Với mỗi hàng, hãy tính hiệu và sai số chuẩn của hiệu.
2. Những hàng nào cho hiệu lớn hơn hai sai số chuẩn?
3. Con đực đối chứng của El Cedro nặng 56,0 mg trong phép thử này và 71,5 mg trong phép thử kia. Một người bạn kết luận rằng đối chứng đã tiến hoá. Hãy nêu một lí do khác, và nói vì sao phép so sánh trong một hàng vẫn công bằng.
:::

::: exercise exr:l1-05-how-fast {level=2 kind=computation}
Người ta đo tốc độ tiến hoá bằng đơn vị *darwin*. Lấy logarit tự nhiên của trung bình sau thay đổi trừ đi logarit tự nhiên của trung bình trước thay đổi. Rồi chia cho thời gian tính bằng triệu năm.

1. Ở Aripo, tuổi trưởng thành trung bình của con đực đi từ 48,6 đến 58,2 ngày trong 11 năm. Hãy cho tốc độ bằng darwin.
2. Các chuỗi hoá thạch cho những trung bình từ 0,7 đến 3,7 darwin [@reznick1997]. Cá bảy màu nhanh hơn ít nhất bao nhiêu lần?
3. Giả sử cá bảy màu giữ tốc độ này trong 1 000 năm. Con đực sẽ trưởng thành ở tuổi nào? Bạn kết luận gì?
:::

::: exercise exr:l1-05-one-acorn {level=2 kind=estimation}
Một khu rừng sồi già giữ nguyên số cây trong nhiều thế kỉ. Giả sử một cây sồi ra quả trong 200 năm và có 2 000 quả trong một năm trung bình. Cả hai con số là ước đoán cho bài này.

1. Một cây sồi có bao nhiêu quả trong đời?
2. Trung bình bao nhiêu quả trong số đó trở thành cây có quả? Hãy nhớ rằng mỗi cây có một mẹ và một bố.
3. Xác suất của một quả sồi là bao nhiêu?
:::

::: exercise exr:l1-05-kitchen-seeds {level=2 kind=estimation}
Hãy dùng hạt mù tạt khô và hạt đậu trong bếp, và một cái cân chỉ đến từng gam. Đừng dùng hạt bán để gieo, vì chúng có thể được bọc thuốc độc.

1. Một hạt mù tạt quá nhẹ với cái cân. Làm sao bạn vẫn tìm được khối lượng của nó?
2. Hãy làm việc đó với cả hai loại hạt, và cho tỉ số của hai khối lượng.
3. Bạn chờ đợi cây con của hạt đậu sống tốt hơn ở nơi nào, và ở nơi nào thì số lượng hạt mù tạt quan trọng hơn?
:::

::: exercise exr:l1-05-many-chicks {level=2 kind=context}
Một tạp chí viết: "Đông con giữ cho chim trẻ lâu. Trong khu rừng của chúng tôi, những đôi có mười chim non trở về nhiều gấp đôi những đôi có năm."

1. Người ta đã làm gì: họ quan sát, hay họ thay đổi điều gì đó?
2. Hãy nêu một thứ có thể nâng cả hai con số.
3. Hãy thiết kế một phép thử trong cùng khu rừng với 60 tổ. Nói rõ tổ nào nhận gì, ai quyết định, và bạn đếm gì.
4. Một phép thử như vậy cần giấy phép và người được huấn luyện. Hãy nêu một điều hại mà nó có thể gây ra.
:::

::: exercise exr:l1-05-the-way-back {level=2 kind=context}
Bài này chỉ làm trên giấy, vì không được chuyển cá từ vùng nước này sang vùng nước khác. Hãy tưởng tượng cá bảy màu từ phía trên một thác nước vào một vũng phía dưới. Ở đó có cá săn mồi lớn.

1. Bạn dự đoán gì về tuổi trưởng thành của con cháu chúng sau 20 thế hệ?
2. Nghiên cứu về sau nêu hai nguyên nhân, cái chết và thức ăn. Mỗi nguyên nhân thay đổi thế nào ở vũng dưới?
3. Kết quả nào sẽ cho thấy dự đoán của bạn sai? Hãy mô tả bạn đo gì, và ở thế hệ nào.
:::

::: exercise exr:l1-05-steady-numbers {level=3 kind=derivation}
Hãy lấy mô hình của @sec:breed-once-or-many-times. Giả sử loại sinh sản nhiều lần giữ nguyên số lượng. Khi đó mỗi con trưởng thành để lại một con trưởng thành sau một năm, là chính nó hoặc một con của nó: $s_j m + s_a = 1$.

1. Hãy chứng tỏ rằng một bố mẹ sinh sản một lần phải có $B = 1/s_j$ con thì mới ngang bằng.
2. Hãy chứng tỏ rằng khi đó $B/m = 1/(1 - s_a)$.
3. Hãy tính $B/m$ với $s_a = 0.1$, $0.5$, $0.8$ và $0.9$.
4. Một cái cây sống qua một năm với xác suất 0,99. Nếu nó ra hoa một lần rồi chết, nó phải làm số hạt gấp bao nhiêu lần? Điều này nói gì về cây gỗ?
5. Bạn tìm được giới hạn nào khi $s_a = 0$, và nó có nghĩa gì?
:::

::: exercise exr:l1-05-wait-one-year {level=3 kind=computation}
Trong một ví dụ với số bịa ra, một loại cá sinh sản lúc một tuổi, có 10 trứng con gái rồi chết. Loại thứ hai lớn thêm một năm, sinh sản lúc hai tuổi, có $F$ trứng con gái rồi chết. Một con cá một tuổi sống đến hai tuổi với xác suất $s$.

1. Trong một quần thể giữ nguyên số lượng, $F$ phải lớn bao nhiêu để loại thứ hai ngang bằng, nếu $s = 0.2$? Và nếu $s = 0.8$?
2. Giá trị nào trong hai giá trị thuộc về một vũng có kẻ săn con trưởng thành? Hãy so với những gì cá bảy màu đã cho thấy.
3. Bây giờ số lượng của loại sớm tăng gấp đôi mỗi năm. $F$ phải lớn bao nhiêu với $s = 0.8$? Hãy giải thích bằng bảng côn trùng ở @sec:a-life-on-one-line.
4. Bạn chờ đợi loại nào ngay sau khi cá đến một vũng còn trống, và loại nào khi vũng đã đầy?
:::

::: exercise exr:l1-05-large-seed-test {level=3 kind=context}
Hạt đậu lớn có mọc thành cây con tốt hơn hạt nhỏ không, và độ dày của lớp đất có quan trọng không? Hãy thiết kế một phép thử với 80 hạt đậu trong bếp, 16 cái chậu và ba tuần.

1. Bạn chia nhóm thế nào, và mỗi nhóm có bao nhiêu chậu?
2. Bạn đo gì, và vào ngày nào?
3. Giả sử hạt đậu lớn tốt hơn. Vì sao bạn vẫn chưa chứng tỏ được rằng một cây nên làm hạt lớn?
:::
