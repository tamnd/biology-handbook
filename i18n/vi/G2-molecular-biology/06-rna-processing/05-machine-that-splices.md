---
title: Bộ máy cắt nối
source: content/G2-molecular-biology/06-rna-processing/05-machine-that-splices.md
source_hash: "3bcb4afc"
translator: agent:g2-ch06
reviewed_by: ""
---

Trong nhân của một tế bào người có những RNA ngắn không bao giờ được dịch mã. Một trong số đó, U1, có 164 nucleotide và nằm cùng các protein trong một hạt nhỏ. Suốt nhiều năm không ai nói được nó làm gì. Rồi năm 1980, hai nhóm viết phần đầu của nó bên cạnh các ranh giới của intron, dòng này trên dòng kia, và thấy các cặp base [@lerner1980; @rogerswall1980].

Đó là một ý tưởng trên giấy. Nó đã thành hiểu biết như thế nào?

## Những cặp base ở ranh giới

Phần đầu của U1 có thể bắt cặp với ranh giới giữa một exon và intron của nó, vị trí cắt nối 5'. @fig:g2-06-u1-pairing cho thấy một vị trí khớp ở cả chín chỗ. Phần lớn vị trí thật chỉ khớp ở một số chỗ. Intron đầu tiên của beta-globin người bắt đầu bằng GTTGGT và đứng sau CAG, và nó khớp ở bảy chỗ.

Trong đoạn này, hai chữ U của U1 ở một dạng đã biến đổi, pseudouridine, bắt cặp với A giống như U. Hình in chúng là U.

::: figure fig:g2-06-u1-pairing {fig=g2-06-u1-pairing width=1 alt="Ba đoạn RNA kép nhỏ. Ở dưới là bản tin từ 5' đến 3', C A G rồi G U A A G U; ở trên là RNA U1 từ 3' đến 5', G U C C A U U C A. Ô a: cả chín base đều bắt cặp, và một đường đứt nét sau base thứ ba đánh dấu ranh giới giữa exon và intron. Ô b: chữ G ở vị trí thứ năm của intron là một chữ A, và nó đứng tách khỏi chữ C của U1. Ô c: chữ C ấy của U1 là một chữ U, và cả chín base lại bắt cặp."}
(a) Phần đầu của U1 trên một ranh giới giữa exon và intron. Hai mạch chạy ngược chiều nhau. (b) Một chữ bị đổi trong intron làm hỏng một cặp. (c) Một thay đổi tương ứng ở U1 đưa cặp ấy trở lại. Các mũi tên đánh dấu những chữ đã đổi. Thay đổi này là ví dụ của chúng tôi.
:::

::: evidence ev:g2-06-u1-rescue (Các chữ có bắt cặp thật không, hay chỉ trông như có thể?)
*Câu hỏi.* Một thay đổi base ở vị trí thứ năm của intron làm ngừng việc cắt nối ở ranh giới này. Có phải vì mất cặp với U1 không?

*Tiên đoán.* Nếu cặp ấy quan trọng, một U1 có thay đổi tương ứng sẽ đưa việc cắt nối trở lại. Nếu intron cần chữ này vì một lí do khác, một U1 đã đổi sẽ không giúp được.

*Phương pháp.* Yuan Zhuang và Alan Weiner đưa vào tế bào người một gene virus có ranh giới bị đổi, và cùng với nó một gene của U1 mang thay đổi tương ứng [@zhuangweiner1986].

*Đối chứng.* Ranh giới bị đổi chỉ với U1 bình thường.

*Kết quả.* Ở một ranh giới bị đổi chữ thứ năm, U1 đã đổi đưa việc cắt nối trở lại mạnh mẽ. Ở một ranh giới khác, bị đổi chữ thứ ba, nó chỉ giúp được một chút, dù cặp base đã được phục hồi.

*Loại trừ.* Ý kiến rằng sự giống nhau trên giấy là tình cờ. Cặp ấy hình thành trong tế bào, và nó quan trọng.

*Còn bỏ ngỏ.* Ranh giới thứ hai cho thấy bắt cặp tốt với U1 là cần nhưng chưa đủ. Về sau còn một RNA khác đọc chính những chữ ấy.
:::

Logic của phép thử này đáng nhớ. Một thay đổi phá vỡ chỗ tiếp xúc, một thay đổi thứ hai ở phía bên kia hàn gắn nó. Khi hai cái sai gộp lại thành một cái đúng, hai chỗ ấy chạm vào nhau.

## Năm hạt đến rồi đi

Cả bộ máy được dựng mới trên từng intron. Các phần chính của nó là năm hạt, mỗi hạt có một RNA ngắn, gọi là U1, U2, U4, U5 và U6, cùng những protein riêng. Người ta đã tìm thấy hơn 170 protein đi cùng bộ máy của người vào lúc này hay lúc khác, và mỗi lúc khoảng 110 protein [@will2011].

::: definition def:g2-06-spliceosome (Thể cắt nối) {lean="none: a term of biology"}
**Thể cắt nối** (spliceosome) là một khối lớn gồm các RNA và protein, hình thành trên một intron, cắt nó ra, rồi lại rời thành từng phần.
:::

Một thể cắt nối hình thành, làm việc và tan ra theo thứ tự này.

1. **Tìm các ranh giới.** U1 bắt cặp với vị trí cắt nối 5'. Các protein giữ phần cuối của intron và vùng quanh chỗ nhánh.
2. **Nâng A nhánh lên.** U2 bắt cặp với các chữ quanh chỗ nhánh. Riêng chữ A không có bạn cặp, lồi ra khỏi đoạn xoắn ngắn, và nhóm OH 2' của nó được tự do tấn công.
3. **Đưa phần còn lại đến.** U4, U5 và U6 cùng vào thành một nhóm. U6 còn bị giữ trong cặp với U4 và chưa làm được gì.
4. **Đổi bạn cặp.** Các protein dùng ATP kéo những cặp RNA rời nhau. U1 rời đi, và U6 thế chỗ nó ở vị trí cắt nối 5'. U4 cũng rời đi. Bây giờ U6 gấp lại cùng U2, và trung tâm hoạt động đã có mặt.
5. **Đổi chỗ hai lần.** A nhánh tấn công, bộ máy xoay chuyển, rồi exon 1 tấn công. U5 giữ hai đầu exon cạnh nhau.
6. **Tan ra.** Hai exon đã nối rời đi, rồi đến thòng lọng. Các hạt được dùng lại.

@fig:g2-06-spliceosome cho thấy khoảnh khắc ở giữa bước 5.

Đây là câu trả lời về năng lượng. Hai phép đổi chỗ chạy trên mặt bằng, nhưng các cặp RNA phải được mở ra đúng thứ tự, và ATP được dùng cho công việc này. Những bước có ATP cũng là những bước kiểm tra. Một ranh giới khớp kém dễ rơi ra trước khi bị cắt.

::: figure fig:g2-06-spliceosome {fig=g2-06-spliceosome width=1 alt="Một đám mây rộng gồm các chấm xám nhạt, là các protein, bề ngang gần 30 nanômét. Bốn sợi RNA có màu uốn vào uốn ra trong đó: U2 xanh dương, U5 xanh lục, U6 cam và RNA tiền thân tím. Chúng gặp nhau ở giữa, nơi hai vòng tròn trắng nhỏ đánh dấu đầu cuối của exon 1 và base A của chỗ nhánh. Một thanh cho biết độ dài 5 nanômét."}
Một thể cắt nối của người ở giữa hai bước, vẽ từ các toạ độ đo được [@zhang2017splice]. Exon 1 đã bị cắt rời, và thòng lọng đã hình thành. Mỗi chấm thay cho năm amino acid của một protein. Mỗi sợi chạy dọc theo các nguyên tử phosphorus của một RNA, và nó đứt quãng ở nơi RNA cử động quá nhiều nên không nhìn thấy được. U1 và U4 đã rời đi.
:::

## Ai làm phần hoá học?

Bộ máy trong hình có 46 chuỗi protein và 4 chuỗi RNA. Chất xúc tác có phải là một protein không? Dấu hiệu đầu tiên chống lại điều đó đến từ một sinh vật nhỏ trong nước ao, *Tetrahymena thermophila*.

Thomas Cech và các cộng sự nghiên cứu một intron dài 413 nucleotide trong một RNA ribosome của nó [@kruger1982]. Trong ống nghiệm, intron tự rời ra mà không cần dịch chiết nào. Có lẽ một protein của tế bào còn dính vào RNA chăng? Thế là họ dùng polymerase của một vi khuẩn để làm RNA ấy từ một gene đã nhân dòng. Có ion magnesium và một guanosine, nó vẫn tự cắt intron của mình ra.

Một RNA có thể là chất xúc tác. Mọi enzyme biết đến lúc ấy đều là protein. Phần hoá học ở *Tetrahymena* cũng gồm hai phép đổi chỗ, nhưng ở đây một guanosine tự do tấn công trước, và không có thòng lọng nào hình thành.

Còn thể cắt nối? Trung tâm hoạt động của nó do U6 giữ. Hai ion kim loại nằm ở đó, bám vào các phosphate của U6, và giúp các oxygen đến rồi đi. Năm 2013, Sebastian Fica và các cộng sự thay từng nguyên tử oxygen của các phosphate này bằng sulfur. Việc cắt nối ngừng lại. Với một kim loại khác, thứ bám tốt vào sulfur, nó trở lại, và điều này đúng cho cả hai bước [@fica2013]. Các protein dựng khung và điều khiển những lần chuyển đổi. RNA thì cắt.

::: check chk:g2-06-u1-seven
Viết ba chữ cuối của exon 1 của beta-globin và sáu chữ đầu của intron dưới dạng RNA: CAGGUUGGU. So sánh chúng với CAGGUAAGU, trình tự khớp với U1 ở mọi chỗ. Những chỗ nào không bắt cặp được theo kiểu G với C hay A với U?
:::

::: check chk:g2-06-atp-gone
Bạn lấy hết ATP ra khỏi một dịch chiết cắt nối trước khi thêm RNA tiền thân. Bạn có chờ đợi exon 1 tự do không? Hãy so sánh với intron của *Tetrahymena*.
:::
