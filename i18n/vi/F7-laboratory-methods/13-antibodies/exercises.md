---
title: Bài tập
source: content/F7-laboratory-methods/13-antibodies/exercises.md
source_hash: "29b9e11d"
translator: agent:f7-ch13
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số liệu tự đặt thì có ghi rõ.

::: exercise exr:f7-13-which-use {level=1 kind=context}
Với mỗi câu hỏi, hãy chọn bản thấm, giếng hay nhuộm, và nêu một lí do.

1. Một protein được làm ra ở những tế bào nào của chiếc lá?
2. 150 mẫu nấm men chứa bao nhiêu X?
3. Protein có bị cắt thành một dạng ngắn hơn không?
4. Protein có đi vào nhân khi tế bào được sưởi ấm không?
:::

::: exercise exr:f7-13-grip-and-crowd {level=2 kind=computation}
*Số liệu tự đặt.* Một kháng thể giữ X với hằng số phân li $\qty{2}{nM}$ và giữ Z với $\qty{200}{nM}$. Một tế bào có 500 phân tử X và 20 000 phân tử Z. Giả sử kháng thể thừa rất nhiều.

1. Ở $\qty{20}{nM}$ kháng thể, bao nhiêu phần của X và của Z bị chiếm? Có bao nhiêu kháng thể ngồi trên mỗi loại?
2. Làm lại với $\qty{2}{nM}$.
3. Ở nồng độ nào trong hai nồng độ, bức hình tốt hơn? Cái giá là gì?
:::

::: exercise exr:f7-13-how-many-in-a-cell {level=2 kind=estimation}
Năm 1979, Towbin và cộng sự thấy được $\qty{100}{pg}$ protein trên tờ màng của họ [@towbin1979]. Giả sử bản thấm của bạn cũng làm được thế. Một làn chứa dịch của khoảng 10 triệu tế bào. Protein nặng 50 kDa.

1. 100 pg là bao nhiêu phân tử?
2. Một tế bào phải có bao nhiêu phân tử thì vạch mới thấy được?
3. Một tế bào nấm men có vài chục triệu phân tử protein. Protein này ít nhất phải chiếm khoảng bao nhiêu phần?
:::

::: exercise exr:f7-13-read-a-cut-figure {level=1 kind=context}
Một bài báo cho xem hai dải hẹp. Dải trên ghi "X" và dải dưới ghi "Pgk1". Không có thang, và dòng chữ viết "một bản thấm tiêu biểu".

1. Nêu ba điều mà bạn không thấy được.
2. Viết một câu lịch sự cho các tác giả, trong đó bạn hỏi xin điều quan trọng nhất.
:::

::: exercise exr:f7-13-plate-of-yeast {level=2 kind=data}
*Số liệu tự đặt.* Dùng bảng ở @ex:f7-13-read-the-curve. Giữa hai điểm, hãy giả định một đường thẳng.

1. Một mẫu cho 0,45. Nó chứa bao nhiêu X?
2. Một mẫu thứ hai đã được pha loãng mười lần và cho 1,00. Trước đó nó chứa bao nhiêu X?
3. Mẫu thứ ba cho 0,03. Bạn viết gì vào bảng?
4. Mẫu thứ tư cho 2,46. Bạn làm gì?
:::

::: exercise exr:f7-13-spike-in-the-well {level=2 kind=computation}
*Số liệu tự đặt.* Một dịch thực vật cho $\qty{4.0}{ng/mL}$ của một protein. Vào một phần khác người ta thêm $\qty{10.0}{ng/mL}$, và phần ấy cho $\qty{9.0}{ng/mL}$.

1. Bao nhiêu phần của lượng đã thêm được tìm lại?
2. Lượng đã sửa trong dịch là bao nhiêu, nếu protein của dịch cũng bị mất theo cùng cách?
3. Dịch được pha loãng năm lần, và giờ một lượng thêm vào được tìm lại đủ. Nguyên nhân có lẽ là gì?
:::

::: exercise exr:f7-13-hidden-rise {level=2 kind=derivation}
Trong một giếng, X cho tín hiệu $x$, và một protein sai luôn cộng thêm $w$. Sau khi xử lí, X lớn gấp $r$ lần, với $r > 1$.

1. Chứng tỏ rằng cái giếng báo hệ số $(r x + w)/(x + w)$.
2. Chứng tỏ rằng nó luôn nhỏ hơn $r$ khi $w > 0$.
3. Cái giếng báo 1,5, và bản thấm cho thấy $r = 3$. So với $x$ thì $w$ lớn bao nhiêu?
:::

::: exercise exr:f7-13-brown-count {level=1 kind=data}
*Số liệu tự đặt.* Trong các lát cắt của giun, bạn đếm các tế bào bắt màu.

| Lát | số tế bào | bắt màu |
| --- | --- | --- |
| bình thường, cả hai kháng thể | 250 | 90 |
| bình thường, chỉ kháng thể thứ hai | 200 | 4 |
| mất gene, cả hai kháng thể | 240 | 12 |

1. Tính ba tỉ lệ.
2. Bao nhiêu phần các tế bào bắt màu ở hàng thứ nhất có thể là nhờ protein ấy?
3. So với bảng ở @ex:f7-13-three-slices. Bạn sẽ dùng kháng thể nào, và vì sao?
:::

::: exercise exr:f7-13-label-and-truth {level=2 kind=data}
Trong nghiên cứu ở @ev:f7-13-bottles-on-trial, các công ty đã giới thiệu 578 lọ cho bản thấm. Trong số này 44 phần trăm vượt qua, 35 phần trăm cho vạch đúng kèm những vạch khác, và 21 phần trăm hỏng.

1. Đó là bao nhiêu lọ?
2. Với nhóm nào trong ba nhóm, bản thấm vẫn dùng được nếu cẩn thận? Bạn sẽ không lấy nhóm này cho cách dùng nào?
3. Trong 143 lọ được giới thiệu để kéo protein ra khỏi dịch, 58 phần trăm làm được, và trong 471 lọ không được giới thiệu, 37 phần trăm làm được. Hãy nói trong một câu lời giới thiệu ấy đáng giá bao nhiêu.
:::

::: exercise exr:f7-13-value-by-hand {level=1 kind=computation}
*Số liệu tự đặt.* Một phép thử kháng thể cho 80 phần trăm lọ tốt và 5 phần trăm lọ xấu vượt qua.

1. Trong 500 lọ có 100 lọ tốt. Bao nhiêu lọ tốt và bao nhiêu lọ xấu vượt qua? Một tiếng "có" đáng giá bao nhiêu?
2. Nó đáng giá bao nhiêu nếu 250 trong 500 lọ là tốt?
3. Hãy khớp câu trả lời thứ nhất với công thức ở @prop:f7-13-value-of-a-positive.
:::

::: exercise exr:f7-13-when-is-yes-half {level=2 kind=derivation}
Dùng công thức ở @prop:f7-13-value-of-a-positive.

1. Với $q$ nào thì một tiếng "có" đáng giá đúng một nửa? Hãy viết $q$ theo $s$ và $f$.
2. Tính nó với $s = 0.9$ và $f = 0.2$, rồi với $f = 0.01$.
3. Công thức cho gì khi $s = f$? Điều này nói gì về phép thử?
:::

::: exercise exr:f7-13-repeat-with-chance {level=3 kind=derivation}
Một lọ xấu có thể vượt qua vì hai lí do. Với một phần $a$ các lọ xấu có một lí do lâu bền, một protein sai có đúng kích thước: chúng lần nào cũng vượt qua. Các lọ xấu khác vượt qua nhờ may rủi, với tỉ lệ $b$, mỗi lần lại rút thăm mới. Các lọ tốt lần nào cũng vượt qua.

1. Chứng tỏ rằng sau một phép thử, phần lọ xấu vượt qua là $a + (1 - a) b$, và sau $k$ phép thử là $a + (1 - a) b^k$.
2. Lấy $a = 0.1$, $b = 0.2$ và 1 000 lọ, trong đó 400 lọ tốt. Một tiếng "có" đáng giá bao nhiêu sau 1, 2 và 5 phép thử?
3. Nó tiến về giá trị nào khi bạn làm lại mãi? Điều gì sẽ nâng nó lên hơn nữa?
:::

::: exercise exr:f7-13-plan-with-little-money {level=3 kind=context}
Bạn nghiên cứu một protein của một loài cây và tìm thấy bốn kháng thể đang bán. Bạn có tiền cho hai cái và cho một thí nghiệm khác. Bạn muốn biết protein nằm ở những tế bào nào của rễ.

1. Bạn tìm gì trước khi mua? Hãy nêu ba nơi hay ba loại bằng chứng.
2. Hãy lập kế hoạch cho các lát mô, với mọi đối chứng. Với mỗi đối chứng, nói nó gỡ nghi ngờ nào.
3. Giả sử không có cây nào mất gene ấy. Cái gì thế chỗ nó, và điều gì còn bỏ ngỏ?
:::

::: exercise exr:f7-13-real-figure {level=3 kind=data}
Hãy tìm một bài báo về nấm men, về giun hay về một loài cây mà bạn đọc được miễn phí và có in một bản thấm. Chọn một ô hình.

1. Viết ra điều đã được đo và những vạch bạn thấy.
2. Liệt kê các đối chứng đang có. Với mỗi đối chứng, nêu nghi ngờ mà nó gỡ được.
3. Nêu đối chứng quan trọng nhất còn thiếu. Hãy tìm cả trong các tệp kèm theo.
4. Tuyên bố chính có đổ không, nếu kháng thể sai? Hay trong bài báo có một cách thứ hai?
:::
