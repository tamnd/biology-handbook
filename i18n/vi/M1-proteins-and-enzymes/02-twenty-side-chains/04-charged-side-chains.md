---
title: Mạch bên tích điện
source: content/M1-proteins-and-enzymes/02-twenty-side-chains/04-charged-side-chains.md
source_hash: "ccffc038"
translator: agent:m1-ch02
reviewed_by: ""
---

Một món canh Nhật thường bắt đầu bằng một loại rong biển khô màu nâu, kombu. Nhà hoá học Kikunae Ikeda muốn biết điều gì cho nước dùng vị ngọt thịt đậm đà. Năm 1908 Ikeda xử lí \qty{12}{kg} kombu khô và thu được từ đó \qty{30}{g} tinh thể. Đó là một muối của glutamic acid [@kurihara2015]. Cũng chính amino acid này góp phần làm nên vị đậm đà của nước mắm [@wangyulu2019]. Nếu bạn biết vị ấy, bạn đã biết vị của một mạch bên. Ở pH của bát canh, nó đã cho đi proton và mang dấu trừ.

## Năm mạch bên trao đổi proton

Hai mạch bên kết thúc bằng một nhóm carboxyl. *Aspartate* có một $\mathrm{CH_2}$ đứng trước nhóm ấy, còn *glutamate* có hai. Trong tế bào cả hai mang điện âm.

*Lysine* có một cánh tay dài gồm bốn nhóm $\mathrm{CH_2}$ với một nhóm amino ở đầu mút. Trong tế bào nó giữ thêm một proton và mang điện dương. *Arginine* có một nhóm phẳng gồm ba nguyên tử nitrogen ở cuối cánh tay. Nó mang điện dương, và điện tích trải ra trên cả nhóm.

*Histidine* có một vòng phẳng năm nguyên tử, trong đó có hai nitrogen. Nó có thể mang điện dương, hoặc trung hoà. Trong tế bào nó thường ở khoảng giữa, một số bản có proton và một số không.

Hai loại nữa có thể mất proton. Thiol của *cysteine* và $\mathrm{OH}$ của *tyrosine* là những acid yếu. Gần pH 7, phần lớn chúng giữ proton và trung hoà. Trong nước xà phòng chúng mất proton và mang điện âm.

Đừng lẫn hai loại nhóm. Một nhóm acid trung hoà khi có proton và mang điện âm khi không có. Một nhóm base mang điện dương khi có proton và trung hoà khi không có. Trong cả hai trường hợp, một proton rời đi mang theo một điện tích dương.

## Con số quyết định

Hãy nhớ lại hai điều từ Tập F2. [[pka|pKa]] của một nhóm là pH mà ở đó một nửa số bản của nó còn giữ proton. [[henderson-hasselbalch-equation|Phương trình Henderson-Hasselbalch]] cho biết cân bằng dịch chuyển thế nào ở hai phía: mỗi bước một đơn vị pH làm tỉ số giữa hai dạng thay đổi mười lần.

Hãy đổi điều này thành một phần, trước hết bằng lời. Ở pH cao hơn pKa một đơn vị, cứ một bản còn proton thì có mười bản không còn. Vậy 1 trên 11 bản giữ proton. Cao hơn hai đơn vị thì là 1 trên 101. Nói chung, phần còn giữ proton là
$$ f = \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}}. $$
Phần không còn proton là $1 - f$.

::: example ex:m1-02-histidine-at-body-ph (Lysine, histidine và glutamate trong máu)
Lấy pKa bằng 10,4 cho lysine, 6,5 cho histidine và 4,3 cho glutamate, và pH 7,4 của máu.

Với lysine, $10^{7.4 - 10.4} = 10^{-3} = 0.001$, và
$$ f = \frac{1}{1 + 0.001} = 0.999. $$
Vậy 999 trên 1 000 lysine mang điện dương.

Với histidine, $10^{7.4 - 6.5} = 10^{0.9} = 7.94$, và
$$ f = \frac{1}{1 + 7.94} = 0.11. $$
Ở mỗi thời điểm, khoảng 11 trên 100 mang điện dương.

Với glutamate, $10^{7.4 - 4.3} = 10^{3.1} = 1259$. Chỉ 1 trên 1 260 còn giữ proton. Những bản khác mang điện âm.
:::

Proton nhảy lên nhảy xuống không ngừng. Vì vậy mỗi histidine riêng lẻ mang điện dương trong khoảng 11 phần trăm thời gian.

## Không phải giá trị ghi trên lọ

Các giá trị pKa đến từ đâu? Tập F3 đã cho bạn giá trị của amino acid tự do, chẳng hạn 2,3 cho nhóm carboxyl trên carbon alpha và 9,6 cho nhóm amino. Trong một chuỗi, hai nhóm này không còn nữa, trừ ở hai đầu, và ở đó bạn cũ của chúng không còn đứng gần. Vì thế amino acid tự do là mô hình sai cho một gốc.

::: evidence ev:m1-02-pentapeptides (pKa của một mạch bên trong chuỗi là bao nhiêu?)
*Câu hỏi.* Mỗi mạch bên có pKa bao nhiêu khi nó nằm trong một chuỗi và quanh nó không có gì đặc biệt?

*Phương pháp.* Richard Thurlkill và cộng sự đặt làm những peptide ngắn: hai alanine, gốc cần thử, rồi hai alanine nữa. Cả hai đầu được bịt bằng những cái mũ không mang điện tích. Như vậy mỗi peptide có một nhóm có thể trao đổi proton. Với hai đầu của chuỗi, họ dùng những peptide không bịt đầu. Họ thêm acid hoặc base từng lượng nhỏ đã biết và đo pH sau mỗi bước, ở \qty{25}{°C} trong potassium chloride \qty{0.1}{mol/L} [@thurlkill2006].

*Đối chứng.* Dung dịch không có peptide đi qua cùng các bước ấy. Lượng mà nước và muối tiêu thụ được trừ đi.

*Kết quả.* Các điểm nửa chừng của nhóm acid nằm ở pH 3,67 (đầu carboxyl), 3,67 (aspartate), 4,25 (glutamate), 8,55 (cysteine) và 9,84 (tyrosine). Của nhóm base, chúng nằm ở 6,54 (histidine), 8,00 (đầu amino) và 10,40 (lysine).

*Loại trừ.* Việc dùng giá trị của amino acid tự do cho một chuỗi mà không xem lại. Nhóm carboxyl đã dịch từ khoảng 2,3 lên 3,67, và nhóm amino từ khoảng 9,6 xuống 8,00, vì điện tích trái dấu nay nằm ở đầu xa.

*Còn bỏ ngỏ.* Thiếu arginine. pKa của nó cao đến mức phương pháp này không nhìn rõ được.
:::

Với arginine, phần lớn sách in một giá trị gần 12 hoặc 12,5. Nó có từ những năm 1920 và 1930. Năm 2015 Carolyn Fitch và cộng sự đo nó bằng hai phương pháp độc lập và tìm được 13,8 [@fitch2015]. Ở mọi pH mà một tế bào chịu được, arginine đều mang điện dương.

Trong chương này ta làm tròn các con số và dùng một bộ duy nhất. Các nhóm acid có 3,7 (đầu carboxyl), 3,7 (aspartate), 4,3 (glutamate), 8,6 (cysteine) và 9,8 (tyrosine). Các nhóm base có 6,5 (histidine), 8,0 (đầu amino), 10,4 (lysine) và 13,8 (arginine).

## Hàng xóm có thể làm gì

Đây là những giá trị của một mạch bên có nước bao quanh. Trong một protein đã gấp, nó có hàng xóm. Nick Pace và cộng sự thu thập 541 giá trị đo được từ 78 protein đã gấp [@pace2009b]. Trung bình của mỗi loại nằm gần giá trị trong peptide, nhưng từng giá trị riêng lẻ thì phân tán rộng.

| Nhóm | Peptide ngắn | Trung bình trong protein | Thấp nhất và cao nhất |
| --- | --- | --- | --- |
| aspartate | 3,7 | 3,5 | 0,5 và 9,2 |
| glutamate | 4,3 | 4,2 | 2,1 và 8,8 |
| đầu carboxyl | 3,7 | 3,3 | 2,4 và 5,9 |
| histidine | 6,5 | 6,6 | 2,4 và 9,2 |
| đầu amino | 8,0 | 7,7 | 6,8 và 9,1 |
| cysteine | 8,6 | 6,8 | 2,5 và 11,1 |
| tyrosine | 9,8 | 10,3 | 6,1 và 12,1 |
| lysine | 10,4 | 10,5 | 5,7 và 12,1 |

Hai quy tắc giải thích phần lớn các dịch chuyển.

*Hàng xóm tích điện.* Một hàng xóm mang điện dương làm cho nhóm acid dễ mang điện âm hơn. pKa của nhóm acid giảm. Một hàng xóm mang điện âm làm điều đó khó hơn, và pKa tăng.

*Chỗ có dầu.* Dầu là một nơi ở tồi cho mọi điện tích. Một lysine trong dầu thà mất proton để trở nên trung hoà, nên pKa của nó giảm. Một aspartate trong dầu thà giữ proton, nên pKa của nó tăng.

Quy tắc thứ hai đã qua một phép thử khắt khe. Daniel Isom và cộng sự lấy một enzyme nhỏ của vi khuẩn và làm ra 25 phiên bản của nó. Trong mỗi phiên bản, một gốc ở bên trong được thay bằng lysine. Sáu lysine trong số đó giữ pKa thường gặp, khoảng 10,4. Ở 19 phiên bản còn lại pKa thấp hơn, và ở một phiên bản nó xuống tới 5,3 [@isom2011]. Ở pH 7,4, lysine ấy trung hoà ở
$$ 1 - \frac{1}{1 + 10^{7.4 - 5.3}} = 0.992 $$
số bản của nó. Vậy câu "lysine mang điện dương" là câu nói về lysine ở trong nước.

Enzyme dùng những chỗ như vậy. Một gốc có pKa đã dịch chuyển có thể cho hoặc nhận proton ở một pH mà các gốc cùng loại không làm được. Chương 12, Bên trong trung tâm hoạt động, cho thấy vài gốc như thế khi làm việc.

::: check chk:m1-02-count-protons
Ở pH 5,3 một histidine có pKa 6,3. Phần nào trong số các bản của nó mang điện dương? Hãy làm mà không dùng máy tính.
:::

::: check chk:m1-02-shift-direction
Một aspartate nằm cạnh hai lysine trên bề mặt một protein. pKa của nó sẽ cao hơn hay thấp hơn 3,7? Còn pKa của một aspartate nằm giữa các leucine ở bên trong?
:::

::: check chk:m1-02-cysteine-at-7
Phần nào trong số cysteine có pKa 8,6 mang điện âm ở pH 7,4? Gọi cysteine là "trung hoà" trong tế bào có đúng không?
:::
