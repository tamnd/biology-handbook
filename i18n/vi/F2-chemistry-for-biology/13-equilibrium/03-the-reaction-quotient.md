---
title: Thương số phản ứng
source: content/F2-chemistry-for-biology/13-equilibrium/03-the-reaction-quotient.md
source_hash: e88ac965
translator: agent:f2-ch13
reviewed_by: ""
---

Hằng số cân bằng mô tả một phản ứng đã an định rồi. Nhưng thường bạn giữ một hỗn hợp chưa an định, và bạn muốn biết nó sẽ đi chiều nào: xuôi tới nhiều sản phẩm hơn, hay ngược tới nhiều chất phản ứng hơn. Với điều đó bạn cần một con số có thể tính ở bất kì lúc nào, không chỉ ở cân bằng. Đó là thương số phản ứng, và nó được dựng từ cùng cái phân số như hằng số cân bằng.

::: definition def:f2-13-reaction-quotient (Thương số phản ứng) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
**Thương số phản ứng** $Q$ có cùng dạng như hằng số cân bằng, với các sản phẩm trên các chất phản ứng và mỗi nồng độ nâng lên số của nó trong phương trình đã cân bằng. Khác biệt là $Q$ dùng các nồng độ ở lúc bạn nhìn, dù phản ứng đã an định hay chưa:
$$ Q = \frac{[\mathrm{C}]^c\,[\mathrm{D}]^d}{[\mathrm{A}]^a\,[\mathrm{B}]^b} \quad\text{ở bất kì lúc nào.} $$
Ở cân bằng, và chỉ khi đó, $Q$ bằng $K$.
:::

Vậy $Q$ là một bức ảnh chụp nhanh và $K$ là cái đích cố định. So hai cái và bạn biết nước đi kế tiếp. Phản ứng luôn chạy theo chiều đưa $Q$ về phía $K$.

- Nếu $Q < K$, có quá ít sản phẩm. Phản ứng chạy xuôi, tạo thêm sản phẩm, cho tới khi $Q$ tăng tới $K$.
- Nếu $Q > K$, có quá nhiều sản phẩm. Phản ứng chạy ngược, tạo thêm chất phản ứng, cho tới khi $Q$ giảm tới $K$.
- Nếu $Q = K$, hỗn hợp đã ở cân bằng rồi và không nhúc nhích.

@fig:f2-13-reaction-quotient vẽ điều này thành một trục số với $K$ cố định và $Q$ trượt về phía nó.

::: figure fig:f2-13-reaction-quotient {fig=f2-13-reaction-quotient width=0.85 alt="Một trục số nằm ngang cho thương số phản ứng Q, thấp bên trái và cao bên phải. Một dấu cố định ở giữa chừng được ghi K, cái đích. Một điểm bên trái K được ghi Q nhỏ hơn K, với một mũi tên chỉ sang phải về phía K và một ghi chú phản ứng chạy xuôi. Một điểm bên phải K được ghi Q lớn hơn K, với một mũi tên chỉ sang trái về phía K và một ghi chú phản ứng chạy ngược. Tại chính K một nhãn nhỏ ghi ở cân bằng."}
Thương số phản ứng và cái đích. $K$ cố định bởi phản ứng và nhiệt độ. $Q$ là nơi hỗn hợp đứng lúc này. Nếu $Q$ nằm bên trái $K$, phản ứng chạy xuôi và $Q$ tăng để gặp $K$. Nếu $Q$ nằm bên phải, phản ứng chạy ngược và $Q$ giảm để gặp $K$. Theo cả hai lối, hỗn hợp chuyển cho tới khi $Q = K$.
:::

::: example ex:f2-13-quotient (Hỗn hợp sẽ đi chiều nào?)
Với $\mathrm{H_2} + \mathrm{I_2} \rightleftharpoons 2\,\mathrm{HI}$ hằng số cân bằng là $K \approx 49$, từ @sec:the-equilibrium-constant. Bạn trộn ba chất khí sao cho $[\mathrm{H_2}] = \qty{0.10}{mol/L}$, $[\mathrm{I_2}] = \qty{0.10}{mol/L}$ và $[\mathrm{HI}] = \qty{0.10}{mol/L}$. Phản ứng sẽ chạy chiều nào? Hãy tính $Q$ với các nồng độ này:
$$ Q = \frac{[\mathrm{HI}]^2}{[\mathrm{H_2}]\,[\mathrm{I_2}]} = \frac{(0.10)^2}{0.10 \times 0.10} = 1.0. $$
Giờ $Q = 1.0$, thấp hơn hẳn $K = 49$. Vậy $Q < K$: có quá ít hydrogen iodide. Phản ứng chạy xuôi, tạo thêm hydrogen iodide và dùng dần hydrogen và iodine, cho tới khi $Q$ leo từ 1 lên 49. Không cần tính gì thêm, bạn biết chiều.
:::

## Điểm cân bằng là năng lượng tự do thấp nhất

Thương số phản ứng là cây cầu từ chương này trở lại Chương 11 và [[gibbs-free-energy>|năng lượng tự do Gibbs]]. Chương 11 nói rằng một phản ứng chạy theo chiều hạ năng lượng tự do, và dừng ở nơi năng lượng tự do thấp nhất. Thương số $Q$ cho bạn biết hỗn hợp đứng ở đâu trên cái dốc ấy. Biến thiên năng lượng tự do của phản ứng ở bất kì lúc nào là
$$ \Delta G = \Delta G^\circ + RT \ln Q, $$
trong đó $\Delta G^\circ$ là biến thiên năng lượng tự do dưới điều kiện chuẩn, $R$ là hằng số khí và $T$ là nhiệt độ [@atkins2016]. Khi $Q$ nhỏ, logarit âm, $\Delta G$ âm, và phản ứng chạy xuôi. Khi phản ứng tiến hành, $Q$ tăng và $\Delta G$ leo về phía không.

Ở cân bằng, năng lượng tự do ở mức thấp nhất của nó, nên nó không đổi lên cũng không đổi xuống: $\Delta G = 0$. Đặt điều đó vào phương trình, với $Q = K$ ở cân bằng, và bạn được một mối nối sạch gọn giữa hai chương:
$$ 0 = \Delta G^\circ + RT \ln K, \quad\text{nên}\quad \Delta G^\circ = -RT \ln K. $$
Một phản ứng có biến thiên năng lượng tự do chuẩn âm lớn thì có một $K$ lớn và đi gần hết chặng. Một phản ứng có biến thiên năng lượng tự do chuẩn dương thì có một $K$ nhỏ và hầu như không đi. Hằng số cân bằng của chương này và năng lượng tự do của Chương 11 là hai cách đọc của một thứ: phản ứng có thể chạy xuống dốc được bao xa trước khi nó tới đáy.

::: check chk:f2-13-q-vs-k
Một phản ứng có $K = 10$. Ở một lúc nào đó thương số phản ứng của nó là $Q = 200$. Phản ứng sẽ chạy chiều nào, và $Q$ xảy ra điều gì khi nó chạy?
:::

::: check chk:f2-13-q-equals-k
Ở một lúc nhất định $Q = K$ cho một phản ứng. Điều gì đang xảy ra trong hỗn hợp, và các nồng độ có thay đổi không?
:::

::: check chk:f2-13-free-energy
Một phản ứng có một biến thiên năng lượng tự do chuẩn $\Delta G^\circ$ âm lớn. Dùng $\Delta G^\circ = -RT \ln K$, hãy nói hằng số cân bằng của nó lớn hay nhỏ, và phản ứng đi gần hết chặng hay hầu như không đi.
:::
