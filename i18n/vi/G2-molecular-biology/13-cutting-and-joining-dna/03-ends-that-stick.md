---
title: Những đầu dính
source: content/G2-molecular-biology/13-cutting-and-joining-dna/03-ends-that-stick.md
source_hash: "dcdf3235"
translator: agent:g2-ch13
reviewed_by: ""
---

Cắt thẳng ngang một dải ruy băng, và hai đầu không biết gì về nhau. Cắt nó thành bậc, để mỗi đầu có một cái lưỡi, và bạn có thể ghép hai lưỡi lại với nhau. EcoRI cắt DNA thành bậc.

Hãy nhìn @fig:g2-13-sticky-ends, khung a. Trên cả hai mạch, enzyme cắt giữa G và A. Hai liên kết này không nằm đối diện nhau: giữa chúng có bốn chữ. Sau nhát cắt, mỗi đầu có một mạch đơn bốn chữ thò ra, 5'-AATT-3'.

## Cùng một cái lưỡi ở mỗi chỗ cắt

Năm 1972, hai nhóm phát hiện ra điều này. Janet Mertz và Ronald Davis ở Stanford thấy rằng các đầu do EcoRI tạo ra giữ được nhau. Khi có ligase, các vòng SV40 đã mở khép lại và vẫn xâm nhập được vào tế bào, nên không chữ nào mất đi ở chỗ cắt [@mertzdavis1972]. Joe Hedgpeth, Howard Goodman và Boyer ở San Francisco đọc các chữ: AATT [@hedgpeth1972].

Bản thân từ AATT cũng đối xứng. Vì thế *mỗi* đầu mà EcoRI tạo ra bắt cặp được với *mọi* đầu khác mà nó tạo ra, và enzyme không phân biệt DNA đến từ đâu. Một đoạn của ếch và một đoạn của vi khuẩn nhận cùng một cái lưỡi.

::: definition def:g2-13-sticky-end (Đầu dính) {lean="none: a term of molecular biology"}
**Đầu dính** là đầu của một DNA mạch kép ở đó một mạch dài hơn mạch kia vài base. Nó bắt cặp với một đầu có các base tự do bổ sung với nó. Một đầu không có bậc như thế gọi là *đầu bằng*.
:::

Các đầu khác nhau tuỳ theo enzyme.

::: compare cmp:g2-13-three-ends (Ba enzyme và các đầu chúng tạo ra)
| | EcoRI | PstI | EcoRV |
| --- | --- | --- | --- |
| Vị trí cắt, một mạch từ 5' đến 3' | GAATTC | CTGCAG | GATATC |
| Cắt sau chữ thứ | 1 | 5 | 3 |
| Các base tự do, từ 5' đến 3' | AATT | TGCA | không có |
| Mạch thò ra | mạch có đầu 5' | mạch có đầu 3' | không có |
| Kiểu đầu | dính | dính | bằng |
| Bắt cặp với | các đầu của EcoRI | các đầu của PstI | không bắt cặp |
:::

## Cái giữ rất yếu

Bốn cặp A và T có tất cả tám liên kết hydrogen. Ở nhiệt độ phòng, chừng ấy không nhiều. Hai đầu như thế gặp nhau, giữ nhau một thoáng rồi lại rời ra, hết lần này đến lần khác. Nếu chỉ có vậy, mỗi DNA được nối sẽ rã ra ở lần va chạm kế tiếp.

Muốn mối nối bền, phải khép kín khung của mạch. Ở mỗi đầu của bậc, một phosphate 5' nằm cạnh một nhóm hydroxyl 3', và liên kết giữa chúng thì thiếu. Đây chính là cái khe còn lại giữa hai [[okazaki-fragment|đoạn Okazaki]], những đoạn ngắn mà theo đó một mạch được sao chép (Chương 3, Sao chép DNA). Vậy tế bào hẳn phải có một enzyme đóng khe. Nó được tìm thấy năm 1967. Martin Gellert thấy rằng một dịch chiết *E. coli* khép kín các vòng DNA lambda [@gellert1967]. Bernard Weiss và Charles Richardson tìm thấy một enzyme như thế trong những tế bào bị một phage xâm nhập [@weissrichardson1967].

::: definition def:g2-13-dna-ligase (DNA ligase) {lean="none: a term of molecular biology"}
**DNA ligase** là một enzyme nối một nhóm hydroxyl 3' với phosphate 5' nằm cạnh nó thành một liên kết phosphodiester. Nó dùng năng lượng của một phân tử nhỏ như ATP. Trong tế bào, nó đóng các khe mà việc sao chép và sửa chữa để lại.
:::

::: mechanism mech:g2-13-sticky-join (Hai DNA thành một như thế nào)
1. EcoRI cắt cả hai DNA ở mỗi chỗ GAATTC. Mọi đầu đều có cùng các chữ tự do.
2. Trong hỗn hợp, các đoạn từ những DNA khác nhau gặp nhau. Các chữ tự do của đoạn này khớp với của đoạn kia, vì AATT bắt cặp với AATT theo chiều ngược lại.
3. Bốn cặp giữ hai đoạn với nhau trong một thời gian ngắn. Mỗi mạch còn một khe.
4. DNA ligase đóng cả hai khe, và mối nối bền như phần còn lại của DNA. Vị trí GAATTC lại có ở đó.

::: figure fig:g2-13-sticky-ends {fig=g2-13-sticky-ends width=1 alt="Bốn khung. Khung a: một DNA mạch kép màu xám T C A G A A T T C T G A với một nhát cắt đỏ thành bậc sau chữ G của mỗi mạch. Khung b: đoạn xám bên trái, với đầu T T A A thò ra ở dưới. Một đoạn cam từ một DNA khác đi tới từ bên phải với A A T T thò ra ở trên. Khung c: hai đầu đã bắt cặp, và đường của mỗi mạch còn một khe hở. Khung d: một enzyme màu lục lam ngồi trên mỗi khe, và các đường đã liền."}
Một DNA xám và một DNA cam, được cắt rồi nối. Đường đậm là mạch mà bạn đọc từ trái sang phải. Hãy nhìn các chữ ở (d): mối nối lại có vị trí cắt của EcoRI. Đây là hình vẽ và không theo tỉ lệ.
:::
:::

Bước 4 có chỗ dùng. Cái gì đã được nối ở một vị trí cắt thì lại cắt ra được ở chính vị trí ấy. Không mất gì cả.

## Một loại phân tử mới

Cùng năm ấy, và cũng ở Stanford, David Jackson, Robert Symons và Paul Berg đi một con đường khác tới cùng đích. Họ không dùng đầu dính của một enzyme. Họ tự làm lấy: một enzyme gắn thêm một cái đuôi gồm một loại base vào các đầu 3' của DNA thứ nhất, và một cái đuôi gồm base bạn của nó vào DNA thứ hai. Các đuôi bắt cặp, một polymerase lấp các chỗ trống, và ligase đóng các khe. Kết quả là một vòng có DNA của SV40 và, nằm trong đó, một đoạn từ vi khuẩn với vài gene của lambda [@jackson1972].

Trong tự nhiên, người ta chưa biết phân tử nào như thế. Một virus của khỉ và một đoạn của một vi khuẩn đường ruột đã thành một bản chữ.

::: definition def:g2-13-recombinant-dna (DNA tái tổ hợp) {lean="none: a term of molecular biology"}
**DNA tái tổ hợp** là một phân tử DNA được nối trong phòng thí nghiệm từ những đoạn có nguồn gốc khác nhau.
:::

Từ này gần với một từ cũ. Ở Tập G1, *thể tái tổ hợp* là những con có một tổ hợp mới các allele của bố mẹ, do trao đổi chéo giữa hai nhiễm sắc thể tương đồng. Ở đây các đoạn không cần giống nhau chút nào, trừ vài chữ ở hai đầu.

Hoá học không kén chọn. Nếu bạn trộn hai DNA, một đầu xám có thể gặp một đầu cam, nhưng nó cũng có thể gặp một đầu xám, hoặc đầu kia của chính đoạn mình.

::: example ex:g2-13-what-can-meet (Cái gì nối với cái gì)
Cắt một vòng một lần bằng EcoRI, và thêm một đoạn lạ có đầu của EcoRI ở cả hai bên. Ligase có thể làm ra những gì từ chúng?

Vòng đã mở có thể tự khép lại. Hai vòng có thể nối thành một vòng đôi. Đoạn lạ có thể khép thành một vòng nhỏ. Và đoạn lạ có thể vào trong vòng, là điều bạn muốn. Nhưng nó vào được theo hai cách, xuôi hoặc ngược, vì hai đầu của nó như nhau. Không enzyme nào cho bạn biết là cách nào.

:::

Vậy một hỗn hợp đã nối luôn là một *hỗn hợp*. Ai đó phải tìm phân tử đúng giữa những phân tử sai, và một phân tử thì quá ít để nhìn thấy. Mục sau cho thấy ai làm cả hai việc ấy: một vi khuẩn.

::: check chk:g2-13-fit
Một đầu của BamHI thò ra 5'-GATC-3'. Một đầu của BglII cũng thò ra 5'-GATC-3'. Các vị trí cắt là GGATCC và AGATCT, cả hai đều bị cắt sau chữ thứ nhất. Hai đầu ấy có bắt cặp không? Và BamHI có cắt lại được chỗ đã nối không?
:::

::: check chk:g2-13-why-ligase
Hai đoạn đã bắt cặp ở các đầu dính, và ai đó quên cho ligase. Bạn làm ấm ống tới nhiệt độ cơ thể. Bạn chờ đợi điều gì? Còn nếu ligase đã làm việc thì sao?
:::
