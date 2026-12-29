---
title: Một hình vẽ dựng từ nhiều lớp
source: content/F6-programming-for-biologists/15-reading-r/05-a-plot-built-in-layers.md
source_hash: "50d28d61"
translator: agent:f6-ch15
reviewed_by: ""
---

Trong mùa sinh sản năm 2008, một con chim cánh cụt quai mũ cái trên đảo Dream nặng 2 700 g. Nó là con nhẹ nhất của cả bảng, dù cánh chèo 192 mm của nó dài như của nhiều con khác. Trong một danh sách 342 hàng, mắt bạn lướt qua nó. Trong một hình vẽ, nó đứng riêng một mình, bên dưới tất cả. Bạn có tìm thấy nó trong @fig:f6-15-one-or-three không?

Ở Chương 10, Hình vẽ của dữ liệu, bạn đã vẽ một hình như thế với những thang đo và hình tròn của mình. Nhiều tập lệnh R cũng kết thúc bằng một hình vẽ, và phần lớn điều chúng nói là *cột nào đi vào đâu*:

```r file=examples/F6/c15birds/plot.R.txt region=one-line
source("birds.R")
library(ggplot2)

picture <- ggplot(birds, aes(x = flipper, y = mass)) +
  geom_point(aes(colour = species, shape = species)) +
  geom_smooth(method = "lm", formula = y ~ x) +
  labs(x = "flipper length (mm)", y = "body mass (g)")

ggsave("penguins.png", picture, width = 6, height = 4)
```

Nó không in ra gì. Dòng cuối ghi một bức hình vào tệp `penguins.png`, rộng 6 inch và cao 4 inch.

## Đọc các dấu cộng thành các lớp

Gói `ggplot2` theo một ý tưởng của Leland Wilkinson, người mô tả mỗi hình vẽ là một tổng của nhiều phần [@ggplot2book]. Cách mô tả một hình vẽ như thế là một **ngữ pháp đồ hoạ**: dữ liệu, một quy tắc buộc các cột vào những thứ nhìn thấy được, và các lớp gồm điểm, đường hoặc cột.

Hãy đi qua đoạn mã cùng với @fig:f6-15-layers.

1. `ggplot(birds, aes(x = flipper, y = mass))` lấy bảng và buộc hai cột vào hai trục. Kết quả là một khung trống. Ba chữ `aes` là viết tắt của "aesthetics", những thứ mắt thấy được: vị trí, màu, hình dạng, kích thước.
2. `geom_point(...)` đặt lên khung mỗi hàng một điểm. `aes` riêng của nó buộc cột `species` vào màu và vào hình dạng. Các thang đo và phần chú giải được làm sẵn cho bạn.
3. `geom_smooth(method = "lm", formula = y ~ x)` đặt một đường lên trên. Dấu ngã lại xuất hiện: y được mô hình hoá theo x, bằng `lm`. Dải xám là khoảng tin cậy 95 phần trăm của đường thẳng [@geomsmooth2026].
4. `labs(...)` viết tên các trục, kèm đơn vị.

::: figure fig:f6-15-layers {fig=f6-15-layers width=1 alt="Bốn biểu đồ nhỏ. Một, chỉ có hai trục trên một khung trống, từ ggplot với aes. Hai, 342 con chim cánh cụt thành hình tròn, vuông và tam giác, từ geom_point. Ba, một đường có dải nhạt đi qua tất cả, từ geom_smooth. Bốn, cùng các lớp ấy với màu nằm ở dòng đầu: ba đường, mỗi loài một đường."}
Một hình vẽ lớn lên theo từng lớp, từ 1 đến 3. Biểu đồ 4 có cùng các lớp với biểu đồ 3, nhưng loài được buộc vào màu ở một chỗ khác. Vẽ lại cho cuốn sách này từ cùng những con số.
:::

Các lớp được nối bằng `+`, không phải bằng đường ống. Đường ống chuyền một bảng đi tiếp, còn dấu cộng đặt tờ này lên tờ kia. Nếu bạn lẫn hai dấu, gói sẽ hỏi có phải bạn đã dùng `|>` thay cho `+` không.

## Màu đứng ở đâu

Giờ hãy đổi một chỗ. Màu và hình dạng chuyển từ các điểm lên dòng đầu:

```r file=examples/F6/c15birds/plot.R.txt region=three-lines
picture <- ggplot(birds, aes(x = flipper, y = mass,
                             colour = species, shape = species)) +
  geom_point() +
  geom_smooth(method = "lm", formula = y ~ x) +
  labs(x = "flipper length (mm)", y = "body mass (g)")
```

Hãy dự đoán bức hình trước khi đọc tiếp. Nó sẽ có mấy đường?

Nó có ba. Thứ gì đứng trong `aes` của dòng đầu thì có hiệu lực cho mọi lớp. Trước đó các điểm đã chia thành nhóm, còn bây giờ lớp đường cũng nhìn thấy các nhóm, và nó khớp cho mỗi nhóm một đường [@geomsmooth2026]. Đây là biểu đồ 4 của hình, và ba độ dốc của nó là ba độ dốc của `mass ~ flipper * species`. Ở bản thứ nhất, chỉ các điểm biết về loài, nên một đường đi qua tất cả các con chim.

Như vậy, vị trí của một từ trong mã quyết định bức hình nói câu nào về chim cánh cụt. Khi bạn thấy một hình vẽ có đường thẳng trong một bài báo, hãy hỏi hai câu của mục trước: qua những con chim nào, và với công thức nào?

Còn câu hỏi thứ ba. Với một bảng có dưới 1 000 hàng, `geom_smooth()` không có gì trong ngoặc sẽ vẽ một đường cong chứ không phải đường thẳng [@geomsmooth2026]. Một độ dốc viết trong bài báo không đến từ đường cong ấy.

::: check chk:f6-15-lines-only
Bạn xoá dòng `geom_point() +` khỏi bản thứ hai. Trong hình còn lại gì? Điều gì về dữ liệu mà không ai còn thấy được nữa?
:::
