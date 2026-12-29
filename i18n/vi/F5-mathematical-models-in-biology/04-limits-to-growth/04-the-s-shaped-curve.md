---
title: Đường cong chữ S
source: content/F5-mathematical-models-in-biology/04-limits-to-growth/04-the-s-shaped-curve.md
source_hash: "a60e3324"
translator: agent:f5-ch04
reviewed_by: ""
---

Trên giấy, ta có một quy luật cho tốc độ. Trong bình, ta có lượng nấm men ở những giờ cho trước. Để so hai thứ với nhau, ta cần lượng nấm men tại mỗi thời điểm, $N(t)$. Ở Chương 3, định luật những phần bằng nhau đã cho đường cong của caffeine giảm dần trong máu. Ta sẽ tìm thấy cũng định luật ấy nấp trong nấm men.

## Hãy hỏi về chỗ trống

Đừng hỏi có bao nhiêu nấm men. Hãy hỏi có bao nhiêu chỗ trống *cho mỗi đơn vị nấm men*. Gọi con số ấy là $q$. Với $K = 665$ và 174,6 đơn vị ở giờ 6, có $665 - 174.6 = 490.4$ chỗ trống, và $q = 490.4 / 174.6 = 2.81$. Hãy tính nó cho những giờ xung quanh, và chia mỗi giá trị cho giá trị ngay trước:

| Giờ | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|
| Nấm men $N$ | 71,1 | 119,1 | 174,6 | 257,3 | 350,7 | 441,0 |
| Chỗ trống cho mỗi đơn vị, $q$ | 8,35 | 4,58 | 2,81 | 1,58 | 0,90 | 0,51 |
| Chia cho giá trị ngay trước | | 0,55 | 0,61 | 0,56 | 0,57 | 0,57 |

Mỗi giờ, $q$ co lại còn chưa tới 0,6 lần giá trị cũ. Những phần bằng nhau trong những khoảng thời gian bằng nhau: caffeine rời khỏi máu đúng theo cách này. Lượng nấm men đi theo một đường cong có chỗ uốn, nhưng số chỗ trống cho mỗi đơn vị lại giảm theo định luật đơn giản nhất mà ta có.

*Nhắc lại một chút giải tích.* Để biết $q = K/N - 1$ thay đổi ra sao khi $N$ thay đổi theo thời gian, ta cần hai quy tắc. Đạo hàm của $1/N$ theo $N$ là $-1/N^2$. Quy tắc đạo hàm của hàm hợp nhân nó với tốc độ của chính $N$. Vậy $\dfrac{d}{dt}\,\dfrac{1}{N} = -\dfrac{1}{N^2}\,\dfrac{dN}{dt}$. Dấu trừ nói rằng $1/N$ giảm khi $N$ tăng.

::: derivation der:f5-04-solution (Từ chỗ trống tới đường cong) {lean="none: the result is stated as a proposition below"}
*Bước 1. Viết phương trình bằng số chỗ trống.* Phần còn trống là $1 - N/K = (K - N)/K$, nên
$$ \frac{dN}{dt} = \frac{r\,N\,(K - N)}{K}. $$

*Bước 2. Tìm tốc độ của $q$.* Dùng $q = (K - N)/N = K/N - 1$ và phần nhắc lại ở trên. $K$ và một thừa số $N$ triệt tiêu:
$$ \frac{dq}{dt} = -\frac{K}{N^2} \cdot \frac{r\,N\,(K - N)}{K} = -r\,\frac{K - N}{N} = -r\,q. $$ {#eq:f5-04-free-places}

*Bước 3. Dùng nghiệm mà ta đã biết.* Đây là định luật những phần bằng nhau của Chương 3, với $r$ là tốc độ mất. Nếu lúc đầu $q$ bằng $q_0$ thì
$$ q = q_0\,e^{-r t}, \qquad q_0 = \frac{K - N_0}{N_0}. $$

*Bước 4. Trở lại với $N$.* Từ $q = K/N - 1$ suy ra $K/N = 1 + q$, và vì thế $N = K/(1 + q)$:
$$ N(t) = \frac{K}{1 + \dfrac{K - N_0}{N_0}\,e^{-r t}}. $$ {#eq:f5-04-solution}
:::

Nhiều cuốn sách đi tới cùng đường cong này bằng cách tách một phân số làm hai rồi lấy logarit. Toán 3.0, Tập N1, trình bày cách ấy.

::: proposition prop:f5-04-logistic-solution (Nghiệm của phương trình logistic)
Cho $r > 0$ và $K > 0$, và cho $0 < N_0 < K$. Khi ấy hàm số
$$ N(t) = \frac{K}{1 + \dfrac{K - N_0}{N_0}\,e^{-r t}} $$
thoả mãn $dN/dt = r N (1 - N/K)$ tại mỗi thời điểm $t$, có giá trị $N_0$ tại $t = 0$, và luôn nằm giữa $0$ và $K$.
:::

::: proof
Viết $q(t) = \frac{K - N_0}{N_0}\,e^{-r t}$, để có $N = K/(1 + q)$. Đạo hàm của $q$ là $-r q$. Theo quy tắc đạo hàm của hàm hợp
$$ \frac{dN}{dt} = -\frac{K}{(1 + q)^2} \cdot (-r\,q) = r \cdot \frac{K}{1 + q} \cdot \frac{q}{1 + q}. $$
Phân số thứ nhất là $N$. Phân số thứ hai là $1 - \frac{1}{1 + q} = 1 - N/K$. Vậy phương trình được thoả mãn. Tại $t = 0$, hàm mũ bằng 1, và $1 + \frac{K - N_0}{N_0} = K/N_0$, cho ra $N(0) = N_0$. Vì $N_0 < K$, số $q(t)$ lớn hơn không tại mỗi thời điểm. Do đó $1 + q > 1$, và $N = K/(1 + q)$ nằm trên $0$ và dưới $K$.
:::

Có phải đó là đường cong duy nhất với điểm đầu này không? Phải, và Toán 3.0, Tập N4, có định lí đứng sau điều ấy cùng chứng minh. Công thức cũng đúng khi điểm đầu nằm trên $K$. Khi ấy $q$ nhỏ hơn không, và đường cong đi từ trên xuống tới $K$.

## Đọc đường cong

Hãy nhìn @eq:f5-04-solution ở hai đầu của nó. Lúc đầu, số hạng mũ lớn, số 1 bên cạnh nó không đáng kể, và $N$ gần bằng $N_0 e^{rt}$ chừng nào $N_0$ còn nhỏ so với $K$. Về sau, hàm mũ tắt dần, và $N$ gần bằng $K$. Nó tới gần bao nhiêu cũng được, và không bao giờ chạm tới.

Giữa hai đầu ấy là chỗ uốn. Ở một nửa của $K$, mỗi cá thể có một chỗ trống, nên $q = 1$. Khi ấy $e^{r t} = q_0$, và

$$ t_{1/2} = \frac{1}{r} \ln \frac{K - N_0}{N_0}. $$ {#eq:f5-04-half-time}

Đó cũng là lúc tăng trưởng nhanh nhất, như mục trước đã cho thấy. Trước lúc ấy đường cong uốn lên, sau lúc ấy nó uốn xuống, và hai nhánh có cùng một hình dạng.

::: example ex:f5-04-yeast-times (Hai câu hỏi cho nấm men)
Lấy $r = \qty{0.53}{h^{-1}}$, $K = 665$ và số đọc đầu tiên $N_0 = 9.6$.

*Khi nào thì bình đầy một nửa?*
$$ t_{1/2} = \frac{1}{r} \ln \frac{K - N_0}{N_0} = \qty{7.97}{h}. $$
Các số đọc đi qua 333 giữa giờ 7 (257,3) và giờ 8 (350,7).

*Sau mười hai giờ có bao nhiêu nấm men?* Với $t = \qty{12}{h}$
$$ N = \frac{K}{1 + \frac{K - N_0}{N_0}\,e^{-r t}} = 595. $$
Carlson đọc được 594,8. Đừng vội thán phục: ở giờ 3, cũng công thức ấy cho 44,6 trong khi số đọc là 47,2, và ở giờ 9 nó cho 421 trong khi số đọc là 441.
:::

@fig:f5-04-yeast-curve cho thấy tất cả. Trong ba giờ đầu, hai đường gần như nằm chồng lên nhau, nên phần đầu hầu như không nói gì về mức trần. Sau đó chúng tách ra. Mô hình đi theo 19 số đọc với độ lệch trung bình 8 đơn vị, và nó chỉ cần hai con số mà ta đọc được từ một đường thẳng. Thế là tốt. Mục sau hỏi điều ấy đáng giá bao nhiêu.

::: figure fig:f5-04-yeast-curve {fig=f5-04-yeast-curve width=1 alt="Một đồ thị lượng nấm men theo giờ, từ 0 tới 18 và từ 0 tới 800. Mười chín chấm đi lên chậm, rồi nhanh, rồi nằm ngang ở gần 660. Một đường chữ S chạy sát các chấm. Những đường mảnh đánh dấu mức trần K, 665, và một nửa của K, 333, ở giờ 8,0, nơi tăng trưởng nhanh nhất. Một đường đứt nét, tăng trưởng không giới hạn, tách khỏi các chấm sau giờ thứ 4 và chạy ra khỏi mép trên của đồ thị ở gần giờ 8,3."}
Nấm men của Carlson (các chấm) và nghiệm của phương trình logistic (đường liền) với $r = 0.53$ mỗi giờ, $K = 665$ và số đọc đầu tiên làm điểm đầu. Đường đứt nét là tăng trưởng không giới hạn, với cùng điểm đầu và cùng $r$.
:::

::: simulation sim:f5-04-logistic (Ba cách đi đến một đường cong) {sim=logistic}
Chương trình `logistic` cho một quần thể tăng theo $dN/dt = rN(1 - N/K)$. Các con số là tự đặt ra: $r = 0.5$ mỗi giờ, $K = 1000$ tế bào, và lúc đầu có 10 tế bào. Chương trình đi theo đường cong bằng ba cách: nghiệm dạng đóng, một quy tắc cẩn thận xem tốc độ bốn lần mỗi bước, và các bước thẳng. Trong một bước thẳng, tốc độ ở đầu bước giữ cho cả bước, như khi điền bảng bằng tay. Nó ghi vào `sims/F5/logistic/out/`. Sau 9,19 giờ, quần thể đạt nửa giới hạn và tăng nhanh nhất, 125 tế bào mỗi giờ. Sau 24 giờ có 999,4 tế bào. Với bước dài một giờ, các bước thẳng sai tới 189 tế bào, còn quy tắc cẩn thận sai nhiều nhất 0,235 tế bào.

*Điều nó bỏ qua.* Quần thể này không có ngẫu nhiên, nên nửa tế bào cũng được tính. Tế bào không cần thời gian làm quen môi trường. Giới hạn không đổi, và mô hình không nói thứ gì cạn đi.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F5/logistic -step 0.5`. Bước ngắn đi một nửa đưa hai sai số xuống 98 và 0,0175 tế bào. Sau đó hãy chạy với `-step 5 -hours 200` và thư mục `-out` của riêng bạn, rồi xem cột cuối của `steps.csv`. Trước hết hãy nói các bước thẳng dài năm giờ có còn dừng ở giới hạn không.
:::

::: check chk:f5-04-half-time-start
Bạn bắt đầu một bình thứ hai với lượng nấm men gấp đôi, 19,2 đơn vị, và cùng thứ dịch mạch nha ấy. Khi nào nó đầy một nửa? Có phải là một nửa của 7,97 giờ không?
:::

::: check chk:f5-04-ninety
Với giá trị nào của $q$ thì quần thể đạt 90 phần trăm của $K$? Hãy dùng $q$ để nói đoạn đường từ một nửa tới 90 phần trăm mất bao lâu, tính theo đơn vị $1/r$.
:::
