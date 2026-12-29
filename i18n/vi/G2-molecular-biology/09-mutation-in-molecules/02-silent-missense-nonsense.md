---
title: Câm, sai nghĩa, vô nghĩa
source: content/G2-molecular-biology/09-mutation-in-molecules/02-silent-missense-nonsense.md
source_hash: "afd7be96"
translator: agent:g2-ch09
reviewed_by: ""
---

Hãy lấy bút chì và viết GAG lên một tờ giấy. Đây là codon 7 của beta-globin. Bây giờ đổi một chữ, và ghi lại mỗi codon mà bạn đến được. Với chữ thứ nhất có ba codon: AAG, CAG, TAG. Chữ thứ hai và chữ thứ ba mỗi chữ cũng cho ba. Vậy GAG có chín láng giềng, và @fig:g2-09-nine-neighbours cho thấy tất cả.

::: figure fig:g2-09-nine-neighbours {fig=g2-09-nine-neighbours width=1 alt="Codon GAG, Glu, đứng trên cùng. Dưới nó là ba cột, mỗi cột ba ô. Đổi chữ thứ nhất: AAG Lys, haemoglobin C; CAG Gln, Machida; TAG dừng, màu đen. Đổi chữ thứ hai: GTG Val, haemoglobin S; GCG Ala, G-Makassar; GGG Gly. Đổi chữ thứ ba: GAT Asp; GAC Asp; GAA Glu, màu trắng vì nó câm. Bảy ô có amino acid khác thì màu xám."}
Chín codon khác GAG một chữ. Trắng: cùng một amino acid. Xám: một amino acid khác. Đen: điểm dừng. Bốn trong các ô xám mang tên một haemoglobin đã tìm thấy ở người.
:::

Bốn trong chín codon có tên, vì có những người mang chúng. Bạn đã biết haemoglobin S, haemoglobin C và G-Makassar. Haemoglobin Machida, với glutamine, được tìm thấy trong một gia đình ở Nhật Bản [@harano1982].

## Ba loại

Chín láng giềng chia thành ba loại. Cách chia này chỉ hỏi một điều: sau thay đổi, codon nói gì?

::: definition def:g2-09-three-classes (Câm, sai nghĩa và vô nghĩa) {lean="none: terms of genetics, not a mathematical statement"}
Một **đột biến câm** đổi một codon thành codon khác của cùng amino acid. Một **đột biến sai nghĩa** đổi nó thành codon của một amino acid khác. Một **đột biến vô nghĩa** đổi nó thành một codon dừng.
:::

Đột biến câm còn được gọi là đột biến đồng nghĩa. GAG thành GAA là câm: cả hai đều nghĩa là glutamate. GAG thành GTG là sai nghĩa. GAG thành TAG là vô nghĩa, vì ribosome không tìm được RNA vận chuyển nào cho TAG, một nhân tố giải phóng bám vào, và chuỗi kết thúc ở đó.

Ba từ này nói về codon. Chúng không nói một thay đổi gây hại đến đâu. Một thay đổi sai nghĩa có thể vô hại như G-Makassar hoặc nặng nề như haemoglobin S, và @sec:mutations-that-break-a-splice cho thấy một thay đổi "câm" gây ra bệnh.

## Điểm dừng đầu tiên tìm thấy ở người

Vào những năm 1970, người ta biết nhiều người có hồng cầu không chứa chút beta-globin nào, hoặc chứa quá ít. Bệnh ấy gọi là beta-thalassaemia. Ở một số người trong đó có bản tin beta-globin, vậy mà vẫn không có chuỗi nào được làm ra.

::: evidence ev:g2-09-codon-seventeen (Một điểm dừng trong bản tin của một người có thalassaemia)
*Câu hỏi.* Judy Chang và Yuet Wai Kan có hồng cầu của một người không làm ra beta-globin nhưng vẫn có bản tin beta-globin. Bản tin ấy có mang một lỗi làm ribosome dừng lại không [@chang1979]?

*Phương pháp.* Họ đọc trình tự của bản tin từ đầu cho đến hết 74 codon đầu tiên sau ATG.

*Đối chứng.* Bản tin beta-globin bình thường, đã được đọc từ trước, cho các chữ để so sánh.

*Kết quả.* Ở bộ ba của amino acid 17 trong chuỗi hoàn chỉnh, AAG chỉ lysine đã thành UAG, một điểm dừng.

*Loại trừ.* Gene không bị mất, và việc phiên mã nó không hỏng. Một chữ đủ để biến một bản tin thành bản tin không cho chuỗi nào dùng được.

*Còn bỏ ngỏ.* Trình tự không cho thấy tế bào đối xử với một bản tin như thế ra sao. @sec:changes-outside-the-coding-part sẽ trở lại điều này.
:::

Theo cách gọi ngày nay, đó là c.52A>T, p.Lys18Ter, trong đó Ter là điểm dừng. Chuỗi kết thúc sau 17 amino acid, kể cả methionine đầu tiên, trong khi một chuỗi trọn vẹn có 147.

## Tất cả các thay đổi có thể có

Một codon có chín láng giềng. Bảng mã có 61 codon cho amino acid. Vậy có $61 \times 9 = 549$ thay đổi một chữ bắt đầu từ một codon có nghĩa. Bao nhiêu trong số đó là câm, sai nghĩa và vô nghĩa? @fig:g2-09-count cho kết quả.

::: figure fig:g2-09-count {fig=g2-09-count width=1 alt="Ba thanh dài bằng nhau, mỗi thanh 183 thay đổi. Chữ thứ nhất: 8 câm, 166 sai nghĩa, 9 dừng. Chữ thứ hai: không có thay đổi câm, 176 sai nghĩa, 7 dừng. Chữ thứ ba: 126 câm, 50 sai nghĩa, 7 dừng. Câm màu trắng, sai nghĩa màu xám, dừng màu đen."}
Cả 549 thay đổi một chữ trong 61 codon có nghĩa, xếp theo chỗ của chữ trong codon.
:::

| Chữ | Câm | Sai nghĩa | Vô nghĩa | Tổng |
| --- | --- | --- | --- | --- |
| thứ nhất | 8 | 166 | 9 | 183 |
| thứ hai | 0 | 176 | 7 | 183 |
| thứ ba | 126 | 50 | 7 | 183 |
| tất cả | 134 | 392 | 23 | 549 |

Vậy 134 trong 549 thay đổi là câm, tức 24 phần trăm. Đó là câu trả lời cho dự đoán thứ nhất: khoảng một phần tư. Thêm 71 phần trăm là sai nghĩa, và 4 phần trăm là vô nghĩa. Gần như mọi thay đổi câm nằm ở chữ thứ ba. Không thay đổi nào của chữ thứ hai là câm.

Bạn có thể kiểm tra một trong các con số này bằng tay.

::: proposition prop:g2-09-changes-to-a-stop (Hai mươi ba thay đổi dẫn đến điểm dừng) {lean="none: a finite count that the proof does by hand"}
Trong bảng mã chuẩn, đúng 23 trong 549 thay đổi một chữ của một codon có nghĩa cho ra một codon dừng.
:::

::: proof
Hãy đi ngược lại. Mỗi thay đổi từ một codon có nghĩa đến một điểm dừng, nhìn từ đầu kia, là một thay đổi từ điểm dừng đến một codon có nghĩa. Có ba điểm dừng, TAA, TAG và TGA. Mỗi điểm có chín láng giềng, nên có $3 \times 9 = 27$ thay đổi bắt đầu từ một điểm dừng. Một số trong đó kết thúc ở một điểm dừng khác. TAA và TAG khác nhau một chữ, TAA và TGA cũng vậy. TAG và TGA khác nhau hai chữ. Hai cặp ấy tính theo cả hai chiều, thành ra $2 \times 2 = 4$. Còn lại $27 - 4 = 23$ thay đổi dẫn đến một codon có nghĩa. Đảo chiều từng thay đổi ấy, và bạn có mọi thay đổi từ một codon có nghĩa đến một điểm dừng.
:::

Bảng tính mỗi codon một lần. Một gene thật dùng codon này nhiều lần và không dùng codon kia lần nào, và đột biến ở nó không đến với cùng tốc độ cho mỗi chữ. Trong 147 codon của beta-globin có $147 \times 9 = 1323$ thay đổi có thể có. Trong đó 323 là câm, 966 sai nghĩa và 34 vô nghĩa. Các phần là 24, 73 và 3 phần trăm, gần với các phần của cả bảng.

::: simulation sim:g2-09-onebase (Mọi thay đổi của một base, rồi các thay đổi ngẫu nhiên) {sim=onebase}
Chương trình `onebase` đi qua 61 codon của các amino acid và làm tất cả 549 thay đổi một base. Nó đếm được 134 thay đổi câm, 392 thay đổi sai nghĩa và 23 thay đổi vô nghĩa. Rồi nó làm như thế với trình tự mã hoá của beta-globin người [@ensembl2026], và tìm thấy 323, 966 và 34 trong 1 323 thay đổi. Cuối cùng, nó đổi ngẫu nhiên các base của gene này, mỗi lần đều từ gene lành. Với 10 000 thay đổi và số mầm 20270101, nó được 24,27 phần trăm câm, 73,30 phần trăm sai nghĩa và 2,43 phần trăm vô nghĩa. Các tỉ lệ chính xác là 24,41, 73,02 và 2,57 phần trăm. Danh sách cả 549 thay đổi nằm trong `sims/G2/onebase/out/code.csv`.

*Điều nó bỏ qua.* Chương trình chỉ biết các codon, ngoài ra không biết gì khác. Nó không có intron, không có vị trí cắt nối, và không có base nào bị mất hay được thêm. Mọi base có cùng khả năng thay đổi, còn trong bộ gene thật, khả năng ấy phụ thuộc các base bên cạnh. Loại của một thay đổi không nói nó gây hại đến đâu. Và ở người, ta chỉ thấy những thay đổi mà chọn lọc đã để lọt qua.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./G2/onebase -change 20T`. Dòng cuối cho thấy thay đổi của bệnh hồng cầu hình liềm, từ GAG thành GTG ở codon 7. Sau đó hãy chạy với `-transition 4`. Bây giờ mỗi thay đổi giữa A và G hoặc giữa C và T xảy ra thường gấp bốn lần mỗi thay đổi khác. Tỉ lệ chính xác của các thay đổi câm tăng lên 30,12 phần trăm. Hãy nhìn base thứ ba của GAG và GAA, và nói vì sao.
:::

## Vì sao các láng giềng thường giống nhau

Sai nghĩa là loại lớn nhất, bỏ xa hai loại kia. Hai sự thật làm cho nhiều trong 392 thay đổi này trở nên nhẹ. Một nằm trong bảng mã, và một nằm trong các protein.

Hãy nhìn chữ thứ ba. Ở đó còn năm mươi thay đổi sai nghĩa, và phần lớn nối hai amino acid cùng kiểu. GAG và GAT khác nhau chữ thứ ba, và chúng nghĩa là glutamate và aspartate, hai acid. Bây giờ nhìn @fig:g2-09-second-letter, ô (a). Ở đó mỗi amino acid đứng ở độ cao cho biết mạch bên của nó tránh nước đến mức nào. Con số lấy từ thang của Kyte và Doolittle, từ 4,5 cho isoleucine xuống -4,5 cho arginine [@kytedoolittle1982].

::: figure fig:g2-09-second-letter {fig=g2-09-second-letter width=1 alt="Ô a: một biểu đồ có độ kị nước từ -4,5 đến 4,5 trên trục đứng và chữ thứ hai của codon, T, C, A hay G, trên trục ngang. Các amino acid của T, là I, V, L, F và M, đều nằm cao. Các amino acid của C, là A T S P, nằm ở giữa. Các amino acid của A, là Y H N D Q E K, nằm thấp. Các amino acid của G thì rải ra, với C ở cao và R thấp nhất. Ô b: bốn thanh cho bước trung bình về độ kị nước của một thay đổi sai nghĩa: chữ thứ nhất 1,7, chữ thứ hai 4,0, chữ thứ ba 1,4, và hai amino acid bất kì 3,5."}
Bảng mã để những thứ giống nhau ở gần nhau. (a) Các amino acid, xếp theo chữ thứ hai trong codon của chúng. Nằm cao nghĩa là mạch bên tránh nước. (b) Độ lớn trung bình của bước trên thang này cho một thay đổi sai nghĩa ở mỗi chữ. Màu trắng: bước trung bình giữa hai amino acid khác nhau bất kì. Tính từ bảng mã chuẩn và thang của Kyte và Doolittle.
:::

Chữ thứ hai phân loại các amino acid. Với T ở giữa, cả năm đều tránh nước. Với A ở giữa, cả bảy đều nằm dưới số không. Vậy một thay đổi của chữ thứ nhất hay thứ ba giữ bạn ở trong một cột, và nó thường dẫn đến một mạch bên cùng kiểu. Ô (b) cho bước trung bình: 1,7 với chữ thứ nhất và 1,4 với chữ thứ ba. Hai amino acid rút ngẫu nhiên cách nhau 3,5. Một thay đổi của chữ thứ hai đưa bạn sang cột khác, và ở đó bước trung bình là 4,0.

Thay đổi hình liềm thuộc kiểu sau cùng này. Nó là một thay đổi của chữ thứ hai, từ cột A sang cột T. Glutamate đứng ở -3,5 và valine ở 4,2. Bước là $4.2 - (-3.5) = 7.7$. Chỉ 24 trong 392 thay đổi sai nghĩa có bước lớn bằng hoặc hơn thế.

Trật tự ấy có phải là ngẫu nhiên không? Bạn thử được. Hãy xáo 20 amino acid giữa các khối của bảng, rồi tính lại bước trung bình. Trong 20 000 bảng mã xáo mà chúng tôi làm cho cuốn sách này, chưa đến một phần trăm tốt hơn bảng mã thật, tính theo trung bình của bình phương các bước. Stephen Freeland và Laurence Hurst làm việc này cẩn thận hơn vào năm 1998. Họ cho nặng cân hơn những lỗi xảy ra nhiều hơn khi dịch mã. Khi ấy trong một triệu bảng mã ngẫu nhiên có một bảng thắng bảng mã thật [@freelandhurst1998]. Họ coi đó là dấu hiệu của chọn lọc trên bảng mã từ thời xa xưa. Trật tự ấy hình thành ra sao vẫn còn bỏ ngỏ, và Chương 15, Phân tử và tiến hoá, sẽ trở lại câu hỏi này.

## Protein chịu được những gì

Sự thật thứ hai nằm trong protein. Một mạch bên ở phía ngoài, trên một vòng xa chỗ hoạt động, thường có thể bị thay. Điều này đã được đo trên protein ức chế *lac* của *Escherichia coli*, một protein mà Chương 10 sẽ cần. Piotr Markiewicz và cộng sự đặt 12 hoặc 13 amino acid khác nhau vào từng chỗ trong 328 chỗ, mỗi lần một chỗ, và thử hơn 4 000 protein đã đổi [@markiewicz1994]. Hai vùng dài cực kì nhạy. Một vùng giữ DNA, và vùng kia là phần lõi. Giữa chúng là những đoạn dài 6 đến 14 gốc, nơi gần như amino acid nào cũng được.

Vậy bảng mã cho bạn biết amino acid nào đến, còn protein quyết định điều đó gây ra gì. G-Makassar và haemoglobin S đều thay cùng một glutamate trên mặt ngoài của chuỗi. Alanine nhỏ và để mặt ngoài như cũ. Valine khớp vào một cái hốc của phân tử bên cạnh, nên các phân tử xếp chồng thành sợi. Không bảng codon nào cho bạn biết được điều đó.

::: pitfall pit:g2-09-mild-on-average (Trung bình là nhẹ thì chưa hứa gì)
Bước trung bình nói một điều về tất cả các thay đổi gộp lại. Nó không nói điều gì chắc chắn về một thay đổi ở một người. Một bước nhỏ ở một chỗ nhạy có thể phá hỏng một enzyme, và một bước lớn trên một vòng có thể không làm gì. Với một biến thể, bạn cần bằng chứng về chính biến thể đó.
:::

::: check chk:g2-09-tgg
TGG là codon duy nhất của tryptophan. Trong chín láng giềng của nó, bao nhiêu là câm, sai nghĩa và vô nghĩa?
:::

::: check chk:g2-09-hbe-class
Haemoglobin E có c.79G>A. Codon là GAG. Thay đổi này thuộc loại nào, và nó làm một bước bao nhiêu trên thang của Kyte và Doolittle? (Lysine đứng ở -3,9.)
:::

::: check chk:g2-09-no-silent-second
Vì sao một thay đổi của chữ thứ hai không bao giờ là câm? Hãy tìm hai codon của cùng một amino acid khác nhau ở chữ thứ hai, và để ý các điểm dừng.
:::
