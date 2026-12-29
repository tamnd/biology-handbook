---
title: Bài tập
source: content/F5-mathematical-models-in-biology/13-space/exercises.md
source_hash: "a596c25e"
translator: agent:f5-ch13
reviewed_by: ""
---

Trước hết hãy vẽ một dãy ô hay một bản đồ nhỏ. Một máy tính bỏ túi là đủ.

::: exercise exr:f5-13-one-more-step {level=1 kind=computation}
Bảy ô liền nhau chứa 0, 0, 0, 100, 0, 0, 0 con bọ. Trong mỗi bước, một phần mười của mỗi ô sang trái và một phần mười sang phải.

1. Hãy tính hai bước.
2. Trung bình bình phương khoảng cách là bao nhiêu sau một bước, và sau hai bước?
3. $D$ bằng bao nhiêu, tính bằng ô bình phương mỗi bước?
:::

::: exercise exr:f5-13-read-the-table {level=1 kind=data}
Hãy dùng bảng bán kính trong @sec:the-muskrat-draws-a-straight-line.

1. Từ 1909 đến 1927, rìa đi được bao nhiêu kilômét, và mỗi năm bao nhiêu?
2. Trung bình mỗi năm chuột xạ hương chiếm thêm bao nhiêu đất, từ 1909 đến 1911, và từ 1920 đến 1927?
3. Vì sao câu trả lời cho 1 và 2 không mâu thuẫn với nhau?
:::

::: exercise exr:f5-13-three-fronts {level=1 kind=computation}
Hãy tính tốc độ $2\sqrt{rD}$ và bề rộng $\sqrt{D/r}$, có đơn vị. Mọi con số đều là tự đặt ra.

1. Một loài rêu: $r = 0.5$ mỗi năm, $D = 2$ m² mỗi năm.
2. Một allele: $s = 0.04$ mỗi thế hệ, $D = 25$ km² mỗi thế hệ.
:::

::: exercise exr:f5-13-hill-or-hollow {level=1 kind=context}
Mật độ của một loài ốc sên dọc một hàng rào cây là 10, 12, 14, 9, 4, 4, 4 trong bảy ô. Không con nào sinh ra và không con nào chết.

1. Trong năm ô bên trong, ở bước kế tiếp số ốc sẽ tăng ở ô nào, giảm ở ô nào, và giữ nguyên ở ô nào?
2. Ở một trong các ô, ốc sên đi qua suốt mà số ốc vẫn giữ nguyên. Đó là ô nào, và nhiều con hơn đi về hướng nào?
:::

::: exercise exr:f5-13-units-of-d {level=1 kind=estimation}
Một con nhím gai đi lang thang sao cho sau một đêm nó cách chỗ xuất phát khoảng 300 mét, đo dọc một hướng. Hãy xem mỗi đêm là một lần xuất phát mới.

1. Hãy tính $D$ theo mét vuông mỗi đêm từ $2Dt$.
2. Sau 30 đêm nó đi xa được bao nhiêu?
3. Giả sử trên thực tế nhím gai trở về cùng những khu vườn cũ. Con số của bạn cho 30 đêm khi ấy quá lớn hay quá nhỏ, và vì sao?
:::

::: exercise exr:f5-13-halve-the-growth {level=2 kind=computation}
Mặt sóng của một loài bọ ăn gỗ cây tiến 12 kilômét mỗi năm. Các con số là tự đặt ra.

1. Kế hoạch A giảm một nửa tốc độ tăng trưởng ở mặt sóng. Khi đó mặt sóng đi nhanh chừng nào?
2. Kế hoạch B hạ hệ số khuếch tán còn một phần tư, vì không ai chở củi đi nữa. Bây giờ nhanh chừng nào?
3. Kế hoạch C giảm một nửa số bọ ở những nơi đã đầy. Theo công thức, bây giờ nhanh chừng nào? Người ta nên làm việc ở phần nào của bản đồ?
:::

::: exercise exr:f5-13-judge-the-pair {level=2 kind=context}
Hãy lấy cặp thứ ba của chuột xạ hương, $r = 1.39$ mỗi năm và $D = 22.97$ km² mỗi năm, và tốc độ đã thấy là 11,3 km mỗi năm.

1. Hãy tính $2\sqrt{rD}$.
2. Một người bạn nói: "Khớp hoàn hảo, vậy mô hình đúng." Trước hết bạn muốn biết gì về hai con số ấy?
3. Giả sử $D$ được tìm bằng cách đảo công thức lại. Khi đó sự khớp cho thấy điều gì?
:::

::: exercise exr:f5-13-from-front-to-d {level=2 kind=computation}
Mặt sóng của một loài chuột chù bịa ra tiến 6 kilômét mỗi năm, và tốc độ tăng trưởng của nó là 0,9 mỗi năm.

1. Hãy tính $D$.
2. Theo $\sqrt{D/r}$, mặt sóng rộng bao nhiêu?
3. Những con chuột chù non được theo dõi di chuyển trung bình sao cho $D$ là 2 km² mỗi năm. Bạn kết luận gì?
:::

::: exercise exr:f5-13-two-cells-by-hand {level=2 kind=computation}
Hãy lấy hai tế bào của @sec:spots-from-two-substances với lỗ cho chất ức chế, $m = 1$, và các bước 0,1 giờ. Lần này khởi đầu khác: $u = 0$ và $w = 1$ trong tế bào trái. Vậy tế bào trái có quá nhiều *chất ức chế*.

1. Hãy tính hai bước đầu.
2. Cuối cùng chất hoạt hoá thắng ở tế bào nào, và vì sao?
:::

::: exercise exr:f5-13-which-wall {level=2 kind=context}
Người ta đặt bốn loại vách giữa hai tế bào: (a) không có lỗ, (b) lỗ cho cả hai chất như nhau, (c) lỗ chỉ cho chất ức chế, với $m = 0.3$, (d) lỗ chỉ cho chất ức chế, với $m = 2$.

1. Dùng phần dẫn giải để nói với mỗi vách, một khác biệt nhỏ có lớn lên không.
2. Điều gì xảy ra khi lỗ chỉ cho chất hoạt hoá đi qua? Hãy đoán trước, rồi tính tốc độ với $m = 0.1$: chất hoạt hoá mất $0.2u$ còn chất ức chế không mất gì qua vách.
:::

::: exercise exr:f5-13-stripes-of-a-tail {level=2 kind=estimation}
Một mô hình tạo ra các sọc cách nhau 1,5 milimét, trên cơ thể có kích thước bất kì.

1. Có bao nhiêu sọc trên một thân dài 9 milimét, và trên một thân dài 60 milimét?
2. Trên một cái đuôi mảnh rộng 1 milimét, cùng mô hình ấy tạo ra những vòng, còn trên thân rộng nó có thể tạo ra đốm. Hãy giải thích vì sao trên cái đuôi mảnh không thể có đốm.
3. Giả sử một con mèo khi còn nhỏ và khi trưởng thành có cùng số đốm. Điều này nói gì về lúc hoa văn được tạo ra?
:::

::: exercise exr:f5-13-design-a-test {level=2 kind=context}
Một loài ốc nhỏ lan dọc bờ tường của một con kênh. Hãy lập kế hoạch cho một phép thử công bằng của $2\sqrt{rD}$.

1. Bạn đo $r$ thế nào, đo $D$ thế nào, và đo tốc độ thế nào?
2. Hai kết quả nào sẽ cho bạn biết rằng mô hình sai?
3. Trong một con kênh có thuyền qua lại, giả định nào làm bạn lo nhất?
:::

::: exercise exr:f5-13-front-in-a-circle {level=3 kind=derivation}
Chuột xạ hương lan theo mọi hướng, chứ không dọc một đường thẳng. Ở xa chỗ xuất phát và khi còn ít con, mật độ của chúng tại khoảng cách $R$ từ chỗ xuất phát là
$$ N = \frac{N_0}{4\pi D t} \, \mathrm{e}^{\,rt - R^2/(4Dt)}. $$
Phân số đầu tiên là sự loãng dần của đám chuột, và $\mathrm{e}^{rt}$ là tăng trưởng.

1. Một người quan sát nhận ra các con vật khi mật độ đạt một giá trị cố định $N_1$. Hãy lấy lôgarit và giải ra $R^2$.
2. Hãy chứng tỏ $R/t$ tiến gần đến $2\sqrt{rD}$ sau một thời gian dài.
3. Số hạng có lôgarit của $t$ làm $R$ nhỏ hơn một chút. Vậy trong những năm đầu, mặt sóng nhanh hơn hay chậm hơn $2\sqrt{rD}$?
:::

::: exercise exr:f5-13-nine-times-faster {level=3 kind=derivation}
Một hàng dài các tế bào tuân theo các quy tắc $u - 2w$ và $2u - 3w$. Với một làn sóng gồm các sọc, gọi $s = D_u(2\pi/L)^2$ là tốc độ chất hoạt hoá mờ đi do trộn, và $d = D_w/D_u$. Khi đó chất ức chế mờ đi do trộn với tốc độ $ds$.

1. Hãy cho chất ức chế đứng yên và chứng tỏ sự khác biệt lớn lên khi $(1 - s)(3 + ds) > 4$.
2. Hãy khai triển. Với $s$ nào thì vế trái lớn nhất?
3. Hãy chứng tỏ giá trị lớn nhất ấy vượt quá 4 chỉ khi $d > 9$.
:::

::: exercise exr:f5-13-smallest-pond {level=3 kind=derivation}
Một đoạn bờ có chiều dài $L$ thích hợp cho một loài ốc, và ở ngoài đoạn ấy con ốc nào cũng chết ngay. Ở bên trong, mật độ tuân theo @eq:f5-13-edge. Hãy thử $N = A(t) \sin(\pi x/L)$, bằng không ở cả hai đầu.

1. Hãy chứng tỏ $A$ thay đổi với tốc độ $r - D\pi^2/L^2$ tính trên mỗi con.
2. Đoạn bờ phải dài bao nhiêu để đàn ốc không chết hết? Hãy so nó với $\sqrt{D/r}$.
3. Hãy tính với $r = 1$ mỗi năm và $D = 0.01$ km² mỗi năm. Điều này nói gì về những khu bảo tồn nhỏ?
:::
