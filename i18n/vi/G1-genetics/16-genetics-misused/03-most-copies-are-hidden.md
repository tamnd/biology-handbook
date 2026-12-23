---
title: Phần lớn bản sao bị giấu
source: content/G1-genetics/16-genetics-misused/03-most-copies-are-hidden.md
source_hash: 7ea3ae91
translator: agent:g1-c1-16
reviewed_by: ""
---

Vậy hãy nhượng cho các nhà ưu sinh tiền đề của họ, và giả sử một tính trạng nào đó quả thật là một kiểu lặn đơn giản, mang ở một gene, chỉ lộ ra khi một người có hai bản sao của allele lặn. Đây là trường hợp tốt nhất cho một chương trình triệt sản, vì ở đây tính trạng quả thật đánh dấu một kiểu gene. Ngay cả ở đây chương trình vẫn thất bại, và di truyền học quần thể chỉ ra vì sao chỉ trong một bước.

Bước ấy là quan hệ Hardy-Weinberg, được suy ra trong Tập E2 và bạn đã gặp ở trường. Nó nói rằng khi giao phối gần như ngẫu nhiên, một gene với một allele lặn tần số $q$ và một allele phổ biến tần số $p = 1 - q$ cho ba kiểu gene trong quần thể theo các phần $p^2$, $2pq$ và $q^2$. Những người bị ảnh hưởng, những người lộ ra tính trạng lặn, là các đồng hợp tử lặn, một phần $q^2$. Các [[carrier>]] khoẻ mạnh, những người giữ một bản sao và không lộ ra gì, là các dị hợp tử, một phần $2pq$. Phần này có một cái tên.

::: definition def:carrier-frequency (Tần số thể mang)
**Tần số thể mang** của một allele lặn là phần của quần thể là các cá thể mang dị hợp tử: một bản sao của allele, không dấu hiệu nào của tính trạng. Theo quan hệ Hardy-Weinberg nó là $2pq$, trong đó $q$ là tần số của allele lặn và $p = 1 - q$. Với một allele hiếm thì $q$ nhỏ và $p$ gần bằng một, nên tần số thể mang $2pq$ gần bằng $2q$, lớn hơn nhiều so với phần $q^2$ của những người bị ảnh hưởng.
:::

Hai phần ấy kéo ra xa nhau khi allele trở nên hiếm hơn. Phần bị ảnh hưởng $q^2$ giảm như bình phương của $q$, nhưng phần thể mang $2pq$ chỉ giảm theo nhịp của $q$. Nên tình trạng càng hiếm, bức tranh càng lệch: một ít người bị ảnh hưởng, và rất nhiều cá thể mang trông chẳng khác gì ai. Hãy tính các con số cho một tình trạng ảnh hưởng một người trên mười nghìn.

::: example ex:g1-16-carriers (Có bao nhiêu cá thể mang cho mỗi người bị ảnh hưởng?)
Lấy một allele lặn với tần số $q = 0.01$, nên allele phổ biến có tần số $p = 0.99$. Quan hệ Hardy-Weinberg của Tập E2 cho các phần kiểu gene là $p^2$, $2pq$ và $q^2$. Những người bị ảnh hưởng là các đồng hợp tử lặn, một phần
$$ q^2 = \qty{1.0e-4}{}, $$
một trên mười nghìn. Các cá thể mang là các dị hợp tử, một phần
$$ 2pq = \qty{1.98e-2}{}, $$
khoảng một trên năm mươi. Vậy số cá thể mang cho mỗi người bị ảnh hưởng là
$$ \frac{2pq}{q^2} = \qty{198}{}. $$
Mỗi người bị ảnh hưởng giữ hai bản sao của allele và mỗi cá thể mang giữ một bản sao, nên phần của tất cả bản sao nằm ở những cá thể mang khoẻ mạnh là
$$ \frac{2pq}{2pq + 2q^2} = \qty{0.99}{}, $$
khoảng chín mươi chín trên một trăm.
:::

Hãy đọc lại con số cuối. Với allele này, khoảng chín mươi chín bản sao trên mỗi một trăm được mang bởi những người khoẻ mạnh không lộ ra tính trạng, những người chưa bao giờ được kiểm tra, và những người không một luật triệt sản nào có thể tìm ra. @fig:g1-16-carriers-bar vẽ nơi các bản sao nằm. Chỉ một bản sao trên một trăm, bản sao ghép với một bản khác để tạo ra một người bị ảnh hưởng, là thấy được với một chương trình tác động lên tính trạng. @fig:g1-16-opening-plate đã cho thấy cùng sự thật ấy dưới dạng một đám đông: một người bị ảnh hưởng, khoảng hai trăm cá thể mang, trong mười nghìn người.

::: figure fig:g1-16-carriers-bar {fig=g1-16-carriers-bar width=0.85 alt="Một thanh ngang dài duy nhất, chia làm hai phần, đại diện cho tất cả bản sao của một allele lặn với tần số một trên một trăm. Phần trái lấp gần như cả thanh và có nhãn ở những cá thể mang khoẻ mạnh, khoảng 99 trên 100. Một vệt mỏng ở đầu phải có nhãn ở những người bị ảnh hưởng, khoảng 1 trên 100. Dưới thanh một cặp dấu nhỏ hơn so sánh phần người: cá thể mang khoảng một trên năm mươi, bị ảnh hưởng khoảng một trên mười nghìn."}
Nơi các bản sao của một allele lặn hiếm nằm. Gần như tất cả chúng, khoảng chín mươi chín trên một trăm, ở những cá thể mang khoẻ mạnh; chỉ một vệt mỏng ở những người bị ảnh hưởng mà một chương trình có thể thấy. Các dấu bên dưới so sánh phần người là cá thể mang, khoảng một trên năm mươi, với phần người bị ảnh hưởng, khoảng một trên mười nghìn.
:::

Đây là vì sao tính trội và tính lặn, từ Chương 5, lại quan trọng đến thế ở đây. Một allele lặn, theo định nghĩa, bị giấu trong dị hợp tử. Chương trình ưu sinh chỉ có thể tác động lên cái nó thấy được, các đồng hợp tử bị ảnh hưởng, mà những người này giữ gần như không có chút allele nào. Kho dự trữ bản sao lớn nằm ngoài tầm với của nó, trong những người mà nó không có cách nào chọn ra. Phần sau biến điều này thành một tốc độ: với việc gần như mọi bản sao đều bị giấu, tần số có thể giảm nhanh đến đâu dù mọi người bị ảnh hưởng đều bị ngăn sinh con?

::: check chk:g1-16-carrier-frequency
Hãy viết tần số thể mang của một allele lặn theo $p$ và $q$. Với một allele hiếm, vì sao nó gần bằng $2q$ chứ không phải $q^2$?
:::

::: check chk:g1-16-ninety-nine
Với một allele có $q = 0.01$, khoảng bao nhiêu phần của tất cả bản sao được giữ bởi những cá thể mang khoẻ mạnh? Vì sao một chương trình triệt sản những người bị ảnh hưởng không thể chạm tới các bản sao ấy?
:::

::: check chk:g1-16-rarer-worse
Khi một allele lặn trở nên hiếm hơn, tỉ số của cá thể mang trên người bị ảnh hưởng tăng lên. Hãy dùng các phần $2pq$ và $q^2$ để nói vì sao.
:::
