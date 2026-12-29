---
title: Aspartate transcarbamoylase ở hai trạng thái
source: content/M1-proteins-and-enzymes/15-switching-enzymes-on-and-off/03-atcase-in-two-states.md
source_hash: "06be9c8f"
translator: agent:m1-ch15
reviewed_by: ""
---

Đây là hai tinh thể của cùng một enzyme. Tinh thể thứ nhất được nuôi khi các trung tâm hoạt động để trống. Tinh thể thứ hai được nuôi với một phân tử trông giống cả hai cơ chất của ATCase nối lại với nhau. Đặt hai bức tranh cạnh nhau, như trong @fig:m1-15-atcase-parts, thì enzyme thứ hai cao hơn. Hai vòng của nó đã rời xa nhau khoảng \qty{1.1}{nm} [@kantrowitz2012].

## Cả enzyme chuyển động cùng một lúc

Chuyển động này có ba phần. Hai vòng rời xa nhau. Vòng này xoay khoảng 12 độ so với vòng kia. Các chuỗi nhỏ ở eo xoay khoảng 15 độ, như những đòn bẩy giữa hai vòng [@kantrowitz2012]. Ở dạng căng, các trung tâm hoạt động bị giữ mở quá rộng nên không nắm chặt được aspartate. Ở dạng chùng, hai nửa của mỗi trung tâm đã khép lại, và các mạch bên giữ cơ chất nằm đúng chỗ.

Bạn đã biết kiểu này từ haemoglobin. Có hai hình dạng, *căng* và *chùng*, và protein tự đi qua đi lại giữa chúng mà không cần giúp. Khi không có gì gắn vào, dạng căng phổ biến hơn. Cơ chất khớp với dạng chùng hơn, nên mỗi phân tử gắn vào lại làm dạng chùng phổ biến hơn, và điều này giúp phân tử tiếp theo gắn vào. Đó là mô hình hai trạng thái của Jacques Monod, Jeffries Wyman và Jean-Pierre Changeux, và họ đã nghĩ đến ATCase khi viết ra nó [@monod1965].

Cơ chất không đẩy enzyme mở ra. Enzyme thỉnh thoảng tự mở, và cơ chất giữ nó ở đó.

## Đếm hai dạng

Cân bằng giữa hai dạng được mô tả bằng một con số, tỉ số giữa enzyme căng và enzyme chùng. Ký hiệu của nó là $L$. Từ sự thay đổi đo được của enzyme khi các phân tử khác nhau gắn vào, người ta tính ra các tỉ số trong bảng này [@kantrowitz2012].

| Chất gắn vào enzyme | Số căng cho một chùng, $L$ |
| --- | --- |
| không gì cả | 250 |
| carbamoyl phosphate | 7 |
| carbamoyl phosphate và ATP | 2 |
| carbamoyl phosphate và CTP | 35 |

::: example ex:m1-15-share (Bao nhiêu phần enzyme ở dạng chùng?)
Lấy $L$ phân tử căng và một phân tử chùng. Tất cả là $L + 1$ phân tử. Vậy phần ở dạng chùng là

$$\frac{1}{1 + L}$$

Bằng lời: một phần trên tổng số phần.

Khi không có gì gắn vào: $1/251 = 0.004$, tức 0,4 %. Với carbamoyl phosphate: $1/8 = 0.125$, tức 12,5 %. Thêm cả ATP: $1/3 = 0.33$, tức 33 %. Với CTP thay cho ATP: $1/36 = 0.028$, tức 2,8 %.

ATP và CTP thay đổi tỉ số theo hệ số 3,5 và 5. Nghe có vẻ nhỏ bên cạnh 250. Nhưng chúng tác động khi carbamoyl phosphate đã đưa $L$ về gần 1, và ở đó một cú đẩy nhỏ làm dịch chuyển một phần lớn.
:::

Cũng tỉ số ấy có thể viết thành một năng lượng tự do, như ở Tập F2, Chương 13. Tỉ số 250 ở \qty{25}{°C} là một hiệu số $RT \ln 250 = 0.593 \times 5.52 = 3.3$ kcal/mol, hay \qty{13.7}{kJ/mol}. Một cỗ máy mười hai chuỗi được giữ thăng bằng trên một hiệu số nhỏ như thế.

::: check chk:m1-15-share-of-ten
Một ATCase đã biến đổi có tỉ số 9 căng trên 1 chùng khi không có gì gắn vào. Bao nhiêu phần ở dạng chùng? Theo bạn, nó cần nhiều hay ít aspartate hơn enzyme bình thường?
:::

## Từ hai dạng đến một đường cong

Một enzyme có một trung tâm hoạt động và một hình dạng cho đường cong tốc độ của Chương 11, Đo tốc độ. Lúc đầu nó lên dốc đứng, rồi nó ngả dần. ATCase cho một đường cong giống chữ S. Khi ít aspartate, đường cong hầu như không lên, rồi nó vọt lên, rồi nó ngả dần.

@fig:m1-15-atcase-curves (a) cho thấy mô hình hai trạng thái nói gì với ba trong số các tỉ số của bảng. Chúng tôi đặt ba giả thiết để vẽ nó. Có sáu chỗ như nhau cho aspartate. Dạng căng hoàn toàn không giữ aspartate. Tốc độ đi cùng nhịp với phần số chỗ được lấp. ATCase thật không gọn gàng như thế, và các đường cong này không phải là đường đo được.

::: figure fig:m1-15-atcase-curves {fig=m1-15-atcase-curves width=1 alt="Hai đồ thị. Trong a, tốc độ từ 0 đến 1 tăng theo aspartate từ 0 đến 4, thành ba đường cong hình chữ S. Đường bên trái là khi có ATP, đường giữa là khi không có chất nào, đường bên phải là khi có CTP. Chúng nằm xa nhau ở 0,5 và 1, và chụm lại ở 4. Trong b, bốn cột cho thấy phần enzyme ở dạng chùng: không gì gắn 0,4 phần trăm, carbamoyl phosphate 12,5, với ATP 33, với CTP 2,8."}
Mô hình hai trạng thái cho ATCase. (a) Các đường cong tính ra với các tỉ số $L$ = 2, 7 và 35. Aspartate được cho theo đơn vị là hằng số phân li của nó với dạng chùng. (b) Phần ở dạng chùng trước khi có aspartate nào gắn vào, tính từ các tỉ số đo được [@kantrowitz2012].
:::

::: example ex:m1-15-curve-point (Đọc mô hình ở hai điểm)
Trong mô hình, với $\alpha$ là lượng aspartate theo đơn vị hằng số phân li của nó, phần được lấp của sáu chỗ là

$$Y = \frac{\alpha(1+\alpha)^5}{L + (1+\alpha)^6}$$

*Ở* $\alpha = 1$. Với ATP, $L = 2$: $Y = 32/(2 + 64) = 0.48$. Với CTP, $L = 35$: $Y = 32/(35 + 64) = 0.32$.

*Ở* $\alpha = 4$. Với $5^5 = 3125$ và $5^6 = 15{,}625$, giá trị của $L$ chìm mất bên cạnh con số thứ hai: $Y = 4 \times 3125/15{,}660 = 0.80$ với CTP, và cũng 0,80 với ATP.

Vậy mô hình cho cả hai sự thật từ ống nghiệm. Các chất điều hoà có ý nghĩa khi ít aspartate, và nhiều aspartate thắng được cái phanh.
:::

## Điều gì được nhìn thấy và điều gì được suy ra

Hai hình dạng thì đã được nhìn thấy, trong nhiều tinh thể. Việc CTP và ATP nằm ở đầu ngoài của các chuỗi nhỏ cũng đã được nhìn thấy. Mô hình hai trạng thái là một cách đếm, và nó khớp với nhiều điều ATCase làm.

Nhưng một phần vẫn còn bỏ ngỏ. Các tinh thể cho thấy các chuỗi nhỏ khi có CTP và khi có ATP, và những khác biệt giữa chúng rất nhỏ. Làm sao những khác biệt nhỏ ấy tới được các vòng cách đó \qty{6}{nm} và cộng lại thành một tỉ số khác, là điều đã được tranh luận hàng chục năm [@lipscomb2012].
