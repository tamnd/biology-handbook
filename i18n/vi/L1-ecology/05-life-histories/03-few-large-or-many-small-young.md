---
title: Ít con lớn hay nhiều con nhỏ
source: content/L1-ecology/05-life-histories/03-few-large-or-many-small-young.md
source_hash: "e201f478"
translator: agent:l1-ch05
reviewed_by: ""
---

Tháng Tư, một con cá chó cái (*Esox lucius*) bơi vào bãi cỏ ngập nước bên bờ biển Baltic. Con cá nằm nghiêng, và trứng của nó dính vào thân cỏ. Mỗi quả trứng là một hạt tròn nhỏ màu vàng. Sẽ không ai canh chúng. Một số cá chó ở cùng bờ biển đẻ trứng nặng gấp đôi trứng của những con khác [@leggieri2026].

Giả sử một con cá có một lượng thức ăn cố định để bỏ vào trứng. Nó có thể làm nhiều trứng nhỏ hoặc ít trứng lớn hơn. Cách nào tốt hơn? Một con non nhỏ vào đời với ít thức ăn dự trữ, và phần lớn con nhỏ chết. Nhưng chúng đông hơn.

## Trước hết là một bảng

Hãy lấy một ví dụ với số bịa ra. Một con cá có 1 000 đơn vị năng lượng cho trứng. Con non 5 đơn vị không bao giờ sống. Trên 8 đơn vị, xác suất sống tăng lên, lúc đầu nhanh rồi chậm dần.

| Đơn vị cho một con non | Số con non | Xác suất sống | Số con sống |
| --- | --- | --- | --- |
| 5 | 200 | 0 | 0 |
| 10 | 100 | 0,09 | 9 |
| 15 | 66,7 | 0,25 | 16,7 |
| 20 | 50 | 0,36 | 18 |
| 25 | 40 | 0,44 | 17,6 |
| 30 | 33,3 | 0,49 | 16,3 |

Hãy thử lại hàng 20 đơn vị: $1000/20 = 50$ con non, và $50 \times 0.36 = 18$ con sống. Hàng tốt nhất không phải hàng đầu cũng không phải hàng cuối. Với con non nhỏ nhất, bạn mất gần hết. Với con non lớn, bạn có quá ít con, và mỗi đơn vị thêm vào làm xác suất sống tăng ngày càng ít.

## Cùng điều ấy trên đồ thị

Christopher Smith và Stephen Fretwell vẽ điều này năm 1974 [@smith1974]. Hãy viết $E$ cho năng lượng mà bố mẹ có để dành cho con, $s$ cho năng lượng trong một con non, và $p$ cho xác suất một con non cỡ này sống sót. Khi đó số con sống là

$$ \frac{E}{s}\,p = E \times \frac{p}{s}. $$

Năng lượng $E$ là cố định. Vậy cỡ tốt nhất là cỡ có tỉ số của $p$ với $s$ lớn nhất, tức là xác suất sống tính cho mỗi đơn vị năng lượng. Trên đồ thị của $p$ theo $s$, như ở @fig:l1-05-egg-size, tỉ số này là độ dốc của đường thẳng đi từ gốc toạ độ đến một điểm của đường cong.

::: figure fig:l1-05-egg-size {fig=l1-05-egg-size width=1 alt="Hai hình theo năng lượng trong một con non, từ 0 đến 40 đơn vị. Hình a: đường cong của xác suất sống bằng không cho đến 8 đơn vị, rồi đi lên và cong dần về phía 0,6. Một đường đứt nét từ gốc toạ độ chạm vào nó ở gần 20 đơn vị. Hình b: số con sống từ 1 000 đơn vị đi lên từ không ở 8 đơn vị đến đỉnh là 18 ở 20 đơn vị, rồi giảm chậm xuống khoảng 14 ở 40 đơn vị."}
Cỡ tốt nhất của một con non, trong một ví dụ với số bịa ra. (a) Hãy xoay một đường thẳng quanh gốc toạ độ và hạ nó xuống cho đến khi chạm đường cong. Điểm chạm có xác suất sống lớn nhất cho mỗi đơn vị. (b) Số con sống có đỉnh ở cùng cỡ ấy. Đỉnh này phẳng: những cỡ ở gần cỡ tốt nhất cũng tốt gần bằng.
:::

Hãy đặt một cây thước lên hình (a), một đầu ở gốc toạ độ, và xoay nó xuống từ phương thẳng đứng cho đến khi nó chạm đường cong lần đầu. Toàn bộ mô hình là như vậy.

Mô hình nói hai điều mà bạn có thể kiểm tra. Điều thứ nhất là một trường hợp giới hạn. Nếu đường cong là một đường thẳng đi từ gốc toạ độ, mỗi đơn vị đem lại cùng một xác suất dù nó vào đâu, và cỡ con không quan trọng. Điều thứ hai gây bất ngờ: cỡ tốt nhất không phụ thuộc vào $E$. Một con cá lớn có 2 000 đơn vị nên có số trứng gấp đôi với cùng cỡ: $2000/20 = 100$ con non, trong đó 36 con sống.

Mô hình giả định rằng một con non ở một cỡ cho trước có cùng xác suất sống, dù mẹ nó là ai và dù bao nhiêu anh chị em nằm bên cạnh. Nó không nói gì về mùa xuân ấm hay lạnh, hay về những bố mẹ nuôi con. Nếu mẹ lớn hơn có trứng lớn hơn, một giả định của nó không còn đúng.

::: evidence ev:l1-05-pike-eggs (Trứng lớn hơn có luôn tốt hơn không?)
*Câu hỏi.* Trứng cá chó lớn hơn có sống tốt hơn không, và điều này có đúng trong nước ấm như trong nước lạnh không?

*Phương pháp.* Leggieri và các cộng sự lấy trứng của cá chó ở biển Baltic. Họ chia trứng của mỗi gia đình trong 75 gia đình vào nước ở 6,4, 10,1, 13,6 và 17,6 °C. Trứng có khối lượng khô từ 1,5 đến 3,2 mg [@leggieri2026].

*Đối chứng.* Mỗi gia đình có mặt ở mỗi nhiệt độ, nên khác biệt giữa các nhiệt độ không thể do các con mẹ khác nhau. Các nhà nghiên cứu không thay đổi cỡ trứng. Họ so các gia đình vốn có trứng lớn hay nhỏ.

*Kết quả.* Ở 6,4 °C trứng lớn hơn sống tốt hơn. Lợi thế nhỏ đi ở mỗi bậc nhiệt độ cao hơn, và ở 17,6 °C nó mất hẳn. Độ dốc của tác dụng là 1,10, 0,74, 0,37 và 0,01, với sai số chuẩn khoảng 0,4 đến 0,5.

*Loại trừ.* Kết quả loại trừ việc có một đường cong duy nhất của xác suất theo cỡ cho mọi điều kiện. Đường cong phụ thuộc vào nước, nên cỡ tốt nhất cũng vậy.

*Còn bỏ ngỏ.* Đây là một quần thể, trong phòng thí nghiệm, và chỉ ở lúc bắt đầu cuộc đời. Những con mẹ có trứng lớn cũng có thể khác ở những điều khác.
:::

Một nhóm đã thay đổi cỡ trứng ngay trong một con suối. Einum và Fleming làm điều đó ở một quần thể cá hồi Đại Tây Dương hoang dã. Theo phần tóm tắt của bài báo, cỡ vừa cho con mẹ nhiều con sống sót nhất, và cỡ tốt nhất gần với cỡ trung bình của quần thể [@einum2000]. Con non thì sống tốt hơn với trứng lớn hơn thế. Điều tốt nhất cho một con non và điều tốt nhất cho mẹ nó không nhất thiết trùng nhau. Tập D4 gặp lại xung đột này ở nhau thai ([[parent-offspring-conflict>|xung đột giữa bố mẹ và con]]).

::: check chk:l1-05-flat-top
Trong bảng, con cá mất bao nhiêu con sống nếu con non của nó có 15 đơn vị, hoặc 25, thay vì 20? Điều này nói gì về việc cỡ trứng trong tự nhiên có thể dao động bao nhiêu mà không hại mấy?
:::

::: check chk:l1-05-cold-spring
Trong một mùa xuân lạnh, xác suất sống của con non nhỏ giảm, còn của con non lớn giữ nguyên. Cỡ tốt nhất dịch về phía nào? Hãy dùng cây thước trên hình (a) của @fig:l1-05-egg-size.
:::
