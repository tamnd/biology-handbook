---
title: Cắt thành những mảnh hai mươi hai chữ
source: content/G2-molecular-biology/12-small-rnas/03-cut-into-pieces-of-twenty-two.md
source_hash: "30370ba0"
translator: agent:g2-ch12
reviewed_by: ""
---

Một RNA mạch kép có các chữ quay vào trong. Vậy nó tìm bản tin bằng cách nào? Câu trả lời đầu tiên đến từ thực vật, và nó nằm ở đáy một tấm gel, nơi những thứ nhỏ chạy tới và ít ai nhìn. Andrew Hamilton và David Baulcombe ở Norwich dùng loại gel dành cho những thứ nhỏ. Ở những cây có một gene bị làm im, họ thấy một vạch RNA dài khoảng 25 chữ. Nó bắt cặp với bản tin của gene bị làm im. Ở những cây mà cũng gene ấy đang hoạt động thì không có vạch này [@hamilton1999].

Một mảnh 25 chữ quá ngắn để làm ra một protein. Nhưng nó đủ dài để nhận ra một bản tin.

::: example ex:g2-12-how-long-is-enough (Bao nhiêu chữ thì chọn ra được một bản tin?)
Một tế bào có chừng 10 000 loại bản tin, mỗi loại dài 2 000 chữ, tổng cộng 20 triệu chữ. (Các con số tròn, do ta đặt ra.) *Một mảnh phải dài bao nhiêu để tìm đúng một chỗ trong đó?*

Với bốn chữ, có $4^{n}$ mảnh khác nhau dài $n$ chữ. Muốn sự trùng khớp ngẫu nhiên là hiếm, $4^{n}$ phải lớn hơn 20 triệu nhiều. Ta có $4^{12} = 16777216$ và $4^{16} = 4294967296$. Một mảnh 12 chữ sẽ gặp khoảng một chỗ khớp ngẫu nhiên. Một mảnh 16 chữ gặp một chỗ khớp ngẫu nhiên trong khoảng 200 tế bào như thế. *Điều rút ra.* Các bản tin thật không ngẫu nhiên, nên đây là một ước lượng thô. Nhưng 21 chữ là quá đủ nếu mọi chữ đều phải bắt cặp.
:::

## Từ một mạch dài đến những mảnh ngắn

Bước tiếp theo diễn ra trong ống nghiệm. Phillip Zamore, Thomas Tuschl, Phillip Sharp và David Bartel dùng dịch chiết từ phôi ruồi giấm (*Drosophila melanogaster*), trong đó can thiệp RNA vẫn diễn ra dù không còn tế bào sống [@zamore2000]. Họ cho vào RNA mạch kép dài có đánh dấu phóng xạ. Nó ra thành những mảnh từ 21 đến 23 chữ. Điều này xảy ra với cả hai mạch, và không cần có bản tin.

Còn bản tin thì sao? Nó cũng bị cắt. Các vết cắt chỉ nằm trong phần có cùng trình tự với mạch kép, và chúng cách nhau 21 đến 23 chữ.

@fig:g2-12-dicer-strip cho thấy bốn bước như ta biết ngày nay.

::: mechanism mech:g2-12-interference (Từ một mạch kép đến một bản tin bị cắt)
1. **Cắt thành mảnh.** Một enzyme tên là Dicer giữ lấy đầu của mạch kép, đo một đoạn, và cắt cả hai mạch. Rồi nó lặp lại việc ấy.
2. **Nạp một mảnh.** Một protein thứ hai, Argonaute, nhận một trong những mảnh kép ngắn.
3. **Giữ lại một mạch.** Mạch kia bị thải ra. Mạch ở lại là *mạch dẫn đường*. Các chữ của nó giờ để ngỏ.
4. **Tìm và cắt.** Một bản tin bắt cặp với mạch dẫn đường thì bị cắt ở giữa phần bắt cặp. Hai nửa rời ra và bị phân huỷ. Argonaute giữ mạch dẫn đường của mình và có thể cắt tiếp.

::: figure fig:g2-12-dicer-strip {fig=g2-12-dicer-strip width=1 alt="Bốn khung. Khung a: một protein màu mận, Dicer, ngồi ở đầu một RNA mạch kép dài; ba mảnh kép ngắn nằm bên trái. Khung b: một protein màu mận thứ hai, Argonaute, giữ một mảnh kép ngắn. Khung c: một mạch của mảnh rời Argonaute, và mạch kia ở lại trong đó. Khung d: mạch trong Argonaute bắt cặp với một bản tin dài, và bản tin có một chỗ đứt ở đó."}
Bốn bước. Mạch bắt cặp với bản tin được vẽ nhạt hơn. Ở (d), đường đứt nét là chỗ cắt.
:::
:::

::: definition def:g2-12-sirna (RNA can thiệp nhỏ) {lean="none: a term of biology"}
Một **RNA can thiệp nhỏ**, viết tắt là siRNA, là một mảnh từ 21 đến khoảng 25 chữ được cắt ra từ một RNA mạch kép dài hơn, và dẫn một protein tới những bản tin có trình tự khớp với nó.
:::

Enzyme cắt mạch kép được Emily Bernstein và cộng sự đặt tên năm 2001. Họ gọi nó là **Dicer**, "máy thái hạt lựu", vì nó thái RNA thành những mẩu cùng một cỡ [@bernstein2001]. Một enzyme đo bằng cách nào? Về sau, hình dạng của một Dicer nhỏ, từ một kí sinh trùng đường ruột, cho câu trả lời. Một đầu của protein giữ đầu của RNA. Chỗ cắt nằm cách đó \qty{6.5}{nm}. Trên một RNA mạch kép, đó là chiều dài của 25 cặp chữ, và 25 chữ chính là cỡ của những mảnh mà Dicer này làm ra [@macrae2006]. Cây thước là thân của protein. Một cây thước ngắn hơn \qty{1}{nm} sẽ cho những mảnh ngắn hơn khoảng 4 chữ.

Sau đó Sayda Elbashir, Winfried Lendeckel và Tuschl đọc các chữ của hơn 200 mảnh ngắn từ dịch chiết ruồi, từng mảnh một [@elbashir2001a]. Phần lớn có 21 hoặc 22 chữ, và mỗi mạch thò ra hai chữ ở đầu 3' của nó.

## Làm theo đơn đặt hàng

Nếu các mảnh là thứ có tác dụng, thì những mảnh lấy từ lọ hoá chất cũng phải có tác dụng. Elbashir và cộng sự tổng hợp hoá học những cặp mạch dài 21 chữ, với hai chữ thò ra ở mỗi đầu 3'. Trong dịch chiết, chúng làm bản tin khớp với chúng bị cắt, mỗi cặp ở một chỗ (@fig:g2-12-cut-in-the-middle). Không cần mạch kép dài nào.

::: figure fig:g2-12-cut-in-the-middle {fig=g2-12-cut-in-the-middle width=1 alt="Hai cặp mạch vẽ bằng chữ. Ở cả hai, đích chạy từ 5' bên trái đến 3' bên phải, và mạch dẫn đường let-7 chạy bên dưới từ 3' đến 5'. Khung a: cả 22 chữ đều bắt cặp, và một mũi tên chỉ chỗ cắt giữa hai chữ của đích nằm đối diện chữ 10 và chữ 11 của mạch dẫn đường. Khung b: ba chữ của đích đối diện các chữ 9, 10 và 11 của mạch dẫn đường không bắt cặp và tách ra, và không có vết cắt."}
(a) Một mạch dẫn đường 22 chữ trên một đích khớp ở mọi chỗ. Hãy đếm các chữ của mạch dẫn đường từ đầu 5' của nó, tức là đầu bên phải. Vết cắt nằm đối diện liên kết giữa chữ 10 và chữ 11. (b) Cùng mạch dẫn đường ấy trên một đích có ba chữ ở giữa đã đổi. Mạch dẫn đường là RNA let-7 của người, mà bạn sẽ gặp ở mục sau, còn các đích là do chúng tôi viết ra.
:::

Chỗ cắt theo một quy tắc. Hãy đếm các chữ của mạch dẫn đường từ đầu 5' của nó. Bản tin bị cắt ở chỗ đối diện liên kết giữa chữ 10 và chữ 11 của mạch dẫn đường [@elbashir2001a]. Vậy bộ máy đếm từ đầu 5' của mạch dẫn đường.

Cùng năm ấy, cùng nhóm ấy đưa những mảnh như vậy vào tế bào thú [@elbashir2001b]. Trong phần lớn tế bào thú, RNA mạch kép dài làm nổ một hồi chuông báo động chống virus, và tế bào ngừng làm ra gần như mọi protein. Các mảnh 21 chữ lọt qua bên dưới hồi chuông này. Chỉ một gene im đi. Từ đó, bất cứ ai có một trình tự đều có thể hỏi một gene của người làm việc gì, bằng cách vặn nhỏ nó xuống.

## Protein cầm kéo

Ai cầm cây kéo? Có người đoán là một enzyme riêng, đến khi mạch dẫn đường đã tìm ra bản tin.

::: evidence ev:g2-12-slicer (Chính Argonaute có phải là kẻ cắt không?)
*Câu hỏi.* Argonaute cắt bản tin, hay nó chỉ giữ mạch dẫn đường?

*Phương pháp.* Thú có bốn protein Argonaute, và chúng rất giống nhau. Jidong Liu và cộng sự xem protein nào cắt được trong tế bào và trong dịch chiết. Rồi họ đổi từng amino acid của Argonaute2, ở những chỗ mà các enzyme cắt RNA dùng để giữ một ion kim loại [@liu2004].

*Đối chứng.* Ba Argonaute còn lại, cũng gắn các RNA ngắn.

*Kết quả.* Chỉ những phức hợp có Argonaute2 cắt bản tin. Những thay đổi ở các chỗ bị nghi vẫn để Argonaute2 giữ được mạch dẫn đường, nhưng nó không cắt nữa.

*Loại trừ.* Rằng một enzyme thứ hai làm việc cắt, còn Argonaute chỉ gọi nó đến.

*Còn bỏ ngỏ.* Vì sao ba protein kia không cắt, dù chúng cũng giữ các RNA nhỏ.
:::

@fig:g2-12-argonaute cho thấy protein này theo các toạ độ đã đo. **Argonaute** giữ mạch dẫn đường dọc suốt chiều dài của nó. Đầu 5' nằm trong một cái túi, đầu 3' trong một cái túi khác. Các chữ từ 2 đến 5 của mạch dẫn đường quay ra ngoài và xếp chồng lên nhau, sẵn sàng bắt cặp [@schirle2014]. Chúng gặp bản tin trước tiên.

::: figure fig:g2-12-argonaute {fig=g2-12-argonaute width=1 alt="Một đám chấm xám nhạt, là protein, rộng khoảng 9 nanomet. Một sợi màu cam, mạch dẫn đường, uốn lượn qua giữa đám ấy, và một sợi màu xanh lam, đích, quấn quanh một đầu của mạch dẫn đường; tám vạch ngắn nối hai sợi. Ba chấm đậm gần giữa đánh dấu các amino acid làm việc cắt. Một thanh cho biết 2 nanomet."}
Argonaute2 của người với một mạch dẫn đường 21 chữ và một đích ngắn, vẽ từ toạ độ của nó [@schirle2014]. Mỗi chấm xám là một amino acid. Các vạch đen là những cặp giữa chữ 2 đến chữ 9 của mạch dẫn đường và đích. Các số đếm chữ của mạch dẫn đường. Ba chấm đậm là các amino acid giữ ion kim loại cho việc cắt.
:::

Vì sao một mạch được giữ và mạch kia bị thải? Hai đầu của mảnh ngắn không giống nhau. Nơi hai mạch được giữ bằng các cặp A với U thì mở ra dễ hơn nơi có các cặp G với C. Mạch nào có đầu 5' nằm ở phía lỏng hơn thì thành mạch dẫn đường [@schwarz2003].

Giờ thì các con số của lũ giun đã có nghĩa. Một mạch kép dài cho hàng chục mạch dẫn đường. Mỗi mạch dẫn đường phục vụ một Argonaute, và Argonaute ấy cắt hết bản tin này đến bản tin khác [@hutvagner2002]. Ở giun và ở thực vật còn có những enzyme chép RNA và làm ra RNA ngắn mới từ chính bản tin [@fire2006lecture; @tang2003].

::: pitfall pit:g2-12-guide-sense (Mạch nào làm việc?)
Mạch *đối nghĩa* bắt cặp với bản tin, nên nó là mạch dẫn đường làm bản tin bị cắt. Một mạch dẫn đường mang chính các chữ của bản tin thì không tìm được gì ở đó. Hãy viết bản tin trước, từ 5' đến 3'. Rồi viết mạch bắt cặp với nó, và đếm từ đầu 5' của mạch này.
:::

::: check chk:g2-12-count-the-cut
Một bản tin có đoạn 5'-GGAUCACUCUCGGCAUGGACGAGC-3'. Một mạch dẫn đường 21 chữ bắt cặp với các chữ từ 3 đến 23 của đoạn này. Argonaute cắt giữa hai chữ nào của đoạn?
:::

::: check chk:g2-12-where-does-it-stop
Bạn cho vào dịch chiết ruồi (a) RNA mạch kép dài nhưng không có Dicer, (b) các mảnh 21 chữ nhưng không có Dicer, (c) các mảnh 21 chữ và một Argonaute không cắt được. Trong từng trường hợp, bản tin có bị cắt không? Hãy nói quá trình dừng ở bước nào.
:::
