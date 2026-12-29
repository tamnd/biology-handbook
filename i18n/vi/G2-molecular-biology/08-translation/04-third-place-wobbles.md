---
title: Vị trí thứ ba linh hoạt
source: content/G2-molecular-biology/08-translation/04-third-place-wobbles.md
source_hash: "3df9f645"
translator: agent:g2-ch08
reviewed_by: ""
---

Hãy nhìn tRNA alanine mà nhóm của Holley đã đọc. Anticodon của nó là IGC. Trong bảng chữ cái bạn biết không có chữ I. Nó là *inosine*, một chữ A có nhóm $\mathrm{NH_2}$ bị thay bằng oxygen sau khi RNA được làm ra. Và một tRNA này đọc ba codon của alanine: GCU, GCC và GCA. Làm sao một chữ bắt cặp được với U, với C và với A?

## Hai chỗ giữ chặt, một chỗ có khoảng hở

Năm 1966, Francis Crick nhìn bảng mã và những chuyện lạ như thế cùng một lúc [@crick1966]. Trong bảng, hai chữ đầu của codon làm phần lớn công việc. Với alanine đó là GC, và chữ thứ ba nào cũng được. Ở chỗ hai codon chung một nghĩa, như UUU và UUC, chữ thứ ba là U và C, hoặc A và G. Crick dựng mô hình bằng dây thép và hỏi điều gì xảy ra nếu cặp ở vị trí thứ ba xê dịch được một chút.

Hai trong những cặp mà ông thấy có thể có nằm ở @fig:g2-08-wobble-pairs. Trong cặp thông thường của G với C, hai base nằm cạnh nhau với ba liên kết hydrogen. Hãy trượt pyrimidine một chút sang một bên, và G với U tạo hai liên kết hydrogen. Bộ khung hầu như không nhúc nhích.

::: figure fig:g2-08-wobble-pairs {fig=g2-08-wobble-pairs width=1 alt="Bên trái: hai cặp base đo được trong cùng một tRNA. Cặp thông thường G3 với C70 có ba liên kết hydrogen. Cặp G4 với U69 có hai, và U đã trượt sang bên. Khoảng cách giữa các đường là 1,07 và 1,05 nanômét. Bên phải: một bảng năm hàng. Chữ thứ nhất của anticodon và những chữ thứ ba của codon mà nó đọc: C đọc G. A đọc U. U đọc A và G. G đọc U và C. Inosine đọc U, C và A."}
Trái: một cặp thông thường và một cặp linh hoạt, theo mục 1EHZ [@shi2000]. Các đường đứt là liên kết hydrogen. Phải: các quy tắc năm 1966 của Crick [@crick1966].
:::

::: definition def:g2-08-wobble (Bắt cặp linh hoạt) {lean="none: a rule for contacts between bases"}
**Bắt cặp linh hoạt** (wobble) là sự bắt cặp lỏng hơn giữa base thứ nhất của anticodon và base thứ ba của codon. Ở đó G bắt cặp được với U cũng như với C, U với G cũng như với A, và inosine với U, C hoặc A.
:::

Hãy nói một hơi, có ghi các đầu: base ở đầu 5' của anticodon nằm trên base ở đầu 3' của codon, và đó là chỗ cặp có thể lỏng. Hai cặp kia phải là cặp thông thường. Ribosome giữ chặt hai cặp ấy giữa những phần RNA của chính nó, và để cho cặp thứ ba rộng chỗ hơn [@ogle2001].

::: example ex:g2-08-gaa-reads (tRNA cho phenylalanine của nấm men đọc những codon nào?)
Anticodon của nó là 5'-GAA-3'. Hãy tìm các codon của nó.

Base cuối của anticodon, A, bắt cặp với base đầu của codon: U. Base giữa, A, bắt cặp với U. Base thứ nhất là G, nên base thứ ba của codon có thể là C hoặc U.

Các codon là 5'-UUC-3' và 5'-UUU-3'. Cả hai đều nghĩa là phenylalanine. Một tRNA là đủ cho hai codon.
:::

## Ít nhất bao nhiêu tRNA thì đủ?

Có 61 codon cho amino acid. Nếu codon nào cũng cần tRNA riêng, tế bào sẽ cần 61 loại. Nếu mỗi amino acid chỉ cần một tRNA, nó sẽ cần 20. Các quy tắc của Crick cho một số ở giữa.

::: proposition prop:g2-08-thirty-one (Ba mươi mốt anticodon) {lean="none: the count rests on rules of pairing that chemistry gives; the counting is done by hand in the text"}
Giả sử các quy tắc của Crick đúng và không tRNA nào được đọc codon của một amino acid khác hay một codon dừng. Khi đó một tế bào dùng mã chuẩn cần ít nhất 31 tRNA khác nhau để đọc 61 codon của nó, và 31 là đủ.
:::

::: proof
Hai base cuối của anticodon ấn định hai base đầu của các codon của nó. Vậy một tRNA chỉ đọc những codon có chung hai chữ đầu, và ta đếm riêng được từng nhóm như thế.

*Tám nhóm bốn codon có một nghĩa* (alanine là một trong số đó). Không base thứ nhất nào đọc được bốn chữ, nên một tRNA là chưa đủ. Hai thì đủ: một có G cho U và C, một có U cho A và G. Vậy là $8 \times 2 = 16$.

*Mười hai nhóm hai codon.* Bảy nhóm kết thúc bằng U hoặc C: phenylalanine, tyrosine, histidine, asparagine, aspartic acid, cysteine và một phần của serine. Một tRNA có G đọc cả hai. Năm nhóm kết thúc bằng A hoặc G: glutamine, lysine, glutamic acid, một phần của leucine và một phần của arginine. Một tRNA có U đọc cả hai. Vậy là 12.

*Còn lại ba nhóm.* Isoleucine có AUU, AUC và AUA, và một tRNA có inosine đọc cả ba. Methionine chỉ có AUG, và tryptophan chỉ có UGG. Mỗi amino acid ấy cần một tRNA, có C. Vậy là 3.

Các nhóm chứa $32 + 24 + 3 + 1 + 1 = 61$ codon, nên không thiếu codon nào. Tổng là $16 + 12 + 3 = 31$.
:::

Tế bào còn cần thêm một tRNA. Methionine mở đầu một chuỗi đến trên một tRNA riêng, và tRNA này không phục vụ AUG ở giữa mRNA. Như vậy là 32.

Nhiều tế bào có hơn 32 loại. Ti thể của bạn có ít hơn. DNA của chúng có 16 569 cặp, và chỉ chứa gene cho 22 tRNA [@anderson1981]. Ở đó một tRNA có U ở vị trí thứ nhất đọc cả bốn codon của một nhóm. Vậy các quy tắc năm 1966 là những quy tắc tốt cho phần lớn ribosome, không phải một định luật. Những chữ đã được sửa ở vị trí thứ nhất làm sự bắt cặp lỏng hơn hoặc chặt hơn, và mỗi loại tế bào có bộ riêng của nó.

## Chỗ lỏng ấy làm gì

Nhờ vị trí thứ ba, một thay đổi một chữ trong DNA thường để protein nguyên như cũ. GCU thành GCC vẫn là alanine. Có phải *vì thế* mà mã là như vậy? Không ai quay lại xem được. Ta có thể nói rằng một mã có kiểu này làm nhẹ đi nhiều đột biến. Chương 9, Đột biến ở mức phân tử, sẽ đếm chúng.

Và hai codon của cùng một amino acid không phải lúc nào cũng được phục vụ như nhau. Ở *E. coli* có loại tRNA dồi dào và có loại hiếm. Một codon có tRNA hiếm thường được đọc chậm hơn [@varenne1984], và hay bị đọc sai hơn [@kramer2007]. Mục sau nói vì sao.

::: check chk:g2-08-one-trna-for-met
AUG nghĩa là methionine và AUA nghĩa là isoleucine. Một tRNA có anticodon 5'-UAU-3' sẽ đọc AUA. Theo các quy tắc của Crick, vì sao nó sẽ nguy hiểm cho tế bào?
:::

::: check chk:g2-08-arginine
Arginine có sáu codon: CGU, CGC, CGA, CGG, AGA và AGG. Nó cần ít nhất bao nhiêu tRNA? Hãy viết anticodon cho chúng, từ 5' đến 3'.
:::
