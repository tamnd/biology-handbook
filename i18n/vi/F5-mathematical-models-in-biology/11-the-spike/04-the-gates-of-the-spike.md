---
title: Các cổng của xung
source: content/F5-mathematical-models-in-biology/11-the-spike/04-the-gates-of-the-spike.md
source_hash: "a45cb1f1"
translator: agent:f5-ch11
reviewed_by: ""
---

Hãy hình dung một cánh cửa có bốn cái chốt. Mỗi chốt tự trượt mở rồi đóng, vào những lúc ngẫu nhiên. Cửa chỉ cho bạn qua khi cả bốn chốt đều mở. Nếu mỗi chốt mở một nửa thời gian, cửa mở trong một phần mười sáu thời gian. Bây giờ có ai đó làm cho các chốt dễ trượt mở hơn. Cửa không bật mở ngay. Chốt đầu tiên mở, rồi một chốt nữa, mà bạn vẫn đứng ngoài.

Đó là bức tranh mà Hodgkin và Huxley đặt phía sau độ dẫn potassium. Thứ họ đã thấy là một đường cong có đoạn đầu bằng phẳng, chứ không phải một cái chốt.

## Một cổng

Lấy rất nhiều cổng như nhau, mỗi cổng hoặc mở hoặc đóng. Một phần $n$ trong số đó đang mở, nên phần $1 - n$ đang đóng.

::: definition def:f5-11-gate (Biến cổng) {lean="none: a definition of a quantity in a model of a membrane"}
**Biến cổng** là một số từ 0 đến 1, chỉ phần các cổng thuộc một loại đang mở. Nó tuân theo
$$ \frac{dn}{dt} = \alpha\,(1 - n) - \beta\,n, $$ {#eq:f5-11-gate}
trong đó $\alpha$ là tốc độ mà một cổng đang đóng mở ra và $\beta$ là tốc độ mà một cổng đang mở đóng lại. Cả hai phụ thuộc vào điện thế, và chỉ vào điện thế.
:::

Nói bằng lời: *phần cổng mở tăng nhờ những cổng đóng mở ra, và giảm vì những cổng mở đóng lại.*

Lấy một bước nhảy lên 50 mV. Ở đó $\alpha = 0.41$ và $\beta = 0.067$ trong mỗi mili giây. Lúc nghỉ $n = 0.318$. Hãy điền bảng bằng tay với những bước nửa mili giây.

| Thời gian, ms | $n$ | Mở ra, $0.41(1-n)$ | Đóng lại, $0.067n$ | Thay đổi trong 0,5 ms | Cửa mở, $n^4$ |
|---|---|---|---|---|---|
| 0 | 0,318 | 0,280 | 0,021 | +0,129 | 0,010 |
| 0,5 | 0,447 | 0,227 | 0,030 | +0,098 | 0,040 |
| 1,0 | 0,545 | 0,187 | 0,037 | +0,075 | 0,088 |
| 1,5 | 0,620 | 0,156 | 0,042 | +0,057 | 0,148 |
| 2,0 | 0,677 | 0,132 | 0,045 | +0,044 | 0,210 |

Hãy nhìn cột thứ hai: $n$ tăng nhanh nhất ở lúc đầu. Giờ nhìn cột cuối. Phần *cửa* mở lúc đầu tăng chậm, 0,030 trong nửa mili giây thứ nhất, rồi nhanh hơn: 0,048, 0,060, 0,062. Đoạn đầu bằng phẳng nằm ở đó. Nó đến từ luỹ thừa bốn.

## Một cổng nghỉ ở đâu, và đến đó nhanh cỡ nào

Bạn đã gặp @eq:f5-11-gate trong Chương 3, với những chữ cái khác.

::: derivation der:f5-11-gate (Mức và độ nhanh của một cổng) {lean="none: the same linear equation as in Chapter 3, with the letters of a gate"}
*Bước 1.* Gom theo $n$: vế phải là $\alpha - (\alpha + \beta)\,n$.

*Bước 2.* Khi $n$ đứng yên, vế này bằng không, nên
$$ n_\infty = \frac{\alpha}{\alpha + \beta}, \qquad \tau = \frac{1}{\alpha + \beta}. $$ {#eq:f5-11-level}

*Bước 3.* Khoảng cách đến mức này giảm theo những phần bằng nhau. Từ giá trị đầu $n_0$,
$$ n(t) = n_\infty - (n_\infty - n_0)\,e^{-t/\tau}. $$ {#eq:f5-11-gate-curve}
:::

Ở 50 mV, ta được $n_\infty = 0.41/0.477 = 0.86$ và $\tau = 1/0.477 = 2.1$ ms. Giá trị đúng sau 2 ms là 0,649, còn bảng ghi 0,677: các bước của bảng hơi thô.

@fig:f5-11-gates cho thấy một cổng, bốn cổng trong một cửa, và luỹ thừa bốn làm gì với đường cong.

::: figure fig:f5-11-gates {fig=f5-11-gates width=1 alt="Hình a: hai ô, đóng và mở, với mũi tên alpha sang phải và mũi tên beta sang trái; bên dưới là một cánh cửa có bốn chốt, một chốt còn đóng. Hình b: một đồ thị trong 14 mili giây, điện thế ở 50 mili vôn cho đến 8 mili giây. Đường của n tăng dốc từ 0,32 đến 0,85 rồi giảm. Đường của n mũ bốn có đoạn đầu bằng phẳng, tăng đến khoảng 0,51, và giảm ngay khi điện thế trở lại."}
Từ một cổng đến một độ dẫn. (a) Hai trạng thái của một cổng, và một cánh cửa có bốn cổng vẫn còn đóng. (b) Các cổng $n$ và các cửa mở $n^4$, cho một bước nhảy lên 50 mV kết thúc sau 8 ms. Đoạn tăng của $n^4$ bắt đầu bằng phẳng, còn đoạn giảm thì không. Tính từ các phương trình.
:::

Khi điện thế trở lại, các chốt bắt đầu đóng. *Một* chốt đóng là đủ để đóng cửa, nên các cửa đóng không chậm trễ. Đó là hình dạng mà kẹp điện thế đã cho thấy. Một chốt thứ năm hay thứ sáu sẽ khớp với đoạn đầu bằng phẳng tốt hơn một chút, và các tác giả viết rằng việc đó không đáng công [@hodgkin1952]. Con số bốn là một lựa chọn.

Vậy độ dẫn của potassium là $g_\mathrm{K} = 36\,n^4$, tính bằng mS/cm².

## Sodium cần hai loại cổng

Độ dẫn sodium tăng lên rồi lại giảm xuống trong khi điện thế vẫn được giữ. Vậy có hai loại cổng. Ba cổng $m$ đóng lúc nghỉ và mở nhanh. Một cổng $h$ mở lúc nghỉ và đóng chậm. Lối thông khi cả bốn đều mở, nên $g_\mathrm{Na} = 120\,m^3h$.

Bằng con số, cho cùng bước nhảy lên 50 mV:

| Thời gian, ms | $m$ | $h$ | $m^3h$ | $g_\mathrm{Na}$, mS/cm² |
|---|---|---|---|---|
| 0 | 0,05 | 0,60 | 0,000 | 0,0 |
| 0,25 | 0,51 | 0,48 | 0,062 | 7,4 |
| 0,75 | 0,82 | 0,31 | 0,173 | 20,8 |
| 2,0 | 0,91 | 0,11 | 0,081 | 9,8 |

Trong một lúc ngắn, các cổng nhanh đã mở mà cổng chậm vẫn còn mở. Một ô cửa sổ mở ra trong khoảng một mili giây, rồi $h$ đóng nó lại.

## Các tốc độ là số đo

Mỗi bước nhảy dưới kẹp điện thế cho một đường cong. Khớp đường cong ấy thì có $n_\infty$ và $\tau$ ở điện thế đó, và do đó có $\alpha$ và $\beta$. Rồi các tác giả tìm những công thức ngắn đi gần các điểm đo. Với $V$ tính bằng mili vôn và tốc độ tính trên mili giây, ở 6,3 °C, chúng là
$$ \begin{aligned} \alpha_n &= \frac{0.01\,(10 - V)}{e^{(10-V)/10} - 1}, & \beta_n &= 0.125\,e^{-V/80}, \\ \alpha_m &= \frac{0.1\,(25 - V)}{e^{(25-V)/10} - 1}, & \beta_m &= 4\,e^{-V/18}, \\ \alpha_h &= 0.07\,e^{-V/20}, & \beta_h &= \frac{1}{e^{(30-V)/10} + 1}. \end{aligned} $$

Bạn không cần học thuộc chúng. Chỉ hãy đọc chiều của chúng: khi điện thế cao hơn, $\alpha_n$ và $\alpha_m$ tăng còn các $\beta$ của chúng giảm, nên $n$ và $m$ mở. Với $h$ thì ngược lại.

Công thức của $\alpha_n$ cho 0,298 trên mili giây ở 38 mV, còn ở sợi trục số 17 các tác giả đo được 0,310. @fig:f5-11-rates đặt các công thức bên cạnh các cổng đo được của sợi trục số 17.

::: figure fig:f5-11-rates {fig=f5-11-rates width=1 alt="Hai đồ thị theo điện thế, từ 0 đến 110 mili vôn. Bên trái là các mức: m tăng theo hình chữ S từ 0,05 và n tăng từ 0,32, cả hai đến gần 1; h giảm từ 0,6 xuống gần 0 ở 30. Bên phải là các hằng số thời gian trên trục logarit: m nằm giữa 0,13 và 0,6 mili giây, h từ 8 xuống 1, n từ 5 xuống 1. Các điểm nằm gần mọi đường; các điểm của mức n nằm cao hơn đường một chút giữa 10 và 40."}
Các cổng đo được và các công thức khớp. Điểm: sợi trục số 17 ở 6 đến 7 °C, lấy từ các bảng của bài báo năm 1952; vòng rỗng là giá trị mà các tác giả đặt trong ngoặc vì khó đo. Đường: các công thức trong bài. Trục thời gian là trục logarit: $m$ nhanh hơn $h$ và $n$ khoảng mười lần.
:::

Hãy kiểm lại những gì ta có. *Đo được*: các dòng dưới kẹp điện thế, ở khoảng một chục điện thế. *Được chọn*: dạng $n^4$ và $m^3h$, cùng dạng của sáu công thức ngắn. *Hoàn toàn không dùng đến*: bất kì bản ghi nào của một xung. Vì thế bước tiếp theo là một phép thử thật sự.

::: check chk:f5-11-four-bolts
Mỗi cổng trong bốn cổng của một cửa mở với xác suất 0,5. Bao nhiêu phần các cửa đang mở?
:::

::: check chk:f5-11-window
Trước một bước nhảy, dây thần kinh được giữ rất lâu ở 30 mV. Ở đó $h$ nghỉ ở 0,03. Bạn chờ đợi dòng sodium ở bước nhảy lên tiếp theo ra sao, và vì sao?
:::
