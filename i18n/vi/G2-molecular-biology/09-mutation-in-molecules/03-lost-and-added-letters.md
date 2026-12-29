---
title: Chữ bị mất và chữ thêm vào
source: content/G2-molecular-biology/09-mutation-in-molecules/03-lost-and-added-letters.md
source_hash: "24016552"
translator: agent:g2-ch09
reviewed_by: ""
---

Một người ở Calabria, miền nam nước Ý, có beta-thalassaemia và hoàn toàn không có beta-globin. Năm 1983 Judy Chang, Angela Alberti và Yuet Wai Kan đọc một trong hai gene beta-globin của người ấy. Thiếu một chữ: chữ A của GAG trong codon 7, đúng chữ A là T trong gene cho haemoglobin S [@chang1983]. Thay chữ A này thì một amino acid của chuỗi đổi. Mất nó thì sao?

Hãy viết mạch mã hoá từ codon 5 trở đi, và bỏ chữ A ấy ra. Rồi đọc tiếp theo nhóm ba, như ribosome vẫn làm. @fig:g2-09-lost-letters cho thấy bạn được gì.

::: figure fig:g2-09-lost-letters {fig=g2-09-lost-letters width=1 alt="Ba hàng, mỗi hàng tám codon từ codon 5 trở đi, viết từ phía 5' đến phía 3'. Bình thường: ACT CCT GAG GAG AAG TCT GCC GTT, Thr Pro Glu Glu Lys Ser Ala Val, 147 gốc. Mất một A: ACT CCT GGG AGA AGT CTG CCG TTA, Thr Pro rồi in đậm Gly Arg Ser Leu Pro Leu, dừng sau 18 gốc. Mất GAG: ACT CCT GAG AAG TCT GCC GTT ACT, Thr Pro Glu Lys Ser Ala Val Thr, 146 gốc."}
Mất một chữ và mất ba chữ ở cùng một chỗ. Mỗi hàng bắt đầu ở codon 5. Chữ A trong khung là chữ bị mất ở hàng thứ hai. Tên in đậm là những amino acid mà chuỗi bình thường không có ở đó. Các số bên phải tính cả methionine đầu tiên.
:::

## Khung trượt đi

Không codon nào mang dấu ở mép của nó. Ribosome đặt khung ở codon mở đầu rồi mỗi lần đi ba chữ. Sau chỗ trống nó vẫn đi ba chữ một, nhưng giờ mỗi bước bắt đầu muộn một chữ. Vậy mọi codon sau chỗ trống đều mới: GGG AGA AGT, thay cho GAG GAG AAG. Sáu amino acid đúng, mười hai amino acid sai theo sau, rồi khung mới gặp một TGA. Chuỗi kết thúc sau 18 amino acid.

::: definition def:g2-09-frameshift (Đột biến dịch khung) {lean="none: a term of genetics, not a mathematical statement"}
Một **đột biến dịch khung** là việc mất hoặc thêm những chữ trong phần mã hoá của một gene khi số chữ ấy không phải bội của ba. Mọi codon sau đó được đọc trong một [[reading-frame>|khung đọc]] khác.
:::

Điểm dừng ấy không phải chuyện tình cờ của riêng ca này. Chương 7, Mã di truyền, đã cho thấy một văn bản ngẫu nhiên gặp điểm dừng sau khoảng 21 codon, vì 3 trong 64 codon là điểm dừng. Trong những khung không được dùng, không có gì giữ cho các điểm dừng ở ngoài. Vậy một chuỗi bị dịch khung gần như luôn ngắn. Phần mã hoá của beta-globin có 4 điểm dừng ở một trong hai khung kia và 12 ở khung còn lại.

::: example ex:g2-09-read-the-name (p.Glu7GlyfsTer13 nói gì?)
*Tách nó ra.* Glu7Gly: amino acid đầu tiên bị khác là số 7, với glycine thay cho glutamate. Hai chữ fs là viết tắt của dịch khung (frameshift). Ter13 nói rằng điểm dừng là codon thứ 13, đếm từ codon bị đổi là số 1.

*Tìm điểm dừng.* Codon bị đổi là số 7, nên điểm dừng là codon $7 + 13 - 1 = 19$.

*Tìm chiều dài.* Codon trước điểm dừng là codon cuối có amino acid, nên chuỗi có $19 - 1 = 18$ amino acid. Điều này khớp với hàng thứ hai của hình.
:::

## Ba chữ là chuyện khác

Bây giờ lấy ra trọn một GAG. Hàng dưới cùng của @fig:g2-09-lost-letters cho kết quả: thiếu một glutamate, và mọi codon khác như cũ. Chuỗi có 146 amino acid chứ không phải 147. Một haemoglobin như thế được tìm thấy năm 1968 và mang tên thành phố Leiden [@dejong1968]. Vậy dự đoán thứ hai có câu trả lời. Mất một chữ phá hỏng cả chuỗi, còn mất ba chữ liền nhau có thể lấy đi một mắt xích và để nguyên phần còn lại.

Nhan đề của bài báo ấy nói rằng thiếu glutamate "6 hoặc 7". Vì sao các tác giả không nói là cái nào? Codon 7 và codon 8 đều là GAG. Lấy cái thứ nhất hay cái thứ hai ra thì các chữ còn lại vẫn như nhau. Nhìn trình tự, không ai nói được cái nào đã mất. Quy tắc đặt tên giải quyết bằng một thoả thuận: chỗ mất như thế được viết ở vị trí cuối cùng còn khớp, về phía đầu 3' [@hgvsdeletion2026]. Vậy đó là c.22_24del, p.Glu8del.

Mất ba chữ không phải lúc nào cũng nhẹ. Ở nhiều người có bệnh xơ nang, ba cặp base bị mất lấy đi một phenylalanine khỏi một protein nằm trong màng tế bào [@riordan1989]. Khung vẫn đúng và mọi amino acid khác vẫn có đó. Chỗ bị mất là điều quan trọng, cũng như với một thay đổi sai nghĩa.

Giờ bạn có thể dự đoán các ca khác:

| Thay đổi | Tên cũ | Số chữ mất | Chuỗi, kể cả Met | Đã thấy ở người |
| --- | --- | --- | --- | --- |
| c.20del | codon 6 (-A) | 1 | 18, 12 gốc cuối sai | có [@chang1983] |
| c.25_26del | codon 8 (-AA) | 2 | 21, 13 gốc cuối sai | có [@orkin1981] |
| c.126_129del | codon 41/42 (-CTTT) | 4 | 59, 18 gốc cuối sai | có [@kimura1983] |
| c.22_24del | haemoglobin Leiden | 3 | 146, không gốc nào sai | có [@dejong1968] |

Thêm chữ cũng theo quy tắc ấy. Thêm một chữ làm khung trượt như khi bớt hai chữ.

## Chữ hay bị mất ở đâu

Hãy nhìn chỗ mất bốn chữ. Ở đó mạch mã hoá đọc là 5' AGG TTC TTT GAG TCC 3'. Nó có một dãy T với một chữ C ở trong, TTCTTT, và đây là kiểu chỗ hay mất chữ. Một cách giải thích là một mạch bị trượt. Khi DNA polymerase chép một dãy chữ giống nhau, mạch mới có thể rời ra rồi bắt cặp lại lệch đi một nấc. Khi ấy một vòng nhỏ nằm ngoài phần bắt cặp, và bản sao ngắn hơn hoặc dài hơn vài chữ. Gene Levinson và George Gutman gom bằng chứng cho những lần trượt như thế vào năm 1987 [@levinsongutman1987]. Với một lần mất nhất định, ở một tổ tiên nhất định, chưa ai thấy nó xảy ra thế nào.

## Bằng chứng nằm trong protein

Một khung bị dịch có gì hơn một hình vẽ trên giấy không? Nếu có thì phải có những protein mang đuôi sai, và cái đuôi ấy phải là cái mà các chữ đã dịch đánh vần ra. Trong phần lớn các ca, một protein như thế quá ngắn để tồn tại lâu. Một gia đình có một ca thuận lợi hơn.

::: evidence ev:g2-09-wayne (Tám amino acid sai ở cuối một chuỗi)
*Câu hỏi.* Một chữ bị mất có giải thích được một chuỗi alpha của haemoglobin có đoạn cuối lạ không [@seidakhavan1976]?

*Phương pháp.* Seid-Akhavan và cộng sự tinh sạch haemoglobin lạ này, gọi là Wayne, và đọc các amino acid ở cuối chuỗi alpha của nó.

*Đối chứng.* Chuỗi alpha bình thường kết thúc bằng Lys-Tyr-Arg. Người ta đã biết một chuỗi alpha dài khác, haemoglobin Constant Spring, trong đó chính điểm dừng bị đổi và ribosome chạy tiếp thêm 31 amino acid [@clegg1971]. Nó cho thấy một số chữ nằm sau điểm dừng. Một khung bị dịch phải khớp với cả hai chuỗi bằng cùng một dãy chữ.

*Kết quả.* Trong haemoglobin Wayne, ba amino acid cuối được thay bằng tám amino acid khác: Asn-Thr-Val-Lys-Leu-Glu-Pro-Arg. Bớt một chữ A trong codon của lysine giải thích được cả tám, và cả điểm dừng mới.

*Loại trừ.* Tám lần thay cùng lúc, cạnh nhau, là một sự tình cờ không thể tin. Một codon dừng bị đổi sẽ thêm amino acid và để nguyên ba amino acid cuối.

*Còn bỏ ngỏ.* Năm 1976 người ta suy ngược các chữ ra từ protein. Ngày nay đọc được gene, và điều đó cho một phép thử mới.
:::

@fig:g2-09-wayne làm phép thử ấy với bản ghi của gene alpha-globin HBA2 [@ensembl2026]. Hàng trên là đoạn cuối bình thường, với các chữ sau điểm dừng nằm trong ô trắng. Hãy lấy ra một chữ A của AAA, rồi đọc lại.

::: figure fig:g2-09-wayne {fig=g2-09-wayne width=1 alt="Hai hàng codon từ cuối bản tin alpha-globin, viết T thay cho U, từ phía 5' đến phía 3'. Bình thường: TCC AAA TAC CGT TAA, Ser Lys Tyr Arg dừng, rồi GCT GGA GCC TCG GTA trong ô trắng, không được dịch mã. Mất một A: TCC AAT ACC GTT AAG CTG GAG CCT CGG TAG, Ser Asn Thr Val Lys Leu Glu Pro Arg dừng. Hai codon dừng có khung đậm."}
Haemoglobin Wayne, đánh vần từ bản ghi của gene. Các ô trắng là những chữ sau điểm dừng bình thường, mà không ribosome nào đọc. Khi mất một chữ A, chúng lọt vào khung. Tên in đậm là tám amino acid mới đã tìm thấy trong protein.
:::

Hàng dưới đánh vần ra tám amino acid của bài báo, cái này nối cái kia, rồi đến một điểm dừng.

::: check chk:g2-09-two-shifts
Một gene đã mất một chữ A trong codon 7. Bây giờ nó được thêm một chữ trong codon 10. Hãy mô tả chuỗi mà nó cho.
:::

::: check chk:g2-09-name-kimura
Hãy dùng tên p.Phe42LeufsTer19 và cách làm của ví dụ. Điểm dừng ở codon nào, và chuỗi dài bao nhiêu?
:::

::: check chk:g2-09-exon-lost
Giả sử trọn một exon bị bỏ khỏi bản tin của một gene nào đó. Khi nào khung ở phía sau vẫn đúng? Hãy thử với exon 2 của beta-globin, có 223 base.
:::
