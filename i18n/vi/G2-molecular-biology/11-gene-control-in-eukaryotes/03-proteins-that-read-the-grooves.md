---
title: Những protein đọc các rãnh
source: content/G2-molecular-biology/11-gene-control-in-eukaryotes/03-proteins-that-read-the-grooves.md
source_hash: "f3be46be"
translator: agent:g2-ch11
reviewed_by: ""
---

@fig:g2-11-fingers-on-dna được vẽ từ một tinh thể. Cái thang màu xám là mười cặp DNA. Chuỗi cuộn trên nó là một mẩu của một protein ở chuột, tên là Zif268. Nó có ba phần nhỏ nối tiếp nhau, và mỗi phần đặt một đoạn xoắn ngắn vào rãnh lớn. Vì chúng bám như những đầu ngón tay, và vì mỗi phần có một nguyên tử kẽm ở giữa, chúng được gọi là *ngón tay kẽm* [@pavletich1991].

::: figure fig:g2-11-fingers-on-dna {fig=g2-11-fingers-on-dna width=1 alt="Một chuỗi xoắn kép ngắn nằm ngang bức hình, hai mạch có hai sắc xám lam. Một chuỗi protein quấn dọc theo nó thành ba phần với ba màu. Mỗi phần có một đoạn xoắn dày nằm trong rãnh rộng, và một viên bi đen nhỏ là ion kẽm. Các mạch bên mảnh vươn từ các đoạn xoắn tới các base. Các chữ GCG, TGG và GCG đứng dưới DNA."}
Ba ngón tay kẽm của protein Zif268 ở chuột trên DNA, vẽ từ toạ độ của mục 1AAY trong PDB [@elrod1996]. Các viên bi đen là ion kẽm. Những mạch bên chạm vào một base được vẽ đầy đủ.
:::

Zif268 thuộc về một nhóm protein lớn.

::: definition def:g2-11-transcription-factor (Yếu tố phiên mã) {lean="none: a term of biology"}
Một **yếu tố phiên mã** là một protein gắn vào một trình tự DNA ngắn và làm thay đổi mức độ thường xuyên mà một gene trên DNA ấy được phiên mã.
:::

Protein ức chế của operon lac và CAP ở Chương 10 là những yếu tố phiên mã của vi khuẩn. Ở chúng ta có nhiều hơn hẳn. Một lần đếm năm 2018 liệt kê 1 639 protein người đã biết hoặc có khả năng là yếu tố phiên mã, tức khoảng một trong mười hai gene mã hoá protein của ta. Gần một nửa trong số đó, 747 protein, giữ DNA bằng ngón tay kẽm thuộc loại trong hình [@lambert2018].

## Một ngón tay đọc ba chữ như thế nào

Một ngón tay kẽm dài khoảng 30 amino acid. Một chuỗi ngắn như vậy không tự giữ được hình dạng. Hai cysteine và hai histidine cùng giữ một ion kẽm ở giữa, và cái nút này giữ cho ngón tay cuộn lại. Một phía của nó là một [[alpha-helix|chuỗi xoắn alpha]]. Đoạn xoắn ấy vừa với rãnh lớn, như Chương 2 đã kể, và các mạch bên của nó với tới rìa của các base.

Mạch bên nào giữ chữ nào thì đọc được từ các toạ độ. Hãy tìm những nguyên tử cách nhau chưa tới 3,4 ångström, đủ gần cho một liên kết hydrogen. Trên mạch 5'-GCGTGGGCG-3', cách này cho sáu chỗ tiếp xúc.

| Ngón | Các chữ dưới nó | Các mạch bên và những chữ chúng giữ |
| --- | --- | --- |
| thứ ba | G1 C2 G3 | arginine 180 với G1, arginine 174 với G3 |
| thứ hai | T4 G5 G6 | histidine 149 với G5, arginine 146 với G6 |
| thứ nhất | G7 C8 G9 | arginine 124 với G7, arginine 118 với G9 |

Ngón nào cũng lấy ba chữ, và cả sáu chữ G của mạch đều được giữ. Arginine và guanine khớp nhau rất tốt, mỗi cặp có hai liên kết hydrogen. Ngón đầu tiên của chuỗi ngồi ở đầu 3' của chỗ gắn, vậy protein và mạch DNA chạy ngược chiều nhau. Không cặp base nào phải mở ra cho việc này. Protein sờ các rìa, như bạn sờ gờ của một đồng xu trong túi.

Không có một bảng đơn giản nào từ amino acid tới chữ cái, như bảng của các codon. Các láng giềng và nước làm thay đổi độ khớp.

## Một từ ngắn không phải là một địa chỉ

Một chỗ gắn chín chữ nghe có vẻ chính xác. Hãy đếm xem nó xuất hiện tình cờ bao nhiêu lần.

::: example ex:g2-11-how-many-sites (Một chỗ gắn chín chữ xuất hiện bao nhiêu lần?)
*Câu hỏi.* Có bao nhiêu chỗ trong hệ gene người mang từ GCGTGGGCG, nếu các chữ đến ngẫu nhiên và cả bốn chữ đều thường gặp như nhau?

*Một chỗ.* Xác suất để chín chữ đều khớp là $1/4^9 = 1/262144$.

*Mọi chỗ.* Hệ gene có khoảng 3 100 triệu cặp base [@nurk2022], và từ ấy có thể nằm trên mạch này hay mạch kia. Vậy có $2 \times 3.1 \times 10^9 = 6.2 \times 10^9$ chỗ để bắt đầu.

*Kết quả.* $6.2 \times 10^9 / 262144 = 23651$, khoảng 24 000 chỗ.

DNA thật không ngẫu nhiên, và CG ở chúng ta hiếm hơn mức tình cờ. Số thật thấp hơn. Nhưng nó vượt xa số gene mà một yếu tố điều khiển.
:::

Phần lớn các yếu tố có chỗ gắn dài 6 đến 12 chữ [@lambert2018]. Vậy một chỗ gắn đứng riêng là một địa chỉ tồi. Ba điều làm nó tốt hơn. Các chỗ gắn của nhiều yếu tố nằm gần nhau, và những protein chạm vào nhau thì bám lâu hơn. Nhiều chỗ gắn bị gói kín, như Mục 5 sẽ cho thấy. Và mỗi loại tế bào chỉ có một số yếu tố.

::: principle prin:g2-11-set-of-factors (Cả bộ quyết định) {scope="genes of plants, animals and fungi" evidence=ev:g2-11-lexa-gal4}
Một tế bào đọc những gene nào tuỳ thuộc vào toàn bộ các yếu tố phiên mã có trong nó, và vào việc chỗ gắn nào của chúng với tới được. Một yếu tố có thể đứng cạnh hàng trăm gene, và một gene lắng nghe nhiều yếu tố.
:::

## Hai nửa với hai công việc

Một yếu tố làm gì khi đã ngồi vào chỗ? Nó phải chạm vào cái gì đó. Năm 1985, Roger Brent và Mark Ptashne tách việc này ra bằng một protein lai từ hai sinh vật xa nhau. LexA là một protein ức chế của *Escherichia coli*: nó giữ một chỗ trên DNA, là operator *lexA*. GAL4 là một protein hoạt hoá của nấm men, và nó mở các gene dùng một loại đường. Brent và Ptashne nối phần giữ DNA của LexA với một phần lớn của GAL4, và cho tế bào nấm men làm ra protein ấy.

::: evidence ev:g2-11-lexa-gal4 (Bàn tay của vi khuẩn, cánh tay của nấm men)
*Câu hỏi.* Phần giữ DNA có tách được khỏi phần khởi động phiên mã không?

*Phương pháp.* Tế bào nấm men làm ra protein lai. Một gene thử có operator *lexA* ở cạnh điểm đầu của nó, hoặc không có [@brent1985].

*Đối chứng.* Những gene thử không có operator. Theo logic, thí nghiệm còn cần những tế bào chỉ có riêng LexA, thứ giữ operator nhưng không có phần nào của GAL4. Chúng tôi chỉ đọc phần tóm tắt của bài báo, và phần đó không nêu đối chứng thứ hai này.

*Kết quả.* Gene thử chỉ được đọc khi có protein lai *và* có operator (@fig:g2-11-hybrid-factor).

*Loại trừ.* Rằng GAL4 cần cách giữ DNA của riêng nó thì mới làm việc được. Bàn tay nào cũng được, miễn là nó đưa cánh tay tới đúng chỗ.

*Còn bỏ ngỏ.* Cánh tay chạm vào cái gì. Các nghiên cứu sau tìm ra những tổ hợp protein lớn nối các yếu tố với RNA polymerase. Tập G6 tháo chúng ra xem.
:::

::: figure fig:g2-11-hybrid-factor {fig=g2-11-hybrid-factor width=1 alt="Bốn khung xếp hai hàng hai cột, mỗi khung có một vạch DNA và một gene. Các hàng: có operator và không có operator. Các cột: chỉ LexA, và LexA nối với GAL4. Chỉ khung có operator và có protein lai mới có mũi tên liền dẫn vào gene. Ba khung kia có mũi tên đứt nét."}
LexA giữ operator (màu cam), và phần của GAL4 (màu xanh) khởi động việc đọc. Gene được đọc ở một trong bốn trường hợp. Đây là hình vẽ của logic, không phải của hình dạng thật.
:::

Từ *lai* còn cho bạn biết một điều về sự sống. Một vi khuẩn và một nấm men đã xa nhau hơn một tỉ năm, vậy mà protein của bên này vẫn tìm ra chỗ gắn của nó bên trong bên kia.

## Một protein làm thay đổi một tế bào

Nếu cả bộ yếu tố quyết định, thì thêm một yếu tố có thể đổi bản chất của một tế bào. Năm 1987, Robert Davis, Harold Weintraub và Andrew Lassar tìm những RNA thông tin thường gặp trong tế bào cơ non và vắng mặt ở các tế bào khác. Họ đưa bản sao DNA của ba RNA như thế vào nguyên bào sợi, tức tế bào của mô liên kết lỏng lẻo. Một bản đã đủ. Các nguyên bào sợi trở thành tế bào thuộc dòng cơ, loại có thể hoà vào nhau và làm ra các protein của cơ [@davis1987]. Gene ấy được đặt tên là *Myod1*, và protein của nó, MyoD, là một yếu tố phiên mã.

Nó không thành công ở mọi tế bào. MyoD tìm được bạn cùng làm việc và những chỗ gắn đang mở trong một nguyên bào sợi, còn trong một số tế bào khác thì không. Tập C1 đã kể bốn yếu tố đưa một tế bào da trở về trạng thái sớm như thế nào. Lần nào cũng vậy, điều đáng kể là cả bộ.

::: check chk:g2-11-one-finger-less
Một nhà hoá học làm ra một Zif268 chỉ có hai ngón, ngón thứ nhất và ngón thứ hai. Nó còn giữ những chữ nào? Theo cách đếm ở trên, chỗ gắn sáu chữ của nó xuất hiện bao nhiêu lần trong hệ gene?
:::

::: check chk:g2-11-hand-without-arm
Tế bào nấm men làm ra GAL4 bình thường, và nhận thêm rất nhiều GAL4 còn giữ được DNA nhưng đã mất cánh tay. Điều gì xảy ra với các gene dùng loại đường ấy?
:::
