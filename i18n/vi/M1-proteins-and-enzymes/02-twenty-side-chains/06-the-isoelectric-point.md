---
title: Điểm đẳng điện
source: content/M1-proteins-and-enzymes/02-twenty-side-chains/06-the-isoelectric-point.md
source_hash: "de8127ba"
translator: agent:m1-ch02
reviewed_by: ""
---

Hãy rót một ít sữa lạnh vào cốc trong và thêm nước chanh, mỗi lần vài giọt. Lúc đầu không có gì xảy ra. Rồi, chỉ trong vài giọt, sữa trở nên lợn cợn. Những bông trắng, tức sữa đông, tụ lại và chìm xuống, phía trên là một thứ nước loãng hơi vàng, tức nước sữa. Nước chanh đã làm gì?

Sữa trắng vì nó đầy những quả cầu protein nhỏ, các micelle casein. Trong sữa tươi chúng trôi nổi nhiều ngày mà không vón lại. Sữa tươi có pH gần 6,6. Casein tách ra khỏi sữa khi pH đã giảm xuống khoảng 4,6 [@nziccasein].

## Nơi cộng và trừ bằng nhau

Ở mục trước, điện tích tổng của một peptide giảm từ dương xuống âm khi pH tăng. Trên đường đi nó phải qua số không. @fig:m1-02-charge-curve cho thấy cả đường cong của ADHK, vẽ bằng công thức chính xác.

::: definition def:m1-02-isoelectric-point (Điểm đẳng điện) {lean="none: a term of chemistry; the existence of one crossing follows from an exercise of the chapter"}
**Điểm đẳng điện** của một phân tử, viết là pI, là pH mà ở đó điện tích tổng trung bình của nó bằng không.
:::

Glycine đã làm điều này ở Tập F3. Hai giá trị pKa của nó là 2,34 và 9,60, và pI của nó là điểm chính giữa, 5,97.

::: figure fig:m1-02-charge-curve {fig=m1-02-charge-curve width=1 alt="Đồ thị điện tích tổng từ trừ 3 đến cộng 4 theo pH từ 0 đến 14 của peptide A D H K. Đường cong bắt đầu gần cộng 3 và giảm theo từng bậc gần 3,7, 6,5, 8,0 và 10,4, được đánh dấu bằng các đường nét đứt, xuống trừ 2. Một chấm đánh dấu chỗ đường cong cắt đường số không ở pH 7,25, điểm đẳng điện."}
Điện tích tổng của peptide ADHK theo pH, tính bằng công thức của chương này. Nó đi qua số không ở một pH duy nhất, điểm đẳng điện.
:::

Cách đếm bằng số nguyên cho biết điện tích đi qua số không ở giữa hai bậc nào.

::: example ex:m1-02-pi-of-adhk (Điểm đẳng điện của ADHK)
Hãy xếp các giá trị pKa theo thứ tự: 3,7 hai lần, 6,5, 8,0, 10,4. Bắt đầu trong acid mạnh với $+3$ rồi đi lên. Sau hai nhóm có 3,7, điện tích tổng là $+1$. Sau 6,5 nó là 0. Sau 8,0 nó là $-1$.

Vậy dạng có điện tích tổng 0 sống giữa 6,5 và 8,0. Ở chính giữa, hai nhóm nằm hai bên nó cân bằng nhau, như ở glycine:
$$ \mathrm{pI} = \frac{6.5 + 8.0}{2} = 7.25. $$
Hãy kiểm tra bằng công thức chính xác. Ở pH 7,25, đầu amino cho $+0.849$, histidine $+0.151$, lysine $+0.999$, và hai nhóm acid mỗi nhóm $-1.000$. Tổng là $-0.001$, bằng không trong giới hạn làm tròn.
:::

::: simulation sim:m1-02-titrate (Điện tích của một peptide theo pH) {sim=titrate}
Chương trình `titrate` cộng điện tích của mọi nhóm trong một peptide ở từng pH, với một pKa cho mỗi nhóm [@thurlkill2006; @fitch2015]. Nó tìm pH mà ở đó điện tích trung bình bằng không, tức điểm đẳng điện. Nó ghi các đường cong vào `sims/M1/titrate/out/`. Với glycine, có hai pKa là 2,34 và 9,60, điểm ấy là 5,97, trung bình của hai số. Peptide mặc định là angiotensin II, một hormone gồm tám gốc amino acid làm tăng huyết áp. Điểm đẳng điện của nó là 7,27. Điện tích trung bình của nó là $+2.96$ ở pH 2, $-0.08$ ở pH 7,4 và $-2.01$ ở pH 12.

*Điều nó bỏ qua.* Mỗi nhóm giữ nguyên pKa của mình. Trong phân tử thật, các điện tích tác động lên nhau, và một nhóm nằm trong protein đã gấp có thể có pKa lệch vài đơn vị so với bảng. Điện tích trung bình bằng không không có nghĩa là phân tử nào cũng không mang điện: ở mỗi thời điểm, một số phân tử có $+1$ và một số có $-1$.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./M1/titrate -sequence DRVYIAPF`. Bây giờ alanine đứng ở chỗ của histidine, và điểm đẳng điện giảm xuống 5,98. Sau đó hãy chạy với `-sequence KKKK`, bốn lysine. Trước khi xem kết quả, hãy nói điểm ấy phải nằm ở phía nào của pH 7.
:::

Quy tắc điểm giữa dùng được khi các giá trị pKa khác nằm xa, như ở đây. Một protein có năm mươi nhóm cần tổng đầy đủ, và máy tính làm việc đó bằng cách thử hết pH này đến pH khác.

Ở pI, peptide có hết điện tích không? Không. Lysine mang điện dương, aspartate và đầu carboxyl mang điện âm. Các điện tích vẫn ở đó, và chúng cân bằng nhau.

## Vì sao sữa vón cục

Ở pH cao hơn pI nhiều, mỗi phân tử mang điện âm, và mọi hàng xóm của nó cũng vậy. Các điện tích cùng dấu đẩy nhau ra. Vì vậy hai phân tử rời xa nhau trước khi kịp chạm.

Khi pH giảm về phía pI, điện tích tổng nhỏ lại, và lực đẩy cũng nhỏ theo. Giờ đây hai phân tử gặp nhau có thể chạm vào nhau. Khi ấy đến lượt các lực tầm ngắn: một mảng kị nước gặp một mảng kị nước, một dấu cộng trên phân tử này gặp một dấu trừ trên phân tử kia. Các phân tử dính lại, thêm nhiều phân tử nữa kéo đến, và một bông kết tủa lớn dần. Vì vậy phần lớn protein kém tan nhất ở gần điểm đẳng điện của chúng [@pace2009b].

Ở pH thấp hơn pI, các phân tử lại mang điện tích tổng, lần này là dương. Chúng lại đẩy nhau như trước. Khi có đủ acid, nhiều protein tan trở lại vào dung dịch. Đây là câu trả lời cho tiên đoán thứ hai: các cục không nhất thiết còn mãi. Trong nhà bếp, nước chanh không đưa bạn đi xa đến thế. Phòng thí nghiệm có acid mạnh hơn thì tới được đó.

Với casein, một chiếc máy có thể theo dõi các quả cầu trôi trong điện trường. Trong điều kiện giống như sữa, chúng có thế bề mặt khoảng \qty{-20}{mV}. Ở pH 5 thế ấy là \qty{-6.0}{mV}, và ở pH 2 đến 3 là \qty{9.7}{mV}. Đường cong cắt số không ở pH 4,7 [@casanova2017]. Bạn có thể tính điều này từ trình tự không? Với casein alpha-S1, một chuỗi 199 gốc trong sữa bò [@uniprotcasa1], công thức của ta cho pI gần 4,8. Nhưng mô hình bỏ qua các nhóm phosphate trên serine của nó, calcium trong các quả cầu và những casein khác. Vì vậy sự trùng khớp đẹp này có phần may mắn.

## Làm sao ta biết? Lòng trắng trứng đổi phía

Vào những năm 1890 chưa ai thấy trình tự của một protein, và từ pH chưa tồn tại. William Bate Hardy ở Cambridge có lòng trắng trứng, acid, kiềm và một bộ pin [@hardy1899]. @fig:m1-02-hardy cho thấy thí nghiệm đã giải quyết vấn đề.

::: evidence ev:m1-02-hardy (Một protein có đổi dấu điện tích của nó không?)
*Câu hỏi.* Các hạt protein mang điện tích của riêng chúng, hay lấy nó từ acid hoặc kiềm quanh mình?

*Phương pháp.* Hardy trộn lòng trắng một quả trứng với lượng nước cất gấp chín lần thể tích của nó, lọc, đun sôi rồi rửa sạch muối. Cách làm ấy để lại một chất lỏng đục đầy những hạt nhỏ. Hardy cho dòng điện chạy qua và quan sát các hạt đi về phía nào. Trong thí nghiệm thứ hai, những cục protein đã rửa được đặt ở chỗ cong của một ống hình chữ U, mỗi nhánh có một điện cực, với 100 vôn trên \qty{10}{cm} [@hardy1900].

*Đối chứng.* Cùng cái ống ấy, cùng những cục ấy và cùng điện áp, không có acid và không có kiềm. Trong 48 giờ không có gì di chuyển.

*Kết quả.* Với một vết kiềm, các hạt đi về cực dương, vậy chúng mang điện âm. Với một vết acid, chúng đi về cực âm, vậy chúng mang điện dương. Trong ống chữ U, một lượng nhỏ nhất acetic acid hoặc xút ăn da cũng đủ làm các cục rời ra. Trong 20 giờ chúng dâng lên ở nhánh này hoặc nhánh kia, gần tới tận miếng kim loại.

*Loại trừ.* Ý kiến rằng protein có một điện tích cố định mang một dấu. Cùng những hạt ấy đã đi theo cả hai chiều. Nó cũng loại trừ khả năng dòng điện cuốn theo bất cứ thứ gì đang trôi, vì khi không có acid hay kiềm thì không có gì di chuyển.

*Còn bỏ ngỏ.* Hardy không thể nói những nguyên tử nào mang điện tích. Hardy thấy rằng các hạt vón lại ở chỗ chúng và nước, theo chính từ được dùng khi đó, là "iso-electric".
:::

::: figure fig:m1-02-hardy {fig=m1-02-hardy width=1 alt="Ba ống hình chữ U đặt cạnh nhau, mỗi ống có cực âm ở nhánh trái và cực dương ở nhánh phải. Phần a, một vết acid: đám mây hạt đã dâng lên ở nhánh trái, và hạt vẽ bên dưới có phần lớn là dấu cộng. Phần b, không thêm gì: đám mây nằm ở chỗ cong, và hạt có số dấu cộng bằng số dấu trừ. Phần c, một vết kiềm: đám mây đã dâng lên ở nhánh phải, và hạt có phần lớn là dấu trừ."}
Thí nghiệm của Hardy với lòng trắng trứng đã rửa trong ống hình chữ U. (a) Có một vết acid. (b) Không thêm gì. (c) Có một vết kiềm. Những vòng tròn nhỏ bên dưới cho thấy điện tích tổng của một hạt. Hình không theo tỉ lệ, và số dấu là số bịa ra.
:::

::: principle prin:m1-02-sequence-and-ph (Điện tích tổng thuộc về protein và về nước của nó) {scope="proteins and peptides in water, without other molecules bound to them; the salt and the temperature shift the values a little" evidence=ev:m1-02-hardy}
Điện tích tổng của một protein do hai điều quyết định: chuỗi của nó mang những nhóm nào, và pH của nước quanh nó. Nó dương ở pH thấp hơn điểm đẳng điện, trung bình bằng không tại điểm này, và âm ở pH cao hơn.
:::

Vậy "một protein dương" là cách nói gọn của "một protein mang điện dương ở pH này". Lysozyme có pI gần 11 (công thức của chương này cho 10,8), và nó mang điện dương ở hầu như mọi nơi có sự sống. Casein có pI dưới 5 và mang điện âm trong sữa.

Khác nhau về điện tích cũng là một cái tay nắm. Hai protein có pI khác nhau có thể được tách ra ở một pH nằm giữa hai giá trị ấy, vì ở đó một cái dương và cái kia âm. Chương 3, Đọc một trình tự, dùng điều này để làm sạch một protein. Trong một bản gel có pH thay đổi dần, mỗi protein chạy cho đến khi tới pI của mình rồi dừng (Tập F7).

## Hãy thử: giọt nào làm sữa đông?

::: lab lab:m1-02-milk-and-acid (Giọt nào làm sữa đông?) {kind=home kit=kitchen hazard=1 minutes=40 days=1 replicates=3 people=none control="cùng loại sữa với cùng số giọt nước"}
Bạn cần sữa tách béo lấy từ tủ lạnh, nước chanh, giấm trong, nước, chín cốc thuỷ tinh nhỏ trong suốt, một thìa canh, một ống hút hoặc ống nhỏ giọt, và một cây bút.

Trước hết hãy viết một tiên đoán: thay đổi sẽ đến từng bước, hay xảy ra cùng một lúc?

1. Cho ba thìa canh sữa lạnh vào mỗi cốc. Đánh dấu ba cốc L, ba cốc V và ba cốc W.
2. Thêm nước chanh vào cốc L thứ nhất, mỗi lần năm giọt. Sau mỗi lần hãy khuấy nhẹ, đợi nửa phút và nhìn lớp sữa bám trên thành cốc. Ghi lại số giọt khi bạn thấy hạt lợn cợn lần đầu.
3. Làm như vậy với giấm trong cốc V thứ nhất. Cho vào cốc W thứ nhất số giọt nước bằng số lớn hơn trong hai số ấy.
4. Lặp lại với các cốc khác. Đổi thứ tự, để chanh không phải lúc nào cũng làm trước.
5. Để mọi cốc đứng yên mười phút. Rồi so sánh chúng.

Lập một bảng với ba con số của chanh và ba con số của giấm. Tính trung bình và độ phân tán của mỗi loại. Các cốc nước cho biết việc khuấy và pha loãng có làm sữa đông khi không có acid hay không.

*Báo cáo gì.* Các con số, và vẻ ngoài của lớp sữa trước và sau thay đổi. Nêu một lí do vì sao chanh và giấm không nhất thiết cần cùng số giọt. Nếu bạn có giấy đo pH, hãy thử nước sữa và so với 4,6.

::: safety
Nước chanh và giấm làm xót mắt và chỗ da bị xước, vì vậy hãy rửa bằng nước nếu chúng dính vào. Không dùng acid nào khác, và không bao giờ trộn acid trong bếp với chất tẩy rửa. Không ai ăn hay uống bất cứ thứ gì từ bài thực hành này. Đổ nước sữa xuống bồn rửa cùng với nước, bỏ sữa đông vào rác nhà bếp, rồi rửa cốc và rửa tay.
:::
:::

::: check chk:m1-02-find-the-pi
Một peptide có các giá trị pKa 3,7 và 4,3 ở hai nhóm acid và 8,0 ở đầu amino. pI của nó là bao nhiêu? Dạng trung hoà sống giữa hai con số nào?
:::

::: check chk:m1-02-which-pole
Lysozyme có pI gần 11 và casein alpha-S1 có pI gần 5. Cả hai nằm giữa một bản gel ở pH 8. Mỗi protein đi về cực nào?
:::
