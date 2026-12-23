---
title: Tám lớp và thứ tự
source: content/G1-genetics/09-three-genes-at-once/02-eight-classes-and-the-order.md
source_hash: db958044
translator: agent:g1-c1-09
reviewed_by: ""
---

Đây là các phép đếm. Trong 1000 đời con của [[three-point-cross]], tám lớp kiểu hình ra như trong bảng. Mỗi lớp được gọi tên theo các tính trạng đột biến nó thể hiện, nên $a\,c$ nghĩa là một đời con đột biến về $a$ và $c$ nhưng kiểu dại về $b$. Bảng được vẽ thành biểu đồ thanh trong @fig:g1-09-eight-classes.

| Lớp (tính trạng đột biến) | Số đếm |
| --- | --- |
| $+\,+\,+$ | 359 |
| $a\,b\,c$ | 353 |
| $a\,c$ | 95 |
| $b$ | 93 |
| $a$ | 46 |
| $b\,c$ | 42 |
| $a\,b$ | 6 |
| $c$ | 6 |

::: figure fig:g1-09-eight-classes {fig=g1-09-eight-classes width=1 alt="Một biểu đồ thanh của tám lớp kiểu hình của một phép lai phân tích ba điểm, từ một tổng đã làm là một nghìn đời con. Trục ngang liệt kê tám lớp theo các tính trạng đột biến chúng mang. Hai thanh cao bên trái, cộng cộng cộng ở 359 và a b c ở 353, được ghi bố mẹ. Rồi a c ở 95 và b ở 93, rồi a ở 46 và b c ở 42, mỗi cặp ngắn hơn cặp trước. Hai thanh rất nhỏ bên phải, a b ở 6 và c ở 6, được ghi trao đổi chéo kép. Một chú thích ghi bố mẹ phổ biến nhất, trao đổi chéo kép hiếm nhất."}
Tám lớp, cao nhất trước. Chúng đi thành bốn cặp, vì mỗi giao tử có một bạn là ảnh phản chiếu của nó ở cả ba gene. Hai lớp cao nhất là các lớp bố mẹ, hai nhiễm sắc thể mà thể dị hợp ba đã bắt đầu. Hai lớp thấp nhất, $a\,b$ và $c$, đến từ một trao đổi chéo ở cả hai khoảng cùng một lúc.
:::

Đọc bảng từ hai đầu. Hai lớp lớn nhất, $+\,+\,+$ ở 359 và $a\,b\,c$ ở 353, là các lớp bố mẹ: chúng mang cùng những tổ hợp allele mà bố mẹ dị hợp ba mang, cả ba đột biến cùng nhau hoặc cả ba kiểu dại cùng nhau. Chúng phổ biến nhất vì phần lớn giao tử không có trao đổi chéo trong đoạn ngắn này của nhiễm sắc thể. Hai lớp nhỏ nhất, $a\,b$ ở 6 và $c$ ở 6, là hiếm nhất. Một lớp hiếm như thế cần hai trao đổi chéo trong cùng một lần giảm phân, một ở mỗi khoảng.

::: definition def:double-crossover (Trao đổi chéo kép)
Một **trao đổi chéo kép** là một giao tử được tạo với một trao đổi chéo ở cả hai khoảng giữa ba gene trong cùng một lần giảm phân. Vì nó cần hai trao đổi chéo cùng lúc, và mỗi cái đã hiếm, các lớp trao đổi chéo kép là hai lớp hiếm nhất trong tám. Chính sự hiếm hoi của chúng làm chúng hữu ích: chúng dễ nhận ra, và chúng chỉ thẳng vào gene ở giữa.
:::

Bây giờ tìm thứ tự, và bạn không cần tính toán gì cho việc đó. Quy tắc nằm trong @fig:g1-09-gene-order. So sánh một lớp trao đổi chéo kép với một lớp bố mẹ. Một trao đổi chéo ở cả hai khoảng đổi chỗ gene giữa, trong khi để hai gene ngoài ở nguyên chỗ cũ. Vậy lớp trao đổi chéo kép chỉ khác lớp bố mẹ ở gene giữa. Xếp chúng cạnh nhau: lớp bố mẹ là $a\,b\,c$, cả ba đột biến; lớp trao đổi chéo kép là $a\,b$, đột biến về $a$ và $b$ nhưng kiểu dại về $c$. Gene duy nhất đã lật là $c$. Do đó $c$ là gene giữa, và thứ tự là $a$, $c$, $b$.

::: figure fig:g1-09-gene-order {fig=g1-09-gene-order width=0.95 alt="Hai nhiễm sắc thể vẽ chồng lên nhau, với ba vị trí gene thẳng hàng theo các cột tiêu đề a, b và c. Nhiễm sắc thể trên là lớp bố mẹ: cả ba chấm đều đặc. Nhiễm sắc thể dưới là một lớp trao đổi chéo kép: chấm a và b đặc nhưng chấm c rỗng. Một vòng nét đứt quanh cột c đánh dấu gene duy nhất khác nhau giữa hai nhiễm sắc thể, với chú thích chỉ gene giữa khác. Một mũi tên chỉ xuống một đường thẳng đơn mang a, rồi c, rồi b, ghi thứ tự thật a c b."}
Gene giữa, tìm bằng mắt. Nhiễm sắc thể bố mẹ đột biến ở cả ba gene. Nhiễm sắc thể trao đổi chéo kép đột biến ở $a$ và $b$ nhưng kiểu dại ở $c$: chỉ gene giữa đã dịch chuyển. Gene nào khác nhau giữa một lớp bố mẹ và một lớp trao đổi chéo kép thì gene đó nằm ở giữa.
:::

Quy tắc đúng là nhờ cách các trao đổi chéo hoạt động. Một trao đổi chéo đơn ở một khoảng tách gene ở một bên của nó khỏi hai gene ở bên kia. Tuy nhiên một trao đổi chéo ở cả hai khoảng với vào và nhấc ra chỉ mẩu nằm giữa chúng, mẩu mang gene giữa, rồi đặt nó trở lại theo chiều ngược. Hai gene ngoài vẫn ở với các bạn ban đầu của chúng. Vậy gene giữa, và chỉ gene giữa, là gene mà một trao đổi chéo kép dời khỏi các gene bên cạnh bố mẹ của nó.

::: check chk:g1-09-find-middle
Trong một phép lai ba điểm các lớp bố mẹ là $d\,e\,f$ và $+\,+\,+$, và hai lớp hiếm nhất là $d\,f$ và $e$. Gene nào nằm ở giữa, và làm sao bạn biết? Hãy viết thứ tự của ba gene.
:::

::: check chk:g1-09-why-rarest
Vì sao các lớp trao đổi chéo kép luôn là hai lớp hiếm nhất trong tám? Sẽ có nghĩa gì nếu một lớp bạn tưởng là trao đổi chéo kép hoá ra lại phổ biến như một lớp trao đổi chéo đơn?
:::
