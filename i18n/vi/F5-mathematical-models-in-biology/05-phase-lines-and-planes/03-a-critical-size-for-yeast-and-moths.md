---
title: Kích thước tới hạn của nấm men và bướm đêm
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/03-a-critical-size-for-yeast-and-moths.md
source_hash: "d419f5fd"
translator: agent:f5-ch05
reviewed_by: ""
---

Men bánh mì không hấp thụ được đường ăn ở dạng nguyên. Tế bào tạo ra một protein, invertase, nằm giữa màng và thành của nó và tách đường ở đó thành hai đường nhỏ hơn. Tế bào giữ được khoảng 1 phần trăm số mảnh ấy. 99 phần trăm còn lại trôi đi và nuôi những tế bào bên cạnh [@sanchezgore2013].

Trong đám đông, mỗi tế bào nhặt được những mảnh của các tế bào khác. Nhưng một tế bào có ít láng giềng thì đổ thức ăn của mình vào nước trống. Vì thế một mẻ loãng tăng chậm và một mẻ đặc tăng nhanh. Nếu mỗi ngày có người đổ đi phần lớn mẻ nấm men, mẻ loãng không bù kịp phần mất.

Ở đây hai điều kéo ngược nhau. Thêm láng giềng thì có lợi, còn quá nhiều láng giềng thì chật. Cái ao chỉ có điều thứ hai.

::: definition def:f5-05-allee-effect (Hiệu ứng Allee) {lean="none: a name for a pattern in living populations"}
**Hiệu ứng Allee** là sự tăng của mức tăng trưởng tính trên mỗi cá thể khi một quần thể nhỏ lớn lên. Nó được gọi là mạnh khi những quần thể nhỏ nhất bị co lại.
:::

Cái tên ghi nhớ nhà động vật học W. C. Allee, người đã nghiên cứu xem động vật được lợi gì khi có bạn [@allee1932]. Lí do khác nhau từ loài này sang loài khác: thức ăn được cùng nhau tách ra, việc chống lại kẻ săn mồi, hoặc đơn giản là phải tìm được bạn tình.

## Phương trình có thêm một chỗ cắt

Hãy lấy một đàn chim biển bịa ra, chúng cùng nhau đuổi mòng biển đi. Một nhúm cặp thì không làm nổi, và mòng biển lấy mất nhiều trứng hơn số mà các cặp có thể bù. Gọi $N$ là số cặp và $t$ là thời gian tính bằng năm. Tốc độ phải dưới không khi có ít cặp, trên không ở khoảng giữa, và dưới không khi đông đúc. Điều đó cần thêm một thừa số trong phương trình logistic:
$$ \frac{dN}{dt} = r\,N \left(\frac{N}{A} - 1\right)\left(1 - \frac{N}{K}\right). $$ {#eq:f5-05-allee}

Thừa số mới đổi dấu tại $N = A$. Các con số của chúng ta là $r = 0.2$ mỗi năm, $A = 50$ cặp và $K = 400$ cặp.

| Số cặp $N$ | $N/50 - 1$ | $1 - N/400$ | Thay đổi, cặp mỗi năm |
| --- | --- | --- | --- |
| 25 | $-0.5$ | 0,9375 | $-2.3$ |
| 50 | 0 | 0,875 | 0 |
| 100 | 1 | 0,75 | $+15$ |
| 200 | 3 | 0,5 | $+60$ |
| 400 | 7 | 0 | 0 |
| 450 | 8 | $-0.125$ | $-90$ |

@fig:f5-05-critical-size vẽ tốc độ và những gì suy ra từ nó.

::: figure fig:f5-05-critical-size {fig=f5-05-critical-size width=1 alt="Hai phần hình. Phần a: đường cong tốc độ cho 0 tới 450 cặp chim võng xuống dưới số không một chút giữa 0 và 50, đi lên tới khoảng 77 cặp mỗi năm gần 276, và đi xuống qua số không ở 400. Dưới nó là một đường pha với một vòng tròn đặc ở 0, một vòng tròn rỗng ở 50 và một vòng tròn đặc ở 400. Phần b: số cặp theo năm từ 0 tới 40. Từ 48 cặp đường đi xuống tới số không, từ 52 nó leo lên tới 400, và từ 450 nó hạ xuống 400."}
Một đàn chim có kích thước tới hạn, với những con số bịa ra. (a) Tốc độ và, bên dưới, đường pha. (b) Ba điểm xuất phát. Hai điểm xuất phát 48 và 52 cặp ở gần nhau nhiều năm rồi tách ra.
:::

Hãy đọc đường pha. Có ba điểm bất động. Các mũi tên dẫn về 0 và về 400, và chúng dẫn ra xa 50. Vậy 50 là một *kích thước tới hạn*: đàn nào bắt đầu dưới nó thì chết hết, đàn nào bắt đầu trên nó thì lấp đầy vách đá. Điểm này không ổn định, nên bạn sẽ không bao giờ thấy một đàn đứng yên ở đó.

Hãy thử bằng độ dốc. Gần một điểm bất động chỉ có một thừa số gần bằng không, các thừa số khác hầu như không đổi. Gần $N = A$ hãy đặt $N = A + u$. Khi ấy đúng $\frac{N}{A} - 1 = \frac{u}{A}$, và phần còn lại bằng khoảng $r A (1 - A/K)$. Vậy $\frac{du}{dt}$ bằng khoảng $r A (1 - A/K) \times \frac{u}{A} = r (1 - A/K)\,u$. Độ dốc tại $A$ là $r(1 - A/K)$, lớn hơn không khi $A$ nhỏ hơn $K$: không ổn định. Cũng theo cách ấy, độ dốc tại 0 là $-r$ và tại $K$ là $-r(K/A - 1)$: cả hai ổn định.

::: example ex:f5-05-two-pairs (Thiếu hai cặp)
Tại $A = 50$ độ dốc là $0.2 \times (1 - 50/400) = 0.175$ mỗi năm. Một đàn 48 cặp có độ lệch $-2$. Sau mười năm độ lệch là khoảng $-2 \times e^{0.175 \times 10} = -11.5$, nên còn khoảng 38 cặp. Phương trình đầy đủ cho 40,1, theo phép tính của chính chúng tôi. Một người trông coi đếm được 48, 47, 47, 46 có thể nghĩ rằng đàn chim đang giữ vững. Thật ra nó đã mất rồi, nếu không có gì thay đổi.
:::

## Chuyện này có xảy ra không?

::: evidence ev:f5-05-yeast-start (Điểm xuất phát có quyết định sống hay chết không?)
*Câu hỏi.* Trong một quần thể thật có kích thước tới hạn không, khi mọi mẻ có cùng thức ăn và cùng độ ấm?

*Phương pháp.* Nấm men tách được đường mọc trong các giếng với 2 phần trăm sucrose ở 30 °C. Mỗi ngày một phần của mẻ được chuyển vào 667 phần môi trường mới. Các mẻ bắt đầu với những mật độ khác nhau [@sanchezgore2013].

*Đối chứng.* Mọi giếng có cùng loại nấm men, cùng môi trường và cùng mức pha loãng. Chỉ con số đầu tiên là khác.

*Kết quả.* Các mẻ sụp đổ hoặc nhanh chóng tới cùng một mật độ ổn định, và điểm xuất phát quyết định chuyện nào xảy ra. Mật độ ổn định là $5.96 \times 10^4$ tế bào trong một micrôlít, tính trung bình của ba mẻ.

*Loại trừ.* Nó loại trừ thức ăn hỏng, nhiệt độ sai hay một chủng yếu là lí do của sự sụp đổ.

*Còn bỏ ngỏ.* Đây là một loài vi sinh vật trong một cái khay, được pha loãng bằng tay. Thí nghiệm không nói kích thước tới hạn phổ biến đến đâu trong tự nhiên.
:::

Trong tự nhiên không ai có thể khởi đầu một trăm đàn. Nhưng một loài gây hại đã làm việc đó. Loài bướm đêm *Lymantria dispar*, tên tiếng Anh là spongy moth, từ châu Âu tới Bắc Mỹ năm 1869, và những đàn mới còn nhỏ của nó được theo dõi bằng bẫy [@tobin2009]. Con cái phải được con đực tìm thấy. Nơi có ít bướm, nhiều con cái không có bạn tình.

| Số bướm trong một bẫy lúc đầu | Tỉ lệ đàn thất bại, bang Washington | Tỉ lệ thất bại, Wisconsin |
| --- | --- | --- |
| 2 trở xuống | 0,80 | 0,21 |
| 3 đến 4 | 0,75 | 0,18 |
| 5 đến 6 | 0,50 | 0,15 |
| 7 đến 8 | 0,00 | 0,13 |
| 9 đến 10 | 0,00 | 0,11 |
| hơn 10 | 0,06 | 0,07 |

::: evidence ev:f5-05-moth-colonies (Đàn bướm đêm nhỏ có thất bại thường hơn không?)
*Câu hỏi.* Ngoài thực địa, khả năng thất bại có phụ thuộc vào kích thước của một đàn mới không?

*Phương pháp.* Bẫy mang mùi của con cái bắt con đực. Bảng ghi tỉ lệ các đàn mới không bám trụ được, cho các năm 1974 đến 1996 ở bang Washington và 1996 đến 2003 ở Wisconsin [@tobin2009; @liebhold2003].

*Quan sát.* Không ai chọn kích thước của các đàn, nên đây là một phép so sánh chứ không phải một thí nghiệm.

*Kết quả.* Ở cả hai nơi, những đàn nhỏ nhất thất bại nhiều nhất. Trong 192 đàn có thể có được tìm thấy ở bang Washington, 162 đàn chết hết mà không cần xử lí gì. Tỉ lệ ở đó giảm từ 0,80 xuống gần không ở khoảng bảy con bướm. Ở Wisconsin nó giảm chậm, từ 0,21 xuống 0,07.

*Loại trừ.* Nó không khớp với một quy tắc trong đó đàn nào cũng có cùng khả năng thất bại.

*Còn bỏ ngỏ.* Đàn nhỏ cũng chết vì vận rủi, kể cả khi con bướm không cần bạn. Bảng này không tách được vận may khỏi sự thiếu bạn tình. Nghiên cứu ấy đưa ra bằng chứng khác cho chuyện bạn tình: những con cái có ít con đực xung quanh được giao phối ít hơn.
:::

Trong cái khay có một ranh giới giữa sống và chết. Ngoài thực địa có một con dốc của những khả năng. Chương 12, Những con số nhỏ, bàn về vận may.

::: principle prin:f5-05-critical-size (Nhóm nhỏ có thể thất bại ở nơi nhóm lớn phát triển) {scope="các quần thể trong đó láng giềng giúp nhau kiếm ăn, sinh sản hay tự vệ, như nấm men trên đường ăn và bướm đêm phải tìm được bạn tình" evidence=ev:f5-05-yeast-start}
Nếu những nhóm nhỏ nhất co lại và những nhóm lớn hơn tăng lên, thì giữa chúng có một kích thước tới hạn. Đó là một điểm bất động không ổn định, và điểm xuất phát quyết định quần thể đi về phía nào.
:::

Phạm vi là điều quan trọng. Một bài tổng quan tìm thấy bằng chứng tốt cho hiệu ứng Allee ở 59 loài động vật, nhưng ít bằng chứng cho một mật độ tới hạn ở phần lớn các quần thể [@kramer2009].

## Ranh giới có thể dịch chuyển

Kích thước tới hạn thuộc về nấm men và thế giới của nó cùng một lúc. Chúng tôi đưa các tốc độ tăng trưởng đo được trong bài báo vào một phép tính nhỏ và chỉ thay đổi mức pha loãng mỗi ngày [@sanchezgore2013].

| Phần giữ lại mỗi ngày | Mật độ tới hạn | Mật độ ổn định |
| --- | --- | --- |
| 1 trên 667 | khoảng 430 | khoảng 78 000 |
| 1 trên 1 333 | khoảng 3 600 | khoảng 66 000 |
| 1 trên 1 739 | khoảng 8 900 | khoảng 54 000 |

Các con số là số tế bào trong một micrôlít vào cuối ngày, lấy từ mô hình chứ không từ phép đếm. Ở 667, mô hình đặt mật độ ổn định cao hơn giá trị đo được khoảng 30 phần trăm.

Khi cuộc sống khó khăn hơn, hai điểm tiến lại gần nhau. Nếu chúng gặp nhau, cả hai biến mất, và mọi điểm xuất phát kết thúc ở số không. Gần chỗ ấy, độ dốc tại điểm ổn định cũng gần bằng không, nên sự trở về sau một ngày xấu diễn ra chậm. Ở nấm men bị đẩy từng bước tới gần sụp đổ, các dao động của mật độ lớn hơn và kéo dài hơn [@dai2012]. Chương 7, Công tắc, nói tiếp về những điểm gặp nhau rồi biến mất.

::: check chk:f5-05-how-many-birds
Những người bạn của chim biển muốn lập một đàn mới trên một vách đá trống có $A = 50$. Họ có thể mang tới 30 cặp mỗi năm trong hai năm, hoặc 60 cặp một lần. Hãy so sánh hai kế hoạch. (Lấy sự thay đổi cho 30 cặp là $-2.2$ cặp mỗi năm.)
:::
