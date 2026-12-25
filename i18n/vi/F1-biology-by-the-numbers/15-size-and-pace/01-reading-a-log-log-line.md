---
title: Đọc một đường log-log
source: content/F1-biology-by-the-numbers/15-size-and-pace/01-reading-a-log-log-line.md
source_hash: c162357f
translator: agent:f1-ch15
reviewed_by: ""
---

Cả chương dựa trên một bức tranh, một đường thẳng trên hai trục logarit, nên việc đầu tiên là học cách đọc nó. Chương 1 đã vẽ một trục logarit cho kích thước: các bước bằng nhau dọc theo nó đứng cho các hệ số mười bằng nhau, nên các vạch đọc là một, mười, một trăm, một nghìn, và một milimét ngồi cách một micrômét bằng một mét ngồi cách một milimét. Một đồ thị log-log dùng một trục như thế cho cả hai chiều cùng lúc, chiều ngang và chiều lên. Nó là đồ thị tự nhiên cho sinh học, bởi các đại lượng của sự sống, từ khối lượng của một tế bào đến khối lượng của một con cá voi, chạy qua nhiều hệ số mười, và chỉ một trục logarit mới có thể giữ hết chúng trên một trang.

Trên một đồ thị như thế một luật lũy thừa vẽ ra một đường thẳng. Một luật lũy thừa là một quy tắc có dạng

$$ y = a\, x^{b}, $$

trong đó $x$ và $y$ là hai đại lượng, $a$ là một hằng số, và $b$ là số mũ. Lấy logarit cả hai vế và quy tắc trở thành

$$ \log y = \log a + b \log x, $$

đó là phương trình của một đường thẳng theo $\log x$ và $\log y$, với độ dốc $b$ và chiều cao $\log a$. Vậy một luật lũy thừa, dẫu trông cong trên các trục thường, lại nằm thẳng trên các trục logarit. Điều ngược lại cũng đúng, và đây là quy tắc làm việc của chương: khi một tập điểm rơi dọc theo một đường thẳng trên một đồ thị log-log, hai đại lượng tuân theo một luật lũy thừa, và độ dốc của đường là số mũ. Sự co giãn của các nét cơ thể theo kích thước, nơi một nét tăng như một lũy thừa cố định của một nét khác, được gọi là [[allometric-scaling>|tỉ lệ dị tốc]], và đường log-log là công cụ đọc nó.

Độ dốc là con số quan trọng, nên hãy học cách đọc nó khỏi đường. Độ dốc là độ tăng trên độ chạy, đếm theo các hệ số mười. Đi một bước ngang, một hệ số mười theo $x$, và đọc xem đường leo bao xa: một bước lên, một hệ số mười theo $y$, là một độ dốc một; nửa bước lên là một độ dốc một nửa; ba phần tư của một bước lên là một độ dốc ba phần tư. Một độ dốc một nghĩa là $y$ theo kịp $x$, nhân đôi khi nó nhân đôi. Một độ dốc nhỏ hơn một nghĩa là $y$ tụt lại, lớn lên theo một hệ số nhỏ hơn $x$. Một độ dốc không là một đường bằng, $y$ giữ nguyên dù $x$ làm gì. Cả cuộc tranh luận của chương này là một tranh cãi về một độ dốc, rằng nó là ba phần tư hay hai phần ba, nên thói quen đọc một độ dốc khỏi một đường là thói quen cần xây trước tiên.

::: estimate est:f1-15-slope (Đọc một độ dốc khỏi một đường)
Hai đại lượng được vẽ trên một đồ thị log-log. Khi $x$ chạy từ 10 đến 1000, một hệ số 100, đường leo từ $y = 2$ đến $y = 20$, một hệ số 10. Độ chạy là hai bước mười và độ tăng là một bước mười, nên độ dốc là
$$ b = \frac{\log 10}{\log 100} = \frac{1}{2}. $$
Luật lũy thừa là $y = a\, x^{1/2}$: $y$ tăng như căn bậc hai của $x$. Hãy kiểm nó với các điểm. Tại $x = 10$, $x^{1/2} \approx 3.16$ và $y = 2$, nên $a \approx 0.63$; tại $x = 1000$, $a\, x^{1/2} \approx 0.63 \times 31.6 \approx 20$, khớp. Một độ dốc đọc khỏi đường cố định số mũ, và số mũ cố định quy luật.
:::

Một lời dè chừng đi kèm công cụ. Một đồ thị log-log dễ dãi, gần như quá dễ dãi: nó duỗi thẳng các đường cong, giấu đi độ tản mạn, và làm cho một đám điểm rời rạc trông như một quy luật chắc chắn. Hai độ dốc chỉ khác nhau một chút, ba phần tư và hai phần ba, vẽ các đường gần nhau đến mức mắt không phân biệt nổi trên một khoảng khối lượng nhỏ, và chỉ qua nhiều hệ số mười thì khoảng cách mới mở đủ rộng để thấy. Vậy đường log-log là một công cụ cần tôn trọng, không nên tin mù. Hãy đọc độ dốc, nhưng hỏi xem các điểm thật sự vươn xa bao nhiêu, chúng tản mạn quanh đường ra sao, và liệu một thay đổi nhỏ của độ dốc có khớp chúng ngang như vậy không. Chương dùng công cụ này để phát biểu một quy luật rồi, một cách trung thực, cho thấy việc ghim xuống con số duy nhất của quy luật khó đến đâu.

::: check chk:f1-15-read-slope
Trên một đồ thị log-log, một đường leo theo một hệ số 1000 khi đại lượng ngang tăng theo một hệ số 10000. Độ dốc là bao nhiêu, và nó đứng cho luật lũy thừa nào? Một độ dốc một, và một độ dốc không, mỗi cái nghĩa là gì?
:::
