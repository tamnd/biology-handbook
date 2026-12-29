---
title: Từ nguyên tử đến số năm
source: content/E4-the-history-of-life/01-clocks-in-rocks/04-from-atoms-to-years.md
source_hash: "051e7497"
translator: agent:e4-ch01
reviewed_by: ""
---

Bảo tàng Khoáng vật học Harvard giữ hơn một nửa của một tinh thể zircon từng nặng 238 gam, chừng bằng một quả táo to. Nó đến từ hồ Kuehl ở Ontario, Canada, và mang số 91500. Khi một phòng thí nghiệm dựng một máy định tuổi mới, họ đo một mảnh của tinh thể này trước và xem con số đúng có hiện ra không [@wiedenbeck1995].

Con số đúng là bao nhiêu? Trong zircon 91500 có 0,17917 nguyên tử chì-206 cho mỗi nguyên tử uranium-238. Một thời gian bán huỷ sẽ cho 1 trên 1, nên tinh thể trẻ hơn 4 468 triệu năm. Trẻ hơn bao nhiêu? Hãy điền một bảng.

## Bảng trước công thức

Trong 500 triệu năm, 7,46 phần trăm số nguyên tử uranium-238 phân rã, và 92,54 phần trăm còn lại. Hãy bắt đầu với 1 000 nguyên tử, nhân với 0,9254 ở mỗi bước, và lấy chì là phần bị thiếu.

| Tuổi, triệu năm | Uranium còn lại | Chì tạo ra | Chì cho mỗi uranium |
| --- | --- | --- | --- |
| 0 | 1 000 | 0 | 0 |
| 500 | 925 | 75 | 0,081 |
| 1 000 | 856 | 144 | 0,168 |
| 1 500 | 792 | 208 | 0,262 |
| 2 000 | 733 | 267 | 0,364 |

Tỉ số 0,179 đứng giữa hai hàng 1 000 và 1 500, gần hàng trước. Bước từ 0,168 đến 0,262 rộng 0,094, và 0,179 nằm trên đầu dưới 0,011, tức 12 phần trăm quãng đường. Vậy tuổi là khoảng 1 000 cộng 12 phần trăm của 500, hay 1 060 triệu năm. Bạn vừa định tuổi một tinh thể bằng một cây bút chì. Nếu bạn bắt đầu với 7 000 nguyên tử, cột cuối vẫn như thế. Đó là lí do con số chưa biết lúc đầu không gây hại gì.

## Vẫn bảng ấy, viết thành công thức

Một công thức làm mọi bước cùng một lúc. Hãy gọi uranium, thứ phân rã, là chất *mẹ*, và chì, thứ sinh ra từ nó, là chất *con*. Trong mỗi bước thời gian bằng nhau, chất mẹ giữ lại cùng một phần. Một đại lượng như thế giảm theo một đường cong mà bạn đã biết từ những nơi khác, sự [[exponential-decay>|giảm theo hàm mũ]]. Với $P_0$ nguyên tử lúc đầu, sau thời gian $t$ còn $P$ nguyên tử, và $P = P_0 \mathrm{e}^{-\lambda t}$. Số $\mathrm{e}$ vào khoảng 2,718, và $\ln$ là phép lôgarit hoá giải nó: $\ln(\mathrm{e}^{x}) = x$. @fig:e4-01-decay-curve cho thấy cả hai loại nguyên tử.

::: figure fig:e4-01-decay-curve {fig=e4-01-decay-curve width=1 alt="Đồ thị số nguyên tử, từ 0 đến 1 000, theo thời gian, từ 0 đến 10 tỉ năm. Đường của uranium-238 giảm từ 1 000, lúc đầu dốc rồi thoải dần. Đường đứt nét của chì-206 tăng từ 0 như ảnh trong gương của nó. Hai đường cắt nhau ở 500 nguyên tử, ghi là một thời gian bán huỷ. Một đường đứng ghi zircon 91500 nằm gần 1 tỉ năm."}
Điều xảy ra với 1 000 nguyên tử uranium-238. Ở chỗ hai đường cong cắt nhau, tinh thể có một nguyên tử chì cho mỗi nguyên tử uranium. Đường đứng nằm ở tuổi của zircon 91500, với 848 nguyên tử uranium và 152 nguyên tử chì.
:::

::: proposition prop:e4-01-age-formula (Tuổi của một tinh thể khép kín)
Cho $\lambda > 0$ và $P_0 > 0$. Một tinh thể bắt đầu với $P_0$ nguyên tử mẹ và không có nguyên tử con. Sau thời gian $t$ nó có $P(t) = P_0 \mathrm{e}^{-\lambda t}$ nguyên tử mẹ và $D(t) = P_0 - P(t)$ nguyên tử con, và không có gì khác đi vào hay đi ra khỏi nó. Khi đó với mỗi $t \ge 0$
$$ t = \frac{1}{\lambda} \ln\left(1 + \frac{D}{P}\right). $$
:::

::: proof
Các nguyên tử mẹ và con gộp lại chính là các nguyên tử lúc đầu, nên $P + D = P_0$. Chia cho $P$, một số lớn hơn 0: $1 + D/P = P_0/P$. Vì $P = P_0 \mathrm{e}^{-\lambda t}$, vế phải là $\mathrm{e}^{\lambda t}$, và $P_0$ đã triệt tiêu. Lấy lôgarit hai vế: $\ln(1 + D/P) = \lambda t$. Chia cho $\lambda$.
:::

Hãy thử một công thức mới bằng một trường hợp bạn đã biết. Với một tinh thể không có chì, $D/P = 0$, và $\ln 1 = 0$, nên tuổi là 0. Với $D/P = 1$, tuổi là $\ln 2/\lambda$, đúng một thời gian bán huỷ.

::: example ex:e4-01-zircon-91500 (Tuổi của zircon 91500)
Tỉ số đo được là 0,17917 [@wiedenbeck1995], và hằng số phân rã là $1.55125 \times 10^{-10}$ cho mỗi năm.
$$ \frac{\ln(1 + 0.17917)}{1.55125 \times 10^{-10}} = \frac{0.16481}{1.55125 \times 10^{-10}} \approx 1.0624 \times 10^{9} \text{ năm.} $$
Tinh thể 1 062,4 triệu năm tuổi. Tuổi đã công bố từ cùng tỉ số này cũng như vậy, với khoảng 0,4 triệu năm mỗi phía. Bút chì đã cho 1 060.
:::

::: definition def:e4-01-radiometric-dating (Định tuổi phóng xạ) {lean="none: a definition of a method; its formula is the proposition of this section"}
**Định tuổi phóng xạ** là việc tìm ra một tuổi từ lượng chất mẹ phóng xạ và lượng chất con của nó trong một mẫu, với hằng số phân rã của chất mẹ. Nó có hai điều kiện: biết lượng chất con lúc đầu, và từ đó đến nay không có gì đi vào hay đi ra khỏi mẫu.
:::

Hãy đọc hai điều kiện ấy hai lần. Công thức không thể sai, vì nó là số học. Các điều kiện là những phát biểu về một hòn đá, và chúng có thể sai. Zircon hợp với điều kiện thứ nhất, vì nó chặn chì ở ngoài khi lớn lên. Chút chì vẫn lọt vào thì có thể phát hiện được: chì tự nhiên luôn chứa một ít chì-204, thứ mà không sự phân rã nào tạo ra, nên chì-204 tố cáo kẻ lạ. Điều kiện thứ hai là chỗ yếu, và mục sau bàn về nó.

Còn các nguyên tử được đếm thế nào? Một máy [[mass-spectrometry>|khối phổ]] bứt nguyên tử khỏi tinh thể, cho chúng một điện tích và gửi chúng qua một nam châm, nơi nguyên tử nhẹ bị bẻ hướng nhiều hơn nguyên tử nặng. Một cách là hoà tan cả hạt trong acid, cách này cho khoảng nhỏ nhất. Cách khác là bắn một chùm tia mảnh vào một chỗ rộng 20 phần nghìn milimét, cách này cho khoảng lớn hơn và giữ lại phần còn lại của tinh thể.

Cùng công thức ấy dùng được cho những chất mẹ khác. Potassium-40 biến thành argon-40 và được dùng cho đá núi lửa. Carbon-14 trong gỗ và xương có thời gian bán huỷ chỉ 5 700 năm [@nubase2020], nên sau chừng 50 000 năm thì còn quá ít để đếm. Đồng hồ phải hợp với việc của nó.

::: check chk:e4-01-lead-ten
Một tinh thể có 10 nguyên tử chì-206 cho mỗi 100 nguyên tử uranium-238. Hãy cho tuổi của nó, trước bằng bảng rồi bằng công thức.
:::

::: check chk:e4-01-which-condition
Một zircon từng bị nung nóng, và một phần chì của nó đã rò ra. Tuổi từ công thức quá lớn hay quá nhỏ? Điều kiện nào trong hai điều kiện đã không được giữ?
:::
