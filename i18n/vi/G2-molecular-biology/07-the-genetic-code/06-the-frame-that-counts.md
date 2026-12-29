---
title: Khung đọc nào mới đúng
source: content/G2-molecular-biology/07-the-genetic-code/06-the-frame-that-counts.md
source_hash: "b02d19fc"
translator: agent:g2-ch07
reviewed_by: ""
---

Hãy lấy thông điệp của beta-globin và bắt đầu muộn một chữ. Thay vì AUG GUG CAU, bạn đọc UGG UGC AUC UGA. Đó là Trp, Cys, Ile, dừng. Sau ba amino acid thì hết. Hãy bắt đầu muộn hai chữ, và bạn đọc GGU GCA UCU GAC UCC UGA: năm amino acid, rồi dừng.

Cùng một mạch, ba cách cắt nó thành từ. Mỗi cách gọi là một [[reading-frame>|khung đọc]]. Có thể có ba khung và không hơn, vì khi bắt đầu muộn ba chữ bạn trở lại khung thứ nhất, chỉ xa hơn một từ.

| Khung | Những từ đầu tiên, từ 5' đến 3' | Chuỗi |
| --- | --- | --- |
| bắt đầu ở base 1 của codon mở đầu | AUG GUG CAU CUG ACU CCU GAG GAG | Met Val His Leu Thr Pro Glu Glu, và 139 amino acid nữa |
| bắt đầu ở base 2 | UGG UGC AUC UGA | Trp Cys Ile, dừng |
| bắt đầu ở base 3 | GGU GCA UCU GAC UCC UGA | Gly Ala Ser Asp Ser, dừng |

Các codon dừng trong những khung sai là do ngẫu nhiên. Trong 147 từ của beta-globin, khung bắt đầu ở base 2 có 4 codon dừng, và khung bắt đầu ở base 3 có 12. Khung đúng không có codon dừng nào trước chỗ kết thúc.

Bây giờ bạn hiểu được các rào chắn của năm 1961 là gì. Ở chín cặp chết, đoạn nằm giữa dấu cộng và dấu trừ được đọc trong một khung sai, và ở đó có một codon dừng đang chờ. Khi các từ đã được biết, các rào chắn trong gene rII hoá ra là codon dừng, đủ cả ba loại [@brenner1967].

## Đọc những từ bị lệch trong một protein

Thí nghiệm với phage có một chỗ yếu: chưa ai nhìn thấy các chữ đi vào và đi ra. Nếu bức tranh là đúng, protein của một cặp cộng với trừ phải có các amino acid đúng ở phía trước, rồi vài amino acid sai, rồi lại các amino acid đúng.

Chưa ai có trong tay protein của gene rII. Một protein khác của phage T4 thì có thể lấy được, đó là lysozyme, thứ nó dùng để phá vỡ vi khuẩn lúc cuối cùng. E. Terzaghi, Y. Okada, George Streisinger và cộng sự tạo ra các thể đột biến của gene lysozyme bằng một thuốc nhuộm cùng loại. Họ ghép hai lỗi chữa được cho nhau, tinh sạch enzyme và tìm ra đoạn bị đổi [@terzaghi1966]. @fig:g2-07-lysozyme cho thấy đoạn ấy cùng những chữ mà bạn sắp tìm ra.

| Enzyme | Đoạn amino acid |
| --- | --- |
| bình thường | Lys Ser Pro Ser Leu Asn Ala |
| hai lỗi | Lys Val His His Leu Met Ala |

::: example ex:g2-07-lysozyme-puzzle (Chữ nào đã mất và chữ nào thêm vào?)
Hãy tìm một thông điệp đánh vần ra hàng thứ nhất, và cho hàng thứ hai sau khi mất một chữ và thêm một chữ.

*Bước 1. Viết ra điều bạn biết.* Từ bánh xe, với N là base bất kì: Lys là AAA hoặc AAG. Ser là UCN, AGU hoặc AGC. Pro là CCN. Leu là CUN, UUA hoặc UUG. Asn là AAU hoặc AAC. Ala là GCN.

*Bước 2. Lệch đi một chữ.* Giả sử chữ đầu của Ser thứ nhất bị mất. Các từ mới lấy chữ cuối của mình từ từ kế tiếp. Từ mới đầu tiên phải là Val, GUN. Vậy phần còn lại của Ser bắt đầu bằng GU. Khi ấy Ser là AGU, và A đã mất.

*Bước 3. Tiếp tục.* Val là GU và chữ C của Pro. Từ tiếp theo gồm phần còn lại của Pro và chữ đầu của Ser: CNU, và nó phải là His, CAU. Vậy Pro là CCA, và Ser bắt đầu bằng U: UCN.

*Bước 4. Tiếp nữa.* Từ tiếp theo là CN và chữ đầu của Leu. Lại là His: CAU hoặc CAC. Vậy Ser là UCA, và Leu bắt đầu bằng U hoặc C.

*Bước 5. Đoạn cuối.* Từ tiếp theo có hai chữ cuối của Leu và chữ đầu của Asn, tức là A. Nó phải là Leu: UUA. Vậy Leu là CUU. Rồi đến AU từ Asn, và một chữ *thêm vào*. Nó phải là Met, AUG. Vậy Asn là AAU và chữ thêm vào là G. Từ GCN trở đi mọi thứ lại đúng nhịp.

Câu trả lời cho gene bình thường là 5'-AAA AGU CCA UCA CUU AAU GCU-3'. Chữ thứ ba của Lys có thể là A hoặc G, và chữ cuối của Ala có thể là bất kì chữ nào. Một chương trình nhỏ duyệt hết các thông điệp không tìm thấy câu trả lời thứ hai.
:::

Nhiều năm sau gene ấy được đọc từng base. Bản ghi của nó có đoạn AAA AGT CCA TCA CTT AAT GCT [@enaphaget4]. Các chữ của câu đố là đúng.

::: figure fig:g2-07-lysozyme {fig=g2-07-lysozyme width=1 alt="Hai hàng codon với các hạt. Bên trên, bình thường: AAA AGU CCA UCA CUU AAU GCU, với Lys Ser Pro Ser Leu Asn Ala. Một mũi tên chỉ chữ A đầu tiên của AGU, chữ bị mất. Bên dưới, hai lỗi: AAA GUC CAU CAC UUA AUG GCU, với Lys Val His His Leu Met Ala. Chữ G ở cuối AUG màu đỏ vì nó được thêm vào. Năm hạt ở giữa màu đỏ."}
Một đoạn của gene lysozyme của phage T4. Chữ A trong ô đứt nét bị mất, và chữ G màu đỏ được thêm vào. Giữa hai chỗ ấy mọi từ lệch đi một chữ, và năm amino acid đã khác.
:::

::: evidence ev:g2-07-lysozyme-frame (Đoạn giữa hai lỗi có được đọc trong một khung khác không?)
*Câu hỏi.* Protein của một gene có một dấu cộng và một dấu trừ có mang một hàng từ bị lệch không?

*Phương pháp.* Lysozyme của một phage có hai lỗi chữa cho nhau được cắt bằng enzyme. Các mảnh của nó được so với các mảnh của enzyme bình thường, và thứ tự amino acid trong đoạn bị đổi được đọc ra [@terzaghi1966].

*Đối chứng.* Chính đoạn ấy ở enzyme bình thường là cái để so. Đối chứng kia nằm trên giấy: hãy thử cùng câu đố với một thông điệp được đọc từ đầu 3'. Khi ấy không thông điệp nào khớp [@crick1967].

*Kết quả.* Năm amino acid liền nhau đã khác. Một thông điệp mất một chữ và thêm một chữ giải thích được cả năm.

*Loại trừ.* Năm lần thay base riêng lẻ, và một ribosome đọc từ đầu 3'.

*Còn bỏ ngỏ.* Một cặp thứ hai, do cùng nhóm nghiên cứu, cần hai chữ thêm vào chứ không phải một [@okada1966]. Vậy thuốc nhuộm không phải lúc nào cũng thêm một chữ, và phải tìm con số ấy cho từng lỗi.
:::

Vậy mất một chữ tệ hơn sai một chữ. Một chữ sai làm đổi nhiều nhất một từ. Một chữ mất làm đổi mọi từ phía sau nó, và ít lâu sau thì gặp một codon dừng. Phần lớn các chuỗi có cái đuôi sai như thế không hoạt động. Một đột biến như thế là một [[frameshift-mutation>|đột biến lệch khung]]. Chương 9 cho thấy một trường hợp ở beta-globin.

::: check chk:g2-07-three-in-a-row
Ba chữ liền nhau bị mất ở giữa một gene. Bạn chờ đợi điều gì, nếu chúng làm nên đúng một codon? Còn nếu chúng là chữ cuối của một codon và hai chữ đầu của codon kế tiếp?
:::

## Rút một thông điệp như rút thăm

::: lab lab:g2-07-cards-until-a-stop (Bao nhiêu từ thì gặp một từ dừng?) {kind=home kit=kitchen adult=false hazard=0 minutes=40 days=1 replicates=10 control="ba từ khác có cùng kiểu chữ được đếm trong chính những lần chia bài ấy" people=none organisms=""}
*Câu hỏi.* Trong một thông điệp ngẫu nhiên, cứ bao nhiêu từ thì bạn đọc gặp một codon dừng?

*Bạn cần* một bộ bài 52 lá, giấy và bút chì. Bích là U, cơ là C, rô là A và chuồn là G.

1. Viết ra phỏng đoán của bạn: trong 170 từ sẽ có bao nhiêu codon dừng?
2. Kẻ một bảng mười hàng và hai cột. Cột thứ nhất dành cho các từ dừng UAA, UAG và UGA. Cột thứ hai là đối chứng, dành cho GCC, GCU và GUC.
3. Xáo kĩ bộ bài. Chia ba lá liền nhau và đọc chúng như một từ, lá chia trước đọc trước. Nếu đó là một trong sáu từ, hãy đánh một dấu vào cột của nó. Để ba lá ấy sang một bên.
4. Tiếp tục cho đến hết bộ bài. Như thế được 17 từ, và còn thừa một lá.
5. Gom tất cả các lá lại, xáo, rồi làm lại cho đến khi có đủ mười hàng.
6. Cộng cả hai cột. Chia 170 cho mỗi tổng.

*Hãy nhìn kết quả.* Phép tính cho 64/3, tức 21,3 từ cho mỗi từ dừng. Với bộ bài thì là 20,6, ít hơn một chút, vì lá đã chia không thể trở lại trong cùng một lượt. Bạn đến gần được bao nhiêu? Các từ đối chứng có cùng kiểu như các từ dừng: một từ có một chữ lặp đôi, hai từ có ba chữ khác nhau. Vậy hai tổng chỉ nên khác nhau do may rủi.

::: safety
Không có nguy hiểm. Không có rác: bộ bài trở về hộp của nó, và tờ giấy bỏ vào chỗ giấy cũ.
:::
:::

Mười hàng ở đây không phải là nhiều. Bạn chờ đợi 8 từ dừng, và một tổng từ 3 đến 14 không có gì lạ.
