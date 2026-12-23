---
title: Sự nhiễu và sự trùng hợp
source: content/G1-genetics/09-three-genes-at-once/04-interference-and-coincidence.md
source_hash: 6f485420
translator: agent:g1-c1-09
reviewed_by: ""
---

Quay lại khoảng chênh từ phần trước. Bản đồ, dựng từng khoảng một, đặt $a$ và $b$ cách nhau 30 đơn vị bản đồ. Vậy mà nếu bạn đo $a$ và $b$ như một đôi, đếm mỗi đời con mà các allele $a$ và $b$ của nó đã tách ra, bạn ra ít hơn. Các thể tái tổ hợp đối với $a$ và $b$ là bốn lớp trao đổi chéo đơn, vì một trao đổi chéo đơn ở một trong hai khoảng tách hai gene ngoài. Các trao đổi chéo kép không nằm trong số đó: một trao đổi chéo ở cả hai khoảng đưa $a$ và $b$ trở lại với nhau theo cách ghép đôi bố mẹ. Vậy
$$ r_{ab} = \frac{46 + 42 + 95 + 93}{1000} = \frac{276}{1000} = 0.276, $$
tức là 27.6 đơn vị bản đồ, thiếu 30. Các trao đổi chéo kép đã biến mất khỏi phép đếm hai gene. Đó là bài học thứ nhất: một khoảng cách hai gene giữa các gene xa luôn thiếu một chút, vì các trao đổi chéo kép giấu mình bên trong các lớp bố mẹ. Cộng các khoảng ngắn của một phép lai ba điểm thu lại chúng, và đó là lý do một bản đồ dựng từ các khoảng ngắn là bản đồ đúng hơn.

Bây giờ câu hỏi sâu hơn. Phải có bao nhiêu trao đổi chéo kép? Nếu một trao đổi chéo ở khoảng I không ảnh hưởng gì đến việc có một trao đổi chéo ở khoảng II, hai cái sẽ là các biến cố độc lập, và xác suất của cả hai sẽ là tích của hai xác suất riêng. Khoảng I có tần số tái tổ hợp 0.10 và khoảng II có 0.20, nên phần trao đổi chéo kép chờ đợi sẽ là
$$ 0.10 \times 0.20 = 0.02, $$
tức là 20 đời con trong 1000. Nhưng ta chỉ đếm được 12. Có ít trao đổi chéo kép hơn so với độc lập tiên đoán. Một trao đổi chéo ở một khoảng đã làm cho một trao đổi chéo thứ hai ở khoảng bên cạnh ít khả năng hơn. Đây là sự nhiễu.

::: definition def:interference (Sự nhiễu)
**Sự nhiễu** là xu hướng của một trao đổi chéo làm giảm cơ hội của một trao đổi chéo khác ở gần đó. Vì nó, các trao đổi chéo kép hiếm hơn so với khi các trao đổi chéo rơi độc lập dọc theo nhiễm sắc thể. Sự nhiễu mạnh nhất với các khoảng gần nhau và mờ dần khi chúng tách xa. Hermann Muller là người đầu tiên đo nó ở ruồi [@muller1916].
:::

Để đặt một con số lên sự nhiễu, hãy so sánh số trao đổi chéo kép bạn thấy với số bạn chờ đợi dưới giả thiết độc lập. Tỉ số đó là hệ số trùng hợp.

::: definition def:coefficient-of-coincidence (Hệ số trùng hợp)
**Hệ số trùng hợp** $c$ là số trao đổi chéo kép quan sát chia cho số chờ đợi nếu các trao đổi chéo ở hai khoảng là độc lập:
$$ c = \frac{\text{double crossovers observed}}{\text{double crossovers expected}}. $$
Số chờ đợi là tích của hai tần số tái tổ hợp khoảng, nhân với tổng. Sự nhiễu là $1 - c$. Khi $c = 1$ không có nhiễu; khi $c = 0$ một trao đổi chéo chặn hoàn toàn cái kia.
:::

Hãy làm cho phép lai của ta. Số trao đổi chéo kép chờ đợi là $0.10 \times 0.20 \times 1000 = 20$, và ta quan sát được 12, nên
$$ c = \frac{12}{20} = 0.6, $$
và sự nhiễu là $1 - c = 0.4$. Đọc thành lời: chỉ 60 phần trăm số trao đổi chéo kép mà độc lập sẽ cho thì có xuất hiện, nên một trao đổi chéo thứ nhất đã loại bỏ 40 phần trăm số trao đổi chéo thứ hai ở khoảng kế tiếp. Điều này cũng buộc các con số lại với nhau. Các trao đổi chéo kép thiếu đi là khoảng chênh giữa 30 và 27.6: khoảng cách hai gene là $r_{ab} = r_{1} + r_{2} - 2 c\, r_{1} r_{2} = 0.10 + 0.20 - 2(0.6)(0.02) = 0.276$, vì mỗi trao đổi chéo kép bị mất hai lần, một lần từ phép đếm thể tái tổ hợp của mỗi khoảng.

::: evidence ev:g1-09-fewer-doubles (Các trao đổi chéo có độc lập không, hay một cái chặn cái kia?)
*Câu hỏi.* Nếu các trao đổi chéo rơi độc lập dọc theo nhiễm sắc thể, phần trao đổi chéo kép sẽ là tích của hai tần số khoảng. Có đúng vậy không?

*Phương pháp.* Đếm tám lớp của một phép lai ba điểm. Lấy hai cặp trao đổi chéo đơn của hai khoảng làm các tần số tái tổ hợp $r_{1}$ và $r_{2}$, và hai lớp hiếm nhất làm số trao đổi chéo kép quan sát. So sánh số kép quan sát với $r_{1} r_{2}$ nhân tổng [@muller1916].

*Quan sát.* Trong phép lai đã làm, $r_{1} = 0.10$ và $r_{2} = 0.20$, nên độc lập tiên đoán $0.02 \times 1000 = 20$ trao đổi chéo kép.

*Kết quả.* Chỉ có 12 trao đổi chéo kép xuất hiện, không phải 20. Hệ số trùng hợp là $12 / 20 = 0.6$, nên bốn trong mỗi mười trao đổi chéo kép chờ đợi đã thiếu.

*Loại trừ.* Nó loại trừ các trao đổi chéo rơi độc lập với nhau. Dưới độc lập $c$ sẽ là 1 và số kép quan sát sẽ khớp với tích. Một giá trị dưới 1 cho thấy một trao đổi chéo ở một khoảng làm giảm cơ hội của một trao đổi chéo ở khoảng kế.

*Còn bỏ ngỏ.* Phép đếm cho thấy sự nhiễu xảy ra và đo độ lớn của nó, nhưng không cho biết vì sao. Điều gì làm một trao đổi chéo chặn một cái khác là một câu hỏi về sự ghép cặp vật lý của nhiễm sắc thể, được bàn trong Tập D10.
:::

Sự nhiễu là có thật, và ở hầu hết sinh vật trên các khoảng cách ngắn nó mạnh. Ta không dẫn ra nguyên nhân của nó ở đây. Nó đến từ cách các nhiễm sắc thể đã ghép cặp được giữ và cách một trao đổi chéo ở một nơi làm thay đổi sức căng dọc theo cặp; Tập D10 bàn điều đó. Với phép lai ba điểm, sự nhiễu chỉ là một con số bạn có thể đọc ra từ các phép đếm, và hệ số trùng hợp là cách bạn đọc nó.

::: check chk:g1-09-coincidence
Một phép lai ba điểm cho các tần số khoảng $r_{1} = 0.08$ và $r_{2} = 0.15$ trong 2000 đời con, với 18 trao đổi chéo kép. Độc lập tiên đoán bao nhiêu trao đổi chéo kép? Hãy tìm hệ số trùng hợp và sự nhiễu.
:::

::: check chk:g1-09-no-interference
Hệ số trùng hợp sẽ là bao nhiêu nếu các trao đổi chéo hoàn toàn độc lập? Nó sẽ là bao nhiêu nếu một trao đổi chéo ở khoảng I làm cho một trao đổi chéo ở khoảng II không thể xảy ra? Hãy nói mỗi trường hợp có nghĩa gì cho các lớp trao đổi chéo kép.
:::
