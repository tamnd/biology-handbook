---
title: Beta-globin trong bản ghi
source: content/G2-molecular-biology/06-rna-processing/06-beta-globin-in-the-record.md
source_hash: "36eb2c3c"
translator: agent:g2-ch06
reviewed_by: ""
---

Hồng cầu của bạn đầy haemoglobin. Một nửa số chuỗi protein của nó là chuỗi beta, và gene của chuỗi này nằm trên nhiễm sắc thể 11 của bạn. Đó là một gene nhỏ. Bản tin của nó chiếm khoảng mười dòng trên trang này, và ai cũng đọc được. Hãy cầm bút chì lên. Ở mục này bạn làm bằng mắt điều mà thể cắt nối làm bằng tiếp xúc.

## Bản ghi nói gì

Cơ sở dữ liệu công khai Ensembl giữ trình tự của bộ gene người và, đặt lên trên đó, ranh giới của các gene đã biết [@ensembl2026]. Bộ dữ liệu `beta-globin` của chúng tôi có một bản sao của riêng gene này, *HBB*. Vị trí 1 là base đầu tiên của bản tin.

| Phần | Vị trí | Độ dài | Các chữ đầu | Các chữ cuối |
| --- | --- | --- | --- | --- |
| exon 1 | 1 đến 142 | 142 | ACATTT | GGGCAG |
| intron 1 | 143 đến 272 | 130 | **GT**TGGT | CCTT**AG** |
| exon 2 | 273 đến 495 | 223 | GCTGCT | TTCAGG |
| intron 2 | 496 đến 1345 | 850 | **GT**GAGT | CCAC**AG** |
| exon 3 | 1346 đến 1608 | 263 | CTCCTG | TTGCAA |

@fig:g2-06-beta-globin-map vẽ gene đúng tỉ lệ. Cả hai intron giữ đúng quy tắc của @prin:g2-06-gt-ag. Ba exon cộng lại được $142 + 223 + 263 = 628$ base, và các intron được 980.

::: figure fig:g2-06-beta-globin-map {fig=g2-06-beta-globin-map width=1 alt="Ba hàng. Gene: ba hộp dài 142, 223 và 263 base, ở giữa là những đường mảnh dài 130 và 850 base. Bản tin: ba hộp đứng sát nhau, dài 628 base. 50 base đầu và 134 base cuối có màu nhạt. Bên dưới, các chữ lớn cho thấy ranh giới thứ nhất: G G C, A G ở cuối exon 1, rồi G T T G G T và C C T T A G của intron, rồi G, C T G ở đầu exon 2, và dưới chúng là các amino acid Gly, Arg và Leu."}
Gene và bản tin của nó, vẽ đúng tỉ lệ. Những phần nhạt của bản tin không được dịch mã: 50 base trước codon mở đầu và 134 base sau codon dừng. Bên dưới: intron thứ nhất cắt đôi một codon, ngay sau AG. Chữ G của exon 2 bổ sung cho nó đủ ba.
:::

## Từ bản tin đến protein

Codon mở đầu ATG đứng ở các vị trí 51 đến 53. Từ đó trở đi, cứ ba chữ làm thành một codon. (Chương 7, Mã di truyền, kể người ta đã đọc các codon ra sao.)

::: example ex:g2-06-frame (Khung đọc có khớp không?)
*Exon 1 chứa 92 base mã hoá, exon 2 chứa 223, và exon 3 chứa 129. Chúng có khớp với nhau không?*

$92 = 30 \times 3 + 2$. Vậy exon 1 kết thúc bên trong codon 31, với hai chữ đầu của nó, AG. Exon 2 cho chữ thứ ba, G. Bây giờ $223 = 1 + 74 \times 3$, nên exon 2 đi tiếp với 74 codon nguyên và kết thúc ở một codon trọn vẹn. Exon 3 có $129 = 43 \times 3$ base, ba base cuối là codon dừng TAA.

Tổng là $92 + 223 + 129 = 444 = 148 \times 3$. Đó là 147 codon cho amino acid và một codon dừng. *Kiểm tra.* Protein trong bản ghi UniProt có 147 amino acid, kể cả methionine đầu tiên, theo đúng thứ tự ấy [@uniprothbb]. Tế bào cắt bỏ methionine này, còn lại 146. Đây là chuỗi beta của Tập M1.
:::

Codon 31 là AGG, arginine. Trong gene, chữ thứ hai và chữ thứ ba của nó cách nhau 130 base. Bộ máy không biết gì về codon, và nó không cần biết. Nếu nhát cắt đúng đến từng chữ, codon lại nguyên vẹn.

Nếu nhát cắt sai một chữ, mọi codon phía sau đều bị đọc sai. Điều tương tự xảy ra khi cả một exon bị bỏ ra ngoài mà độ dài của nó không phải bội số của ba. Exon 2 có 223 base. Bỏ nó đi, và ribosome gặp một codon dừng sau 83 amino acid.

Còn nếu intron 1 ở lại? Khi đó việc đọc chạy thẳng vào intron. Tình cờ codon 31 và 32 vẫn cho đúng amino acid. Từ codon 33 trở đi chúng sai, và một codon dừng đến sau 61 amino acid. Vì vậy một bản tin phải được hoàn thiện trước khi được dịch mã.

## Nhờ đâu ta biết ranh giới ở chỗ nào

::: example ex:g2-06-border (Intron 1 bắt đầu chính xác ở đâu?)
Đặt bản tin dưới gene và trượt nó, cho đến khi mỗi chữ của bản tin có cùng chữ ấy ở phía trên. *Làm thế có cho ra các ranh giới không?*

Chưa. Có bốn cách cắt cho *cùng một* bản tin. Exon 1 có thể kết thúc ở vị trí 140, 141, 142 hoặc 143, nếu exon 2 bắt đầu cách đầu cuối ấy 131 vị trí. Lí do là các chữ AGG đứng ở 141 đến 143 và lại đứng ở 271 đến 273. Chỉ một trong bốn cách cho một intron bắt đầu bằng GT và kết thúc bằng AG: nhát cắt sau vị trí 142.

*Ta học được gì?* Một mình hai trình tự không chọn được giữa bốn cách, nhưng thêm quy tắc thì chọn được. Nhát cắt thật nằm ở đó là điều hoá học đã cho thấy, như trong @ev:g2-06-two-steps: chữ G ở đầu intron được tìm thấy ngay trên chỗ nhánh.
:::

::: lab lab:g2-06-beta-globin (Cắt một intron bằng tay) {kind=data data=beta-globin minutes=40 alt="Các base 51 đến 300 của gene beta-globin người trong năm hàng, mỗi hàng 50 chữ, chia thành nhóm mười chữ, với số thứ tự của chữ đầu tiên đứng trước mỗi hàng."}
Đây là các vị trí 51 đến 300 của mạch mã hoá, từ 5' đến 3'. Con số là vị trí của chữ đầu tiên trong hàng.

| Vị trí | Trình tự |
| --- | --- |
| 51 | `ATGGTGCATC TGACTCCTGA GGAGAAGTCT GCCGTTACTG CCCTGTGGGG` |
| 101 | `CAAGGTGAAC GTGGATGAAG TTGGTGGTGA GGCCCTGGGC AGGTTGGTAT` |
| 151 | `CAAGGTTACA AGACAGGTTT AAGGAGACCA ATAGAAACTG GGCATGTGGA` |
| 201 | `GACAGAGAAG ACTCTTGGGT TTCTGATAGG CACTGACTCT CTCTGCCTAT` |
| 251 | `TGGTCTATTT TCCCACCCTT AGGCTGCTGG TGGTCTACCC TTGGACCCAG` |

1. *Hãy đoán trước.* Trong 250 chữ rút thăm ngẫu nhiên, bạn chờ đợi bao nhiêu lần gặp GT? Bây giờ hãy đếm.
2. Vị trí dành cho U1 là CAGGTAAGT. Intron bắt đầu bằng GTTGGT. Sáu chữ này đứng ở *hai* chỗ trong bảng. Hãy tìm cả hai.
3. So sánh chín chữ quanh mỗi chỗ (ba chữ trước, sáu chữ kể từ G) với CAGGTAAGT. Chỗ nào khớp hơn?
4. Chỗ nhánh nằm ở chữ A của CACTGAC, vị trí 236. Từ đó hãy đi sang phải. AG đầu tiên bạn gặp là AG nào?
5. Gạch bỏ intron. Viết các codon từ ATG trở đi, qua mối nối, đến vị trí 300.
6. Các amino acid đầu tiên là Met, Val, His, Leu, Thr. Hãy kiểm tra các codon của bạn với tệp `codons.csv` của bộ dữ liệu.

*Điều gì có thể sai.* Bạn đã biết chỗ nhánh ở đâu. Một máy tính chỉ có trình tự sẽ đánh dấu nhiều ranh giới giả.
:::

Bước 4 của bài thực hành cho thấy một thói quen của bộ máy. Ở nhiều intron, AG đầu tiên sau chỗ nhánh là AG được dùng.

::: check chk:g2-06-second-intron
Exon 2 của beta-globin kết thúc bằng TTCAGG, intron 2 bắt đầu bằng GTGAGT và kết thúc bằng CCACAG, và exon 3 bắt đầu bằng CTCCTG. Cách cắt nào khác cho cùng bản tin? Vì sao nó không phải là cách trong bản ghi?
:::

::: check chk:g2-06-insert-lengths
Một exon nhỏ dài 54 base bị bỏ nhầm ra khỏi một bản tin. Điều gì xảy ra với protein? Còn với một exon 55 base?
:::
