---
title: Cái đuôi ở cuối
source: content/G2-molecular-biology/06-rna-processing/03-a-tail-at-the-end.md
source_hash: "91b3308c"
translator: agent:g2-ch06
reviewed_by: ""
---

Lấy một ống thuỷ tinh đựng bột cellulose, trên bột có gắn những mạch ngắn toàn chữ T. Rót toàn bộ RNA của một tế bào qua đó. Gần như mọi thứ chảy ra ở đáy, vì phần lớn RNA của tế bào thuộc về ribosome. Một phần nhỏ ở lại trong bột. Rửa bằng một dung dịch ấm và ít muối, nó rời ra. Bạn đang cầm trên tay các bản tin.

Lớp bột đã câu chúng bằng cái đuôi. Ở đầu 3' của phần lớn bản tin ở động vật và thực vật có một dãy dài chữ A, và T bắt cặp với A.

## Đi tìm cái khuôn

Dãy này từ đâu ra? Phỏng đoán đầu tiên là DNA: ở cuối gene, mạch khuôn sẽ có một dãy chữ T. Hãy nhìn thử. Đây là phần cuối của gene beta-globin người và đoạn DNA phía sau [@ensembl2026]. Vạch đứng đánh dấu chỗ bản tin hoàn chỉnh kết thúc.

`5'-AATAAAAAACATTTATTTTCATTGCAA | TGATGTATTTAAATTATTTC-3'`

Sau vạch không có dãy dài chữ A nào. DNA đi tiếp với những chữ khác. Vậy đuôi không có khuôn. Nó được một enzyme gắn vào, cũng như mũ.

::: definition def:g2-06-tail (Đuôi poly(A)) {lean="none: a term of chemistry and biology"}
**Đuôi poly(A)** là một dãy adenosine ở đầu 3' của một bản tin. Một enzyme gắn chúng lần lượt từng cái vào đầu 3' đã có sẵn, không cần khuôn.
:::

## Một tín hiệu, một nhát cắt, một dãy chữ A

Phải có gì đó trong RNA nói đuôi được gắn vào đâu. Nicholas Proudfoot và George Brownlee đặt phần cuối của sáu bản tin dưới nhau, lấy từ thỏ, người, chuột và gà. Tất cả đều có các chữ AAUAAA, trước đuôi khoảng 20 base [@proudfoot1976]. Bạn thấy chúng trong dòng ở trên, dưới dạng AATAAA trong DNA. @fig:g2-06-tail-strip cho thấy điều xảy ra ở đó.

::: mechanism mech:g2-06-tailing (Phần cuối của bản tin được làm ra thế nào)
1. **Sao quá đà.** Polymerase sao tín hiệu rồi chạy tiếp. Một nhóm protein giữ tín hiệu AAUAAA và một đoạn thứ hai ở xa hơn, ít chặt chẽ hơn.
2. **Cắt, rồi gắn chữ A.** Một trong các protein ấy cắt RNA, thường ở sau tín hiệu 10 đến 30 base [@beaudoing2000]. Một enzyme, poly(A) polymerase, lấy ATP và nối AMP vào nhóm OH 3' mới, hết lần này đến lần khác. Mỗi lần có hai phosphate rời đi.
3. **Che phủ.** Những protein bám vào dãy chữ A ngồi xuống trên đuôi. Bản tin đã có đủ hai đầu.

::: figure fig:g2-06-tail-strip {fig=g2-06-tail-strip width=1 alt="Ba ô. Ô a: một polymerase màu mận trên DNA kép màu xanh ở bên phải, và một RNA màu cam có mũ đen đi ra khỏi nó về bên trái. RNA mang các chữ A A U A A A, và phía sau chúng một đường đứt nét đánh dấu chỗ cắt. Ô b: RNA kết thúc ở chỗ cắt. Một enzyme màu xám đứng ở đầu 3' của nó và đã gắn thêm bốn chữ A; polymerase chạy tiếp cùng phần còn lại của RNA. Ô c: RNA hoàn chỉnh có mũ ở đầu 5', có tín hiệu, và có một dãy chữ A ở đầu 3'."}
Ba bức hình về phần cuối của một bản tin. Các khoảng cách không đúng tỉ lệ: giữa tín hiệu và chỗ cắt có 10 đến 30 base, và một cái đuôi có nhiều chữ A hơn hẳn.
:::
:::

::: evidence ev:g2-06-signal-test (AAUAAA có quan trọng không, hay chỉ tình cờ ở đó?)
*Câu hỏi.* Sáu bản tin cùng có AAUAAA. Tế bào cần nó, hay các gene họ hàng giữ nó lại một cách tình cờ?

*Tiên đoán.* Nếu tín hiệu quyết định vị trí, thì làm mất vài base giữa tín hiệu và đầu cũ sẽ dời đầu ấy đi. Nếu mất chính tín hiệu, sẽ không có đầu nào được tạo ra ở đó.

*Phương pháp.* Molly Fitzgerald và Thomas Shenk tạo những mất đoạn nhỏ gần cuối một gene của một virus khỉ, rồi xem RNA trong các tế bào bị nhiễm [@fitzgerald1981].

*Đối chứng.* Virus không mất đoạn nào.

*Kết quả.* Khi tín hiệu còn và các base phía sau nó bị mất, đuôi vẫn hình thành, cách tín hiệu 11 đến 19 base. Đầu của RNA đã dời theo. Khi tín hiệu bị mất, không có đuôi nào hình thành ở chỗ này.

*Loại trừ.* Ý kiến rằng tế bào đo từ đầu gene, hay rằng nó cần đúng trình tự cũ ở chỗ cắt.

*Còn bỏ ngỏ.* Tín hiệu này chưa phải là tất cả. Trong một lần đếm các bản tin người, một phần đáng kể có một dạng biến đổi của sáu chữ ấy [@beaudoing2000], và AAUAAA cũng có mặt ở những nơi không bị cắt.
:::

## Đuôi có ích gì

::: evidence ev:g2-06-tail-lasts (Điều gì xảy ra với một bản tin không đuôi?)
*Câu hỏi.* Đuôi giúp ribosome, hay giúp bản tin tồn tại lâu?

*Tiên đoán.* Nếu mỗi lượt dịch mã đều cần đuôi, một bản tin không đuôi làm việc kém ngay từ giờ đầu. Nếu đuôi bảo vệ, cả hai bản tin khởi đầu tốt như nhau rồi một trong hai tàn dần.

*Phương pháp.* Georges Huez và các cộng sự lấy bản tin globin, bỏ đuôi của một số, rồi tiêm cả hai loại vào tế bào trứng ếch. Họ theo dõi lượng globin được làm ra [@huez1974].

*Đối chứng.* Cùng bản tin ấy còn nguyên đuôi.

*Kết quả.* Lúc đầu cả hai cho globin với cùng tốc độ. Sau một thời gian, bản tin không đuôi cho ít hơn nhiều.

*Loại trừ.* Ý kiến rằng trong những tế bào này mọi lượt dịch mã đều cần đuôi.

*Còn bỏ ngỏ.* Thứ gì tháo rời bản tin, và vì sao một cái đuôi chặn được nó.
:::

Vậy đuôi cho bản tin thời gian. Trong tế bào chất nó mòn dần, và Chương 10, Điều hoà gene ở vi khuẩn, làm việc với chu kì bán rã của các bản tin. Hai đầu còn cùng làm việc với nhau. Trong một ống nghiệm có protein của nấm men, một protein thứ ba bắc cầu giữa protein trên mũ và protein trên đuôi. Bản tin khép lại thành một cái vòng mà kính hiển vi nhìn thấy được [@wells1998]. Trong tế bào sống, vào một lúc bất kì, phần lớn bản tin có ở dạng vòng hay không thì người ta vẫn đang nghiên cứu.

::: example ex:g2-06-tail-length (Một cái đuôi dài bao nhiêu?)
Ở hai dòng tế bào nuôi, một của người và một của chuột, giá trị giữa của độ dài đuôi nằm trong khoảng 50 đến 100 chữ A [@chang2014]. *Nếu một bản tin beta-globin có 75 chữ A, đuôi chiếm bao nhiêu phần?*

Phần được sao có 628 base. Tỉ lệ là $75/(628 + 75) = 0.107$, khoảng một phần mười.
:::

::: check chk:g2-06-tail-and-signal
Một mất đoạn lấy đi 8 trong 21 base giữa tín hiệu và đầu cũ của beta-globin. Bạn chờ đợi gì về vị trí của nhát cắt, và về độ dài của bản tin không kể đuôi?
:::

::: check chk:g2-06-poly-t-column
Bạn rót RNA của *Escherichia coli* qua lớp bột có các dãy chữ T. Gần như không có gì ở lại. Hãy nêu một lí do, và nói vì sao điều này không chứng minh rằng vi khuẩn không có bản tin.
:::
