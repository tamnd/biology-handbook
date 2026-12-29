---
title: Ba gene thành vòng
source: content/F5-mathematical-models-in-biology/08-rhythms/05-three-genes-in-a-ring.md
source_hash: "9988b602"
translator: agent:f5-ch08
reviewed_by: ""
---

Năm 2000 Michael Elowitz và Stanislas Leibler báo cáo về những tế bào của vi khuẩn đường ruột *Escherichia coli* sáng lên rồi tối đi, hết lần này đến lần khác, trong nhiều giờ [@elowitz2000]. Không có ánh sáng hay thức ăn nào báo giờ cho chúng. Chu kì dài hơn thời gian để một tế bào như thế phân chia, nên trạng thái của nhịp đi từ tế bào mẹ sang các tế bào con.

Họ đã đưa vào tế bào một vòng nhỏ gồm ba gene tự chọn. Không gene nào trong ba gene ấy thuộc về một đồng hồ tự nhiên. Một gene đến từ công tắc của đường sữa, một từ gene kháng thuốc, và một từ một virus của vi khuẩn. Thứ được ghép lại ấy mang tên repressilator.

## Một vòng những cái phanh

Mỗi gene trong ba gene tạo ra một protein ức chế. Đó là protein đậu xuống bên cạnh một gene và làm dừng việc đọc gene ấy. Protein thứ nhất làm dừng gene thứ hai, protein thứ hai làm dừng gene thứ ba, và protein thứ ba làm dừng gene thứ nhất. Hãy lấy ngón tay đi một vòng quanh @fig:f5-08-gene-ring.

Protein 1 nhiều, nên gene 2 bị dừng, và protein 2 hiếm dần vì nó bị pha loãng và phân huỷ. Bây giờ không còn gì làm dừng gene 3, và protein 3 đầy dần trong tế bào. Nó làm dừng gene 1, và protein 1 hiếm dần. Vậy protein 1 đã tự gây ra sự sụt giảm của mình, đi vòng qua hai protein kia. Đó là cái phanh tự hãm mình. Và nó đến trễ, vì mỗi bước phải chờ một protein tích lại hoặc mất đi.

::: figure fig:f5-08-gene-ring {fig=f5-08-gene-ring width=1 alt="Bên trái là ba ô, protein 1, protein 2 và protein 3, xếp thành vòng. Từ mỗi ô một mũi tên đứt nét có dấu trừ dẫn sang ô kế tiếp. Bên phải ba sóng cùng dạng nối nhau, với các đỉnh theo thứ tự 1, 3, 2, giữa khoảng 0,5 và 13, trong 20 tuổi thọ."}
Trái: mỗi protein ức chế làm dừng protein kế tiếp. Phải: ba lượng protein, tính từ @eq:f5-08-ring với $n = 3$ và $\alpha = 20$, lấy đơn vị là lượng làm việc tạo ra giảm một nửa. Thời gian tính bằng tuổi thọ trung bình của một protein ức chế.
:::

Hãy đặt vào vòng hai cái phanh thay vì ba. Khi đó 1 làm dừng 2, và 2 không còn làm dừng 1. Protein 1 đã tự giúp mình. Vòng ấy không phải đồng hồ mà là một công tắc có hai trạng thái, và Chương 7, Công tắc, kể chuyện của nó. Hãy đếm số phanh: số lẻ quanh vòng cho cái phanh tự hãm mình, số chẵn cho cú đẩy có lợi cho chính mình.

## Các con số của vòng

::: model mod:f5-08-ring (Ba protein ức chế xếp thành vòng) {lean="none: a set of assumptions about genes in a cell, written as equations"}
*Giả định.* Ba gene và ba protein cư xử như nhau. Các lượng là những con số trơn. Việc tạo ra mỗi protein đi theo một [[hill-function|hàm Hill]] giảm của protein ức chế đứng trước nó, với độ dốc $n$. Mỗi protein mất đi với tốc độ $g$ cho mỗi phân tử. RNA thông tin bị bỏ qua.

*Các phương trình.*
$$ \frac{dp_1}{dt} = g \left( \frac{\alpha}{1 + p_3^{\,n}} - p_1 \right), \quad \frac{dp_2}{dt} = g \left( \frac{\alpha}{1 + p_1^{\,n}} - p_2 \right), \quad \frac{dp_3}{dt} = g \left( \frac{\alpha}{1 + p_2^{\,n}} - p_3 \right). $$ {#eq:f5-08-ring}

*Mô hình hỏng ở đâu.* Một tế bào có ít phân tử của mỗi loại, nên ngẫu nhiên có vai trò, mà mô hình thì không có nó.
:::

Một đơn vị của $p$ là lượng làm việc tạo ra protein kế tiếp giảm một nửa. Chữ $\alpha$ (alpha) là lượng mà một gene giữ được nếu không có phanh nào. Trong các phương trình này không có độ trễ $\tau$. Chính ba bước tạo ra độ trễ.

Cân bằng nằm ở đâu? Khi cả ba như nhau, $p^* (1 + p^{*n}) = \alpha$. Với $n = 3$ và $\alpha = 20$, hãy thử vài giá trị: $2 \times 9 = 18$ thì nhỏ quá, còn $2.1 \times 10.26 = 21.5$ thì lớn quá. Thử thêm vài lần nữa thì được $p^* = 2.06$.

::: derivation der:f5-08-ring (Khi nào vòng dao động) {lean="none: only small gaps are followed, which is a step of modelling and not of proof"}
Hãy theo dõi các độ lệch nhỏ $x_1$, $x_2$, $x_3$ so với cân bằng. Nếu protein 3 cao hơn cân bằng $x_3$, gene 1 tạo ra ít đi $s\, x_3$. Ở đây $s$ là độ dốc của phản ứng ở trạng thái nghỉ. Vậy
$$ \frac{dx_1}{dt} = -g \left( x_1 + s\, x_3 \right), $$
và hai độ lệch kia cũng thế, đi quanh vòng. Từ đường cong Hill ta tìm được
$$ s = n\, \frac{p^{*n}}{1 + p^{*n}}. $$

Vì ba protein giống nhau, hãy tìm một dao động mà các sóng cách nhau một phần ba vòng. Hình cho thấy thứ tự: protein 3 có đỉnh sau protein 1 một phần ba vòng. Lấy cả ba có độ lớn $A$, với $x_1 = A \cos \omega t$ và $x_3 = A \cos(\omega t - \frac{2\pi}{3})$.

Vì $\cos \frac{2\pi}{3} = -\frac{1}{2}$ và $\sin \frac{2\pi}{3} = \frac{\sqrt{3}}{2}$, cú đẩy của protein 3 lên protein 1 là
$$ -g s\, x_3 = g s A \left( \tfrac{1}{2} \cos \omega t - \tfrac{\sqrt{3}}{2} \sin \omega t \right). $$

Phần đầu đi cùng nhịp với $x_1$ và nuôi nó với tốc độ $\frac{gs}{2}$. Sự mất đi lấy bớt $g$. Vậy độ lớn $A$ tăng với tốc độ
$$ g \left( \frac{s}{2} - 1 \right). $$ {#eq:f5-08-ring-growth}
Phần sau làm sóng quay, với $\omega = \frac{\sqrt{3}}{2}\, g s$. Dao động lớn lên nếu $s > 2$.
:::

Kết quả này có ý nghĩa rõ ràng. Một lần sụt của protein 1 phải đi quanh vòng và trở về lớn hơn lúc ra đi. Nếu phản ứng của một gene quá thoải, mỗi bước làm dao động yếu đi, và nó tắt. Vì $s$ luôn nhỏ hơn $n$, một đường cong Hill với $n = 2$ hoặc nhỏ hơn không cho nhịp nào trong mô hình này, dù các gene được đọc mạnh đến đâu. Cần có một cái phanh dốc, nên protein ức chế nào làm việc theo nhóm thì có ích.

::: example ex:f5-08-ring-period (Các con số của một vòng)
Với $n = 3$ và $p^* = 2.06$, trước hết $p^{*3} = 2.06 \times 2.06 \times 2.06 = 8.74$. Rồi
$$ s = \frac{3 \times 8.74}{9.74} = 2.69, $$
lớn hơn 2, nên vòng dao động. Ở ranh giới, độ dốc là 2 và $\omega = \sqrt{3}\, g$. Chu kì ở đó là $2\pi/(1.732\, g) = 3.63/g$, chưa tới bốn tuổi thọ trung bình. Dao động đã lớn thì chậm hơn: chu kì tính được trong @fig:f5-08-gene-ring là 6,5 tuổi thọ.
:::

Chu kì do tuổi thọ của các protein ấn định. Nếu một protein bền và chỉ mất đi khi tế bào lớn lên và phân chia, một tuổi thọ trung bình là 1,44 thế hệ, và chu kì tính được là 9,4 thế hệ. Với những tế bào phân chia mỗi giờ một lần, đó là độ dài một ngày làm việc.

## Những gì thấy được trong tế bào

::: evidence ev:f5-08-ring-cells (Một vòng ba cái phanh có đủ không?)
*Câu hỏi.* Ba gene không thuộc đồng hồ nào có tạo được một nhịp không, và điều gì làm nhịp ấy kém?

*Phương pháp.* Một protein phát sáng khi được chiếu sáng được gắn với một gene của vòng, và từng tế bào được theo dõi dưới kính hiển vi. Laurent Potvin-Trottier và cộng sự giữ tế bào trong những rãnh hẹp và theo chúng qua nhiều thế hệ [@potvintrottier2016].

*Đối chứng.* Cùng một vòng được so với các vòng đã thay đổi: có và không có sự phân huỷ nhanh của các protein, và với protein phát sáng đặt ở chỗ khác.

*Kết quả.* Trong công trình đầu, chu kì là 160 phút, thêm bớt 40 phút [@fernandeznino2017], và chỉ thấy khoảng 40 phần trăm số tế bào dao động [@vandervlist2025]. Trong công trình sau, mọi tế bào đều dao động. Khi không có sự phân huỷ nhanh, chu kì là khoảng mười thế hệ. Ở vòng tốt nhất nó là khoảng 14 thế hệ, và các chu kì riêng lẻ tản ra 14 phần trăm.

*Loại trừ.* Ý cho rằng một nhịp phải có những gene đã được gọt giũa để làm đồng hồ.

*Còn bỏ ngỏ.* Các vòng này chạy trong một loài, ở phòng thí nghiệm. Từ đó không suy ra được rằng đồng hồ tự nhiên làm việc theo cùng một cách.
:::

Những vòng tốt nhất đều đến mức cả một bình tế bào, chỉnh giờ một lần, cứ thế đi cùng bước mà không có tín hiệu nào giữa các tế bào. Một khuẩn lạc trên đĩa mọc ra những vòng sáng tối, như một thân cây [@potvintrottier2016]. Phần tản ra còn lại đến từ ngẫu nhiên khi số phân tử nhỏ, và Chương 12, Những con số nhỏ, bàn tiếp chuyện đó.

Mô hình nói khoảng chín thế hệ, và những tế bào không phân huỷ nhanh nói mười. Hãy cẩn thận với điều này. Giá trị $\alpha = 20$ được chọn cho hình vẽ, còn $\alpha = 100$ thì cho 14,7 thế hệ. Mô hình đáng tin nhờ phát biểu kia của nó: phản ứng quá thoải thì không có nhịp.

::: check chk:f5-08-count-the-brakes
Một vòng có năm protein ức chế, mỗi protein làm dừng protein kế tiếp. Một protein trong đó tác động lên chính mình như cái phanh hay như cú đẩy? Còn với bốn protein thì sao?
:::

::: check chk:f5-08-longer-life
Trong một vòng của mô hình, các protein được làm cho bền gấp đôi, còn $\alpha$ và $n$ giữ nguyên. Chu kì thay đổi ra sao, và vì sao?
:::
