---
title: Hai trạng thái ổn định của một công tắc
source: content/F5-mathematical-models-in-biology/07-switches/03-two-stable-states-of-a-switch.md
source_hash: "3aaf57fa"
translator: agent:f5-ch07
reviewed_by: ""
---

Hãy hình dung một vi khuẩn có một protein mà ta quan tâm. Protein ấy giúp tạo ra thêm chính nó. Các bản sao cũng mất đi, vì tế bào lớn lên và chia chúng cho các tế bào con. Khi nào một tế bào như thế đầy, khi nào nó rỗng, và nó có thể ở lưng chừng không?

Ta lấy vòng ngắn nhất, một ô với một mũi tên quay về chính nó, để bạn tính được bằng tay. Mọi con số của nó là số tự đặt.

## Tạo ra và mất đi, tính bằng tay

Hai quy tắc xác định mô hình. *Tạo ra:* protein phải có từng cặp thì mới giúp được, nên ít bản sao giúp ít và nhiều bản sao giúp nhiều, cho tới một mức trần. Chương 6, Liên kết và enzyme, cho một đáp ứng như thế dạng của [[hill-function|hàm Hill]], với số mũ $n = 2$ cho các cặp. Mức trần là 125 bản sao mỗi giờ, và nửa mức trần đạt được ở 100 bản sao. *Mất đi:* mỗi giờ mất một nửa số bản sao, hiểu là tốc độ cho mỗi bản sao.

Hãy che ba cột cuối, tự tính vài hàng, rồi đọc cột cuối từ trên xuống dưới.

| Số bản sao $x$ | Tạo ra trong một giờ | Mất đi trong một giờ | Thay đổi |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 25 | 7,4 | 12,5 | giảm |
| 50 | 25 | 25 | 0 |
| 75 | 45 | 37,5 | tăng |
| 100 | 62,5 | 50 | tăng |
| 150 | 86,5 | 75 | tăng |
| 200 | 100 | 100 | 0 |
| 250 | 107,8 | 125 | giảm |

Với hàng 75: lượng tạo ra là $125 \times 75^2/(100^2 + 75^2) = 125 \times 0.36 = 45$, và lượng mất đi là $0.5 \times 75 = 37.5$.

Ba hàng có số không. Tế bào rỗng vẫn rỗng, vì không có gì ở đó để giúp. Tế bào có 200 bản sao tạo ra 100 và mất 100 trong mỗi giờ. Tế bào có 50 bản sao cũng đứng yên, nhưng hãy nhìn hai bên nó. Với 25 bản sao, con số giảm, rời xa 50. Với 75 nó tăng, cũng rời xa 50. Hai trạng thái ở hai đầu kéo vào, còn trạng thái ở giữa đẩy ra. @fig:f5-07-three-crossings vẽ bảng này thành hai đường cong.

::: figure fig:f5-07-three-crossings {fig=f5-07-three-crossings width=0.95 alt="Đồ thị bản sao mỗi giờ theo số bản sao trong tế bào từ 0 đến 280. Lượng mất đi là một đường thẳng đứt nét đi từ gốc. Lượng tạo ra là một đường cong nét liền hình chữ S. Hai đường gặp nhau ở các điểm tô đầy tại 0 và 200 và ở một điểm để trống tại 50. Một đường nằm dưới đồ thị có cùng các điểm ấy, với những mũi tên dẫn ra xa 50 và dẫn về 0 và 200."}
Lượng tạo ra (nét liền) và lượng mất đi (đứt nét) trong mô hình, với số tự đặt. Ở chỗ lượng tạo ra nằm trên lượng mất đi, số bản sao tăng. Đường bên dưới là đường pha của Chương 5: vòng tròn tô đầy là trạng thái ổn định, và vòng tròn để trống là trạng thái không ổn định.
:::

::: definition def:f5-07-bistability (Tính lưỡng ổn) {lean="none: a definition in words; no formal statement is made"}
**Tính lưỡng ổn** là tính chất của một hệ có hai trạng thái dừng ổn định trong cùng một điều kiện. Giữa hai trạng thái có một ranh giới, và hệ bắt đầu ở phía nào của ranh giới thì sẽ kết thúc ở phía ấy.
:::

Ranh giới cũng là một [[fixed-point|điểm dừng]], nhưng không ổn định: chỉ một cú đẩy rất nhẹ là tế bào rời nó. Đó chính là chiếc bình của @sec:a-flask-that-says-half: vi khuẩn đầy, vi khuẩn rỗng, và gần như không có con nào ở giữa.

## Phương trình

::: model mod:f5-07-self-switch (Một protein giúp tạo ra chính nó) {lean="none: the assumptions are about living cells; the mathematics is in the derivation below"}
*Giả thiết.* Một con số, số bản sao $x$, mô tả tế bào. Mọi bản sao mất đi ở cùng tốc độ $g$. Protein làm việc theo cặp, và tác động lên việc tạo ra là tức thì. Tín hiệu thêm lượng tạo ra $s$, không phụ thuộc $x$. Các con số đủ lớn để coi $x$ thay đổi trơn.

*Phương trình.*
$$ \frac{dx}{dt} = s + \frac{k\,x^2}{K_\mathrm{half}^2 + x^2} - g\,x. $$ {#eq:f5-07-switch}
Nói bằng lời: thay đổi là *lượng do tín hiệu tạo ra, cộng lượng protein tự tạo ra cho mình, trừ lượng mất đi*. Ở đây $k$ là mức trần của phần tạo ra thứ hai, tính bằng bản sao mỗi giờ, và $K_\mathrm{half}$ là số bản sao mà tại đó nó đạt một nửa của $k$.

*Khi nào sai.* Khi việc tạo ra đáp ứng với độ trễ dài, và khi tế bào có ít bản sao tới mức sự ngẫu nhiên quyết định (Chương 12, Những con số nhỏ).
:::

Mỗi số hạng đếm bản sao mỗi giờ, nên các đơn vị khớp nhau. Khi $x$ nhỏ, bình phương làm số hạng thứ hai rất bé, và còn lại phương trình cũ $dx/dt = s - g\,x$.

Bây giờ hãy tìm các trạng thái dừng mà không cần bảng, khi tín hiệu đã mất, $s = 0$.

::: derivation der:f5-07-three-rests (Ba trạng thái dừng khi không có tín hiệu) {lean="none: a quadratic equation, solved in full in the text"}
*Bước 1. Cho thay đổi bằng không.* Lượng tạo ra phải bằng lượng mất đi:
$$ \frac{k\,x^2}{K_\mathrm{half}^2 + x^2} = g\,x. $$

*Bước 2. Tách trạng thái $x = 0$ ra.* Nó là nghiệm của phương trình, vì cả hai vế đều bằng không. Với mọi trạng thái khác ta được chia cho $x$:
$$ \frac{k\,x}{K_\mathrm{half}^2 + x^2} = g. $$

*Bước 3. Đo bằng điểm nửa.* Đặt $u = x/K_\mathrm{half}$, một số không có đơn vị. Thay $x = u\,K_\mathrm{half}$ vào, giản ước một $K_\mathrm{half}$, rồi chia cho $g$:
$$ \frac{q\,u}{1 + u^2} = 1, \qquad q = \frac{k}{g\,K_\mathrm{half}}. $$

*Bước 4. Giải.* Nhân với $1 + u^2$ và chuyển tất cả về một vế: $u^2 - q\,u + 1 = 0$. Vậy
$$ u = \frac{q \pm \sqrt{q^2 - 4}}{2}. $$ {#eq:f5-07-quadratic}

*Bước 5. Đọc kết quả.* Nếu $q > 2$, có hai nghiệm khác nhau, đều lớn hơn không, và cùng với $x = 0$ tế bào có ba trạng thái dừng. Nếu $q = 2$, hai nghiệm gặp nhau ở $u = 1$. Nếu $q < 2$, căn của một số âm xuất hiện, nên $x = 0$ là trạng thái dừng duy nhất.
:::

Con số $q$ có ý nghĩa. Tích $g\,K_\mathrm{half}$ là lượng tế bào mất mỗi giờ khi ở điểm nửa. Vậy $q$ so mức trần của việc tạo ra với lượng mất ấy. *Trí nhớ cần $q$ lớn hơn 2: ở điểm nửa, lượng tạo ra, tức $k/2$, phải lớn hơn lượng mất đi.* Tốc độ sinh trưởng có vai trò ở đây. Tế bào lớn nhanh hơn có $g$ lớn hơn và $q$ nhỏ hơn, và vì thế nó có thể mất trí nhớ.

::: example ex:f5-07-rests (Các con số của bảng)
Với $k = \qty{125}{1/h}$, $g = \qty{0.5}{1/h}$ và $K_\mathrm{half} = 100$ bản sao,
$$ q = \frac{k}{g\,K_\mathrm{half}} = \frac{125}{0.5 \times 100} = 2.5. $$
Khi đó $q^2 - 4 = 2.25$, và căn của nó là 1,5. Hai giá trị của $u$ là $(2.5 - 1.5)/2 = 0.5$ và $(2.5 + 1.5)/2 = 2$. Đó là 50 và 200 bản sao, như trong bảng.

*Một giới hạn để kiểm tra.* Tích của hai nghiệm là 1. Khi ranh giới hạ xuống, trạng thái bật tăng lên theo cùng một hệ số.
:::

## Vì sao cần các cặp

Một vòng dương tính đã đủ chưa? Hãy thử cũng tế bào ấy với từng bản sao đơn lẻ giúp việc, số mũ $n = 1$. Lượng tạo ra là $125\,x/(100 + x)$, dốc nhất ngay ở đầu.

| Số bản sao $x$ | Tạo ra trong một giờ | Mất đi trong một giờ | Thay đổi |
| --- | --- | --- | --- |
| 1 | 1,2 | 0,5 | tăng |
| 50 | 41,7 | 25 | tăng |
| 150 | 75 | 75 | 0 |
| 200 | 83,3 | 100 | giảm |

Chỉ một bản sao đã đủ đưa tế bào này lên 150. Vòng này dương tính mà không có trí nhớ nào dùng được. Muốn có trí nhớ, lượng mất đi phải thắng lượng tạo ra ở những con số thấp và thua ở những con số cao hơn. Vậy lượng tạo ra phải bắt đầu bằng phẳng rồi mới cong lên, như chữ S. Các cặp protein làm được điều này, và những dạng [[cooperative-binding>|liên kết hợp tác]] khác cũng vậy. *Một công tắc cần một vòng dương tính, và vòng ấy phải có chỗ cong.*

## Một tín hiệu đến rồi đi

Bây giờ là câu hỏi của chương. Tế bào rỗng. Một tín hiệu tạo ra 30 bản sao mỗi giờ trong vài giờ rồi ngừng. Các con số dưới đây lấy từ @eq:f5-07-switch, giải theo từng bước nhỏ bằng một chương trình máy tính ngắn của tác giả.

| Độ dài của tín hiệu | Số bản sao khi tín hiệu hết | Số bản sao 5 giờ sau | Cuối cùng |
| --- | --- | --- | --- |
| 1 h | 26 | 5 | 0 |
| 1,5 h | 39 | 17 | 0 |
| 2 h | 53 | 66 | 200 |
| 4 h | 133 | 180 | 200 |

Với cột cuối, bạn không cần chương trình. Tế bào đã vượt 50 bản sao trước khi tín hiệu ngừng chưa? Nếu rồi, vòng đưa nó đi tiếp. Nếu chưa, lượng mất đi thắng. @fig:f5-07-pulse vẽ bốn tế bào.

::: figure fig:f5-07-pulse {fig=f5-07-pulse width=0.95 alt="Số bản sao trong tế bào theo giờ, từ 0 đến 20. Bốn đường cong cùng đi lên từ không và tách ra khi tín hiệu của chúng hết, sau 1, 1,5, 2 và 4 giờ. Một mức kẻ chấm đánh dấu ranh giới ở 50 bản sao. Hai đường đầu ở dưới mức ấy và rơi về không. Hai đường kia vượt qua nó và đi lên 200."}
Cùng một tín hiệu trong 1, 1,5, 2 và 4 giờ, trong mô hình với số tự đặt. Vòng tròn nhỏ đánh dấu lúc hết tín hiệu. Tế bào nhận 2 giờ chỉ ở hơi trên ranh giới, nên nó cần nhiều giờ để đi lên.
:::

Vậy dự đoán thứ nhất của bạn có câu trả lời: nửa giờ quyết định giữa không có gì và có tất cả. Tế bào nhận hai giờ thì bật mãi trong mô hình này, trong khi mỗi bản sao của nó được thay nhiều lần. Trí nhớ nằm ở sự cân bằng: 200 bản sao tạo ra 100 bản sao mới mỗi giờ, và 100 bản sao mới mỗi giờ giữ được 200.

::: check chk:f5-07-half-ceiling
Một thay đổi trong gene hạ mức trần từ 125 xuống 90 bản sao mỗi giờ, với cùng $g$ và $K_\mathrm{half}$. Tế bào còn trí nhớ không? Những tế bào đang bật sẽ ra sao?
:::

::: check chk:f5-07-read-the-crossings
Trong @fig:f5-07-three-crossings, hãy làm đường mất đi dốc hơn bằng cách xoay nó quanh gốc. Hãy nói điều gì xảy ra với giao điểm ở 50 và giao điểm ở 200.
:::
