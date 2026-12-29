---
title: Đường cong Hill
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/07-the-hill-curve.md
source_hash: "039a6006"
translator: agent:f5-ch06
reviewed_by: ""
---

*Escherichia coli* bơi bằng những chiếc chân vịt mảnh, và ở gốc mỗi chiếc có một động cơ quay. Khi các động cơ quay theo một chiều, tế bào bơi thành đường. Khi có một động cơ quay chiều kia, tế bào lộn nhào. Một protein nhỏ, ở dạng hoạt động gọi là CheY-P, gắn vào một cái vòng ở gốc động cơ và báo cho nó quay chiều nào. Nếu cái vòng là một cái chén, nó sẽ đầy 10 phần trăm khi $L/(K_\mathrm{d} + L) = 0.1$, tức là tại $L = K_\mathrm{d}/9$. Nó sẽ đầy 90 phần trăm tại $L = 9 K_\mathrm{d}$. Để đi từ chỗ này tới chỗ kia, tín hiệu phải tăng $9 \times 9 = 81$ lần.

Philippe Cluzel và các đồng sự đo tín hiệu và động cơ trong cùng một tế bào. Động cơ chuyển từ gần như luôn quay một chiều sang gần như luôn quay chiều kia khi tín hiệu tăng thêm khoảng một nửa [@cluzel2000]. Đường cong loại nào làm được như vậy?

## Một đường cong với một con số thứ hai

Hãy lấy đầu vào $x$ của đường cong liên kết và nâng nó lên một luỹ thừa $n$ trước khi dùng.

::: definition def:f5-06-hill-function (Hàm Hill) {lean="none: the name of a formula; its proposition is the part to prove"}
Cho $n$ và $K_\mathrm{half}$ lớn hơn không. **Hàm Hill** với số mũ $n$ và điểm nửa $K_\mathrm{half}$ là
$$ h(x) = \frac{x^n}{K_\mathrm{half}^n + x^n}, \qquad x \ge 0. $$ {#eq:f5-06-hill}
:::

Trước hết là một bảng nhỏ của $h$, và @fig:f5-06-hill-curves vẽ nó ra.

| $x/K_\mathrm{half}$ | $n = 1$ | $n = 2$ | $n = 4$ |
| ---: | ---: | ---: | ---: |
| 0,5 | $0.5/1.5 = 0.33$ | $0.25/1.25 = 0.20$ | $0.0625/1.0625 = 0.06$ |
| 1 | 0,50 | 0,50 | 0,50 |
| 2 | $2/3 = 0.67$ | $4/5 = 0.80$ | $16/17 = 0.94$ |

Ở điểm nửa, giá trị bằng một nửa, dù $n$ là bao nhiêu. Dưới điểm ấy, luỹ thừa cao hơn làm giá trị nhỏ đi; trên điểm ấy, nó làm giá trị lớn lên. Với $n = 1$, đó là đường cong của liên kết và của Michaelis-Menten. Với $n$ lớn, nó gần giống một bậc thềm.

::: figure fig:f5-06-hill-curves {fig=f5-06-hill-curves width=1 alt="Các đường cong với n bằng 1, 2, 4 và 10, tất cả đi qua 0,5 ở điểm nửa. a: đầu vào từ 0 tới 4 trên trục thường; đường cong với 10 gần giống một bậc thềm. b: đầu vào từ 0,01 tới 100 trên trục logarit, với các chấm ở 0,1 và 0,9 và, ở phía trên, những thanh rộng đúng bằng khoảng ấy với 81, 9, 3 và 1,55 lần."}
Các hàm Hill. (a) Trên trục thường. (b) Trên trục logarit. Các chấm đánh dấu 10 và 90 phần trăm; các thanh ở trên cho biết đầu vào phải tăng bao nhiêu lần để đi từ chỗ này tới chỗ kia.
:::

## Dốc là dốc chừng nào?

Hãy hỏi đầu vào phải tăng bao nhiêu lần để đưa đầu ra từ 10 lên 90 phần trăm.

::: proposition prop:f5-06-hill-81 (Số lần tăng từ mười tới chín mươi phần trăm)
Cho $n > 0$ và $K_\mathrm{half} > 0$, và gọi $h$ là hàm Hill của @eq:f5-06-hill. Khi đó có đúng một đầu vào $x_{10}$ với $h(x_{10}) = 0.1$ và đúng một đầu vào $x_{90}$ với $h(x_{90}) = 0.9$, và
$$ \frac{x_{90}}{x_{10}} = 81^{1/n}. $$
:::

::: proof
Viết $z = (x/K_\mathrm{half})^n$. Chia cả tử và mẫu của $h$ cho $K_\mathrm{half}^n$ thì được $h = z/(1 + z)$. Khi đó $1 - h = 1/(1 + z)$. Chia cái thứ nhất cho cái thứ hai:
$$ \frac{h}{1 - h} = z = \Big(\frac{x}{K_\mathrm{half}}\Big)^n. $$ {#eq:f5-06-odds}
Với $h = 0.9$, vế trái là $0.9/0.1 = 9$. Với $h = 0.1$, nó là $0.1/0.9 = 1/9$. Luỹ thừa $n$ của một số dương có đúng một căn dương, nên
$$ x_{90} = K_\mathrm{half}\,9^{1/n}, \qquad x_{10} = K_\mathrm{half}\,9^{-1/n}. $$
Chia số thứ nhất cho số thứ hai. Điểm nửa bị triệt tiêu, và $9^{1/n} \times 9^{1/n} = 81^{1/n}$.
:::

Hãy thử. Với $n = 1$, số lần là 81, như ta đã tìm được cho một cái chén. Với $n = 2$, nó là 9, và với $n = 4$, nó là 3. Khi $n$ càng ngày càng lớn, nó tiến tới 1, và đường cong thành một bậc thềm.

::: example ex:f5-06-motor-factor (Số lần tăng của động cơ)
Đường cong của các động cơ trong từng tế bào có $n = 10.3$ [@yuan2013]. Số lần tăng là $81^{1/10.3} = 1.53$. Điều này trả lời câu dự đoán thứ hai ở đầu chương: tín hiệu phải tăng thêm khoảng một nửa.
:::

## Một luỹ thừa như vậy từ đâu ra?

Giả sử có $n$ ligand nhảy lên một thụ thể và rời nó cùng một lúc. Khi đó dòng vào là $k_\mathrm{on} L^n (R_\mathrm{T} - C)$, và các bước của @der:f5-06-level cho @eq:f5-06-hill với $K_\mathrm{half}^n = k_\mathrm{off}/k_\mathrm{on}$.

Nhưng bốn phân tử thì không gặp nhau ở một điểm trong một khoảnh khắc. Thật ra các ligand gắn vào lần lượt, và một ligand đã gắn làm cho ligand kế tiếp gắn dễ hơn. Đó là [[cooperative-binding>|liên kết hợp tác]], và Tập M1 cho thấy nó ở [[haemoglobin>|haemoglobin]]. Protein ấy gắn bốn oxygen, và đường cong của nó kém dốc hơn $n = 4$.

Năm 1910, Archibald Hill đặt ra công thức này cho đường cong ấy của máu. Mục đích là xem một phương trình như vậy có khớp với số liệu không, chứ không phải "gán cho *n* và *K* một ý nghĩa vật lí trực tiếp nào" [@hill1910]. Hàm Hill là một cây thước tốt để đo độ dốc. Nó không phải là bức tranh của một cơ chế. Năm 1981, Albert Goldbeter và Daniel Koshland cho thấy rằng hai enzyme làm việc ngược nhau cũng có thể cho một đường cong dốc, mà không cần liên kết hợp tác nào [@goldbeter1981].

## Trung bình thì thoải hơn các phần của nó

10,3 có phải là số mũ của một động cơ không? Junhua Yuan và Howard Berg xem xét lại chuyện này.

::: evidence ev:f5-06-motor (Một động cơ dốc chừng nào?)
*Câu hỏi.* Mọi động cơ có cùng đường cong với số mũ 10, hay đó là trung bình của những đường cong dốc hơn?

*Phương pháp.* Cái vòng của động cơ nhận thêm và mất đi các bộ phận một cách chậm chạp, và điều này làm điểm nửa của nó di chuyển. Yuan và Berg dùng những tế bào không tự chỉnh được tín hiệu của mình. Họ đổi tín hiệu theo từng bậc bằng một chất mà tế bào cảm nhận được, và đọc từng động cơ trước khi cái vòng của nó kịp thay đổi [@yuan2013].

*Đối chứng.* Họ tách riêng những động cơ có ít và có nhiều protein của vòng.

*Kết quả.* Số mũ của hai nhóm là $16.5 \pm 1.8$ và $20.7 \pm 1.6$, với điểm nửa ở 3,28 và \qty{3.12}{µmol/L}.

*Loại trừ.* Ý cho rằng 10 là độ dốc của một động cơ có vòng cố định. Ở lần đo cũ, các tế bào có những cái vòng lớn nhỏ khác nhau, nên đường cong cũ đã trộn lẫn những động cơ có điểm nửa khác nhau.

*Còn bỏ ngỏ.* Các bộ phận của vòng truyền cho nhau điều mà một bộ phận cảm nhận được bằng cách nào, người ta vẫn đang nghiên cứu.
:::

::: example ex:f5-06-five-motors (Năm đường cong dốc, một trung bình thoải)
Trong một ví dụ với các con số bịa ra, năm động cơ đều có số mũ 20. Điểm nửa của chúng là 2,5; 2,8; 3,1; 3,4 và \qty{3.7}{µmol/L}. Cộng năm hàm Hill lại rồi chia cho năm. Trung bình đi qua 10 phần trăm ở 2,46 và qua 90 phần trăm ở 3,79. Số lần tăng là $3.79/2.46 = 1.54$. Giải $81^{1/n} = 1.54$ bằng logarit: $n = \ln 81/\ln 1.54 = 4.394/0.432 = 10.2$. Năm đường cong với số mũ 20 trông như một đường cong với số mũ 10.
:::

Vậy nếu bạn đo nhiều tế bào trong một ống và được một đường cong thoải, từng tế bào vẫn có thể là một công tắc dứt khoát. Trong Chương 7, Công tắc, hàm Hill trở lại ở bên trong một vòng. Ở đó, một đường cong thoải và một đường cong dốc dẫn tới những số phận khác nhau.

::: check chk:f5-06-hill-half
Một hàm Hill có số mũ 3 và điểm nửa 10. Giá trị của nó tại 10 là bao nhiêu, và tại 20 là bao nhiêu?
:::

::: check chk:f5-06-hill-factor-three
Khi $n = 3$, đầu vào phải tăng bao nhiêu lần để đi từ 10 tới 90 phần trăm? Khi số lần tăng là 5 thì số mũ là bao nhiêu?
:::
