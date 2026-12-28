---
title: Bài tập
source: content/F4-experiments-and-statistics/14-lines/exercises.md
source_hash: 9935c565
translator: agent:f4-ch14
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi bài, hãy hỏi: biểu đồ phân tán trông thế nào, con số nào đo mối liên hệ chặt đến đâu và con số nào đo nó lớn đến đâu, và câu hỏi có nằm trong phạm vi của dữ liệu không?

::: exercise exr:f4-14-read-scatter {level=1 kind=data}
Với mỗi cặp phép đo, hãy nói biểu đồ phân tán đi lên, đi xuống, hay không nghiêng rõ, và nói bằng lời độ mạnh ước chừng.

1. Chiều dài và khối lượng của một tập cá cùng một loài.
2. Nhiệt độ không khí và thời gian lò sưởi trong nhà một người được bật mỗi ngày.
3. Số hiệu sơn trên lưng một con dế và số tiếng gáy nó phát ra.
:::

::: exercise exr:f4-14-sign-of-r {level=1 kind=context}
Bốn biểu đồ phân tán có các tương quan $r = 0.95$, $r = -0.6$, $r = 0.1$ và $r = -1$.

1. Biểu đồ nào có các điểm nằm đúng trên một đường thẳng đi xuống?
2. Biểu đồ nào gần nhất với một đám không hình dạng, không có độ nghiêng thẳng?
3. Xếp bốn cái theo thứ tự từ mối liên hệ chặt nhất đến lỏng nhất, bỏ qua dấu.
:::

::: exercise exr:f4-14-slope-meaning {level=1 kind=context}
Một đường bình phương tối thiểu của khối lượng lá tính bằng gam theo chiều dài lá tính bằng xentimét, khớp qua một cây, có độ dốc $0.4$ và tung độ gốc $-1$.

1. Nói trong một câu độ dốc $0.4$ nghĩa là gì theo đơn vị của dữ liệu.
2. Nói đường thẳng dự đoán gì cho khối lượng của một chiếc lá dài 10 xentimét.
3. Nói vì sao tung độ gốc $-1$ gam không phải là một khối lượng bạn có thể đo.
:::

::: exercise exr:f4-14-line-predict {level=1 kind=computation}
Một đường hồi quy của khối lượng một con chim tính bằng gam theo ngày tuổi của nó là $\hat{y} = 3 + 4 x$.

1. Đường thẳng dự đoán khối lượng bao nhiêu vào ngày 2?
2. Đường thẳng dự đoán khối lượng bao nhiêu vào ngày 5?
3. Đường thẳng dự đoán khối lượng bao nhiêu vào ngày 10?
:::

::: exercise exr:f4-14-range {level=1 kind=context}
Đường thẳng của con dế $\hat{y} = -2 + 2 x$ được khớp với các buổi tối từ 14 đến 22 độ C.

1. Nhiệt độ nào trong các nhiệt độ này nằm trong phạm vi của dữ liệu: 15, 22, 5, 30?
2. Nói bạn sẽ tin dự đoán nào trong bốn dự đoán và không tin dự đoán nào.
3. Nói trong một câu vì sao đường thẳng cho một câu trả lời ngay cả ở một nhiệt độ không ai đo.
:::

::: exercise exr:f4-14-compute-r {level=2 kind=computation}
Năm cây con cho các cặp sau gồm lượng nước tính bằng mililít cho mỗi ngày và chiều cao tính bằng xentimét: (1, 4), (2, 7), (3, 8), (4, 12) và (5, 14).

1. Tìm hai trung bình, rồi các độ lệch của mỗi phép đo so với trung bình của nó.
2. Lập tổng các độ lệch bình phương của mỗi phép đo và tổng các tích của các độ lệch theo cặp.
3. Tính hệ số tương quan, và nói trong một câu nó cho bạn biết gì.
:::

::: exercise exr:f4-14-fit-line {level=2 kind=computation}
Dùng cùng năm cây con như ở bài trước: (1, 4), (2, 7), (3, 8), (4, 12) và (5, 14).

1. Tính độ dốc của đường bình phương tối thiểu từ các tổng bạn đã lập.
2. Tính tung độ gốc.
3. Viết đường thẳng và nói độ dốc nghĩa là gì theo đơn vị của dữ liệu.
:::

::: exercise exr:f4-14-residuals {level=2 kind=computation}
Với đường thẳng cây con $\hat{y} = 1.5 + 2.5 x$ được khớp với các cặp (1, 4), (2, 7), (3, 8), (4, 12) và (5, 14):

1. Tính giá trị khớp mà đường thẳng cho tại mỗi lượng nước trong năm lượng.
2. Tính khoảng chênh giữa mỗi chiều cao đo được và giá trị khớp.
3. Cộng năm khoảng chênh, và nói tổng của chúng phải bằng bao nhiêu với một đường bình phương tối thiểu.
:::

::: exercise exr:f4-14-estimate-slope {level=2 kind=estimation}
Một biểu đồ phân tán của tốc độ chạy của một con thằn lằn tính bằng mét mỗi giây theo nhiệt độ cơ thể của nó tính bằng độ C cho thấy một đám điểm chặt đi lên. Ở 20 độ đám điểm nằm gần 0.5 mét mỗi giây, và ở 35 độ nó nằm gần 2.0.

1. Ước lượng độ dốc của đường thẳng tính bằng mét mỗi giây cho mỗi độ.
2. Ước lượng tung độ gốc bằng cách đọc đường thẳng lùi về 0 độ.
3. Nói bạn có tin tung độ gốc là một tốc độ chạy thật không, và vì sao.
:::

::: exercise exr:f4-14-lurking {level=2 kind=context}
Trong một mẫu gồm người ở mọi độ tuổi, lượng tóc bạc đi cùng với nguy cơ bị nhồi máu cơ tim.

1. Nêu tên một biến ẩn có thể chi phối cả hai.
2. Nói vì sao tương quan đó không phải bằng chứng rằng tóc bạc làm tăng nguy cơ.
3. Nói cần nghiên cứu nào để kiểm xem có điều gì về chính tóc bạc là quan trọng không.
:::

::: exercise exr:f4-14-interpret-report {level=2 kind=context}
Một bản tin nói: người uống nhiều cà phê hơn sống lâu hơn, nên cà phê kéo dài sự sống. Khẳng định đó dựa trên một cuộc khảo sát đã đo việc uống cà phê và tuổi lúc chết, không thay đổi gì có chủ đích.

1. Nói cuộc khảo sát có thể và không thể cho thấy điều gì.
2. Nêu tên hai biến ẩn có thể chi phối cả việc uống cà phê lẫn độ dài của sự sống.
3. Nói bản tin đáng ra nên viết gì thay cho từ kéo dài.
:::

::: exercise exr:f4-14-curve {level=2 kind=data}
Một enzyme làm việc chậm khi lạnh, nhanh nhất ở khoảng 40 độ, và lại chậm khi nóng. Một sinh viên đo tốc độ của nó từ 10 đến 70 độ, và sau đỉnh tốc độ giảm khoảng bằng mức nó đã tăng trước đỉnh. Sinh viên đó tính tương quan trên cả phạm vi và được $r$ gần không.

1. Nói vì sao tương quan gần không dù tốc độ và nhiệt độ liên hệ chặt với nhau.
2. Nói sinh viên đó đáng ra nên vẽ gì trước khi tính $r$.
3. Nói một tương quan gần không loại trừ điều gì và không loại trừ điều gì.
:::

::: exercise exr:f4-14-slope-correlation {level=3 kind=derivation}
Độ dốc của đường bình phương tối thiểu có thể viết theo hai cách: $b = \sum (x_i - \bar{x})(y_i - \bar{y}) / \sum (x_i - \bar{x})^2$ và $b = r \, s_y / s_x$, trong đó $s_x$ và $s_y$ là hai độ lệch chuẩn.

1. Dùng định nghĩa của $r$ và của độ lệch chuẩn từ Chương 7, hãy chỉ ra rằng hai dạng khớp nhau.
2. Từ dạng thứ hai, nói vì sao độ dốc và tương quan luôn cùng dấu.
3. Nói độ dốc sẽ bằng bao nhiêu nếu $r = 0$, và điều đó nghĩa là gì với đường thẳng.
:::

::: exercise exr:f4-14-through-means {level=3 kind=derivation}
Tung độ gốc của đường bình phương tối thiểu là $a = \bar{y} - b \bar{x}$.

1. Đặt $x = \bar{x}$ vào đường thẳng $\hat{y} = a + b x$ và rút gọn.
2. Nói bằng lời điểm mà đường thẳng luôn đi qua.
3. Nói vì sao điều đó làm cho trung bình của phép đo thứ nhất là một nơi an toàn để đọc đường thẳng.
:::

::: exercise exr:f4-14-critique {level=3 kind=context}
Hãy tìm một khẳng định trên tin tức, trên một nhãn hàng hay trong một bài báo đọc ra một nguyên nhân từ một tương quan giữa hai phép đo mà không ai thay đổi có chủ đích.

1. Nêu tên hai phép đo và hướng của mối liên hệ được báo cáo.
2. Nêu tên ít nhất một biến ẩn có thể chi phối cả hai.
3. Mô tả thí nghiệm cần có để kiểm khẳng định về nguyên nhân, với đối chứng của nó và một thứ được thay đổi.
:::

::: exercise exr:f4-14-own-data {level=3 kind=data}
Hãy gom một tập phép đo theo cặp của riêng bạn trên ít nhất tám cá thể: chiều dài và chiều rộng của các lá từ một cây, chiều cao và sải tay của những người đồng ý được đo, hoặc khối lượng và giá của các quả trái cây.

1. Vẽ một biểu đồ phân tán với phép đo thứ nhất dọc theo đáy và phép đo thứ hai theo cạnh bên, và đọc hướng, dạng và độ mạnh của nó bằng mắt.
2. Tính hệ số tương quan và đường bình phương tối thiểu, và đánh dấu đường thẳng lên đồ thị của bạn.
3. Nói trong một hoặc hai câu độ dốc nghĩa là gì theo đơn vị của bạn, nêu phạm vi bạn đã khớp, và nêu tên một biến ẩn bạn không loại trừ được.
:::
