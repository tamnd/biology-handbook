---
title: Một enzyme cắt ở sáu chữ
source: content/G2-molecular-biology/13-cutting-and-joining-dna/01-an-enzyme-that-cuts-at-six-letters.md
source_hash: "b3ad6dff"
translator: agent:g2-ch13
reviewed_by: ""
---

Đây là hai đĩa, mỗi đĩa phủ một thảm *Escherichia coli*. Trên đĩa thứ nhất mọc chủng C, trên đĩa thứ hai mọc chủng K-12. Bạn rót cùng một số phage lên cả hai. Đó là phage lambda, và chúng ra từ các tế bào của chủng C.

Trên đĩa thứ nhất hiện ra 5 000 đốm trong. Mỗi đốm là một chỗ mà một phage đã nhân lên và giết các tế bào chủ của nó. Trên đĩa thứ hai có *một* đốm [@murray2000]. Phage cũng đã tới được các tế bào K-12. Có cái gì đó trong K-12 đã chặn gần hết chúng.

## Kẻ lọt qua được

Lấy phage từ đốm duy nhất ấy, và lại rót chúng lên K-12. Bây giờ gần như tất cả đều nhân lên. Điều gì đã thay đổi? Ý đầu tiên của bạn có thể là đột biến: cứ 5 000 phage có một phage mang một gene đã đổi, và nó sống được trong K-12. Tập G1 đã dạy bạn nghĩ như vậy.

Ý này đưa ra một tiên đoán. Một đột biến được viết trong DNA, nên nó còn lại khi phage đi qua một tế bào chủ khác. Khoảng năm 1950, Salvador Luria và Mary Human, rồi Giuseppe Bertani và Jean Weigle, làm phép kiểm tra này với vài loại phage và tế bào chủ [@luriahuman1952; @bertaniweigle1953].

::: evidence ev:g2-13-host-mark (Một dấu do tế bào chủ ghi)
*Câu hỏi.* Phage lọt qua được có một gene đã đổi, hay nó mang một cái dấu từ tế bào chủ trước?

*Phương pháp.* Nuôi lambda trên K-12. Rồi cho nó nhân lên một vòng trong chủng C, và lại rót đời con lên K-12.

*Tiên đoán.* Một gene đã đổi thì còn mãi, và đời con nhân lên trong K-12. Một cái dấu của tế bào chủ thì mất đi khi đổi chủ, và đời con lại bị chặn.

*Đối chứng.* Cùng những phage ấy trên chủng C, chủng không chặn phage nào. Nó cho biết đã rót bao nhiêu phage sống.

*Kết quả.* Phage từ K-12 nhân lên tốt như nhau trong K-12 và trong C. Sau một vòng trong C, chỉ khoảng 1 trong 5 000 nhân lên được trong K-12 [@murray2000]. Và tất cả lại nhân lên được sau khi chúng đã đi qua K-12 một lần.

*Loại trừ.* Một đột biến. Một vòng nhân lên không thể đưa một gene đã đổi trở về như cũ ở gần như mọi con cháu.

*Còn bỏ ngỏ.* Cái dấu là gì, và cái gì chặn những phage không có dấu.
:::

Sự nhân lên của phage bị tế bào chủ *giới hạn*, và các enzyme của chương này có tên từ chữ đó. Năm 1962, Werner Arber và Daisy Dussoix ở Geneva tìm ra cái dấu nằm ở đâu. Nó nằm trên DNA của phage. Và khi DNA phage không có dấu đi vào tế bào, nó bị phân giải [@arberdussoix1962; @dussoixarber1962].

Cái dấu rất nhỏ. Nó là một nhóm methyl, một carbon với ba hydrogen, trên một base nằm trong một từ ngắn nhất định của DNA. Bạn đã biết hành động này ở Tập F3, là [[methylation|sự methyl hoá]]. Base vẫn bắt cặp như trước, nên bản chữ không đổi.

## Một cặp enzyme

Vậy tế bào cần hai dụng cụ. Một cái ghi dấu, và một cái cắt ở nơi thiếu dấu (@fig:g2-13-defence).

::: definition def:g2-13-restriction-enzyme (Enzyme cắt giới hạn) {lean="none: a term of molecular biology"}
Một **enzyme cắt giới hạn** là một [[enzyme]] của vi khuẩn nhận ra một trình tự ngắn trên DNA mạch kép và cắt cả hai mạch. Một enzyme bạn của cùng tế bào gắn một nhóm methyl vào một base trong trình tự này, và khi đó enzyme cắt giới hạn không cắt ở đấy. Trình tự ngắn ấy là *vị trí cắt* của enzyme.
:::

::: mechanism mech:g2-13-restriction (Một tế bào cắt DNA lạ và chừa DNA của mình như thế nào)
1. Mỗi vị trí cắt trong DNA của tế bào mang các nhóm methyl của nó. Sau khi sao chép, mạch cũ vẫn có dấu còn mạch mới thì không. Dấu trên một mạch đủ để ngăn việc cắt. Enzyme bạn sớm ghi dấu lên cả mạch mới.
2. Một phage bơm DNA của nó vào. Phage đã nhân lên trong một tế bào có enzyme khác, nên các vị trí cắt của nó không có dấu.
3. Enzyme cắt giới hạn cắt cả hai mạch ở một vị trí như thế. Các enzyme khác gặm các đoạn từ hai đầu, và cuộc xâm nhập kết thúc.

::: figure fig:g2-13-defence {fig=g2-13-defence width=1 alt="Một tế bào dài với hai cảnh. Bên trái, 1: một vòng DNA xám có những chấm nhỏ màu xanh, và cạnh nó một enzyme màu mận chưa cắt. Bên phải, 2: một phage rỗng đứng trên thành tế bào, và DNA màu cam của nó đã vào trong. DNA màu cam không có chấm nào, và ba enzyme màu mận đã cắt nó thành bốn đoạn, 3."}
Một enzyme và hai loại DNA. (1) DNA của tế bào có dấu. (2) DNA của một phage đi vào mà không có dấu. (3) Nó bị cắt. Đây là hình vẽ và không theo tỉ lệ.
:::
:::

Đây là một cuộc chạy đua. Thỉnh thoảng enzyme bạn tới được các vị trí cắt của một phage trước khi chúng bị cắt. Khi đó DNA có dấu, và mọi con cháu cũng có dấu. Đó là đốm duy nhất trên đĩa thứ hai.

## Sáu chữ, giống nhau trên cả hai mạch

Enzyme của K-12 thuộc loại gọi là loại I. Nó nhận ra vị trí của mình nhưng cắt ở rất xa đó, không ở chỗ nào cố định. Muốn lấy một gene ra thì loại này ít có ích. Loại có ích được tìm thấy năm 1970. Hamilton Smith và Kent Wilcox ở Baltimore tinh sạch được từ *Haemophilus influenzae* một enzyme cắt DNA lạ và để yên DNA của chính tế bào nó [@smithwilcox1970]. Sau đó Thomas Kelly và Smith đọc các chữ ở chỗ cắt [@kellysmith1970]. Enzyme này cắt *bên trong* vị trí của nó, và luôn ở cùng một liên kết. Những enzyme như thế thuộc loại II, và từ đây chúng ta chỉ nói về chúng.

Enzyme được biết đến nhiều nhất là EcoRI, do Robert Yoshimori, một sinh viên trong phòng thí nghiệm của Boyer, tinh sạch [@loenen2014]. Cái tên nói lên nguồn gốc: *E. coli*, chủng R, enzyme số một. Vị trí cắt của nó là

5'-GAATTC-3'

3'-CTTAAG-5'

Hãy đọc mạch trên từ đầu 5' của nó: GAATTC. Bây giờ đọc mạch dưới từ đầu 5' *của nó*, tức là từ bên phải: lại là GAATTC. Vị trí cắt giống nhau trên cả hai mạch. Một trình tự đọc giống nhau trên cả hai mạch, mỗi mạch từ 5' đến 3', gọi là một *trình tự đối xứng* (palindrome).

Bạn thấy lí do trong hình dạng của enzyme (@fig:g2-13-ecori-on-dna). EcoRI gồm hai chuỗi như nhau giữ lấy nhau. Xoay cặp này nửa vòng, trông nó vẫn thế. DNA mang trình tự đối xứng cũng trông vẫn thế sau nửa vòng ấy. Vậy mỗi nửa của enzyme gặp cùng những chữ ấy và cắt cùng một liên kết, mỗi nửa trên một mạch.

::: figure fig:g2-13-ecori-on-dna {fig=g2-13-ecori-on-dna width=1 alt="Bên trái, một protein gồm hai chuỗi cuộn như nhau, một màu mận đậm và một màu mận nhạt, ôm như một cái kẹp quanh một chuỗi xoắn kép ngắn có hai sắc xám xanh. Chuỗi xoắn nằm ngang trang. Hai chấm đỏ đánh dấu chỗ cắt, mỗi mạch một chấm. Một thanh chỉ 2 nanomet. Bên phải, vị trí cắt bằng chữ: G A A T T C ở trên và C T T A A G ở dưới, với một đường cắt đỏ sau chữ G của mỗi mạch."}
EcoRI trên DNA của nó, vẽ từ toạ độ đo được [@pdb1ckq]. Một chuỗi đậm và một chuỗi nhạt. Hai chấm đỏ là hai liên kết mà enzyme cắt. Bên phải, cùng các chỗ cắt ấy bằng chữ.
:::

Làm sao enzyme phân biệt vị trí của nó với một chỗ sai? Nó dò các cạnh của base trong rãnh. Cấu trúc chi tiết đầu tiên cho thấy mười hai [[hydrogen-bond|liên kết hydrogen]] giữa protein và các base, hai cho mỗi cặp trong sáu cặp [@mcclarin1986]. Đổi một cặp, và mất ít nhất một trong các liên kết ấy. Enzyme không uốn được DNA vào đúng chỗ để cắt, và nó trượt đi tiếp. Cái mà nó cắt là khung của mạch, một [[phosphodiester-bond|liên kết phosphodiester]].

::: check chk:g2-13-palindromes
Những trình tự nào ở đây là đối xứng: GGATCC, GATTAC, AAGCTT, GGAACC? Hãy viết mạch kia của mỗi trình tự từ đầu 5' của nó.
:::

## Một vị trí cắt xuất hiện bao lâu một lần?

Giả sử mỗi chữ của một DNA được rút ngẫu nhiên, mỗi base có một cơ may trong bốn. Khi đó một chỗ cho trước bắt đầu chữ GAATTC với xác suất

$$\left(\frac{1}{4}\right)^{6} = \frac{1}{4096}.$$

Vậy bạn chờ đợi một vị trí cắt trong khoảng 4 100 chữ.

::: example ex:g2-13-sites-in-lambda (Các vị trí cắt trong một phage thật)
DNA của lambda có 48 502 cặp base [@sanger1982]. Với một enzyme sáu chữ, bạn chờ đợi $48502/4096 = 11.8$ vị trí. Chúng tôi đã đếm trong trình tự [@enalambda]. EcoRI có 5 vị trí, HindIII có 6, và BamHI có 5. Enzyme PstI, từ một loài khác, có 28.

Công thức cho đúng cỡ nhưng không cho đúng con số. DNA không phải một hàng chữ rút ngẫu nhiên. Mô hình ngẫu nhiên cho biết nên chờ đợi điều gì *trước khi* bạn nhìn, và một khoảng cách lớn giữa nó và số đếm là một câu hỏi. Có phải chọn lọc đã lấy bớt vị trí cắt ở những phage hay gặp enzyme ấy? Hai hay ba enzyme thì chưa trả lời được.
:::

Bây giờ trở lại tiên đoán thứ nhất của bạn. Với 4,6 triệu chữ, công thức cho khoảng 1 100 vị trí. Một vi khuẩn có enzyme cắt chúng chỉ sống được vì mỗi vị trí đều có dấu. Hãy làm lại lập luận này một lần nữa cho một thể đột biến:

::: check chk:g2-13-lost-partner
Một tế bào của chủng có EcoRI mất gene của enzyme bạn và giữ gene của enzyme cắt. Điều gì xảy ra trong các thế hệ sau đó? Còn nếu nó mất gene kia và giữ enzyme bạn thì sao?
:::

Những cặp như thế rất phổ biến. Tới năm 2013, cơ sở dữ liệu REBASE đã liệt kê hơn 19 000 enzyme có lẽ là enzyme cắt giới hạn, và hơn 300 enzyme loại II được bán [@loenen2014]. Trong 2 145 hệ gene đã giải trình tự của vi khuẩn và vi khuẩn cổ, cứ một trăm thì 53 có một hệ thống loại I [@loenen2014b]. Tất cả các enzyme này đứng giữa vi khuẩn và DNA lạ. Không cái nào ra đời vì chúng ta.
