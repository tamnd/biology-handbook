---
title: Dấu ngã nghĩa là gì
source: content/F6-programming-for-biologists/15-reading-r/03-what-the-tilde-means.md
source_hash: "40322f3d"
translator: agent:f6-ch15
reviewed_by: ""
---

Một nhóm thực địa đứng bên chiếc tổ với cây thước, còn cân lò xo thì đã hỏng. Họ đo được cánh chèo. Họ nên chờ đợi khối lượng nào? Bạn đã giải loại bài này ở Chương 5, Nhiều thứ cùng lúc, với vùng đất dương rung và một hàm của chính bạn, `fitLine`. Với chim cánh cụt, bạn sẽ gọi nó bằng hai *slice*, một chứa chiều dài cánh chèo và một chứa khối lượng.

Trong R, bạn không nêu tên hai *slice*. Bạn viết một câu hỏi:

```r file=examples/F6/c15birds/tilde.R.txt region=tilde
source("birds.R")

line <- lm(mass ~ flipper, data = birds)
line
```

```text file=examples/F6/c15birds/session.txt region=tilde
$ Rscript tilde.R

Call:
lm(formula = mass ~ flipper, data = birds)

Coefficients:
(Intercept)      flipper
   -5780.83        49.69
```

`lm` là viết tắt của "linear model", mô hình tuyến tính. Nó khớp một đường thẳng theo [[least-squares|bình phương tối thiểu]], như `fitLine`, và `data = birds` nói phải tìm các tên `mass` và `flipper` trong bảng nào.

::: definition def:f6-15-model-formula (Công thức mô hình) {lean="none: a notation of a programming language, not a statement of mathematics"}
**Công thức mô hình** là một biểu thức của R có dấu ngã, `~`. Biến ở bên trái được mô hình hoá theo các số hạng ở bên phải.
:::

Hãy đọc dấu ngã là "được mô hình hoá theo" [@rformula2026]. Công thức `mass ~ flipper` nói: khối lượng được mô hình hoá theo chiều dài cánh chèo. Nó không phải là một phương trình, và R không tính gì khi đọc nó. Nó phân vai. Bên trái là thứ bạn muốn giải thích hoặc muốn đoán trước. Bên phải là thứ bạn dùng để làm việc ấy.

## Từ công thức đến con số

Công thức không có con số nào, và `lm` đi tìm chúng. Kết quả cho hai số, dưới chữ `Coefficients`, nghĩa là các hệ số:

- `flipper`, 49,69: đây là độ dốc. Khi cánh chèo dài thêm 1 mm, đường thẳng lên thêm 49,69 g.
- `(Intercept)`, -5780,83: đây là tung độ gốc, độ cao của đường thẳng ở chỗ cánh chèo dài 0.

Vậy kết quả ấy là đường thẳng

$$
\text{mass} = -5780.83 + 49.69 \times \text{flipper}.
$$

Hãy thử với cánh chèo dài 200 mm: $49.69 \times 200 = 9938$, và $9938 - 5780.83 = 4157.17$. Nhóm thực địa nên chờ đợi khoảng 4 160 g, và một con chim riêng lẻ có thể cách số này vài trăm gam.

Còn tung độ gốc? Không nơi nào có một con chim cánh cụt không có cánh chèo và có khối lượng âm. Cánh chèo ngắn nhất trong bảng dài 172 mm, và ở 0 mm thì đường thẳng đã bỏ lại đàn chim từ lâu. Đây là [[extrapolation|ngoại suy]], và hàng `(Intercept)` có mặt vì một đường thẳng cần một tung độ gốc, không phải vì nó tả một con chim.

Bạn không viết tung độ gốc trong công thức mà nó vẫn đến. R thêm nó vào mọi công thức, và `mass ~ flipper - 1` lấy nó ra [@rformula2026].

## Hai vế không ngang nhau

Với dấu bằng, bạn có thể đổi hai vế cho nhau. Hãy thử với dấu ngã:

```r file=examples/F6/c15birds/swapped.R.txt region=swapped
swapped <- lm(flipper ~ mass, data = birds)
coef(swapped)
```

```text file=examples/F6/c15birds/session.txt region=swapped
$ Rscript swapped.R
 (Intercept)         mass
136.72955927   0.01527592
```

Độ dốc giờ là 0,0153 mm cho 1 g. Nếu đây vẫn là đường thẳng cũ nhìn từ phía bên, thì 1 chia cho 0,01527592 phải trả lại 49,69. Nó cho 65,46. Vậy đây là một đường khác.

@fig:f6-15-two-sides cho thấy vì sao. Bình phương tối thiểu làm nhỏ các khoảng hụt của vế đứng bên trái dấu ngã. Với `mass ~ flipper`, các khoảng hụt là sai lệch tính bằng g, vẽ theo chiều lên xuống. Với `flipper ~ mass`, chúng là sai lệch tính bằng mm, vẽ theo chiều ngang. Đường tốt nhất cho loại sai lệch này không phải là đường tốt nhất cho loại kia, trừ khi mọi điểm đều nằm trên nó.

::: figure fig:f6-15-two-sides {fig=f6-15-two-sides width=1 alt="Hai biểu đồ có cùng một đám mây nhạt gồm 342 con chim cánh cụt, chiều dài cánh chèo theo chiều ngang và khối lượng cơ thể theo chiều lên, cùng tám điểm đậm. Ở biểu đồ trái, mass dấu ngã flipper, một đường thẳng đi lên qua đám mây và mỗi điểm đậm được nối với nó bằng một nét thẳng đứng. Ở biểu đồ phải, flipper dấu ngã mass, đường thẳng dốc hơn và các nét nằm ngang."}
Cùng những con chim ấy và hai câu hỏi. Tám con được đánh dấu, cùng khoảng hụt của chúng đến đường thẳng. Trái: khối lượng cách đường bao xa? Phải: cánh chèo cách đường bao xa?
:::

Vậy câu hỏi đầu tiên cho mọi công thức là: họ muốn biết vế nào? Nhóm có thước cần `mass ~ flipper`. Một nhóm có cân mà không có thước cần `flipper ~ mass`.

Có một điều dấu ngã không nói. "Được mô hình hoá theo" không phải là "do điều ấy gây ra". Cánh chèo dài không làm cho con chim nặng. Những con chim to có cả hai thứ nhiều hơn.

::: check chk:f6-15-in-kg
Bạn đổi công thức thành `mass / 1000 ~ flipper`, để khối lượng tính bằng kg. Hãy dự đoán hai hệ số.
:::
