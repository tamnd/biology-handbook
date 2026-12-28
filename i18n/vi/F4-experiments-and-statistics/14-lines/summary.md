---
title: Tóm tắt
source: content/F4-experiments-and-statistics/14-lines/summary.md
source_hash: 74afe175
translator: agent:f4-ch14
reviewed_by: ""
---

- Hãy vẽ hai phép đo của mỗi cá thể thành một điểm, phép đo thứ nhất dọc theo đáy và phép đo thứ hai theo cạnh bên. Biểu đồ phân tán cho thấy hướng, dạng và độ mạnh của mối liên hệ, và nó đến trước mọi con số, vì một tóm tắt đường thẳng chỉ an toàn khi đám điểm đúng là một đường nghiêng (@sec:the-scatter-plot).
- Hệ số tương quan $r$ đo các điểm bám một đường thẳng chặt đến đâu. Nó không mang đơn vị và chạy từ $-1$ đến $1$: một giá trị dương cho một đám điểm đi lên, một giá trị âm cho một đám điểm đi xuống, và một giá trị gần không khi không có mối liên hệ thẳng. Dữ liệu dế cho $r = 0.99$ (@def:f4-14-correlation).
- Đường bình phương tối thiểu là đường thẳng có tổng các khoảng chênh dọc bình phương tính từ các điểm nhỏ nhất. Độ dốc $b$ của nó nói phép đo thứ hai thay đổi bao nhiêu cho mỗi bước của phép đo thứ nhất, theo đơn vị của dữ liệu, và tung độ gốc $a$ của nó đặt độ cao; đường thẳng của con dế là $\hat{y} = -2 + 2 x$, một độ dốc 2 tiếng gáy cho mỗi độ (@def:f4-14-least-squares).
- Một tương quan chặt không phải là bằng chứng của một nguyên nhân. Phép đo thứ nhất có thể chi phối phép đo thứ hai, phép đo thứ hai chi phối phép đo thứ nhất, hoặc một biến ẩn có thể chi phối cả hai, như tuổi của một đứa trẻ chi phối cả chiều dài bàn chân lẫn điểm đọc. Một khẳng định về nguyên nhân cần một thí nghiệm, không phải một đường thẳng (@sec:correlation-is-not-causation).
- Một đường đã khớp chỉ đúng trong phạm vi của dữ liệu. Đọc nó ngoài phạm vi đó và dạng đường thẳng thành một phỏng đoán: đường thẳng của con dế dự đoán một nhịp gáy dưới không ở 0 độ. Hãy đánh dấu phạm vi bạn đã khớp và chỉ đọc đường thẳng bên trong nó (@sec:beyond-the-data).

@fig:f4-14-summary đặt chương lên một bức tranh.

::: figure fig:f4-14-summary {fig=f4-14-summary width=0.9 alt="Một bức tranh duy nhất của phương pháp. Bên trái một biểu đồ phân tán của các điểm đi lên về bên phải, ghi vẽ trước. Hai mũi tên dẫn sang phải tới các con số rút từ đám điểm. Mũi tên trên dẫn tới tương quan r bằng không phẩy chín chín, ghi chặt đến đâu. Mũi tên dưới dẫn tới một đường thẳng qua đám điểm với độ dốc b và tung độ gốc a, ghi lớn đến đâu. Dưới đường ngăn là hai dấu cảnh báo: một dấu gạch chéo một mũi tên từ đám điểm tới từ nguyên nhân, ghi tương quan không phải nhân quả; dấu kia cho thấy đường thẳng chạy đứt nét ra khỏi rìa hộp điểm, ghi đừng đọc quá rìa. Một dải băng ngang trên cùng đọc hai phép đo, một đường."}
Chương trong một bức tranh. Che các nhãn và nói biểu đồ phân tán cho thấy gì trước mọi con số, con số nào đo mối liên hệ chặt đến đâu và con số nào đo nó lớn đến đâu, và hai dấu cảnh báo canh chống điều gì.
:::

## Thuật ngữ mới

| Thuật ngữ mới | Mục |
| --- | --- |
| biểu đồ phân tán | @sec:the-scatter-plot |
| tương quan | @sec:the-correlation-coefficient |
| bình phương tối thiểu | @sec:the-least-squares-line |
| đường hồi quy | @sec:the-least-squares-line |
| biến ẩn | @sec:correlation-is-not-causation |
| ngoại suy | @sec:beyond-the-data |

## Kí hiệu

| Kí hiệu | Nghĩa | Ở đâu |
| --- | --- | --- |
| $x$ | một giá trị của phép đo trên trục ngang | @sec:the-scatter-plot |
| $y$ | một giá trị của phép đo trên trục dọc | @sec:the-scatter-plot |
| $r$ | hệ số tương quan | @def:f4-14-correlation |
| $b$ | độ dốc của đường bình phương tối thiểu | @def:f4-14-least-squares |
| $a$ | tung độ gốc của đường bình phương tối thiểu | @def:f4-14-least-squares |
| $\hat{y}$ | giá trị khớp của y trên đường bình phương tối thiểu | @def:f4-14-least-squares |
| $n$ | số đơn vị độc lập trong một mẫu | @sec:the-correlation-coefficient |

## Nhớ lại

Gập sách lại và trả lời trên giấy. Câu cuối đi tiếp trong tập này.

::: check chk:f4-14-recall
1. Bạn đọc ba đặc điểm nào từ một biểu đồ phân tán, và theo thứ tự nào?
2. Hệ số tương quan đo cái gì, phạm vi của nó là gì, và dấu của nó cho bạn biết gì?
3. Đường bình phương tối thiểu làm cho cái gì nhỏ nhất có thể, và độ dốc của nó nghĩa là gì theo đơn vị của dữ liệu?
4. Cho ba cách một tương quan giữa hai phép đo có thể nảy sinh, chỉ một trong đó là cái thứ nhất gây ra cái thứ hai.
5. Vì sao một đường đã khớp không được đọc ngoài phạm vi của dữ liệu?
6. Báo cáo trung thực đòi bạn nêu phạm vi mà bạn đã khớp một đường thẳng và bạn khẳng định một mối liên hệ hay một nguyên nhân. Vì sao cả hai đều quan trọng với người đọc? (Chương này, nhìn tới trước báo cáo trung thực của Chương 16.)
:::
