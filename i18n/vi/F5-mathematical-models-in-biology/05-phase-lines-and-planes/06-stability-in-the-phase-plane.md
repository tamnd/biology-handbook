---
title: Sự ổn định trong mặt phẳng pha
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/06-stability-in-the-phase-plane.md
source_hash: "9c52d9dc"
translator: agent:f5-ch05
reviewed_by: ""
---

Lớp biểu bì của lá đậu có những khí khổng mở ra rồi đóng lại. Khí khổng mở thì nước thoát ra. Khi lá đã mất quá nhiều nước, khí khổng đóng, nhưng không đóng ngay. Vì thế lá có thể khô quá một chút, hồi phục, giữ hơi nhiều nước, rồi mở khí khổng quá rộng. Khi ấy trạng thái đi vòng quanh điểm nghỉ của nó và lại gần hơn sau mỗi vòng.

Trên một đường pha, một điểm bất động hút hoặc đẩy. Trong một mặt phẳng có nhiều cách hơn, vì có nhiều hướng để đi tới hơn. Trước mọi công thức, hãy nhìn các hình trong @fig:f5-05-stability-gallery.

## Bốn hình cần biết

::: figure fig:f5-05-stability-gallery {fig=f5-05-stability-gallery width=1 alt="Bốn mặt phẳng pha nhỏ với một vòng tròn ở giữa. Phần a: các đường đi từ mọi phía uốn cong rồi chạy thẳng vào một vòng tròn đặc. Phần b: hai đường đi quấn quanh một vòng tròn đặc và lại gần hơn sau mỗi vòng. Phần c: các mũi tên chạy tới một vòng tròn rỗng dọc theo một đường xiên và rời khỏi nó dọc theo một đường xiên khác, còn các đường đi khác lại gần rồi quay đi. Phần d: các đường đi quấn ra ngoài từ một vòng tròn rỗng."}
Bốn cách ở gần một điểm bất động. (a) Mọi đường đi đều vào: một nút ổn định. (b) Các đường đi vòng quanh và vào: một xoắn ổn định. (c) Vào dọc theo một đường, ra dọc theo đường khác: một điểm yên ngựa. (d) Vòng quanh và ra: một xoắn không ổn định.
:::

*Nút.* Trong phần (a) các đường đi tới từ mọi phía và đi vào. Cây củ thuộc loại này.

*Xoắn.* Trong phần (b) chúng vòng quanh và đi vào. Muốn vậy cần hai điều: mỗi biến tác động lên biến kia, và hai tác động ngược dấu nhau. Chiếc lá có cả hai điều ấy. Nhiều nước hơn thì khí khổng mở, và khí khổng mở thì mất nước.

*Điểm yên ngựa.* Trong phần (c) các đường đi vào dọc theo một đường và rời đi dọc theo một đường khác. Trên yên ngựa, một quả bóng lăn về giữa theo chiều dọc lưng ngựa và lăn xuống hai bên. Điểm yên ngựa không ổn định, vì hầu như mọi điểm xuất phát đều rời xa nó. Điểm $(2, 2)$ của hòn đảo là một điểm yên ngựa, và đường đi tới nó là đường tới hạn.

*Đi ra.* Trong phần (d) các đường đi vòng quanh và ra. Hãy đảo chiều các mũi tên của (a) và bạn có một nút không ổn định.

Một điểm bất động trong mặt phẳng là ổn định khi mọi điểm xuất phát ở gần nó đều đi tới nó, từ mọi hướng. Chỉ một hướng thoát ra là đủ làm hỏng điều đó.

## Phép thử bốn độ dốc

Đôi khi mắt không chắc. Khi ấy hãy dùng độ dốc, như trên đường pha. Bây giờ hai tốc độ phụ thuộc vào hai biến, nên có bốn độ dốc.

Gọi $u$ là độ lệch theo $x$ và $v$ là độ lệch theo $y$, cả hai đều nhỏ. Mỗi tốc độ bằng không tại điểm bất động. Ở gần điểm đó, mỗi tốc độ gần bằng một tổng theo quy tắc đường thẳng của cả hai độ lệch:
$$ \frac{du}{dt} = a\,u + b\,v, \qquad \frac{dv}{dt} = c\,u + d\,v. $$ {#eq:f5-05-four-slopes}

| Độ dốc | Nó cho biết |
| --- | --- |
| $a$ | tốc độ của $x$ thay đổi bao nhiêu cho mỗi đơn vị của $x$ |
| $b$ | tốc độ của $x$ thay đổi bao nhiêu cho mỗi đơn vị của $y$ |
| $c$ | tốc độ của $y$ thay đổi bao nhiêu cho mỗi đơn vị của $x$ |
| $d$ | tốc độ của $y$ thay đổi bao nhiêu cho mỗi đơn vị của $y$ |

Bạn tìm được $a$ khi giữ $y$ đứng yên và lấy đạo hàm của $dx/dt$ theo $x$. Ba số kia cũng có được theo cách ấy. Với cây củ, bốn con số nằm sẵn trong các phương trình: $a = -1$, $b = 0.5$, $c = 0.5$ và $d = -1$.

::: proposition prop:f5-05-four-slopes (Phép thử bốn độ dốc) {lean="none: the box below derives the conditions; the full theorem is in Mathematics 3.0, Volume N4, on linear systems and on linearization"}
Giả sử hai tốc độ có các độ dốc liên tục ở gần một điểm bất động, với các giá trị $a$, $b$, $c$, $d$ tại đó.

1. Nếu $a + d < 0$ và $a d - b c > 0$ thì điểm bất động ổn định.
2. Nếu $a d - b c < 0$ thì nó là một điểm yên ngựa, nên không ổn định.
3. Nếu $a d - b c > 0$ và $a + d > 0$ thì nó không ổn định.
4. Các đường đi ở gần nó vòng quanh nó khi $(a - d)^2 + 4 b c < 0$.
:::

::: derivation der:f5-05-straight-paths (Phép thử từ đâu ra) {lean="none: school algebra, done in full in the text"}
*Bước 1. Tìm một đường đi thẳng.* Giả sử một đường đi chạy thẳng dọc theo $v = m u$, với độ nghiêng cố định $m$. Khi ấy @eq:f5-05-four-slopes trở thành $\frac{du}{dt} = (a + b m)\,u$ và $\frac{dv}{dt} = (c + d m)\,u$.

*Bước 2. Đặt tên cho nhịp đi.* Phương trình thứ nhất là $du/dt = s\,u$ với $s = a + b m$. Đó là quy tắc của đường pha: độ lệch đi theo $e^{s t}$.

*Bước 3. Ở lại trên đường thẳng.* Vì $v = m u$ nên cũng có $dv/dt = m\,du/dt = m s\,u$. Vậy $c + d m = m s$, hay $m (s - d) = c$.

*Bước 4. Bỏ $m$ đi.* Bước 2 nói $b m = s - a$. Hãy nhân bước 3 với $b$ rồi thay điều này vào:
$$ (s - a)(s - d) = b c, \qquad \text{or} \qquad s^2 - (a + d)\,s + (a d - b c) = 0. $$
Nếu $b$ bằng không, bạn không tìm được $m$ theo cách này, nhưng phương trình cuối vẫn cho đúng các nhịp đi là $a$ và $d$.

*Bước 5. Đọc hai đáp số.* Hai nghiệm của một phương trình bậc hai như thế có tổng $a + d$ và tích $a d - b c$. Nếu tích dưới không, một nhịp đi trên không và một nhịp đi dưới không: vào dọc theo một đường, ra dọc theo đường kia. Nếu tích trên không, cả hai mang dấu của tổng. Vậy cả hai độ lệch co lại đúng khi tổng dưới không.

*Bước 6. Không có đường đi thẳng.* Phương trình chỉ có nghiệm thực nếu $(a + d)^2 - 4(a d - b c) \ge 0$. Nhân ra thì đó là $(a - d)^2 + 4 b c \ge 0$. Nếu nó dưới không, chẳng có đường đi thẳng nào cả, và trạng thái đi vòng quanh. Khi ấy bề rộng của các vòng đi theo $e^{(a + d) t / 2}$, như Tập N4 chỉ ra.
:::

Vậy tổng $a + d$ hỏi hai biến có tự làm mình lắng lại không, và $a d - b c$ hỏi điều đó có mạnh hơn sự giúp đỡ mà chúng dành cho nhau không. Điều kiện 4 chỉ có thể đúng khi $b c$ dưới không, tức là khi hai tác động ngược dấu nhau, như trong chiếc lá.

::: example ex:f5-05-test-the-bulb (Cây củ và chiếc lá)
*Cây củ.* Tổng là $-1 + (-1) = -2$, dưới không. Hiệu là $(-1) \times (-1) - 0.5 \times 0.5 = 0.75$, trên không. Vậy $(6, 4)$ ổn định. Điều kiện xoắn cho $0 + 4 \times 0.25 = 1$, không dưới không. Vậy nó là một nút.

*Chiếc lá, với những con số bịa ra.* Gọi $u$ là lượng nước dư và $v$ là độ mở dư, với $a = -0.4$, $b = -2$, $c = 2$ và $d = -0.4$ mỗi giờ. Tổng là $-0.8$. Hiệu là $0.16 + 4 = 4.16$. Điều kiện xoắn cho $4 \times (-2) \times 2 = -16$, dưới không. Vậy nó là một xoắn ổn định.
:::

::: example ex:f5-05-test-the-island (Hòn đảo)
Trong @eq:f5-05-flower, các độ dốc của tốc độ thứ nhất là $a = -1$ và $b = 1$, và $d = -1$. Để tìm $c$, hãy viết phần cong thành $\frac{10 x^2}{16 + x^2} = 10 - \frac{160}{16 + x^2}$. Đạo hàm của nó là $\frac{320\,x}{(16 + x^2)^2}$.

*Tại $(2, 2)$:* $c = 640/400 = 1.6$, và hiệu là $1 - 1.6 = -0.6$. Đó là một điểm yên ngựa.

*Tại $(8, 8)$:* $c = 2560/6400 = 0.4$, và hiệu là $1 - 0.4 = 0.6$. Tổng là $-2$. Nó ổn định.

*Tại $(0, 0)$:* $c = 0$, và hiệu là 1. Nó ổn định: một hòn đảo có ít cả hai thì mất cả hai.
:::

## Nơi phép thử im lặng

Phép thử nói về những điểm xuất phát đủ gần. Nó không nói thế nào là gần, và nó không thấy được đường tới hạn. Muốn thấy đường ấy bạn cần cả bức tranh.

Khi $a d - b c$ bằng không, hoặc khi nó trên không và $a + d$ bằng không, phép thử không quyết định được. Chương 9, Hai loài, bắt đầu với trường hợp thứ hai. Và nếu bốn độ dốc là đoán, thì câu trả lời cũng là đoán.

::: check chk:f5-05-four-signs
Một điểm bất động có $a = -0.3$, $b = 1$, $c = -1$ và $d = 0.1$. Nó có ổn định không? Các đường đi có vòng quanh không?
:::
