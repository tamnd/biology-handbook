---
title: Bộ nối mà Crick chờ đợi
source: content/G2-molecular-biology/08-translation/01-an-adaptor-that-crick-expected.md
source_hash: "daca2647"
translator: agent:g2-ch08
reviewed_by: ""
---

Nickel Raney là một thứ bột xám. Các nhà hoá học giữ nó dưới nước, vì nó có thể bốc cháy khi khô đi trong không khí. Nó làm tốt một việc: kéo lưu huỳnh ra khỏi các phân tử hữu cơ và đặt hydrogen vào chỗ đó. Năm 1962, sáu người lắc thứ bột này nửa giờ với một RNA nhỏ có một amino acid ở đầu. Rồi họ hỏi một ribosome xem nó nghĩ gì về kết quả. Mục này nói về câu trả lời.

## Hai bảng chữ cái không chạm nhau

Một [[codon]] là ba base liền nhau. Một [[amino-acid]] có một mạch bên. Làm sao cái này tìm ra cái kia?

Lời đoán đầu tiên của nhiều người là một cái khuôn. Có lẽ các base của mRNA làm thành hai mươi kiểu hốc, và mỗi mạch bên rơi vào hốc của mình. Francis Crick không tin điều đó. Một hàng base bày ra những chỗ cho [[hydrogen-bond|liên kết hydrogen]], suốt dọc mép của nó. Hốc nào bằng base có thể giữ isoleucine mà từ chối valine, khi hai chất chỉ khác nhau một nhóm $\mathrm{CH_2}$?

Vì vậy Crick lật ngược câu hỏi. Nếu amino acid không vừa với codon, phải có một thứ đứng giữa chúng. Ông đề nghị một *bộ nối* (adaptor): một phân tử nhỏ mang một amino acid ở chỗ này và gặp codon ở chỗ khác. Nó sẽ gặp codon bằng ba base của chính nó, nên nó phải chứa RNA. Sẽ có ít nhất hai mươi bộ nối, và hai mươi enzyme, mỗi enzyme nối một amino acid vào bộ nối của nó [@crick1958].

Bạn dùng một thứ như thế khi đi xa mà phích cắm của cây đèn không vừa ổ điện trên tường. Bạn không đổi cây đèn, cũng không đổi bức tường. Bạn đặt giữa chúng một mẩu nhỏ vừa với cả hai.

Crick nghĩ ra điều này từ ghế bành. Ở Boston, Mahlon Hoagland, Paul Zamecnik và các cộng sự tìm thấy chính vật ấy trong ống. Họ cho amino acid phóng xạ vào dịch chiết gan chuột cống. Trước khi nhãn đi vào protein, nó nằm trên một RNA nhỏ trong phần trong của dịch chiết, được giữ bằng một liên kết cộng hoá trị [@hoagland1958]. Ngày nay nó được gọi là RNA vận chuyển, và mục sau sẽ nhìn vào hình dạng của nó.

## Cái gì được đọc, bộ nối hay hàng nó mang?

Hãy nghĩ đến ribosome vào lúc RNA vận chuyển mang cysteine đến codon UGU. Ở đó có thể có hai thứ được kiểm tra.

- *Hàng được đọc.* Ribosome, hoặc codon, cảm nhận mạch bên của cysteine.
- *Bộ nối được đọc.* Chỉ RNA là đáng kể. Ribosome nhận bất cứ thứ gì treo trên đó.

Trong một tế bào bình thường bạn không phân biệt được. Cysteine luôn treo trên RNA cho cysteine, nên hai ý tưởng tiên đoán cùng một protein. Bạn cần một bộ nối mang sai hàng. Và ở đây thứ bột kia giúp được. Mạch bên của cysteine là $\mathrm{CH_2SH}$. Lấy lưu huỳnh đi, nó thành $\mathrm{CH_3}$. Đó là mạch bên của alanine. Phần còn lại của phân tử không đổi, và nó vẫn treo trên RNA cho cysteine (@fig:g2-08-alanine-swap).

::: figure fig:g2-08-alanine-swap {fig=g2-08-alanine-swap width=1 alt="Ở trên, ba hình vẽ trong một hàng. Một RNA vận chuyển cho cysteine mang cysteine có nhóm SH. Nickel lấy lưu huỳnh đi. Bây giờ chính RNA vận chuyển ấy mang alanine có nhóm CH3, và nó bắt cặp với codon UGU. Ở dưới, từng cặp thanh cho biết số đếm trong protein mới khi không có và khi có mRNA gồm U và G. Cysteine trên RNA của nó: 162 và 508. Alanine trên RNA của nó: 158 và 169. Alanine trên RNA cho cysteine: 67 và 527."}
Cuộc tráo đổi năm 1962 và kết quả của nó. Các thanh là số đếm ở Bảng 2 của bài báo [@chapeville1962]. Cặp thứ ba cư xử như cặp thứ nhất, không như cặp thứ hai.
:::

Bây giờ hai ý tưởng tách nhau ra. mRNA được làm từ U và G theo thứ tự ngẫu nhiên. Nó có UGU, một codon của cysteine. Nó không có codon nào của alanine, vì chúng đều bắt đầu bằng GC. Nếu hàng được đọc, alanine trên sai RNA sẽ không tìm được chỗ nào. Nếu bộ nối được đọc, nó sẽ đi vào như cysteine.

::: evidence ev:g2-08-alanine-swap (Ribosome đọc amino acid hay đọc RNA của nó?)
*Câu hỏi.* Khi một amino acid trên RNA vận chuyển đến ribosome, mạch bên của chính nó có giúp chọn chỗ không?

*Phương pháp.* François Chapeville, Fritz Lipmann, Günter von Ehrenstein, Bernard Weisblum, William Ray và Seymour Benzer nạp cysteine phóng xạ cho RNA vận chuyển của *E. coli*. Họ lắc nó với nickel Raney, và một phần cysteine biến thành alanine. Họ cho nó vào dịch chiết *E. coli* có ribosome và có một mRNA gồm U và G, rồi đếm nhãn trong protein mới [@chapeville1962].

*Đối chứng.* Có thể nickel làm hỏng RNA đến mức nó đi vào bất cứ đâu. Vì vậy họ xử lí RNA mang phenylalanine theo cùng cách và thử nó với một mRNA toàn U. Nó làm việc tốt như trước: 782 số đếm, so với 775 khi không có nickel. Và khi không có mRNA, nó không cho nhiều hơn trước, 111 so với 108. Đối chứng thứ hai là alanine trên RNA của chính nó. mRNA gồm U và G không gọi nó: 169 số đếm khi có mRNA, 158 khi không có.

*Kết quả.* RNA đã xử lí đáp lại mRNA, 527 số đếm so với 67. Rồi họ tháo protein mới ra. RNA đưa vào có 65 phần nhãn là alanine cho mỗi 35 phần là cysteine. Trong protein có 67 phần cho mỗi 33 phần.

*Loại trừ.* Ý tưởng rằng ribosome hoặc codon kiểm tra mạch bên. Một ribosome làm như vậy sẽ lấy cysteine và để alanine lại.

*Còn bỏ ngỏ.* Chuỗi được làm trên một mRNA nhân tạo trong dịch chiết. Với một protein thật thì có như vậy không?
:::

::: example ex:g2-08-label-in-protein (Ribosome có hơi thích cysteine hơn không?)
RNA đã xử lí có 3 500 số đếm là cysteine và 6 500 là alanine. Trong protein, bài báo tìm được 990 số đếm của cysteine và 2 020 của alanine. Ribosome có lựa chọn không?

Phần của alanine lúc trước: $6500/(3500+6500) = 0.650$.

Phần của alanine lúc sau: $2020/(990+2020) = 0.671$.

Hai phần khác nhau 2 phần trăm, và alanine có phần lớn hơn. Không có dấu hiệu nào cho thấy ribosome giữ hàng sai lại.
:::

Câu hỏi bỏ ngỏ được giải quyết trong vòng một năm. Von Ehrenstein, Weisblum và Benzer cho RNA đã tráo vào một dịch chiết làm ra haemoglobin thật của thỏ. Alanine xuất hiện trong một đoạn của chuỗi, ở chỗ của cysteine [@ehrenstein1963].

::: principle prin:g2-08-adaptor (Bộ nối được đọc) {scope="Hai mươi amino acid thông thường trên ribosome của mọi loại tế bào. Một amino acid lạ đi vào tốt đến đâu còn tuỳ hình dạng của nó." evidence=ev:g2-08-alanine-swap lean="none: a statement about molecules, found by experiment"}
Ribosome đặt một amino acid theo ba base của RNA mang nó. Nó không kiểm tra xem amino acid trên RNA ấy có đúng không.
:::

Hãy dừng ở đây một lát, vì điều này có giá của nó. Nếu một amino acid sai đã nằm trên RNA, về sau không có gì sửa lại được. Vậy mã di truyền không được giữ trong ribosome. Nó được giữ ở nơi RNA nhận hàng. Kẻ làm việc nạp hàng phải biết cả hai bảng chữ cái.

::: check chk:g2-08-valine-on-phe
Một nhà hoá học đặt valine lên RNA vận chuyển cho phenylalanine và cho nó vào một dịch chiết có mRNA toàn U. Chuỗi nào được làm ra? Chuỗi nào được làm ra nếu ribosome đọc hàng?
:::
