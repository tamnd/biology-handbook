---
title: Đốm từ hai chất
source: content/F5-mathematical-models-in-biology/13-space/06-spots-from-two-substances.md
source_hash: "c57a4d32"
translator: agent:f5-ch13
reviewed_by: ""
---

Bây giờ đến lượt con cá. Làm sao trộn lại có thể tạo ra hoa văn? Với một chất trên một nền đồng đều thì không thể. Đồi mất đi, chỗ trũng được thêm, và thế là hết ngọn đồi. Ý tưởng của Turing năm 1952 là lấy *hai* chất làm thay đổi lẫn nhau [@turing1952].

## Một tế bào với chất hoạt hoá và chất ức chế

Hãy nghĩ đến một tế bào trong da của một con cá. Nó làm ra hai chất.

- *Chất hoạt hoá* làm ra thêm chính nó, và nó cũng làm ra thêm chất thứ hai.
- *Chất ức chế* lấy bớt chất hoạt hoá đi, và nó cũng tự phai dần.

Ở một mức nào đó của cả hai chất, phần làm ra và phần mất đi cân bằng nhau. Gọi $u$ là phần chất hoạt hoá cao hơn mức ấy, và $w$ là phần tương tự của chất ức chế. Hãy lấy các quy tắc tự đặt ra sau đây, với giờ là đơn vị thời gian:

<!-- bhb:allow U003 the numbers in the rules are rates in units of one per hour -->
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = u - 2w, \qquad \frac{\mathrm{d}w}{\mathrm{d}t} = 2u - 3w. $$ {#eq:f5-13-one-cell}

Hãy đẩy chất hoạt hoá lên một chút, $u = 1$ và $w = 0$, rồi theo các quy tắc với những bước 0,1 giờ. Bước đầu tiên cho $u = 1 + 0.1 \times 1 = 1.1$ và $w = 0 + 0.1 \times 2 = 0.2$.

| Thời gian, giờ | 0 | 0,1 | 0,2 | 0,3 | 1 | 2 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Chất hoạt hoá $u$ | 1 | 1,10 | 1,17 | 1,22 | 1,12 | 0,66 | 0,15 |
| Chất ức chế $w$ | 0 | 0,20 | 0,36 | 0,49 | 0,78 | 0,54 | 0,13 |

Lúc đầu chất hoạt hoá tăng. Rồi chất ức chế đuổi kịp và kéo nó xuống, và cả hai trở về mức cân bằng. Trạng thái này là bền, theo nghĩa của Chương 5, Đường pha và mặt phẳng pha.

## Hai tế bào và một vách có lỗ

Hãy đặt hai tế bào như thế cạnh nhau. Tế bào trái bắt đầu cao hơn mức cân bằng, $u = 1$, còn tế bào phải thấp hơn cũng chừng ấy, $u = -1$. Chúng luôn là ảnh gương của nhau, nên ta chỉ theo tế bào trái.

Trên vách ngăn giữa chúng có những cái lỗ. Tế bào trái ở mức $u$ và tế bào phải ở mức $-u$, nên *hiệu số* là $2u$. Nếu mỗi giờ các lỗ cho phần $m$ của hiệu số đi qua, thì tế bào trái mất $2mu$ mỗi giờ.

*Lần thử thứ nhất: lỗ cho cả hai chất*, với $m = 0.5$ cho mỗi chất. Khi đó mỗi giờ tế bào trái còn mất thêm $u$ chất hoạt hoá và $w$ chất ức chế.

*Lần thử thứ hai: lỗ chỉ cho chất ức chế đi qua*, với $m = 1$:

$$ \frac{\mathrm{d}u}{\mathrm{d}t} = u - 2w, \qquad \frac{\mathrm{d}w}{\mathrm{d}t} = (2u - 3w) - 2w. $$

Bạn chờ đợi điều gì? Đây là chất hoạt hoá trong tế bào trái, vài bước đầu tính bằng tay, rồi tính bằng máy.

| Thời gian, giờ | 0 | 0,1 | 0,2 | 0,3 | 1 | 2 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Lỗ cho cả hai chất | 1 | 1,00 | 0,96 | 0,90 | 0,38 | 0,07 | 0,00 |
| Lỗ cho chất ức chế | 1 | 1,10 | 1,17 | 1,22 | 1,48 | 1,87 | 2,98 |

Hãy nhìn hàng cuối. Chất ức chế làm điều mà sự trộn luôn làm: nó trở nên đều hơn. Thế mà hiệu số của chất hoạt hoá lại *lớn lên*. Tế bào trái đi lên và tế bào phải đi xuống.

## Vì sao chỗ rò làm sự khác biệt lớn thêm

Hãy theo câu chuyện của @fig:f5-13-two-cells trọn một vòng.

::: mechanism mech:f5-13-pattern-from-mixing (Một chỗ rò có thể làm sự khác biệt lớn lên như thế nào)
1. *Tình cờ.* Tình cờ, tế bào trái có nhiều chất hoạt hoá hơn tế bào phải một chút.
2. *Làm ra.* Chất hoạt hoá làm ra thêm chính nó, và nó làm ra chất ức chế. Vậy tế bào trái cũng có nhiều chất ức chế hơn.
3. *Rò qua.* Chất ức chế rò qua vách. Bên trái, giờ còn ít hơn mức tế bào trái cần để ghìm chất hoạt hoá của nó xuống. Bên phải thì có nhiều hơn mức tế bào phải chịu được.
4. *Lớn lên.* Bên trái chất hoạt hoá tăng, bên phải nó giảm. Sự khác biệt lớn hơn trước, và câu chuyện bắt đầu lại.

::: figure fig:f5-13-two-cells {fig=f5-13-two-cells width=1 alt="Bốn khung, mỗi khung có hai tế bào và trong mỗi tế bào có hai cột, một cho chất hoạt hoá và một cho chất ức chế. Khung a, tình cờ: chất hoạt hoá bên trái cao hơn một chút. Khung b, làm ra: tế bào trái có nhiều hơn ở cả hai chất. Khung c, rò qua: một mũi tên đưa chất ức chế sang phải, và hai cột của nó trở nên gần bằng nhau. Khung d, lớn lên: chất hoạt hoá bên trái cao và bên phải thấp."}
Một vòng quay của bánh xe. Chỉ chất ức chế đi qua vách. Đường đứt nét là mức cân bằng. Hình vẽ với các độ cao tự đặt ra.
:::
:::

Khi nào điều này xảy ra? Hãy dùng mẹo của Chương 6, Liên kết và enzyme: ở ranh giới giữa lớn lên và tắt đi, các thay đổi diễn ra chậm, nên hãy đặt tốc độ của chất ức chế bằng không.

::: derivation der:f5-13-when-a-difference-grows (Khi nào sự khác biệt lớn lên?) {lean="none: a worked case of two linear rules with chosen numbers; the numbers are checked on the page"}
Chỉ chất ức chế đi qua, với phần $m$ mỗi giờ. Trong tế bào trái, nó mất $3w$ do phai dần và $2mw$ qua vách. Nó đứng yên khi
$$ 2u = (3 + 2m) \, w, \qquad \text{so} \qquad w = \frac{2u}{3 + 2m}. $$
Đặt kết quả ấy (*so* nghĩa là vậy thì) vào quy tắc của chất hoạt hoá:
<!-- bhb:allow U003 the numbers in the rules are rates in units of one per hour -->
$$ \frac{\mathrm{d}u}{\mathrm{d}t} = u - 2 \times \frac{2u}{3 + 2m} = \left( 1 - \frac{4}{3 + 2m} \right) u. $$
Cái ngoặc quyết định. Khi không có lỗ, $m = 0$, nó là $1 - 4/3 = -0.33$, và sự khác biệt tắt đi. Tại $m = 0.5$ nó là $1 - 4/4 = 0$. Tại $m = 1$ nó là $1 - 4/5 = 0.2$, và sự khác biệt lớn lên.
:::

Phép tính chính xác, không dùng mẹo, cho cùng ranh giới ấy và mức tăng 0,24 mỗi giờ khi $m = 1$. Còn nếu chất hoạt hoá cũng rò với cùng một phần thì sao? Khi đó cái ngoặc là $1 - 2m - 4/(3 + 2m)$, bắt đầu ở $-0.33$ và chỉ có giảm.

::: definition def:f5-13-diffusion-driven (Mất ổn định do khuếch tán) {lean="none: a name in words; the two boxes of the text show it with numbers"}
Một trạng thái cân bằng có sự **mất ổn định do khuếch tán** khi nó bền chừng nào mọi thứ còn được trộn đều, và trở nên không bền vì các chất lan với tốc độ khác nhau.
:::

Vậy câu hỏi thứ hai của chương có một câu trả lời thận trọng. Chỉ trộn thì không tạo ra đốm. Hai chất tác động lên nhau, *và* được trộn với tốc độ khác nhau, thì có thể. Và các tế bào phải nuôi phản ứng ấy suốt. Hãy cắt nguồn cung, và sự trộn sẽ thắng.

## Vì sao hoa văn có một bề rộng

Một tấm da có nhiều hơn hai tế bào. Hãy lấy một hàng dài các tế bào, và cho cả chất hoạt hoá lan đi, với hệ số khuếch tán $D_u$, còn chất ức chế với $D_w$. Bây giờ những khác biệt nào lớn lên?

Trong các sọc *hẹp*, ngay cả chất hoạt hoá chậm chạp cũng trở nên đều. Trong một sọc *rộng*, chất ức chế không có chỗ nào để đi, nên mỗi phần lại là một tế bào riêng lẻ trở về mức cân bằng. Ở giữa hai loại ấy có một bề rộng lớn lên nhanh nhất.

Hãy lấy một làn sóng gồm các sọc, với độ dài $L$ từ sọc này đến sọc kế tiếp. Trộn làm nó mờ đi với tốc độ bằng $(2\pi/L)^2$ nhân với hệ số khuếch tán, vì mỗi đạo hàm của một làn sóng kéo xuống một thừa số $2\pi/L$. Bảng dưới cho cái ngoặc của phần dẫn giải với $D_u = 1$ và $D_w = 20$, tính bằng bình phương bề rộng một tế bào mỗi giờ.

| Độ dài $L$, số tế bào | 5 | 7 | 10 | 14 | 20 | 40 |
| --- | --- | --- | --- | --- | --- | --- |
| Mức tăng của sự khác biệt mỗi giờ | -0,70 | -0,01 | 0,24 | 0,23 | 0,10 | -0,17 |

Các sọc cách nhau khoảng mười tế bào thắng, còn các sọc cách nhau năm hay bốn mươi tế bào thì mờ đi. Bề rộng ấy đến từ các phản ứng và từ hai hệ số khuếch tán. Một thân dài gấp đôi có số sọc gấp đôi, chứ *không* có những sọc rộng gấp đôi. Bây giờ hãy nhìn lại con cá chim.

Trong ví dụ này, hoa văn chỉ xuất hiện khi $D_w$ lớn hơn 9 lần $D_u$ (một bài tập tìm ra con số này). Với các phản ứng khác, ranh giới nằm ở chỗ khác, nhưng chất ức chế phải là chất nhanh hơn: giúp đỡ ở gần, cản trở ở xa. Alfred Gierer và Hans Meinhardt đi đến cùng quy tắc ấy năm 1972 [@gierer1972].

@fig:f5-13-patterns cho thấy cả một tấm da gồm 60 nhân 60 tế bào trong máy tính.

::: figure fig:f5-13-patterns {fig=f5-13-patterns width=1 alt="Ba bản đồ hình vuông của chất hoạt hoá, chỗ đậm là chỗ có nhiều hơn. Khung a, chất ức chế nhanh gấp 5: không có hoa văn. Khung b, nhanh gấp 20: các sọc uốn lượn cách nhau khoảng mười tế bào. Khung c, giống thế nhưng thêm một số hạng: các đốm đậm, phần lớn hình tròn, cách nhau khá đều."}
Ba lần chạy của một chương trình nhỏ với các quy tắc của phần này, bắt đầu từ những khác biệt tí xíu do ngẫu nhiên. Một số hạng nữa chặn sự lớn lên khi khác biệt đã lớn. (a) $D_w/D_u = 5$. (b) $D_w/D_u = 20$. (c) Như (b), nhưng chất hoạt hoá tự giúp mình ở trên mức cân bằng nhiều hơn một chút so với ở dưới. Mọi con số đều là tự đặt ra.
:::

Hoá học có một hoa văn như thế trong đĩa. Năm 1990, nhóm của Patrick De Kepper ở Bordeaux thấy những đốm đứng yên trong một tấm gel được nuôi bằng hoá chất mới từ hai phía [@castets1990]. Ở động vật, câu hỏi khó hơn.

::: check chk:f5-13-both-the-same
Có người nói: "Tôi lắc hai tế bào mạnh đến mức cả hai chất ở hai bên như nhau." Hoa văn sẽ ra sao?
:::

::: check chk:f5-13-cut-the-fish
Giả sử da của một con cá theo @fig:f5-13-patterns (b), với các sọc cách nhau 2 milimét. Con cá dài 10 milimét, rồi 20. Mỗi lúc nó có khoảng bao nhiêu sọc?
:::
