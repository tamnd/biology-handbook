---
title: So với một tỉ lệ kì vọng
source: content/F4-experiments-and-statistics/12-counts/02-against-an-expected-share.md
source_hash: e6c3f314
translator: agent:f4-ch12
reviewed_by: ""
---

Một quy tắc di truyền nói một phép lai nên cho ba hoa tím cho mỗi hoa trắng. Bạn trồng 160 cây và đếm 118 tím và 42 trắng. Quy tắc dự đoán 120 tím và 40 trắng. Các số đếm trượt dự đoán một chút. Một phép lai thứ hai có thể trượt nhiều. Bạn cần một con số nói một tập số đếm nguyên nằm cách điều một quy tắc dự đoán bao xa, để một miếng trượt nhỏ và một miếng trượt lớn có thể phân biệt được. Mục này dựng con số đó.

Bắt đầu với một nhóm. Quy tắc dự đoán 120 tím; bạn thấy 118. Khoảng chênh là số đếm quan sát trừ số đếm kì vọng, $118 - 120 = -2$. Làm tương tự cho trắng: $42 - 40 = 2$. Mỗi khoảng chênh là một khoảng cách có dấu giữa điều bạn thấy và điều quy tắc muốn. Rắc rối là các khoảng chênh qua tất cả các nhóm cộng lại bằng không, vì cả số đếm quan sát lẫn số đếm kì vọng đều cộng về cùng một tổng. Một tổng trơn của các khoảng chênh giấu mọi miếng trượt. Bạn đã gặp đúng kiểu triệt tiêu này với các độ lệch khỏi một trung bình ở Chương 7, và cách chữa cũng vậy: bình phương mỗi khoảng chênh trước khi cộng.

Bình phương bỏ dấu đi và làm một khoảng chênh lớn đáng kể hơn nhiều so với một khoảng chênh nhỏ. Nhưng một khoảng chênh bình phương đứng riêng không nói đủ. Một khoảng chênh 12 so với một kì vọng 40 là một miếng trượt lớn, vì nó gần một phần ba điều đã kì vọng. Cùng khoảng chênh 12 đó so với một kì vọng 400 là một miếng trượt nhỏ. Nên chia mỗi khoảng chênh bình phương cho số đếm đã kì vọng ở đó. Việc đó biến khoảng chênh thành một phần của kì vọng, và đặt mọi nhóm trên cùng một vị thế dù cỡ của nó thế nào. Cộng các khoảng chênh bình phương đã chia tỉ lệ này qua tất cả các nhóm, và bạn có thống kê khi bình phương.

::: definition def:f4-12-chi-square (Thống kê khi bình phương)
Với các số đếm xếp vào các nhóm, gọi $O$ là số đếm quan sát trong một nhóm và $E$ là số đếm kì vọng ở đó theo quy tắc đang được kiểm định. Thống kê khi bình phương là
$$ \chi^2 = \sum \frac{(O - E)^2}{E}, $$ {#eq:f4-12-chi-square}
tổng chạy qua tất cả các nhóm. Mỗi số hạng là một khoảng chênh bình phương giữa quan sát và kì vọng, chia cho số đếm kì vọng. Thống kê bằng không khi mọi số đếm quan sát rơi đúng vào kì vọng của nó, và nó lớn lên khi các số đếm trôi xa quy tắc.
:::

Hình dạng của thống kê đáng một lần đọc kĩ. Bình phương ở tử số nghĩa là một nhóm nằm xa kì vọng của nó thêm một số hạng lớn, trong khi một nhóm gần kì vọng thêm hầu như không gì. Số đếm kì vọng ở mẫu số nghĩa là một khoảng chênh cố định cân nặng hơn nơi đã kì vọng ít và nhẹ hơn nơi đã kì vọng nhiều, nên một miếng trượt 12 trong 40 không bị một miếng trượt 12 trong 400 nhấn chìm. Mọi số hạng đều bằng không hoặc dương, nên thống kê không bao giờ giảm khi bạn thêm nhóm. Một $\chi^2$ lớn hơn luôn nghĩa là các số đếm nằm xa quy tắc hơn.

Dùng $\chi^2$ để kiểm định các số đếm so với một tỉ lệ kì vọng là kiểm định mức độ phù hợp: nó hỏi các số đếm quan sát khớp với một tỉ lệ ấn định trước tốt đến đâu, như ba trên một của một phép lai di truyền. Kiểm định là bản sinh đôi dạng số đếm của các kiểm định ở các chương trước. Bạn có một thống kê đo một khoảng chênh, và một câu hỏi về ngẫu nhiên: nếu quy tắc đúng và các miếng trượt là ngẫu nhiên tự thân, ngẫu nhiên tạo một $\chi^2$ lớn thế này bao lâu một lần? Câu hỏi đó có câu trả lời bạn gặp ở Chương 10, một giá trị p.

::: definition def:f4-12-goodness-of-fit (Kiểm định mức độ phù hợp)
Một kiểm định mức độ phù hợp so một tập số đếm quan sát với một tập số đếm kì vọng từ một tỉ lệ ấn định trước. Nó đo khoảng chênh bằng thống kê khi bình phương của @eq:f4-12-chi-square và đọc thống kê đó thành một giá trị p: xác suất, nếu tỉ lệ đúng, của một khoảng chênh ít nhất lớn thế này. Một giá trị p nhỏ nói các số đếm không khớp với tỉ lệ.
:::

@fig:f4-12-observed-expected cho thấy phép so sánh mà thống kê thực hiện. Mỗi nhóm cho một cột cho điều đã quan sát và một cột cho điều đã kì vọng, và thống kê cộng các khoảng chênh bình phương giữa các cặp, mỗi cái chia tỉ lệ theo cột kì vọng.

::: figure fig:f4-12-observed-expected {fig=f4-12-observed-expected width=0.9 alt="Một biểu đồ cột ghép cặp cho một phép lai đậu với hai nhóm, tím và trắng. Trong nhóm tím một cột quan sát một trăm mười tám đứng cạnh một cột kì vọng một trăm hai mươi, gần như cùng chiều cao. Trong nhóm trắng một cột quan sát bốn mươi hai đứng cạnh một cột kì vọng bốn mươi, lại gần như cùng chiều cao. Một dấu ngoặc nhỏ đánh dấu mỗi khoảng chênh. Bên dưới, tổng khi bình phương được viết ra là khoảng chênh tím bình phương trên một trăm hai mươi cộng khoảng chênh trắng bình phương trên bốn mươi, cộng về khoảng không phẩy một ba. Một chú thích đọc khoảng chênh nhỏ, khi bình phương nhỏ, các số đếm khớp."}
Số đếm quan sát bên cạnh số đếm kì vọng, từng nhóm một. Thống kê khi bình phương bình phương mỗi khoảng chênh, chia cho số đếm kì vọng, rồi cộng. Ở đây cả hai khoảng chênh đều nhỏ, nên thống kê nhỏ và các số đếm khớp với tỉ lệ ba trên một.
:::

Để biến $\chi^2$ thành một giá trị p bạn cần thêm một con số, bậc tự do. Với một kiểm định mức độ phù hợp, bậc tự do là số nhóm trừ một. Trừ một có mặt vì các số đếm phải cộng về một tổng cố định: một khi bạn biết số đếm ở mọi nhóm trừ nhóm cuối, nhóm cuối bị ép. Với hai nhóm, tím và trắng, có một bậc tự do. Bậc tự do định đọc giá trị p từ đường cong khi bình phương nào, như cỡ mẫu đã định đọc đường cong nào ở các chương trước.

Với hai nhóm, thống kê đến từ một số đếm, vì số đếm kia bị ép. Điều đó cho nó một cách đọc thứ hai, như một khoảng cách bạn đã biết. Trong phát biểu sau $p$ là tỉ lệ kì vọng của nhóm thứ nhất, không phải một giá trị p.

::: proposition prop:f4-12-two-groups (Khi bình phương với hai nhóm)
Xếp $n$ đơn vị vào hai nhóm với các tỉ lệ kì vọng $p$ và $1 - p$, trong đó $0 < p < 1$, và cho $k$ đơn vị rơi vào nhóm thứ nhất. Khi đó
$$ \chi^2 = \left(\frac{k - np}{\sqrt{np(1-p)}}\right)^2. $$
:::

::: proof
Khoảng chênh ở nhóm thứ nhất là $k - np$. Nhóm thứ hai có số đếm quan sát $n - k$ và số đếm kì vọng $n(1-p)$, nên khoảng chênh của nó là $-(k - np)$, với cùng bình phương. Vậy $\chi^2 = (k - np)^2 \left(\frac{1}{np} + \frac{1}{n(1-p)}\right)$. Hai phân số cộng lại thành $\frac{1}{np(1-p)}$, vì $(1 - p) + p = 1$.
:::

::: lean prop:f4-12-two-groups
:::

Cái căn ở mẫu số là độ lệch chuẩn của số đếm khi các đơn vị độc lập và quy tắc đúng. Vậy với hai nhóm, $\chi^2$ là bình phương của số độ lệch chuẩn mà số đếm nằm cách kì vọng của nó.

::: example ex:f4-12-pea-fit (Một phép lai khớp với tỉ lệ)
Một phép lai 160 cây đậu cho 118 tím và 42 trắng, so với quy tắc ba trên một dự đoán 120 tím và 40 trắng. Thống kê khi bình phương là
$$ \chi^2 = \frac{(118 - 120)^2}{120} + \frac{(42 - 40)^2}{40} = \frac{4}{120} + \frac{4}{40} = 0.033 + 0.100 = 0.13. $$
Có một bậc tự do. Một khi bình phương 0,13 là nhỏ, và xác suất của một khoảng chênh ít nhất lớn thế này, nếu quy tắc đúng, là trên 0,7. Các số đếm khớp với tỉ lệ ba trên một. Các miếng trượt nhỏ là kiểu ngẫu nhiên tạo ra suốt.
:::

Phép lai mở đầu của chương là trường hợp kia. Ở đó bạn thấy 132 tím và 28 trắng, so với cùng dự đoán 120 và 40. Các khoảng chênh là $132 - 120 = 12$ và $28 - 40 = -12$, gấp sáu lần các khoảng chênh của phép lai khớp.

::: example ex:f4-12-pea-misfit (Phép lai mở đầu, đã kiểm định)
Phép lai mở đầu cho 132 tím và 28 trắng, so với 120 và 40. Thống kê khi bình phương là
$$ \chi^2 = \frac{(132 - 120)^2}{120} + \frac{(28 - 40)^2}{40} = \frac{144}{120} + \frac{144}{40} = 1.2 + 3.6 = 4.8. $$
Với một bậc tự do, một khi bình phương trên 3,84 rơi dưới một giá trị p 0,05. Ở đây $\chi^2 = 4.8$, nên xác suất của một khoảng chênh lớn thế này theo quy tắc ba trên một là dưới 0,05. Khoảng chênh lớn hơn điều ngẫu nhiên tự thân tạo ra một cách đều đặn, và tỉ lệ ba trên một bị nghi ngờ. Hai phép lai, một dự đoán, hai phán quyết: thống kê, không phải mắt, đã phân biệt chúng.
:::

::: check chk:f4-12-goodness-of-fit
Một phép lai dự đoán một chia một trên một của hai màu hoa. Trong 80 cây, 46 là một màu và 34 là màu kia, nên quy tắc dự đoán 40 và 40. Tính thống kê khi bình phương và nói kiểm định có bao nhiêu bậc tự do. Kết quả nằm trên hay dưới mốc 3,84?
:::

Kiểm định mức độ phù hợp cân các số đếm với một tỉ lệ bạn đã ấn định trước. Câu hỏi tiếp bỏ tỉ lệ ấn định. Bạn có hai cách phân nhóm của cùng các cá thể, như một điều trị và một kết cục, và bạn hỏi chúng có liên kết không. Cho việc đó bạn bày các số đếm vào một bảng, và tính kì vọng từ chính dữ liệu.
