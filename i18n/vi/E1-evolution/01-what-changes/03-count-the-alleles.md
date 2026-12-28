---
title: Đếm các allele
source: content/E1-evolution/01-what-changes/03-count-the-alleles.md
source_hash: 6f1da223
translator: agent:e1-ch01
reviewed_by: ""
---

"Bọ đen trở nên ít hơn" là một câu tốt, nhưng nó đếm cơ thể. Cái truyền từ bố mẹ sang con là allele, nên đếm chính các allele sẽ có ích hơn. Muốn thế, bạn cần một con vật mà cơ thể nó cho thấy cả hai allele. Bướm hổ đỏ, *Callimorpha dominula*, là một loài như vậy. Đó là một loài bướm đêm bay ban ngày ở những đồng cỏ ẩm, cánh trước sẫm và cánh sau đỏ.

Trong một đầm lầy ở Cothill, gần Oxford, phần lớn bướm này có nhiều đốm nhạt trên cánh trước sẫm. Một số ít có ít đốm hơn, và thỉnh thoảng có một con sẫm hơn hẳn, gần như không có đốm. Việc nuôi cho sinh sản cho thấy có một gene ở đây, và không allele nào che allele kia. Dạng phổ biến có hai bản sao của allele $C$, nên nó là $CC$. Dạng ít đốm hơn là thể dị hợp $Cc$. Dạng sẫm có hai bản sao của allele hiếm, $cc$. Đó là [[incomplete-dominance|trội không hoàn toàn]], như ở Chương 5 của Tập G1, và là một món quà cho người đi đếm. Nhìn vào cánh, bạn đọc được [[genotype|kiểu gene]].

## Từ mười con bướm đến hai mươi allele

Lấy một mẻ bắt giả định gồm 10 con bướm: 7 con dạng phổ biến, 2 con ít đốm và 1 con sẫm. @fig:e1-01-counting-alleles vẽ chúng cùng các allele dưới dạng chấm. Mỗi con bướm có hai allele của gene này, nên mẻ bắt có 20 allele. Hãy đếm các chấm đặc, đứng cho $c$. 7 con phổ biến không có chấm nào. 2 thể dị hợp mỗi con có một, thành 2. Con sẫm có 2. Vậy có 4 chấm đặc trong 20, tức một phần năm.

::: figure fig:e1-01-counting-alleles {fig=e1-01-counting-alleles width=0.95 alt="Mười con bướm đêm xếp thành hai hàng, mỗi hàng năm con, mỗi con có hai chấm ở dưới. Bảy con có ba đốm nhạt trên mỗi cánh trước và hai chấm rỗng. Hai con có hai đốm trên mỗi cánh trước, một chấm rỗng và một chấm đặc. Một con không có đốm và có hai chấm đặc. Bên phải là chú giải: chấm rỗng là allele C, 16 trong 20, và chấm đặc là allele c, 4 trong 20."}
Mười con bướm và hai mươi allele của chúng, một ví dụ với số liệu giả định. Hình vẽ đơn giản hơn bướm thật. Hãy đọc cánh để biết kiểu gene, rồi đếm chấm chứ đừng đếm bướm.
:::

Con số một phần năm có một cái tên. Đó là *tần số allele* của $c$ trong mẻ bắt. Nói bằng lời: muốn tìm tần số của một allele, hãy đếm số bản sao của nó, rồi chia cho số tất cả các bản sao của gene ấy. Một thể dị hợp góp một bản sao, và một thể đồng hợp góp hai.

::: definition def:e1-01-allele-frequency (Tần số allele) {lean="none: the definition is a count of copies in a group; the first statement with a proof is in Chapter 6"}
**Tần số allele** của một allele trong một quần thể là số bản sao của nó chia cho số tất cả các bản sao của gene ấy trong quần thể. Đó là một số từ 0 đến 1. Ở 0, quần thể không có bản sao nào của allele. Ở 1, quần thể không có allele nào khác của gene ấy. Với một gene có hai allele $A$ và $a$ ở $N$ cá thể lưỡng bội, trong đó $N_{AA}$ cá thể là $AA$ và $N_{Aa}$ cá thể là $Aa$, tần số của $A$ là
$$ p = \frac{2N_{AA} + N_{Aa}}{2N}. $$
:::

Công thức nói đúng điều bạn đã làm với các chấm. Mỗi cá thể trong $N$ cá thể mang hai bản sao, nên có tất cả $2N$ bản sao. Mỗi $AA$ góp hai bản sao của $A$, và mỗi $Aa$ góp một. Nếu chỉ có hai allele, tần số của allele kia là $1 - p$, vì các tỉ lệ cộng lại bằng 1.

## Một mẻ bắt thật

Năm 1939, các nhà tự nhiên học ở Oxford bắt bướm ở Cothill, nhìn cánh, và ghi lại các dạng. Mẻ bắt có 184 con dạng phổ biến, 37 con ít đốm và 2 con sẫm [@fisher1947].

::: example ex:e1-01-cothill-count (Allele hiếm ở Cothill năm 1939)
*Đếm cái gì?* Có $184 + 37 + 2 = 223$ con bướm, và mỗi con có hai allele, nên có $2 \times 223 = 446$ allele.

*Có bao nhiêu bản sao của allele hiếm $c$?* Mỗi con trong 2 con sẫm góp hai bản sao, và mỗi con trong 37 thể dị hợp góp một: $2 \times 2 + 37 = 41$.

*Tần số.* Chia số bản sao cho số tất cả các allele:
$$ \frac{2 \times 2 + 37}{2 \times 223} = \frac{41}{446} = 0.092. $$
Khoảng 9 trong mỗi 100 allele là $c$. Tần số của allele phổ biến $C$ là $1 - 0.092 = 0.908$.

*Kiểm tra lại.* 184 con phổ biến và 37 thể dị hợp góp $2 \times 184 + 37 = 405$ bản sao của $C$, và $405 + 41 = 446$. Không mất bản sao nào.
:::

Chỉ 2 trong 223 con bướm có màu sẫm, chưa đến 1 trong 100. Thế mà allele ấy phổ biến gấp khoảng mười lần con số đó, vì phần lớn bản sao của nó nằm trong thể dị hợp. Bạn đã gặp đúng sự thật này ở Tập G1, Chương 16: khi một allele hiếm, phần lớn bản sao của nó nằm trong những cơ thể chỉ mang một bản sao.

Việc đếm ở Cothill kéo dài 60 năm, và tần số dịch chuyển từ năm này sang năm khác [@ohara2005]. Vậy tần số allele không phải là một dấu hiệu cố định của loài, như số chân. Nó thuộc về một quần thể ở một thời điểm. Bao nhiêu phần của sự dịch chuyển ấy là may rủi là một cuộc tranh luận lâu năm, và Chương 7 cho bạn các công cụ để theo dõi nó.

## Dạng và allele không có cùng tỉ lệ

Với bướm, bạn đọc được mọi kiểu gene. Với bọ rùa thì không. Đen là trội, nên một con bọ đen có thể mang một allele đỏ, và 22 con đen trong 100 con ở Tilburg không có nghĩa là 22 trong 100 allele là allele đen. Nếu phần lớn bọ đen là thể dị hợp, allele đen ít hơn thế. Khi một allele che allele kia, hãy nói rõ bạn muốn nói tỉ lệ nào: tỉ lệ của một *dạng* hay tần số của một *allele*.

Bọ rùa cũng trả lời câu thứ hai trong phần dự đoán. Các allele đen là trội, thế mà màu đen trở nên *ít hơn* suốt 24 năm. Tính trội nói một cơ thể dị hợp trông như thế nào. Nó không nói gì về việc cơ thể ấy để lại bao nhiêu con. Một allele trội có thể trở nên hiếm, một allele lặn có thể trở nên phổ biến, và nếu số con bằng nhau trong một quần thể lớn thì cả hai đều không dịch chuyển.

::: check chk:e1-01-count-thirty
Một mẻ bắt 30 con bướm có 24 con $CC$, 5 con $Cc$ và 1 con $cc$. Mẻ bắt có bao nhiêu allele, và tần số của $c$ là bao nhiêu?
:::

::: check chk:e1-01-all-heterozygous
Một quần thể có 50 cá thể, và tất cả đều là $Aa$. Tần số của $A$ là bao nhiêu? Bạn có thể biết tần số từ tỉ lệ của dạng trội mà không xem kiểu gene không?
:::

::: check chk:e1-01-frequency-of-one
Một allele có tần số bằng 1 nghĩa là gì? Điều đó nghĩa là gì với thế hệ sau, nếu không có allele mới nào xuất hiện và không con vật nào từ ngoài đến?
:::
