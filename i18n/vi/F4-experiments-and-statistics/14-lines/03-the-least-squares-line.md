---
title: Đường bình phương tối thiểu
source: content/F4-experiments-and-statistics/14-lines/03-the-least-squares-line.md
source_hash: d69f6036
translator: agent:f4-ch14
reviewed_by: ""
---

Tương quan nói các điểm của con dế nằm gần như trên một đường thẳng, nhưng nó không cho bạn đường thẳng đó. Vì thế bạn cần đường thẳng duy nhất chạy sát đám điểm nhất, để có thể đọc một nhịp gáy từ một nhiệt độ và nói nhịp gáy thay đổi bao nhiêu cho mỗi độ. Nhiều đường thẳng đi qua gần các điểm. Bạn muốn đường tốt nhất, và từ tốt nhất cần một nghĩa giản dị trước khi bạn tìm được nó.

Cố định một đường thẳng và đọc ra, cho mỗi nhiệt độ bạn đã đo, nhịp gáy mà đường đó dự đoán. Khoảng chênh giữa nhịp gáy bạn đếm được và nhịp gáy đường thẳng dự đoán là sai số mà đường thẳng mắc phải tại điểm đó, đo theo chiều lên xuống, tức khoảng cách thẳng đứng từ điểm đến đường. Một đường nằm sát đám điểm tạo ra các khoảng chênh nhỏ; một đường nằm xa tạo ra các khoảng chênh lớn. Để cân một đường thẳng bằng các khoảng chênh của nó, hãy bình phương mỗi khoảng chênh, để các khoảng chênh trên và dưới đường đều được tính là dương và một khoảng chênh lớn được tính nặng hơn nhiều so với một khoảng chênh nhỏ, rồi cộng các bình phương. Đường tốt nhất là đường có các khoảng chênh bình phương cộng lại nhỏ nhất.

::: definition def:f4-14-least-squares (Đường bình phương tối thiểu)
Phương pháp **bình phương tối thiểu** khớp một đường thẳng với một đám điểm bằng cách chọn đường có tổng các khoảng chênh dọc bình phương tính từ các điểm nhỏ nhất có thể. Giá trị khớp $\hat{y}$ cho một $x$ đã cho là độ cao của đường thẳng tại đó, $\hat{y} = a + b x$, trong đó $b$ là độ dốc và $a$ là tung độ gốc. Khoảng chênh $y - \hat{y}$ giữa một giá trị đo được và giá trị khớp là sai số mà đường thẳng mắc phải tại điểm đó.
:::

Đường thẳng mà phương pháp này cho ra là **đường hồi quy**, và độ dốc cùng tung độ gốc của nó đến thẳng từ các tổng bạn đã lập cho tương quan. Độ dốc là tổng các tích theo cặp chia cho tổng các độ lệch bình phương của phép đo thứ nhất, và tung độ gốc sau đó đặt độ cao sao cho đường thẳng đi qua điểm của hai trung bình. Bằng kí hiệu,
$$ b = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}, \qquad a = \bar{y} - b \bar{x}. $$
Độ dốc cũng có thể đọc là tương quan được chỉnh theo hai độ trải, $b = r \, s_y / s_x$, trong đó $s_x$ và $s_y$ là độ lệch chuẩn của hai phép đo. Điều này cho thấy dấu của độ dốc và dấu của tương quan luôn khớp nhau: một đám điểm đi lên có cả hai dương, một đám điểm đi xuống có cả hai âm.

::: example ex:f4-14-fit-line (Đường thẳng cho dữ liệu dế)
Các tổng đã có sẵn từ phần tương quan: $\sum (x_i - \bar{x})(y_i - \bar{y}) = 80$ và $\sum (x_i - \bar{x})^2 = 40$. Vậy độ dốc là $b = 80 / 40 = 2$ tiếng gáy cho mỗi độ. Các trung bình là $\bar{x} = 18$ và $\bar{y} = 34$, nên tung độ gốc là $a = 34 - 2 \times 18 = -2$ tiếng gáy. Đường hồi quy là $\hat{y} = -2 + 2 x$. Tại nhiệt độ trung bình 18 độ nó dự đoán $\hat{y} = -2 + 2 \times 18 = 34$ tiếng gáy, đúng là nhịp gáy trung bình, nên đường thẳng đi qua điểm của hai trung bình, như nó phải thế.
:::

@fig:f4-14-least-squares vẽ đường thẳng qua năm điểm, với một đoạn dọc ngắn để cho thấy mỗi khoảng chênh mà đường thẳng để lại. Các giá trị khớp là 26, 30, 34, 38 và 42 tiếng gáy, nên các khoảng chênh là $0, 1, -1, -1, 1$. Chúng nhỏ, chúng nằm ở cả hai phía, và chúng cộng lại bằng không, đó là dấu hiệu của một đường thẳng khớp tốt. Hãy đọc độ dốc theo đơn vị của dữ liệu: một độ dốc bằng 2 nghĩa là mỗi độ nhiệt độ không khí thêm vào đi cùng với khoảng 2 tiếng gáy nữa trong 15 giây. Con số đó là điều đường thẳng thêm vào cho tương quan. Tương quan nói mối liên hệ chặt; độ dốc nói nó lớn bao nhiêu, theo số tiếng gáy cho mỗi độ.

::: figure fig:f4-14-least-squares {fig=f4-14-least-squares width=0.9 alt="Một biểu đồ phân tán của năm điểm của con dế trên các trục tiếng gáy theo nhiệt độ, với đường thẳng đã khớp vẽ qua chúng. Điểm ở mười bốn độ nằm trên đường thẳng. Từ mỗi điểm trong bốn điểm còn lại một đoạn dọc ngắn chạy tới đường thẳng, dài một tiếng gáy, đánh dấu khoảng chênh giữa nhịp gáy đếm được và nhịp gáy đường thẳng dự đoán. Hai điểm nằm trên đường và hai điểm nằm dưới đường, dấu hiệu của một đường thẳng khớp tốt. Đường thẳng tăng hai tiếng gáy cho mỗi độ."}
Đường bình phương tối thiểu qua năm buổi tối. Buổi tối mát nhất nằm trên đường, và mỗi buổi trong bốn buổi còn lại lệch khỏi nó một tiếng gáy. Không đường thẳng nào khác cho một tổng khoảng chênh bình phương nhỏ hơn đường này, với tổng bằng 4.
:::

::: check chk:f4-14-slope-units
Một đường hồi quy của nhịp tim lúc nghỉ tính bằng nhịp mỗi phút theo khối lượng cơ thể tính bằng kilôgam, khớp qua các loài thú nặng 10 đến 60 kilôgam, có độ dốc $-0.9$. Hãy nói trong một câu độ dốc đó nghĩa là gì theo đơn vị của dữ liệu, và nói dấu trừ cho bạn biết gì về hướng của mối liên hệ.
:::

Tung độ gốc cần được đọc cẩn thận hơn độ dốc. Ở đây nó là $-2$ tiếng gáy, nhịp gáy mà đường thẳng dự đoán ở 0 độ. Một con dế không thể phát ra $-2$ tiếng gáy, và trên thực tế nó im lặng từ lâu trước khi tới 0 độ. Tung độ gốc là độ cao của đường thẳng ở nơi phép đo thứ nhất bằng không. Khi số không nằm xa ngoài dữ liệu, như 0 độ ở đây, tung độ gốc là một con số ghim đường thẳng lại, không phải một nhịp gáy mà ai đó có thể đo. Khoảng chênh đó giữa điều đường thẳng nói và điều có thật ở các rìa là chủ đề của mục cuối.
