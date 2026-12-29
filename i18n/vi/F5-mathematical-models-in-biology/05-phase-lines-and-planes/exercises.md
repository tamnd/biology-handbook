---
title: Bài tập
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/exercises.md
source_hash: "fdb619d3"
translator: agent:f5-ch05
reviewed_by: ""
---

Trước khi tính, hãy vẽ bức tranh mà bạn chờ đợi. "Chim biển" là @eq:f5-05-allee với $r = 0.2$ mỗi năm, $A = 50$ và $K = 400$ cặp. Những con số không có nguồn là bịa ra.

::: exercise exr:f5-05-smaller-pond {level=1 kind=computation}
Một cái ao nhỏ hơn có $r = 0.3$ mỗi tháng và $K = 600$ con ốc, với quy tắc logistic của @eq:f5-05-pond.

1. Tính sự thay đổi ở 150, 300 và 700 con ốc.
2. Vẽ đường pha với đủ các vòng tròn và mũi tên.
:::

::: exercise exr:f5-05-read-a-line {level=1 kind=context}
Một đường pha có một vòng tròn đặc ở 10, một vòng tròn rỗng ở 40 và một vòng tròn đặc ở 100.

1. Các điểm xuất phát 5, 39, 41 và 200 kết thúc ở đâu?
2. Phác bốn câu chuyện thành đồ thị theo thời gian. Hai câu chuyện nào ở gần nhau lâu nhất?
:::

::: exercise exr:f5-05-three-rules {level=1 kind=computation}
Tìm mọi điểm bất động của mỗi quy tắc, và dùng độ dốc để nói điểm nào ổn định.

1. $\frac{dx}{dt} = 6 - 0.3\,x$
2. $\frac{dx}{dt} = x^2 - 9x$
3. $\frac{dx}{dt} = x\,(5 - x)(x - 2)$
:::

::: exercise exr:f5-05-name-the-picture {level=1 kind=computation}
Bốn điểm bất động có các độ dốc $(a, b, c, d)$ sau đây. Hãy dùng phép thử bốn độ dốc và nêu tên phần hợp với nó trong @fig:f5-05-stability-gallery.

1. $(-2, 1, 1, -2)$
2. $(1, 0, 0, -1)$
3. $(0.2, -1, 1, 0.2)$
4. $(-1, -3, 1, -1)$
:::

::: exercise exr:f5-05-snail-harvest {level=2 kind=derivation}
Có người lấy $h$ con ốc mỗi tháng từ cái ao thứ nhất, với $r = 0.5$ và $K = 800$. Quy tắc là $\frac{dN}{dt} = 0.5\,N(1 - N/800) - h$.

1. Tìm các điểm bất động khi $h = 75$, và nói điểm nào ổn định.
2. Điều gì xảy ra khi $h = 100$, và khi $h = 110$?
3. Cái ao với $h = 75$ có 190 con ốc. Điều gì sẽ tới, và đó là ý tưởng nào của chương này?
:::

::: exercise exr:f5-05-two-cliffs {level=2 kind=estimation}
Bạn có thể mang 90 cặp chim biển tới hai vách đá trống, cả hai theo quy tắc của chim biển.

1. Tính sự thay đổi mỗi năm cho 90, 60, 45 và 30 cặp.
2. So sánh ba kế hoạch: 90 và 0, 60 và 30, 45 và 45.
3. Nêu một điều mà bạn sẽ tìm hiểu trước khi mang dù chỉ một con chim.
:::

::: exercise exr:f5-05-luck-of-the-moths {level=2 kind=data}
Hãy nhìn cột Wisconsin trong bảng về bướm đêm. Một người bạn nói: "Chỉ là vận may thôi. Mỗi con bướm thất bại với cùng một xác suất $q$, và một đàn thất bại khi mọi con bướm của nó thất bại." Vậy một đàn $n$ con bướm thất bại với xác suất $q^n$.

1. Tìm $q$ từ hàng đầu, với $n = 2$ và tỉ lệ 0,21.
2. Quy tắc của người bạn cho gì với 8 con bướm? Hãy so với bảng.
3. Nêu hai lí do vì sao quy tắc và bảng có thể khác nhau.
:::

::: exercise exr:f5-05-moss-and-water {level=2 kind=derivation}
Rêu trên mái nhà uống nước trong lớp đệm của nó. Gọi $x$ là nước và $y$ là rêu, với $\frac{dx}{dt} = 10 - x - 2y$ và $\frac{dy}{dt} = 0.5\,x - y$.

1. Nói mỗi số hạng bằng lời.
2. Làm theo bốn bước của @mech:f5-05-nullclines và tìm điểm bất động.
3. Nó có ổn định không? Các đường đi có vòng quanh nó không?
:::

::: exercise exr:f5-05-poorer-flowers {level=2 kind=derivation}
Trong @eq:f5-05-flower, số 10 cho biết hòn đảo tốt nhất nuôi được bao nhiêu trăm con ong mỗi năm. Hoa nghèo đi, và con số ấy giảm xuống 8, rồi xuống 7.

1. Tìm các điểm bất động cho 8 và cho 7.
2. Điều gì xảy ra với một hòn đảo đang nghỉ ở điểm trên, khi hoa nghèo đi từng bước?
3. Hoa hồi phục về 10. Hòn đảo có hồi phục không?
:::

::: exercise exr:f5-05-who-recovers-first {level=2 kind=data}
Đây là ba ngày của hai mẻ hỗn hợp sau thay đổi đột ngột [@sanchezgore2013], đọc từ bản vẽ như trong @fig:f5-05-yeast-plane.

| Ngày | Mẻ 5: mật độ | Mẻ 5: tỉ lệ kẻ làm | Mẻ 6: mật độ | Mẻ 6: tỉ lệ kẻ làm |
| --- | --- | --- | --- | --- |
| 1 | 11 400 | 0,089 | 15 520 | 0,098 |
| 2 | 4 430 | 0,143 | 12 710 | 0,132 |
| 3 | 4 070 | 0,234 | 13 560 | 0,172 |

1. Tính mật độ của kẻ làm và của kẻ hưởng cho mỗi ngày.
2. Loại tế bào nào tăng trở lại trước?
3. Mẻ 5 chết vào ngày 10 của bản vẽ. Làm sao kẻ làm có thể tăng vào ngày 3 mà mẻ vẫn chết?
:::

::: exercise exr:f5-05-ducks-that-return {level=2 kind=context}
Một bản báo cáo viết: "Số vịt trên hồ giảm, rồi tăng vượt mức cũ, giảm và lắng lại. Đàn vịt theo quy tắc $\frac{dN}{dt} = f(N)$ với một điểm bất động ổn định."

1. Báo cáo này trái với phát biểu nào của chương?
2. Đưa ra hai cách sửa mô hình, và với mỗi cách hãy nói bạn sẽ đo cái gì.
:::

::: exercise exr:f5-05-slow-return {level=3 kind=derivation}
Hãy đi tiếp với cái ao của @exr:f5-05-snail-harvest.

1. Chứng tỏ rằng điểm bất động trên là $N^* = 400 + \sqrt{160000 - 1600\,h}$.
2. Tìm độ dốc ở đó khi $h = 0$, 75 và 99, và thang thời gian của sự trở về.
3. Một người trông coi được lấy ra 10 con ốc một lần rồi theo dõi sự trở về. Người ấy học được gì từ khoảng thời gian đó, và không học được gì?
:::

::: exercise exr:f5-05-how-much-help {level=3 kind=derivation}
Hãy cho cây củ một mức giúp đỡ chung $h > 0$ ở cả hai phía: $\frac{dx}{dt} = 4 + h\,y - x$ và $\frac{dy}{dt} = 1 + h\,x - y$.

1. Với những $h$ nào thì điểm bất động ổn định? Các đường đi có thể vòng quanh nó không?
2. Tìm điểm bất động dưới dạng một công thức theo $h$. Kiểm tra nó với $h = 0.5$.
3. Điều gì xảy ra với cây khi $h$ tới gần 1? Mô hình còn thiếu gì?
:::

::: exercise exr:f5-05-turns-of-the-leaf {level=3 kind=computation}
Lấy chiếc lá bịa ra, với $a = -0.4$, $b = -2$, $c = 2$ và $d = -0.4$ mỗi giờ.

1. Viết phương trình bậc hai cho $s$ và chứng tỏ nó không có nghiệm thực.
2. Một vòng mất 3,14 giờ. Bề rộng của các vòng giảm theo hệ số nào sau một vòng?
3. Sau bao nhiêu vòng trọn thì độ lệch dưới 1 phần trăm so với lúc đầu?
:::

::: exercise exr:f5-05-find-the-distance {level=3 kind=context}
Bạn muốn biết điểm nghỉ của một mẻ nấm men hỗn hợp nằm cách đường tới hạn bao xa. Bạn được pha loãng một mẻ một lần theo hệ số do bạn chọn, rồi đi tiếp như trước.

1. Lập kế hoạch cho các mẻ, các hệ số, các phép đếm và đối chứng.
2. Kết quả nào sẽ cho thấy bức tranh có đường tới hạn là sai?
3. Kế hoạch này không bao giờ thử cú đẩy nào?
:::
