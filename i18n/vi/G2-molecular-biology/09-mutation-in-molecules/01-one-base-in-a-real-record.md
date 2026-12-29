---
title: Một base trong một bản ghi thật
source: content/G2-molecular-biology/09-mutation-in-molecules/01-one-base-in-a-real-record.md
source_hash: "b62161ad"
translator: agent:g2-ch09
reviewed_by: ""
---

Hãy mở bản ghi của gene beta-globin người trong một cơ sở dữ liệu. Đó là một trang đầy chữ. Đây là các vị trí từ 51 đến 95, viết theo mạch mã hoá từ 5' đến 3', thành nhóm ba chữ:

```text
place 51   ATG GTG CAT CTG ACT CCT GAG GAG AAG TCT GCC GTT ACT GCC CTG   place 95
```

Vị trí 1 (place 1) là base đầu tiên của bản tin. ATG đầu tiên bắt đầu ở vị trí 51, và ribosome bắt đầu ở đó. Bây giờ hãy đếm đến vị trí 70. Đó là chữ A trong GAG đầu tiên. Trong một bản sao của gene cho haemoglobin S, chữ này là T, và codon là GTG. 1 607 chữ còn lại có thể giống hệt. Trong chương này các codon được viết như trong gene, với T ở chỗ mà bản tin có U.

Gene là một đoạn của chuỗi xoắn kép, nên một base đổi thật ra là một cặp đổi. Một A đối diện với T đã thành một T đối diện với A. Tập G1 đã kể những thay đổi như thế nảy sinh ra sao, chẳng hạn từ một base sai khi sao chép mà không khâu sửa chữa nào bắt được.

## Từ vị trí đến codon

Giữa một vị trí trong gene và một codon có một phép tính nhỏ, và bạn sẽ cần nó suốt chương này. Phần mã hoá bắt đầu ở vị trí 51. Vậy chữ ở vị trí 51 là chữ số 1 của phần mã hoá, và vị trí 70 là chữ số 20.

::: example ex:g2-09-place-to-codon (Vị trí 70 thuộc codon nào?)
*Đếm từ codon mở đầu.* Phần mã hoá bắt đầu sau 50 base, nên vị trí 70 là chữ mã hoá số $70 - 50 = 20$.

*Chia thành nhóm ba.* Sáu codon chiếm $6 \times 3 = 18$ chữ. Các chữ 19, 20 và 21 làm thành codon 7. Vậy chữ 20 là chữ thứ hai của codon 7.

*Đối chiếu với bản ghi.* Codon 1 là ATG và codon 7 là GAG. Chữ thứ hai của nó là A.
:::

Trong exon 1 bạn trừ đi 50. Các exon sau cần trừ nhiều hơn, vì giữa chúng có các intron, và các chữ của intron không được tính. Intron 1 có 130 base, nên trong exon 2 bạn trừ $50 + 130 = 180$. Intron 2 có 850 base, nên trong exon 3 bạn trừ $180 + 850 = 1030$. Chữ 298 của gene nằm trong exon 2. Nó là chữ mã hoá số $298 - 180 = 118$, và đó là chữ đầu của codon 40. Chúng ta sẽ gặp lại nó.

## Bốn tên cho một thay đổi

@fig:g2-09-four-names cho thấy cùng mười lăm cặp base dưới ba cây thước. Mỗi cây thước bắt đầu ở một chỗ khác, nên cùng một base có nhiều số.

::: figure fig:g2-09-four-names {fig=g2-09-four-names width=1 alt="Mười lăm cặp base của gene beta-globin. Mạch trên đọc là 5' ACT CCT GAG GAG AAG 3' và mạch dưới là 3' TGA GGA CTC CTC TTC 5'. Ba cây thước ở trên cho base đầu, base được đánh dấu và base cuối: nhiễm sắc thể 11: 5 227 009, 5 227 002 và 5 226 995; vị trí trong gene 63, 70 và 77; chữ mã hoá 13, 20 và 27. Bên dưới là các codon 5 đến 9: Thr, Pro, Glu, Glu, Lys. Bốn tấm thẻ cho thay đổi của cặp được đánh dấu: T thành A ở 5 227 002, A thành T ở vị trí 70, c.20A>T, và p.Glu7Val."}
Một thay đổi và các tên của nó. Cặp trong khung là cặp khác đi trong gene cho haemoglobin S. Các số trên nhiễm sắc thể giảm từ trái sang phải, vì mạch mã hoá của gene này là mạch ngược của nhiễm sắc thể 11. Tấm thẻ thứ nhất cho thay đổi trên mạch kia của cặp. Các số lấy từ Ensembl bản 116, hệ gene GRCh38 [@ensembl2026].
:::

Các phòng xét nghiệm trên cả thế giới viết những tên như thế theo cùng một bộ quy tắc, và bộ quy tắc này được cập nhật theo thời gian [@dendunnen2016]:

| Tên | Nó đếm gì | Thay đổi hình liềm |
| --- | --- | --- |
| c. | các chữ của phần mã hoá, từ chữ A của codon mở đầu | c.20A>T |
| p. | các amino acid của chuỗi, từ methionine đầu tiên | p.Glu7Val |
| nhiễm sắc thể | các base của một phiên bản cố định của hệ gene | chr11, 5 227 002, T>A |
| số rs | một mục trong danh sách biến thể, con số không có nghĩa gì | rs334 |

Dấu > nghĩa là "đổi thành". Chữ c là viết tắt của DNA mã hoá (coding DNA) và p là protein. Một chữ trong intron được gọi tên theo chữ mã hoá gần nhất. Vậy c.92+1G>A là base đầu tiên sau chữ mã hoá 92, và c.93-21G>A nằm trước chữ mã hoá 93 đúng 21 base. Một dấu trừ ngay sau c. thì đếm lùi từ codon mở đầu: c.-79A>G nằm 79 base trước chữ A của ATG.

Trong bảng này có hai cái bẫy.

::: pitfall pit:g2-09-old-count (Một codon, hai số)
Các bài báo cũ gọi codon hình liềm là số 6. Các báo cáo mới gọi nó là số 7. Cả hai chỉ cùng một codon. Chuỗi hoàn chỉnh trong hồng cầu đã mất methionine đầu tiên, và các nhà hoá học những năm 1950 đếm từ valine đứng sau nó. Quy tắc ngày nay đếm từ methionine. Vậy một bài báo năm 1979 về "codon 17" nói về codon 18. Khi so hai nguồn, hãy nhìn các chữ quanh chỗ thay đổi chứ đừng nhìn mỗi con số.
:::

::: pitfall pit:g2-09-other-strand (A thành T, hay T thành A?)
Trong danh sách của nhiễm sắc thể, thay đổi hình liềm được viết là T>A. Viết thế cũng đúng. Quy tắc đánh số nhiễm sắc thể dọc theo một mạch, mạch xuôi, còn beta-globin có mạch mã hoá ở mạch kia. Trước hết hãy hỏi bảng in mạch nào. Rồi nếu cần, đổi mỗi base thành base bắt cặp với nó.
:::

## Có phải chính chữ này gây ra không?

Một bảng tên không phải là bằng chứng. Làm sao ta biết rằng chữ này gây ra haemoglobin S? Bước đầu tiên được làm trên protein. Chương 4, Gene và protein, đã kể Vernon Ingram cắt haemoglobin thành các peptide và thấy một peptide khác đi, với valine thay cho glutamate [@ingram1957]. Lúc ấy chưa ai đọc được một gene.

Bảng mã khi đó cho một phép thử. Glutamate có hai codon, GAA và GAG, còn valine có bốn, tất cả bắt đầu bằng GT. Từ GAA hay GAG, bạn đến được một codon của valine bằng một phép thay: chữ A ở giữa phải thành T. Vậy bảng mã dự đoán một chữ, và nó dự đoán đó là chữ nào. Khi người ta đọc được gene, thay đổi ấy có ở đó: GAG thành GTG.

Các thay đổi khác ở codon này là phép thử thứ hai. Năm 1958 John Hunt và Ingram thấy rằng haemoglobin C có lysine ở đúng chỗ mà haemoglobin S có valine [@huntingram1958]. Các codon của lysine là AAA và AAG. Một phép thay dẫn từ GAG đến AAG, và đó phải là chữ thứ nhất. Trong bản ghi của haemoglobin C, thay đổi là c.19G>A, đứng trước thay đổi hình liềm một chữ. Vậy hai codon láng giềng khác nhau của cùng một codon cho hai haemoglobin khác nhau.

Điều đó chưa giải thích căn bệnh. Từ một valine đến một sợi cứng, rồi đến một hồng cầu hình lưỡi liềm, là một quãng đường dài. Tập M1 đã đi phần đầu của quãng đường ấy, từ một mạch bên đến chỗ các protein khớp với nhau. Điều ta quan tâm ở đây là bước đầu tiên của nó, từ một chữ đến một amino acid. Mục sau làm bước này cho mỗi thay đổi có thể có.

::: check chk:g2-09-find-place
Một thay đổi mang tên c.79G>A. Nó ở codon nào, và ở chữ nào của codon? Nó nằm ở vị trí nào của gene?
:::

::: check chk:g2-09-rename
Một danh sách theo mạch xuôi của nhiễm sắc thể 11 ghi thay đổi C>T ở 5 227 003 trong gene beta-globin. Đó là vị trí nào của gene, thay đổi trên mạch mã hoá là gì, và đó là haemoglobin nào? (Hãy dùng @fig:g2-09-four-names.)
:::
