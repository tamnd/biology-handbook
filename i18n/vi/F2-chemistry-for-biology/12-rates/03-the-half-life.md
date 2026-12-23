---
title: Thời gian bán huỷ
source: content/F2-chemistry-for-biology/12-rates/03-the-half-life.md
source_hash: 0b67e800
translator: agent:f2-ch12
reviewed_by: ""
---

Một phản ứng bậc một ăn một phần cố định của cái còn lại trong mỗi giây. Điều đó cho nó một tính chất hữu ích đến mức có tên riêng. Hãy khởi đầu với một lượng chất phản ứng nào đó và bấm giờ xem mất bao lâu để dùng hết một nửa của nó. Rồi bấm giờ xem mất bao lâu để một nửa của cái còn lại biến đi. Bạn thấy hai thời gian ấy bằng nhau. Phản ứng mất cùng một thời gian để rơi từ đầy xuống nửa như nó mất để rơi từ nửa xuống một phần tư, và cũng vậy một lần nữa từ một phần tư xuống một phần tám. Thời gian cố định ấy là thời gian bán huỷ.

::: definition def:f2-12-half-life (Thời gian bán huỷ) {lean="none: a term of chemistry, not a statement of mathematics"}
**Thời gian bán huỷ** của một chất phản ứng, viết là $t_{1/2}$, là thời gian để nồng độ của nó rơi xuống một nửa. Với một phản ứng bậc một thời gian bán huỷ là như nhau ở mọi chặng, bất kể lượng khởi đầu, và nó được định ra bởi hằng số tốc độ và không gì khác:
$$ t_{1/2} = \frac{\ln 2}{k} \approx \frac{0.693}{k}. $$
Một hằng số tốc độ lớn cho một thời gian bán huỷ ngắn, một phản ứng nhanh; một hằng số tốc độ nhỏ cho một thời gian bán huỷ dài.
:::

Điều đáng chú ý là thời gian bán huỷ của một phản ứng bậc một không phụ thuộc vào lượng bạn khởi đầu. Một chai đầy và một chai vơi nửa của cùng một thứ mất cùng thời gian để mất một nửa. @fig:f2-12-half-life-curve cho thấy vì sao: đường cong rơi cùng một phần trong mỗi bước thời gian bằng nhau, nên nó cắt qua một nửa, rồi một phần tư, rồi một phần tám ở những thời điểm cách đều nhau.

::: figure fig:f2-12-half-life-curve {fig=f2-12-half-life-curve width=0.85 alt="Một đường cong nồng độ đi xuống theo thời gian cho một phản ứng bậc một. Trục đứng được đánh dấu bằng các phân số một, một nửa, một phần tư và một phần tám của nồng độ khởi đầu. Các đường chấm chấm rơi từ đường cong xuống trục thời gian ở những phân số này. Các khoảng dọc trục thời gian giữa chúng đều bằng nhau, mỗi khoảng được ghi là một thời gian bán huỷ. Đường cong không bao giờ hẳn chạm tới không. Một ghi chú nói mỗi thời gian bán huỷ cắt phần còn lại đi một nửa."}
Một sự suy giảm bậc một. Mỗi bước đi xuống một nửa mất cùng một thời gian, thời gian bán huỷ $t_{1/2}$. Sau một thời gian bán huỷ, còn một nửa; sau hai, một phần tư; sau ba, một phần tám. Khoảng cách đều nhau dọc trục thời gian là dấu hiệu của một phản ứng bậc một. Đường cong tiến về không nhưng không bao giờ chạm tới nó.
:::

Sau $n$ thời gian bán huỷ phần còn lại là $1/2^n$: một nửa, một phần tư, một phần tám, một phần mười sáu, và cứ thế. Sau mười thời gian bán huỷ chỉ còn khoảng một phần nghìn, vì $2^{10} = 1024$. Một vài thời gian bán huỷ để lại gần như không gì.

::: example ex:f2-12-half-life-number (Từ hằng số tốc độ tới thời gian bán huỷ)
Một phản ứng bậc một có hằng số tốc độ $k = \qty{0.0231}{s^{-1}}$. Thời gian bán huỷ của nó là
$$ t_{1/2} = \frac{0.693}{\qty{0.0231}{s^{-1}}} = \qty{30}{s}. $$
Vậy một nửa chất phản ứng biến đi trong \qty{30}{s}, ba phần tư trong \qty{60}{s}, và bảy phần tám trong \qty{90}{s}. Để xuống dưới một phần trăm bạn chờ khoảng bảy thời gian bán huỷ, hơn ba phút một chút, vì $2^7 = 128$.
:::

Ý niệm này vươn xa khỏi căn bếp. Sự phân rã của một nguyên tố phóng xạ là bậc một, và thời gian bán huỷ của nó là cách các nhà địa chất định tuổi đá và cách xác định niên đại bằng carbon hoạt động. Sự thải một loại thuốc khỏi máu thường gần với bậc một. Khi đó một loại thuốc có một thời gian bán huỷ cho một bác sĩ biết phải cho liều bao lâu một lần; phần trọn vẹn nằm trong Tập H2. Cùng một định luật giản dị bao trùm sữa chua đi, một loại thuốc tan dần và một tảng đá đếm ngược suốt hàng triệu năm. Sợi chỉ chung là động học bậc một: một phần cố định mất đi trong mỗi bước thời gian bằng nhau.

::: check chk:f2-12-three-halves
Một phản ứng bậc một có thời gian bán huỷ là \qty{20}{min}. Phần nào của chất phản ứng còn lại sau \qty{60}{min}?
:::

::: check chk:f2-12-amount-independent
Hai cốc chứa cùng một phản ứng, một cốc đầy và một cốc vơi nửa. Cốc nào mất một nửa chất phản ứng của nó trước, hay chúng mất cùng thời gian? Nói vì sao.
:::

::: check chk:f2-12-k-from-half
Một phản ứng bậc một có thời gian bán huỷ là \qty{10}{s}. Hằng số tốc độ của nó lớn hơn hay nhỏ hơn hằng số của một phản ứng có thời gian bán huỷ \qty{100}{s}? Nói phản ứng nào nhanh hơn.
:::
