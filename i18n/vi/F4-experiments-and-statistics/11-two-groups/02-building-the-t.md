---
title: Dựng t
source: content/F4-experiments-and-statistics/11-two-groups/02-building-the-t.md
source_hash: a7917ea9
translator: agent:f4-ch11
reviewed_by: ""
---

Tín hiệu là khoảng cách giữa hai trung bình. Viết trung bình của nhóm thứ nhất là $\bar{x}_1$ và của nhóm thứ hai là $\bar{x}_2$, thì tín hiệu là

$$ \bar{x}_1 - \bar{x}_2. $$

Giờ đến nhiễu. Mỗi trung bình có một dao động riêng: nếu bạn chạy lại nghiên cứu với các đơn vị mới, mỗi trung bình sẽ rơi hơi khác một chút, và Chương 8 gọi cỡ điển hình của dao động đó là sai số chuẩn của trung bình. Với một nhóm $n$ đơn vị có độ lệch chuẩn $s$, sai số chuẩn đó là $s / \sqrt{n}$. Khoảng cách là một hiệu của hai trung bình, nên dao động của nó được dựng từ dao động của mỗi cái. Quy tắc từ Chương 7 là với hai đại lượng độc lập thì các phương sai cộng, chứ không phải các độ lệch chuẩn. Phương sai của trung bình thứ nhất là $s_1^2 / n_1$ và của trung bình thứ hai là $s_2^2 / n_2$, nên phương sai của khoảng cách là tổng của chúng, và sai số chuẩn của khoảng cách là căn bậc hai:

$$ \sqrt{\frac{s_1^2}{n_1} + \frac{s_2^2}{n_2}}. $$

Đây là nhiễu: khoảng cách điển hình mà khoảng cách sẽ lạc đi từ lần chạy này sang lần chạy khác của nghiên cứu nếu chỉ có may rủi làm việc. Chú ý rằng nó mang cả hai độ trải, $s_1$ và $s_2$, và cả hai cỡ, $n_1$ và $n_2$. Một độ trải rộng hơn nâng nhiễu lên; một mẫu lớn hơn hạ nó xuống, vì $n$ nằm dưới độ trải. Vậy một nhóm rộng, tản mát vẫn có thể cho một nhiễu nhỏ nếu bạn đo đủ nhiều đơn vị, đó là vì sao cỡ mẫu quan trọng ngang với độ trải.

Thống kê t đặt tín hiệu trên nhiễu:

$$ t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{\dfrac{s_1^2}{n_1} + \dfrac{s_2^2}{n_2}}}. $$

::: definition def:f4-11-t-statistic (Thống kê t)
**Thống kê t** là khoảng cách giữa hai trung bình nhóm chia cho sai số chuẩn của khoảng cách đó. Phần trên là tín hiệu, hiệu mà nghiên cứu đặt ra để đo. Phần dưới là nhiễu, cỡ điển hình của khoảng cách mà tình cờ cho ra. Thống kê là một con số thuần túy không mang đơn vị: nó đếm xem dữ liệu chứa bao nhiêu bề rộng nhiễu của khoảng cách. Một giá trị gần không nói khoảng cách bằng cỡ nhiễu; một giá trị ba hay bốn nói khoảng cách nổi hẳn trên nó.
:::

Các đơn vị triệt tiêu vì tín hiệu và nhiễu đều được đo bằng đơn vị của dữ liệu, milimét trên milimét, gam trên gam, nên t là cùng một con số dù bạn đo bằng gì. Đó là điều cho phép một đường cong phục vụ mọi phép kiểm định t. Nó cũng có nghĩa bạn có thể đọc một t ngay khi liếc một khi đã quen: một t bằng 1 là một khoảng cách bằng cỡ nhiễu của chính nó, chẳng có gì để báo; một t bằng 3 là một khoảng cách gấp ba lần nhiễu của nó, khó đạt tới bằng may rủi.

Dạng ở trên giữ hai độ trải tách rời, mỗi nhóm mang $s$ riêng và $n$ riêng của nó. Đây là dạng Welch, và nó là dạng an toàn để dùng, vì nó không đòi hỏi hai nhóm phải trải theo cùng một kiểu [@welch1947]. Một dạng cũ hơn giả định hai độ trải bằng nhau và gộp chúng thành một độ trải chung trước khi chia. Dạng gộp gọn hơn một chút trên giấy và từng là lựa chọn khả thi duy nhất trước khi có máy tính, nhưng nó đánh lừa khi một nhóm trải rộng hơn hẳn nhóm kia, điều thường gặp trong sinh học khi một phương pháp điều trị hay làm đổi cả độ tản mát lẫn trung bình. Hãy dùng dạng Welch trừ khi bạn có lý do vững để tin hai độ trải khớp nhau. Phép so sánh có lời giải ở @sec:a-worked-comparison dùng nó xuyên suốt.

Dùng dạng nào thì hình hài cũng vẫn như nhau: một khoảng cách ở trên, một nhiễu dựng từ các độ trải và cỡ ở dưới, và một con số thuần túy làm kết quả. Phần sau hỏi phải đọc con số đó trên đường cong nào, và vì sao đường cong tùy thuộc bạn có bao nhiêu dữ liệu.

::: check chk:f4-11-variances-add
Để dựng nhiễu, bạn cộng phương sai của trung bình thứ nhất, $s_1^2 / n_1$, với phương sai của trung bình thứ hai, $s_2^2 / n_2$, rồi lấy căn bậc hai, chứ không cộng hai sai số chuẩn. Vì sao cộng các phương sai mà không cộng các sai số chuẩn?
:::
