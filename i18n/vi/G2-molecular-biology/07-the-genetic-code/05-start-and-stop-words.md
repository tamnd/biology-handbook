---
title: Những từ mở đầu và dừng
source: content/G2-molecular-biology/07-the-genetic-code/05-start-and-stop-words.md
source_hash: "f76645d8"
translator: agent:g2-ch07
reviewed_by: ""
---

Một phage lây nhiễm một vi khuẩn, và một trong các protein của nó ra quá ngắn. Phần đầu thì đúng. Rồi chuỗi kết thúc, như thể có ai đã cắt nó. Gene không mất mẩu nào: một base đã bị đổi thành một base khác.

Vậy phải có những từ kết thúc một chuỗi. Làm sao tìm được một từ như thế, khi bạn không nhìn thấy gene nào?

## Bảy láng giềng làm lộ ra nó

Alan Garen và Martin Weigert làm việc với một enzyme của *Escherichia coli*, alkaline phosphatase. Họ có một thể đột biến với một chuỗi dừng quá sớm. Ở chỗ dừng ấy, enzyme bình thường có tryptophan. Bây giờ họ tìm những vi khuẩn mà enzyme hoạt động lại, và có nhiều con như thế. Ở mỗi con, từ chưa biết đã đổi một chữ để thành một từ gọi một amino acid nào đó. Vậy họ tinh sạch enzyme của các vi khuẩn này và hỏi amino acid nào đứng ở chỗ ấy [@weigert1965; @garen1968].

Bảy loại khác nhau xuất hiện: tryptophan, serine, tyrosine, leucine, glutamic acid, glutamine và lysine. Đây là một danh sách *láng giềng*. Từ chưa biết chỉ cách một chữ so với một từ của mỗi amino acid trong bảy loại ấy. Từ nào có những láng giềng như thế? Ta hãy tìm nó bằng bánh xe. Năm 1965 bảng còn những chỗ trống, và lập luận dài hơn.

*Tryptophan* có một từ, UGG. Từ chưa biết khác nó ở một chữ. Vậy còn chín khả năng: AGG, CGG, GGG, UAG, UCG, UUG, UGA, UGC, UGU.

*Lysine* có AAA và AAG. Từ nào trong chín từ cách một trong hai từ này một chữ? Chỉ có AGG và UAG.

*Tyrosine* có UAC và UAU. AGG khác cả hai ở cả ba chữ. UAG khác ở một chữ. Vậy từ ấy là UAG, và @fig:g2-07-one-from-uag cho thấy tất cả láng giềng của nó.

::: figure fig:g2-07-one-from-uag {fig=g2-07-one-from-uag width=1 alt="Ở giữa là codon UAG trong một ô đỏ ghi chữ dừng. Chín đường nối tới chín codon xung quanh, ba codon cho mỗi chữ. Đổi chữ thứ nhất: AAG Lys, CAG Gln, GAG Glu. Đổi chữ thứ hai: UCG Ser, UGG Trp, UUG Leu. Đổi chữ thứ ba: UAA dừng, UAC Tyr, UAU Tyr."}
Chín từ cách UAG một chữ. Một trong số đó cũng là từ dừng. Tám từ kia gọi bảy amino acid khác nhau, và đó chính là bảy loại đã được tìm thấy.
:::

::: evidence ev:g2-07-seven-amino-acids (Từ nào kết thúc chuỗi?)
*Câu hỏi.* Ba chữ nào kết thúc chuỗi ở thể đột biến này?

*Phương pháp.* Những vi khuẩn có enzyme hoạt động được chọn ra từ thể đột biến. Enzyme của mỗi dòng được tinh sạch, và người ta tìm amino acid ở chỗ có lỗi [@garen1968].

*Đối chứng.* Có thể danh sách chỉ cho biết chỗ này của enzyme chịu được những amino acid nào. Vậy từ dừng UAG được đổi thành từ dừng kia, UAA, ở đúng chỗ ấy, và cuộc tìm kiếm được làm lại. Sáu trong bảy loại trở lại, còn tryptophan thì không. Chỗ ấy không đổi, nhưng từ đã đổi. Vậy danh sách phụ thuộc vào từ.

*Kết quả.* Với từ thứ nhất có bảy amino acid, kể cả tryptophan. Với từ thứ hai có sáu, không có tryptophan.

*Loại trừ.* Mọi từ trừ UAG. Trong bảng không có từ nào khác có đủ bảy loại này trong số láng giềng.

*Còn bỏ ngỏ.* Có còn từ dừng nào nữa không. Danh sách của UAA là một bài toán ở cuối chương.
:::

Các phage của Sydney Brenner và cộng sự dẫn đến cũng hai từ ấy theo một đường khác [@brenner1965]. Từ thứ ba, UGA, là chỗ trống cuối cùng của bảng. Hoá ra một thể đột biến của gene rII có nó, và năm 1967 nó được gọi tên là từ dừng thứ ba [@brenner1967].

::: definition def:g2-07-stop-codon (Codon dừng) {lean="none: a term of molecular biology"}
**Codon dừng** là codon dừng chuỗi. Trong mã chuẩn có ba codon như thế: UAA, UAG và UGA.
:::

Codon dừng không có amino acid nào, và trong mã chuẩn không RNA vận chuyển nào vừa với nó. Một protein gắn vào nó thay cho RNA vận chuyển và giải phóng chuỗi đã xong (Chương 8, Dịch mã). Trong phòng thí nghiệm người ta vẫn gọi UAG là *amber* (hổ phách) và UAA là *ochre* (đất son).

::: check chk:g2-07-one-from-uga
Những amino acid nào có thể thay vào chỗ một từ dừng, nếu UGA đổi một chữ? Lysine có xuất hiện không?
:::

## Chuỗi bắt đầu ở đâu?

Ribosome không bắt đầu ở base đầu tiên của thông điệp. Ở beta-globin, 50 base đứng trước từ đầu tiên. Vậy phải có gì đó nói: ở đây.

Gợi ý đầu tiên đến từ hoá học. Năm 1964 Kjeld Marcker và Frederick Sanger tìm thấy trong *E. coli* một RNA vận chuyển mang một thứ lạ. Nó mang methionine có một nhóm formyl (CHO) trên nhóm amino [@marcker1964]. Hãy xem điều đó dẫn tới đâu. Một amino acid nối vào chuỗi bằng nhóm amino của nó. Nếu nhóm này bị che, amino acid không thể đứng ở giữa chuỗi. Nó chỉ có thể đứng ở đầu. Hai năm sau người ta cho thấy protein của vi khuẩn đúng là bắt đầu bằng nó [@adams1966].

Những từ gọi nó là AUG và cả GUG [@crick1967]. Trong tế bào của chính bạn, amino acid đầu tiên là methionine không có nhóm formyl. Trong cả hai trường hợp, enzyme thường cắt nó đi về sau. Vì thế chuỗi beta-globin hoàn chỉnh có 146 amino acid, trong khi thông điệp có 147 từ trước chỗ dừng.

::: definition def:g2-07-start-codon (Codon mở đầu) {lean="none: a term of molecular biology"}
**Codon mở đầu** là codon đầu tiên được dịch của một thông điệp. Thường nhất đó là AUG.
:::

"Thường nhất" là thường đến mức nào? Trong danh sách gene của 69 nhiễm sắc thể và plasmid vi khuẩn, AUG chiếm 81,8 phần trăm, GUG 13,8 phần trăm và UUG 4,3 phần trăm [@hecht2017]. Tất cả các từ khác cộng lại chưa đến một phần mười của một phần trăm.

AUG có hai việc. Ở chỗ mở đầu nó nói "hãy bắt đầu bằng methionine". Bên trong gene nó nói "methionine". Codon dừng có thể nhận ra qua ba chữ của nó. Codon mở đầu thì không. Cái cho ribosome biết AUG nào là AUG đầu tiên chính là phần thông điệp *quanh* nó, và Chương 8 cho thấy bằng cách nào.

::: pitfall pit:g2-07-gug-start (GUG ở chỗ mở đầu không phải là valine)
Bạn dịch một gene của *E. coli* bắt đầu bằng GUG và viết Val là amino acid đầu tiên. Tế bào không đồng ý. Ở chỗ mở đầu, RNA vận chuyển đặc biệt mang methionine gắn vào, và nó chấp nhận GUG và UUG. Vậy amino acid đầu tiên là methionine. Một GUG ở phía sau mới là valine.
:::

## Văn bản ngẫu nhiên dừng sớm đến đâu?

Ba trong 64 từ là từ dừng. Giả sử bạn viết bốn base theo thứ tự ngẫu nhiên, base nào cũng thường gặp như nhau, rồi đọc từ chữ đầu tiên. Bạn sẽ đọc bao nhiêu từ cho đến chỗ dừng đầu tiên, tính cả từ dừng?

Gọi số trung bình là $m$. Bạn luôn đọc từ thứ nhất. Trong 3 trên 64 trường hợp nó là từ dừng, và bạn xong việc. Trong 61 trên 64 trường hợp thì không, và khi ấy bạn lại ở đúng chỗ lúc xuất phát, với trung bình $m$ từ trước mặt. Vậy
$$ m = 1 + \frac{61}{64}\, m. $$
Chuyển phần thứ hai sang trái: $\frac{3}{64}\,m = 1$, và vậy $m = 64/3 = 21.3$ từ. Tập F6 tìm ra cùng con số này bằng một chương trình viết văn bản ngẫu nhiên.

::: example ex:g2-07-how-far (Gene không phải là văn bản ngẫu nhiên)
Beta-globin có 147 từ trước chỗ dừng. Trong văn bản ngẫu nhiên điều đó có xác suất bao nhiêu?

*Bước 1. Một từ.* Nó không phải từ dừng với xác suất $61/64 = 0.953$.

*Bước 2. Cả 147 từ.* Nhân lên: $(61/64)^{147} = 0.00086$, chưa đến một phần nghìn.

*Bước 3. So sánh.* Với 20 từ, cùng quy tắc ấy cho $(61/64)^{20} = 0.38$. Một đoạn ngắn không có từ dừng là chuyện thường. Một đoạn dài thì hiếm.

Vậy một hàng dài các từ không có từ dừng là dấu hiệu cho thấy ở đó có một gene. Đó là dấu hiệu, không phải bằng chứng chắc chắn. Trong một hệ gene hàng triệu chữ, cả những chuyện hiếm cũng xảy ra, và trong DNA thật các base không có tỉ lệ bằng nhau.
:::
