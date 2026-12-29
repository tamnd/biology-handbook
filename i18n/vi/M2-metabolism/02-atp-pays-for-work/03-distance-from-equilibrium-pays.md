---
title: Khoảng cách tới cân bằng trả công
source: content/M2-metabolism/02-atp-pays-for-work/03-distance-from-equilibrium-pays.md
source_hash: "9e9e439c"
translator: agent:m2-ch02
reviewed_by: ""
---

Cho một ít ATP vào chai nước muối có một enzyme giúp nó phản ứng với nước, đóng chai lại, rồi một năm sau quay lại. Phản ứng đã nằm yên. Cứ một phân tử ATP còn lại thì có hàng chục triệu phân tử ADP. Không gì trong chai này làm được công, dù nó chứa cùng những loại phân tử như một tế bào sống.

Một hồng cầu có chín phân tử ATP cho mỗi phân tử ADP. Các phân tử thì vẫn thế. *Hỗn hợp* thì không, và chính hỗn hợp trả công.

## Giá trị chuẩn là giá trị của một hỗn hợp duy nhất

Biến thiên năng lượng tự do của một phản ứng phụ thuộc vào việc mỗi chất có bao nhiêu. Tập F2 đã cho định luật. Nói bằng lời: lấy giá trị của một hỗn hợp chuẩn, rồi cộng một phần hiệu chỉnh cho hỗn hợp mà bạn có.

<!-- bhb:allow U003,U004 the circle after the prime marks a standard value, not degrees -->
$$ \Delta G = \Delta G'^{\circ} + RT \ln Q, \qquad Q = \frac{[\mathrm{ADP}]\,[\mathrm{P_i}]}{[\mathrm{ATP}]}. $$ {#eq:m2-02-price}

$Q$ là [[reaction-quotient|thương số phản ứng]], với mỗi nồng độ tính bằng mol trên lít. Nước không có mặt trong đó, vì nồng độ của nó hầu như không đổi. $\Delta G'^{\circ}$ là *giá trị chuẩn hoá sinh*, đọc là "delta G không phẩy". Đó là biến thiên năng lượng tự do khi mỗi chất ở một mol trên lít, ở pH 7 và \qty{25}{°C}. Dấu phẩy nhỏ nói rằng pH bằng 7, và cho bạn biết proton không có trong $Q$.

Với việc tách ATP, giá trị chuẩn là \qty{-30.5}{kJ/mol} [@nelson2021]. Trên sách báo có những giá trị từ \qty{-26}{kJ/mol} tới \qty{-32}{kJ/mol}, ứng với những lượng magnesium và muối khác nhau, nên đừng tin chữ số cuối.

Một mol trên lít là si rô. Không tế bào nào tới gần mức đó: tế bào có cỡ milimol của cả ba chất. Trong hỗn hợp chuẩn, $Q$ bằng 1. Trong tế bào, nó là vài phần nghìn hoặc nhỏ hơn. Phần hiệu chỉnh là logarit của một số nhỏ, nên nó âm, và nó làm tiền công lớn lên.

## Q so với K

Có một cách thứ hai để viết cũng định luật ấy, và nó cho thấy điều gì đang diễn ra. Khi phản ứng nằm yên, $\Delta G$ bằng không và $Q$ có giá trị của hằng số cân bằng $K'$, cũng cho pH 7. Đặt điều đó vào @eq:m2-02-price: $0 = \Delta G'^{\circ} + RT \ln K'$. Vậy giá trị chuẩn *chính là* hằng số cân bằng, viết dưới dạng năng lượng:

<!-- bhb:allow U003,U004 the circle after the prime marks a standard value, not degrees -->
$$ \Delta G'^{\circ} = -RT \ln K', \qquad \Delta G = RT \ln \frac{Q}{K'}. $$ {#eq:m2-02-distance}

Biến thiên năng lượng tự do cho biết hỗn hợp cách trạng thái nằm yên bao xa, đếm bằng các thừa số.

::: proposition prop:m2-02-distance-pays (Khoảng cách trả công)
Cho $T$, $Q$ và $K$ lớn hơn không, và $\Delta G = RT \ln(Q/K)$. Khi đó $\Delta G$ nhỏ hơn không đúng khi $Q < K$, và bằng không đúng khi $Q = K$. Mỗi lần $Q/K$ nhỏ đi mười lần, $\Delta G$ giảm cùng một lượng, $RT \ln 10$.
:::

::: proof
$R$ và $T$ lớn hơn không, nên $\Delta G$ cùng dấu với $\ln(Q/K)$. Logarit của một số dương $x$ nhỏ hơn không đúng khi $x < 1$, và bằng không đúng khi $x = 1$. Ở đây $x = Q/K$, và vì $K > 0$, $Q/K < 1$ nói cùng một điều với $Q < K$, còn $Q/K = 1$ cùng một điều với $Q = K$.

Với phần cuối, hãy đặt $Q/K$ chia cho mười vào công thức. Vì $\ln(x/10) = \ln x - \ln 10$, giá trị mới là $RT \ln(Q/K) - RT \ln 10$.
:::

Đây là một phát biểu về một công thức. Một tế bào có đúng những nồng độ mà bạn đặt vào hay không, không chứng minh nào nói được. Để biết điều đó, ta cần mục tiếp theo.

Mỗi bước lớn bao nhiêu? Ở \qty{37}{°C}, $RT$ là \qty{2.58}{kJ/mol} và $RT \ln 10$ là \qty{5.94}{kJ/mol}. Vậy mỗi thừa số mười giữa một tế bào và trạng thái nằm yên của nó đáng giá khoảng 6 kilôjun cho mỗi mol. @fig:m2-02-distance vẽ đường thẳng có được từ đó.

::: figure fig:m2-02-distance {fig=m2-02-distance width=1 alt="Một đồ thị. Dọc cạnh dưới là tỉ số Q trên K theo các luỹ thừa của mười, từ 1 ở bên trái tới mười mũ trừ 11 ở bên phải. Một đường thẳng đi xuống từ 0 ở bên trái tới khoảng trừ 65 kilôjun trên mol ở bên phải. Trên đó có bốn dấu: nằm yên ở 0, hỗn hợp chuẩn gần trừ 30, hồng cầu gần trừ 53, và cơ bắp chân khi nghỉ gần trừ 61. Một dấu ngoặc nhỏ chỉ một thừa số mười, 6 kilôjun."}
Năng lượng tự do của việc tách ATP theo khoảng cách tới cân bằng, ở \qty{37}{°C}. Ở bên trái, phản ứng nằm yên. Mỗi bước sang phải làm $Q/K$ nhỏ đi mười lần và thêm cũng 5,9 kilôjun ấy. Hai tế bào sẽ được tính trong mục tiếp theo.
:::

Hỗn hợp chuẩn là một điểm giữa nhiều điểm trên đường này. Trong tự nhiên không có gì đứng ở đó. Các nhà hoá học thoả thuận với nhau về nó để có thể so sánh các bảng.

## Tính cho một hồng cầu

::: example ex:m2-02-red-cell (Tiền công trong một hồng cầu người)
Một hồng cầu người chứa \qty{2.25}{mmol/L} ATP, \qty{0.25}{mmol/L} ADP và \qty{1.65}{mmol/L} phosphate (BNID 100870, 100873 và 100872) [@milo2010; @nelson2021]. Nhiệt độ của nó là \qty{37}{°C}, nên $T = \qty{310.15}{K}$.

*Bước 1. Thương số, tính bằng mol trên lít.* $Q = 0.00025 \times 0.00165/0.00225 = 0.000183$.

*Bước 2. Phần hiệu chỉnh.* $RT \ln Q = \qty{2.58}{kJ/mol} \times (-8.60) = \qty{-22.2}{kJ/mol}$.

*Bước 3. Cộng giá trị chuẩn.* $\Delta G = \qty{-30.5}{kJ/mol} - \qty{22.2}{kJ/mol} = \qty{-52.7}{kJ/mol}$.

*Bước 4. Khoảng cách.* Với $K' = 1.4 \times 10^{5}$, tỉ số $Q/K'$ vào khoảng $1.3 \times 10^{-9}$. Hỗn hợp cách trạng thái nằm yên gần một tỉ lần.
:::

Bước 3 cần một lời cảnh báo. Giá trị chuẩn được đo ở 25 độ mà ta dùng nó ở 37 độ. Độ lệch thì nhỏ, chưa tới nửa kilôjun, và một bài tập sẽ cho bạn tính nó.

Vậy tế bào nhận 53 kilôjun cho một mol ATP chứ không phải 30. Phần 22 thêm vào không đến từ phân tử. Phải có ai đó giữ cho hỗn hợp cách xa trạng thái nằm yên: những enzyme lấy ADP và phosphate rồi làm lại ATP, suốt ngày đêm, bằng năng lượng từ thức ăn. Khi chúng dừng, hỗn hợp trượt về trạng thái nằm yên, và phần ATP còn lại ngày càng mất giá, cho tới khi chẳng đáng gì nữa.

Hãy nghĩ tới một cái hồ trên núi, phía trên một nhà máy thuỷ điện. Nước của nó trả công vì nó nằm cao, và nó nằm cao vì mưa cứ mang nước lên. Một tế bào vừa là cái hồ vừa là cơn mưa.

::: check chk:m2-02-standard-mixture
$\Delta G$ bằng bao nhiêu trong một hỗn hợp có ATP, ADP và phosphate mỗi thứ một mol trên lít, ở pH 7 và \qty{25}{°C}? $Q$ bằng bao nhiêu?
:::

::: check chk:m2-02-ten-times
Trong một cơ làm việc nặng, $Q$ lớn lên gấp một trăm lần so với khi nghỉ. Tiền công thay đổi bao nhiêu kilôjun trên mol, và theo chiều nào? Lấy \qty{37}{°C}.
:::
