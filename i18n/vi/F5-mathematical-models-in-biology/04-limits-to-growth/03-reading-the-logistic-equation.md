---
title: Đọc phương trình logistic
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/03-reading-the-logistic-equation.md
source_hash: "fd54ea80"
translator: agent:f5-ch04
reviewed_by: ""
---

Một người nông dân nuôi bèo tấm cho vịt ăn và mỗi ngày vớt đi một ít. Vớt lúc nào thì tốt nhất? Khi trên ao có ít bèo, mỗi cây nảy chồi nhanh, nhưng chỉ có ít cây. Khi ao đầy thì có nhiều cây, mà hầu như không có chồi. Ở đâu đó giữa hai trường hợp, ao cho nhiều bèo nhất. Phương trình chỉ ra chỗ ấy, trước cả khi ta giải nó.

## Nhanh nhất ở giữa

Hãy lấy lại cái đĩa với $r = 0.4$ mỗi ngày và $K = 200$, và viết ra xem @eq:f5-04-logistic nói gì với những số cánh bèo khác nhau. Bảng này không có thời gian.

| Số cánh bèo | Mỗi cánh tạo ra trong một ngày | Cả đĩa tạo ra trong một ngày |
|---|---|---|
| 0 | 0,40 | 0 |
| 50 | 0,30 | 15 |
| 100 | 0,20 | 20 |
| 150 | 0,10 | 15 |
| 200 | 0 | 0 |
| 250 | $-0.10$ | $-25$ |

Cột giữa giảm đều từ hàng này sang hàng khác. Cột cuối leo lên, quay đầu ở 100 rồi đi xuống. @fig:f5-04-growth-parabola vẽ nó ra. Đường cong là một hình vòm, một parabol gặp số không ở $N = 0$ và ở $N = K$.

::: figure fig:f5-04-growth-parabola {fig=f5-04-growth-parabola width=0.95 alt="Một đồ thị. Trục ngang là số cánh bèo từ 0 tới 260, trục đứng là tăng trưởng của cả đĩa tính bằng cánh bèo mỗi ngày, từ âm 30 tới 25. Một đường cong hình vòm bắt đầu từ không, lên tới đỉnh 20 ở 100 cánh bèo, trở về không ở 200 rồi xuống dưới không sau đó. Một vòng tròn rỗng nằm ở số không, một chấm đặc nằm ở 200, ghi K. Các mũi tên chỉ sang phải ở giữa hai điểm ấy và chỉ sang trái ở phía trên 200."}
Tăng trưởng của cả đĩa theo số cánh bèo, với $r = 0.4$ mỗi ngày và $K = 200$. Phía trên trục, con số tăng lên; phía dưới trục, nó giảm xuống. Các mũi tên cho thấy nó đi về phía nào. Chúng dẫn ra khỏi 0 và dẫn về $K$.
:::

::: derivation der:f5-04-half-of-k (Tăng trưởng nhanh nhất ở một nửa mức trần) {lean="none: a short use of the derivative, written out here"}
Tăng trưởng của quần thể là $r N - r N^2 / K$. Ở đỉnh vòm, độ dốc của nó theo $N$ bằng không. Độ dốc của $r N$ là $r$, và độ dốc của $r N^2/K$ là $2 r N / K$. Vậy ở đỉnh
$$ r - \frac{2\,r\,N}{K} = 0, \qquad N = \frac{K}{2}. $$
Đặt giá trị này vào @eq:f5-04-logistic. Phần còn trống là một nửa, và tăng trưởng ở đó là
$$ r \cdot \frac{K}{2} \cdot \frac{1}{2} = \frac{r\,K}{4}. $$ {#eq:f5-04-top-speed}
:::

::: example ex:f5-04-yeast-top-speed (Giờ nhanh nhất của nấm men)
Với bình của Carlson, $r = \qty{0.53}{h^{-1}}$ và $K = 665$. Mô hình nói rằng nấm men tăng nhanh nhất ở một nửa của 665, tức 333 đơn vị, và tốc độ ở đó là
$$ \frac{r\,K}{4} = \qty{88.1}{h^{-1}}, $$
tức khoảng 88 đơn vị mỗi giờ. Bây giờ hãy nhìn vào các số đọc. Thay đổi lớn nhất trong một giờ là 93,4 đơn vị, từ giờ 7 tới giờ 8, khi lượng trung bình là 304. Vậy cả vị trí lẫn độ lớn đều ra gần đúng.
:::

Đây là câu trả lời đầu tiên cho câu hỏi của người nông dân. Trong mô hình, bạn vớt được nhiều nhất khi giữ cho ao đầy khoảng một nửa. Một bài toán ở cuối chương tính ra bao nhiêu. Ao thật không phải là mô hình, nên hãy bắt đầu bằng cách vớt ít hơn, và đếm.

## Phía trên mức trần

Nếu bạn đổ 300 cánh bèo vào một cái đĩa cho 200 thì sao? Phần còn trống là $1 - 300/200 = -0.5$. Không gì trong một cái đĩa có thể trống âm một nửa. Nhưng phương trình cứ đi tiếp và cho $0.4 \times 300 \times (-0.5) = -60$ mỗi ngày: bèo mất đi. Chuyện sinh học đằng sau dấu trừ ấy là cánh bèo chết nhanh hơn cánh mới nảy ra. Con số giảm xuống 258 sau một ngày, 235 sau hai ngày, rồi tiến về 200 càng lúc càng chậm.

Vậy mức $K$ kéo con số về mình từ cả hai phía. Từ dưới, nó tăng lên tới $K$, và từ trên, nó giảm xuống tới $K$. Mức còn lại mà ở đó không gì thay đổi, $N = 0$, làm điều ngược lại. Một cái đĩa trống thì cứ trống, nhưng chỉ cần một cánh bèo là đủ để rời khỏi mức ấy. Chương 5, Đường pha và mặt phẳng pha, biến những mũi tên như thế thành một phương pháp dùng được cả cho các phương trình không ai giải nổi.

## Mức trần được làm từ gì

Ta đã gọi $K$ là số chỗ. Với cánh bèo trong đĩa, đó là một hình ảnh ổn. Với nấm men trong dịch mạch nha thì không, vì cái bình còn lâu mới chật tế bào. Vậy $K$ từ đâu ra?

Hãy trở lại với phương trình mẹ của tất cả các phương trình này: thay đổi là cái đi vào trừ cái đi ra. Với một quần thể, đó là số sinh trừ số chết. Giả sử chen chúc tác động lên cả hai, mỗi cái theo cách đơn giản nhất. Mỗi cá thể sinh với tốc độ $b_0$ khi có chỗ, và bớt đi $b_1$ cho mỗi cá thể có thêm. Mỗi cá thể chết với tốc độ $d_0$ khi có chỗ, và tăng thêm $d_1$ cho mỗi cá thể có thêm.

::: derivation der:f5-04-births-deaths (Mức trần từ sinh và chết) {lean="none: a rearrangement of terms, written out here"}
Thay đổi bằng số sinh trừ số chết:
$$ \frac{dN}{dt} = (b_0 - b_1 N)\,N - (d_0 + d_1 N)\,N. $$
Trong dấu ngoặc, gom các số hạng không có $N$ lại, rồi các số hạng có $N$:
$$ \frac{dN}{dt} = \big[(b_0 - d_0) - (b_1 + d_1)\,N\big]\,N. $$
So với @eq:f5-04-per-head. Tăng trưởng của mỗi cá thể ở một nơi còn trống là $r$, và nó bằng không ở $K$. Vậy
$$ r = b_0 - d_0, \qquad K = \frac{b_0 - d_0}{b_1 + d_1}. $$ {#eq:f5-04-made-of}
:::

::: example ex:f5-04-snail (Một con ốc trong đĩa)
Cánh bèo nảy chồi với tốc độ $b_0 = \qty{0.50}{d^{-1}}$ và chết với tốc độ $d_0 = \qty{0.10}{d^{-1}}$. Với mỗi cánh bèo có thêm, chen chúc lấy đi $b_1 = \qty{0.0015}{d^{-1}}$ của việc nảy chồi và thêm $d_1 = \qty{0.0005}{d^{-1}}$ vào việc chết. Khi ấy $r = b_0 - d_0 = \qty{0.40}{d^{-1}}$, và
$$ K = \frac{b_0 - d_0}{b_1 + d_1} = 200. $$
Bây giờ một con ốc bò vào và ăn bèo, khiến tốc độ chết $d_0$ tăng gấp đôi thành 0,20 mỗi ngày. Cái đĩa vẫn rộng như trước. Nhưng $r$ bây giờ là 0,3 mỗi ngày, và $K = 0.3 / 0.002 = 150$. (Các con số là bịa ra.)
:::

Từ đây suy ra ba điều. Thứ nhất, ở mức trần sự sống vẫn tiếp diễn. Trong cái đĩa không có ốc, mỗi cánh trong 200 cánh bèo vẫn tạo ra 0,2 cánh mới mỗi ngày, và cũng chừng ấy cánh chết đi. Con số đứng yên, còn cánh bèo thì không. Thứ hai, $K$ không phải là tính chất của một loài, cũng không phải là tính chất của một cái đĩa. Nó thuộc về một loài trong những điều kiện của loài ấy, và một con ốc, một tuần nhiều mây hay một thìa phân bón đều dời nó đi. Thứ ba, nhìn vào một đường cong, bạn không thấy được $K$ làm từ gì. Sinh ít đi và chết nhiều lên cho cùng một phương trình.

::: check chk:f5-04-same-speed
Cái đĩa tăng thêm 15 cánh bèo mỗi ngày. Trong đĩa có bao nhiêu cánh? Hãy tìm cả hai câu trả lời trong bảng, và nói xem bạn sẽ đo gì để phân biệt chúng.
:::

::: check chk:f5-04-snail-food
Trong $b_0$, $b_1$, $d_0$ và $d_1$, cái nào thay đổi, và $K$ tăng hay giảm? (a) Một ấu trùng côn trùng ăn cánh bèo. (b) Bạn cho thêm phân bón vào nước nghèo dinh dưỡng. (c) Bạn đặt đĩa vào chỗ tối hơn.
:::
