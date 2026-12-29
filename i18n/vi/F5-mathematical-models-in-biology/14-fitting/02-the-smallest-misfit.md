---
title: Độ lệch nhỏ nhất
source: content/F5-mathematical-models-in-biology/14-fitting/02-the-smallest-misfit.md
source_hash: "6434dc74"
translator: agent:f5-ch14
reviewed_by: ""
---

Hãy hình dung một người đi bộ trong sương mù muốn tìm điểm thấp nhất của một thung lũng. Người ấy không nhìn thấy nó, nhưng mỗi bước chân cho biết mặt đất đi lên hay đi xuống. Khớp mô hình cũng giống vậy. Vị trí trên bản đồ là cặp tham số, còn độ cao là độ lệch.

Tìm bằng tay trên cả tấm bản đồ thì lâu. Với quy luật này, bạn có thể bỏ bớt một trong hai tham số, chỉ bằng một dòng giải tích.

## Trước hết là tốc độ cao nhất

Hãy giữ yên $K_\mathrm{M}$ một lúc, ở 20. Khi đó mỗi ống có một phần cố định của tốc độ cao nhất,

$$ h = \frac{s}{K_\mathrm{M} + s}, $$ {#eq:f5-14-share}

và mô hình nói $v = V_\mathrm{max} h$. Đây là một đường thẳng đi qua gốc. Chỉ còn độ dốc của nó là chưa biết.

::: derivation der:f5-14-best-top-speed (Tốc độ cao nhất tốt nhất ứng với một điểm nửa cho trước) {lean="none: one derivative of a parabola, done in full in the text"}
Độ lệch là tổng của $(v - V_\mathrm{max} h)^2$ trên mọi ống. Khai triển ra, mỗi số hạng là $v^2 - 2 V_\mathrm{max} v h + V_\mathrm{max}^2 h^2$. Xem như một hàm của $V_\mathrm{max}$, tổng ấy là một parabol mở lên trên, nên nó có một điểm thấp nhất, nơi đạo hàm bằng không.

Đạo hàm của một số hạng là $-2vh + 2V_\mathrm{max}h^2$. Hãy viết $\sum$ thay cho "cộng trên mọi ống". Ở điểm thấp nhất

$$ -2\sum v h + 2V_\mathrm{max}\sum h^2 = 0, \qquad\text{nên}\qquad V_\mathrm{max} = \frac{\sum v h}{\sum h^2}. $$ {#eq:f5-14-best-top}

*Đơn vị.* Phần $h$ không có đơn vị, nên vế phải có đơn vị của $v$. *Phép thử.* Nếu dữ liệu nằm đúng trên đường cong, $v = V h$, thì vế phải là $V\sum h^2/\sum h^2 = V$.
:::

Điền bảng cho $K_\mathrm{M} = 20$:

| $s$ | $v$ | $h$ | $vh$ | $h^2$ |
| --- | --- | --- | --- | --- |
| 5,2 | 8,66 | 0,206 | 1,79 | 0,043 |
| 10,4 | 14,66 | 0,342 | 5,02 | 0,117 |
| 20,8 | 21,14 | 0,510 | 10,78 | 0,260 |
| 41,6 | 26,66 | 0,675 | 18,00 | 0,456 |
| 83,3 | 32,36 | 0,806 | 26,09 | 0,650 |
| 167 | 36,36 | 0,893 | 32,47 | 0,798 |
| 333 | 36,36 | 0,943 | 34,30 | 0,890 |
| **Tổng** | | | **128,45** | **3,214** |

Tốc độ cao nhất tốt nhất ứng với điểm nửa này là $128.45/3.214 = 39.97$. Sinh viên B đã đoán 40, và đó là một lần đoán giỏi. Độ lệch là 4,10.

## Rồi tới điểm nửa

Giờ chỉ còn một con số. Hãy làm như trên với vài giá trị của $K_\mathrm{M}$, và mỗi lần ghi lại độ lệch.

| $K_\mathrm{M}$ đem thử | 10 | 15 | 16 | 17 | 18 | 19 | 20 | 25 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $V_\mathrm{max}$ tốt nhất | 35,2 | 37,8 | 38,3 | 38,7 | 39,2 | 39,6 | 40,0 | 41,8 | 43,5 |
| Độ lệch | 47,7 | 6,7 | 4,1 | 2,6 | 2,3 | 2,8 | 4,1 | 19,2 | 43,0 |

Độ lệch giảm, quay đầu rồi lại tăng. Điểm thấp nhất nằm gần 18. Tìm kĩ hơn thì được $K_\mathrm{M} = 17.9$ và $V_\mathrm{max} = 39.1$, với độ lệch 2,26 (@fig:f5-14-misfit-curve).

::: figure fig:f5-14-misfit-curve {fig=f5-14-misfit-curve width=1 alt="Phần a: độ lệch theo điểm nửa từ 5 tới 35. Chín chấm nằm trên một đường cong đi xuống dốc từ 47,7 ở 10, chạm điểm thấp nhất 2,26 ở 17,9, rồi lên chậm tới 43 ở 30. Phần b: bảy chấm của tốc độ theo lượng đường và đường cong tốt nhất đi qua chúng, với một đường đứt nét mảnh ở tốc độ cao nhất 39,1 và một đường chấm đi xuống từ đường cong ở 17,9."}
(a) Độ lệch ứng với mỗi điểm nửa, mỗi điểm đi với tốc độ cao nhất tốt nhất của nó. (b) Đường cong ở điểm thấp nhất: tốc độ cao nhất 39,1, điểm nửa 17,9. Dữ liệu từ [@michaelis1913], khớp bằng chương trình ngắn của chúng tôi.
:::

Điểm nửa 10 thì không thể được, 30 cũng vậy. Nhưng 17 và 19 tốt gần bằng 18. Hãy nhớ điều này: *đáy* của đường cong cho con số tốt nhất, còn *bề rộng* của nó nói dữ liệu quan tâm tới đâu.

::: example ex:f5-14-average-gap (Một phần dư thường gặp lớn bao nhiêu?)
Độ lệch 2,26 là của bảy ống. Phép khớp đã dùng hai tham số để tới gần chúng, nên hãy chia cho $7 - 2 = 5$ chứ không chia cho 7:

<!-- bhb:allow U003 the numbers stand without their unit -->
$$ \sigma^2 = \frac{2.26}{5} = 0.452, \qquad \sigma = \sqrt{0.452} = 0.672 . $$

Một phần dư thường gặp là 0,67 miliđộ mỗi phút. Đó là khoảng 2 phần trăm của những tốc độ nhanh nhất và 8 phần trăm của tốc độ chậm nhất.
:::

Vì sao chia cho 5? Với hai tham số tự do, đường cong có thể chạy qua đúng hai điểm mà không để lại phần dư nào. Vậy hai trong bảy phần dư đã bị dùng hết, và còn năm phần dư để cho thấy sai số.

::: remark rem:f5-14-program (Chương trình máy tính làm gì)
Một bảng tính hay một chương trình thống kê làm việc tìm kiếm này cho mọi loại đường cong. Nó khởi đầu từ lần đoán của bạn rồi đi xuống dốc, và nó có thể dừng lại trong một cái hố sai. Vì vậy hãy cho nó khởi đầu từ vài lần đoán khác nhau, và vẽ đường cong lên trên dữ liệu trước khi bạn tin một con số.
:::

## Con số tốt nhất không phải là gì

Kết quả 17,9 thuộc về ba thứ cùng lúc: enzyme, bảy ống và quy luật. Nó là con số ít tệ nhất cho quy luật này, và nó không nói rằng quy luật là đúng. Những ống khác sẽ cho con số khác. Trong mục tới, ta khớp một loạt thứ hai với lượng enzyme gấp đôi. $V_\mathrm{max}$ có giữ nguyên không? Còn $K_\mathrm{M}$?

::: check chk:f5-14-best-slope
Chỉ có hai ống: $h = 0.5$ với tốc độ 21, và $h = 0.8$ với tốc độ 32. Dùng @eq:f5-14-best-top để tìm $V_\mathrm{max}$ tốt nhất. Rồi tìm hai phần dư.
:::
