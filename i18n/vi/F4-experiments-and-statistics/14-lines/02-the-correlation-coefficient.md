---
title: Hệ số tương quan
source: content/F4-experiments-and-statistics/14-lines/02-the-correlation-coefficient.md
source_hash: 5af7c9f5
translator: agent:f4-ch14
reviewed_by: ""
---

Biểu đồ phân tán cho thấy độ mạnh của một mối liên hệ thẳng, nhưng mắt là quan toà kém về nó và không có hai người đọc nào đồng ý về một từ như chặt. Một con số giải quyết việc đó. Nó không được phụ thuộc vào đơn vị, để một mối liên hệ giữa nhiệt độ và tiếng gáy có thể đặt cạnh một mối liên hệ giữa chiều dài và chiều rộng của lá. Cách bỏ đơn vị là cách của Chương 7: đo mỗi giá trị không theo đơn vị riêng của nó mà theo số độ lệch chuẩn tính từ trung bình của nó.

Lấy một phép đo, ví dụ nhiệt độ. Trừ đi trung bình của nó và chia cho độ lệch chuẩn của nó, và giá trị thành một số thuần: nó nằm trên hay dưới trung bình bao nhiêu độ lệch chuẩn. Làm như vậy với nhịp gáy. Giờ mỗi điểm có hai giá trị chuẩn hoá, mỗi trục một cái, và cả hai không còn đơn vị. Khi hai phép đo cùng tăng, một điểm nằm trên trung bình ở trục này thường nằm trên trung bình ở trục kia, nên hai giá trị chuẩn hoá cùng dấu và tích của chúng là dương. Khi hai phép đo đi ngược nhau, các giá trị chuẩn hoá khác dấu và tích của chúng là âm. Trung bình của các tích này, lấy qua $n$ cá thể, là con số đo mối liên hệ. Cũng như với phương sai, tổng được chia cho $n - 1$ chứ không phải cho $n$.

::: definition def:f4-14-correlation (Hệ số tương quan)
Hệ số **tương quan** $r$ đo các điểm của một biểu đồ phân tán bám một đường thẳng chặt đến đâu. Nó là tích trung bình của các giá trị chuẩn hoá của hai phép đo,
$$ r = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2 \; \sum (y_i - \bar{y})^2}}, $$
trong đó $\bar{x}$ và $\bar{y}$ là trung bình của hai phép đo. Số $n - 1$ của phép lấy trung bình và số $n - 1$ bên trong hai độ lệch chuẩn triệt tiêu nhau, nên không còn số nào trong công thức. Con số này không mang đơn vị, và nó chạy từ $-1$ đến $1$.
:::

Hãy đọc $r$ theo dấu và theo cỡ của nó. Dấu cho biết hướng: $r$ dương cho một đám điểm đi lên, $r$ âm cho một đám điểm đi xuống. Cỡ cho biết độ mạnh. Tại $r = 1$ mọi điểm nằm đúng trên một đường thẳng đi lên, và tại $r = -1$ mọi điểm nằm đúng trên một đường thẳng đi xuống. Tại $r = 0$ đám điểm không có độ nghiêng thẳng nào, nên biết phép đo này không cho bạn điều gì theo kiểu đường thẳng về phép đo kia. Phần lớn dữ liệu thật nằm ở giữa, ví dụ $r = 0.8$ cho một đám đi lên khá chặt hay $r = -0.3$ cho một đám đi xuống lỏng. @fig:f4-14-correlation-strength cho thấy năm đám điểm cùng giá trị của chúng, từ một hàng gọn đi xuống ở $-1$, qua một đám không hình dạng ở $0$, đến một hàng gọn đi lên ở $1$, để bạn có thể ghép một giá trị với một bức tranh.

::: figure fig:f4-14-correlation-strength {fig=f4-14-correlation-strength width=1 alt="Năm biểu đồ phân tán nhỏ xếp thành hàng, mỗi cái có mười điểm và được ghi một giá trị tương quan. Ở trừ một các điểm nằm đúng trên một đường thẳng đi xuống. Ở trừ không phẩy năm chúng đi xuống một cách lỏng lẻo, tản nhiều quanh xu hướng. Ở không chúng làm thành một đám không hình dạng và không nghiêng. Ở không phẩy năm chúng đi lên một cách lỏng lẻo. Ở một chúng nằm đúng trên một đường thẳng đi lên. Độ nghiêng đi từ xuống qua ngang đến lên, và sự tản ít nhất ở hai đầu và nhiều nhất ở giữa."}
Năm đám, mỗi đám mười điểm được đặt ra, dựng sao cho có đúng tương quan ghi bên trên. Hai đám ở hai đầu là các đường thẳng chính xác. Hãy nhìn xem một đám với $r = 0.5$ vẫn còn lỏng đến đâu: độ nghiêng có đó, nhưng phép đo này nói được ít về phép đo kia.
:::

::: example ex:f4-14-work-out-r (Tương quan của dữ liệu dế)
Làm từ năm cặp. Các nhiệt độ có trung bình $\bar{x} = 18$, nên các độ lệch của chúng là $-4, -2, 0, 2, 4$, bình phương lên và cộng lại thành $\sum (x_i - \bar{x})^2 = 40$. Các nhịp gáy có trung bình $\bar{y} = 34$, nên các độ lệch của chúng là $-8, -3, -1, 3, 9$, bình phương lên và cộng lại thành $\sum (y_i - \bar{y})^2 = 164$. Nhân mỗi độ lệch nhiệt độ với độ lệch tiếng gáy của cùng buổi tối cho $32, 6, 0, 6, 36$, cộng lại thành $\sum (x_i - \bar{x})(y_i - \bar{y}) = 80$. Vậy tương quan là $r = 80 / \sqrt{40 \times 164} = 0.99$. Giá trị này gần $1$, nói rằng các điểm nằm gần như trên một đường thẳng đi lên duy nhất, như đồ thị đã cho thấy.
:::

Một $r$ bằng 0,99 nằm gần đỉnh của phạm vi, nên nhịp gáy tăng theo nhiệt độ gần như không tản. Hãy để ý điều $r$ không mang theo. Nó không có đơn vị, nên nó không nói có thêm bao nhiêu tiếng gáy cho mỗi độ; đó là độ dốc của mục sau. Nó chỉ nói các điểm bám một đường thẳng chặt đến đâu, không nói đường đó dốc bao nhiêu. Một đường thoải và một đường dốc đều có thể có $r = 1$, miễn là các điểm nằm trên chúng mà không tản. Tương quan đo độ chặt của mối liên hệ, và đường thẳng đo độ lớn của nó.

::: check chk:f4-14-read-r
Ba nghiên cứu báo các tương quan $r = 0.05$, $r = -0.8$ và $r = 0.9$. Với mỗi cái, hãy nói trong một câu nó cho bạn biết gì về hướng và độ mạnh của mối liên hệ thẳng giữa hai phép đo.
:::

Một cái bẫy nấp trong $r$. Một giá trị gần $0$ loại bỏ một mối liên hệ thẳng, nhưng không loại bỏ mọi mối liên hệ. Các điểm nằm trên một đường cong gọn, lên rồi xuống, có thể cho $r$ gần $0$ trong khi hai phép đo đi cùng nhau sát hết mức. Tương quan chỉ thấy phần thẳng của một mối liên hệ, và đó là lí do biểu đồ phân tán đến trước: một $r$ nhỏ nghĩa là không có đường thẳng, không phải không có liên hệ, và đồ thị phân biệt hai điều đó.
