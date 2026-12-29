---
title: Cùng một thứ tự trong gene và protein
source: content/G2-molecular-biology/04-genes-and-proteins/03-the-same-order-in-gene-and-protein.md
source_hash: "d921bd7a"
translator: agent:g2-ch04
reviewed_by: ""
---

Một gene là một đường, và một chuỗi protein là một đường. Một điểm đổi trên đường thứ nhất cho một điểm đổi trên đường thứ hai. Đó là một cặp điểm duy nhất, và qua một cặp thì vẽ gì cũng được. Cái bạn muốn là một gene có nhiều thay đổi, tất cả được đặt lên một bản đồ, và protein của nó được đọc từ đầu đến cuối.

## Hai đường, một câu hỏi

Đầu những năm 1960 chưa ai đọc được các chữ của một gene. Nhưng *bản đồ* của nó thì làm được. Seymour Benzer đã dùng một phage để cho thấy hai đột biến trong cùng một gene có thể bị một phép lai tách rời, và tần số tách rời cho biết chúng cách nhau bao xa [@benzer1959]. Tập G1 kể người ta làm một [[fine-structure-map|bản đồ chi tiết]] như thế bằng cách nào.

Vậy có hai thứ tự để so sánh. Một là thứ tự của các vị trí đột biến dọc theo gene, từ các phép lai. Hai là thứ tự của các amino acid bị đổi dọc theo chuỗi, từ các dấu vân tay và trình tự. Thứ tự thứ nhất được tìm ra mà không nhìn vào protein, và thứ tự thứ hai mà không nhìn vào gene. Phép so sánh có thể cho thấy gì?

::: compare cmp:g2-04-rival-orders (Ba ý tưởng về cách một gene ấn định một chuỗi)
| | Thứ nhất: gene được đọc từ đầu này đến đầu kia | Thứ hai: gene là khuôn đúc cho protein *đã gấp* | Thứ ba: phần nào của gene cũng có thể tác động lên phần nào của chuỗi |
| --- | --- | --- | --- |
| Thứ tự các vị trí trong gene | giống như trong chuỗi | những vị trí chạm nhau khi gấp nằm gần nhau | không có thứ tự |
| Khoảng cách | xa nhau trong gene thì xa nhau trong chuỗi | xa nhau trong chuỗi có thể gần nhau trong gene | không có quy tắc |
:::

Ý tưởng thứ hai không ngớ ngẩn. Một protein làm việc khi đã gấp lại thành khối. Nếu gene là khuôn đúc của khối ấy, các amino acid từ những phần xa nhau của chuỗi sẽ là hàng xóm trong gene.

## Nhiều thể đột biến của một enzyme

Charles Yanofsky và nhóm của ông ở Stanford chọn một enzyme của *Escherichia coli* làm ra amino acid tryptophan. Enzyme ấy có hai loại chuỗi, và chuỗi nhỏ hơn, với 268 amino acid [@uniprottrpa], hồi đó được gọi là protein A. Gene của nó là *trpA*. Một thể đột biến không có protein A hoạt động chỉ mọc được nếu bạn cho nó tryptophan hoặc một tiền chất, nên dễ tìm ra các thể đột biến.

::: evidence ev:g2-04-colinear (Gene và protein có chạy theo cùng thứ tự không?)
*Câu hỏi.* Các vị trí đột biến trong *trpA* có nằm theo cùng thứ tự với các amino acid mà chúng làm đổi không?

*Dự đoán.* Xem @cmp:g2-04-rival-orders. Ý tưởng thứ nhất nói cùng một thứ tự từ đầu đến cuối. Ý tưởng thứ ba nói thứ tự nào cũng như thứ tự nào.

*Phương pháp.* Nhóm này thu thập những thể đột biến làm ra protein A có một amino acid sai. Với gene, họ lai các thể đột biến từng cặp, nhờ một phage mang các mẩu DNA từ tế bào này sang tế bào khác, và lập một bản đồ. Với protein, họ làm dấu vân tay, tìm mảnh khác biệt và đọc nó [@yanofsky1964].

*Đối chứng.* Hai thứ tự đến từ hai loại thí nghiệm độc lập. Protein A của kiểu dại, được xử lý theo cùng một cách, cho thấy vết nào đã dời.

*Kết quả.* Các vị trí có cùng thứ tự trong gene và trong chuỗi. Năm 1967 cả chuỗi đã được đọc xong, và thứ tự ấy đúng từ đầu này đến đầu kia [@yanofsky1967]. Các vị trí gần nhau làm đổi các amino acid gần nhau, và các vị trí xa nhau làm đổi các amino acid xa nhau.

*Loại trừ.* Một gene làm khuôn đúc cho protein đã gấp, và một gene không có thứ tự.

*Còn bỏ ngỏ.* Khoảng cách trên bản đồ chỉ khớp gần đúng với khoảng cách trong chuỗi. Thí nghiệm không cho thấy thứ tự ấy được mang từ DNA sang protein bằng cách nào.
:::

@fig:g2-04-colinear-map cho thấy hai đường, đường này ở trên đường kia. Hãy lần theo các đường nối từ gene đến protein, và tìm xem có hai đường nào cắt nhau.

::: figure fig:g2-04-colinear-map {fig=g2-04-colinear-map width=1 alt="Hai thanh nằm ngang. Thanh trên là gene với mười dấu cách đều, tên là A3, A33, A446, A487, A223, A23, A46, A187, một cặp A78 và A58, và A169. Thanh dưới là chuỗi 268 amino acid vẽ đúng tỉ lệ, có vạch ở 1, 50, 100, 150, 200 và 268 và có dấu ở các chỗ 49, 175, 177, 183, 211, 213, 234 và 235. Các đường nối mỗi dấu của gene với chỗ của nó trong chuỗi, và không có hai đường nào cắt nhau. A3 và A33 dẫn đến cùng một chỗ, và A23 với A46 cũng vậy."}
Gene *trpA* và protein của nó. Các vị trí trong gene được vẽ theo thứ tự trên bản đồ và cách đều nhau, không theo tỉ lệ. Các chỗ trong chuỗi thì theo tỉ lệ, đếm cả methionine đầu tiên. Không có hai đường nào cắt nhau. Các tên là tên của các thể đột biến.
:::

::: example ex:g2-04-order-by-chance (Thứ tự ấy có thể là may rủi không?)
*Đọc hình.* Tám chỗ khác nhau của chuỗi bị chạm đến: 49, 175, 177, 183, 211, 213, 234 và 235. Nếu các vị trí không có thứ tự, mọi thứ tự của tám chỗ này đều có khả năng như nhau. *Khả năng gặp đúng thứ tự ấy do may rủi là bao nhiêu?*

Tám vật có thể xếp thành hàng theo $8! = 40320$ cách. Một bản đồ từ các phép lai không có trái và phải của riêng nó, nên cả thứ tự ấy lẫn ảnh gương của nó đều tính là trúng. Khả năng là
$$ \frac{2}{40320} = \frac{1}{20160}. $$

*So sánh.* Điều đó cũng khó như tung đồng xu được 14 mặt ngửa liên tiếp, với khả năng 1 trên 16 384. May rủi là một lời giải thích kém. Hãy để ý phép đếm này giả định điều gì: tám chỗ độc lập với nhau nếu ý tưởng "không có thứ tự" đúng.
:::

Bây giờ ta có thể đặt tên cho điều mà hình cho thấy.

::: definition def:g2-04-colinearity (Tính đồng tuyến) {lean="none: a term of biology"}
Một gene và chuỗi polypeptide của nó có **tính đồng tuyến** khi các vị trí thay đổi trong gene nằm theo cùng thứ tự với các amino acid mà chúng làm đổi trong chuỗi.
:::

## Tỉ lệ có giống nhau không?

Thứ tự là một chuyện, khoảng cách là chuyện khác. Bản đồ làm từ các phép lai, và đơn vị của nó là [[map-unit]]: một đơn vị là tần số 1 phần trăm. Nếu trao đổi chéo có khả năng xảy ra như nhau ở khắp nơi, một amino acid phải ứng với cùng một độ dài bản đồ ở mọi phần của gene.

::: example ex:g2-04-ends-of-the-gene (Thử tỉ lệ ở hai đầu)
Giữa A3, ở chỗ 49, và A169, ở chỗ 235, có $235 - 49 = 186$ amino acid. Nhóm Yanofsky tìm được khoảng 0,015 đơn vị bản đồ cho mỗi amino acid trong quãng này, vậy nó dài khoảng $186 \times 0.015 = 2.8$ đơn vị.

*Dự đoán hai đầu.* Trước chỗ 49 có 48 amino acid, và quãng đó phải là $48 \times 0.015 = 0.72$ đơn vị. Sau chỗ 235 có $268 - 235 = 33$, và quãng đó phải là $33 \times 0.015 = 0.50$ đơn vị.

*So sánh.* Hai đầu đo được là khoảng 0,7 đơn vị ở bên trái và khoảng 0,5 đơn vị ở bên phải [@yanofsky1967]. Vậy tỉ lệ khớp với phần giữa cũng khớp với hai đầu, trong phạm vi sai số của các phép lai.
:::

Tính trung bình thì cách này tốt, nhưng với một cặp thì nó có thể sai. Chẳng hạn, các phép lai với thể đột biến A446 cho những khoảng cách quá ngắn. Một bản đồ từ các phép lai là bản đồ của các *sự kiện*, và có những chữ mời gọi sự kiện ấy nhiều hơn những chữ khác. Vì thế hãy tin thứ tự hơn tin độ dài.

## Hai vị trí cho một amino acid

Hãy nhìn lại @fig:g2-04-colinear-map. Các thể đột biến A23 và A46 nằm ở hai vị trí khác nhau trên bản đồ, cái này cạnh cái kia. Thế nhưng cả hai làm đổi cùng một amino acid, glycine ở chỗ 211: thành arginine ở A23, và thành glutamic acid ở A46. Điều này nói gì?

Nếu hai vị trí có thể bị một phép lai tách rời mà vẫn thuộc về một amino acid, thì một amino acid được viết bằng *nhiều hơn một chữ* DNA. Điều này suy ra từ một bản đồ và một protein, không cần đọc DNA chút nào. Có bao nhiêu chữ, và là những chữ nào, là chủ đề của Chương 7, Mã di truyền.

## Một gene thứ hai, bằng một con đường khác

Cùng năm ấy, một nhóm ở Cambridge, nước Anh, đi đến cùng một đích bằng cách khác. Anand Sarabhai, Antony Stretton, Sydney Brenner và Antoinette Bolle làm việc với protein tạo nên phần đầu của phage T4 [@sarabhai1964]. Các thể đột biến của họ không làm đổi một amino acid. Ở chúng, chuỗi *dừng lại* quá sớm.

Lập luận thì ngắn. Nếu một chuỗi dài ra từ một đầu, một đột biến làm nó dừng lại sẽ để lại một mẩu, và mẩu ấy dài hơn khi vị trí đột biến nằm xa hơn. Vậy thứ tự các vị trí trên bản đồ phải là thứ tự của các chiều dài. Đúng như thế. Hai nhóm, hai sinh vật và hai loại đột biến cho cùng một câu trả lời, và điều đó làm nó chắc hơn nhiều so với từng kết quả riêng lẻ.

::: principle prin:g2-04-one-gene-one-chain (Một gene, một thứ tự các amino acid) {scope="genes that code for proteins; in cells with a nucleus one gene can give several chains, because its message can be joined in more than one way" evidence=ev:g2-04-colinear lean="none: a statement about cells, found by experiment"}
Thứ tự các chữ trong một quãng DNA ấn định thứ tự các amino acid trong một chuỗi polypeptide. Hai thứ tự chạy theo cùng một chiều.
:::

## Gần nhau trong chuỗi, hay gần nhau khi gấp?

Ý tưởng khuôn đúc đã thua, nhưng nó đã thấy một điều đúng. Hãy nhìn các chỗ ấy thêm một lần: 49, rồi một khoảng trống rộng, rồi 175 đến 183, rồi 211 đến 235. Vì sao các thể đột biến nằm ở vài chỗ này mà không ở khắp chuỗi?

Bây giờ khi đã biết chuỗi gấp ra sao, bạn có thể nhìn [@nishio2005]. @fig:g2-04-trpa-fold cho thấy điều đó. Các chỗ 49, 175, 177, 211, 213, 234 và 235 đều nằm quanh một cái hốc, nơi enzyme làm việc của nó. Chỗ 49 và chỗ 234 cách nhau 185 amino acid trong chuỗi, và 0,9 nanômét khi gấp.

::: figure fig:g2-04-trpa-fold {fig=g2-04-trpa-fold width=1 alt="Hình a: đường đi của chuỗi protein A vẽ như một ống uốn lượn, sẫm dần từ amino acid đầu tiên đến amino acid cuối cùng. Bảy quả cầu màu, ghi 49, 175, 177, 211, 213, 234 và 235, quây quanh một chỗ rỗng ở giữa. Quả cầu thứ tám, 183, nằm ngoài vòng này. Hình b: cũng chuỗi ấy kéo thẳng thành một đường, với cùng những quả cầu: 49 đứng xa ở bên trái, và các quả khác nằm ở nửa bên phải."}
Một chuỗi, nhìn hai lần. (a) Protein A đã gấp, vẽ từ vị trí đo được của các amino acid của nó. Bảy trong tám chỗ quây quanh một cái hốc. (b) Cũng chuỗi ấy như một đường thẳng. Gene giữ thứ tự của (b) và không biết gì về (a).
:::

Vậy lý do các chỗ dồn lại là một cái lọc. Người ta chỉ tìm ra một thể đột biến nếu enzyme hỏng, và enzyme dễ hỏng nhất khi cái hốc của nó bị chạm đến. Gene không cất giữ hình gấp. Nó cất giữ thứ tự, và chuỗi tự gấp lại, như Tập M1 cho thấy.

::: pitfall pit:g2-04-order-not-length (Cùng thứ tự không có nghĩa là cùng độ dài)
Ở vi khuẩn, ba chữ tiếp theo ba chữ, không có khoảng trống. Trong phần lớn gene người, ở giữa có những quãng dài mà bản tin bỏ đi. Thứ tự các amino acid vẫn khớp với thứ tự trong gene. Nhưng hai hàng xóm trong chuỗi có thể nằm cách nhau hàng trăm chữ. Trong beta-globin người, amino acid 105 và 106 là hàng xóm, còn trong gene có 850 chữ đứng giữa chúng. Chương 6, Hoàn thiện RNA, cho thấy việc này diễn ra thế nào.
:::

::: check chk:g2-04-crossed-lines
Giả sử hoá ra A187 làm đổi chỗ 60. Bạn sẽ thấy gì trong @fig:g2-04-colinear-map? Hãy kể hai sai sót của thí nghiệm mà bạn sẽ tìm trước khi từ bỏ ý tưởng thứ nhất.
:::
