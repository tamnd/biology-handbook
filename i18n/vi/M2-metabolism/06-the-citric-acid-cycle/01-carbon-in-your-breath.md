---
title: Carbon trong hơi thở của bạn
source: content/M2-metabolism/06-the-citric-acid-cycle/01-carbon-in-your-breath.md
source_hash: "700059b7"
translator: agent:m2-ch06
reviewed_by: ""
---

Hãy hình dung một cái cân nhà bếp, và đặt lên đó hơi thở cả một ngày của bạn. Nước thì cho bay đi. Chỉ carbon dioxide ở lại trên cân. Phần lớn mọi người đoán là vài gam, vì chất khí trông như không có gì.

::: estimate est:m2-06-a-day-of-breath (Một ngày bạn thở ra bao nhiêu carbon dioxide?)
Phòng đông người cần không khí mới, nên các kĩ sư có những bảng cho biết một người toả ra bao nhiêu carbon dioxide. Với người từ 21 đến 30 tuổi ngồi yên, giá trị trung bình là \qty{0.0031}{L/s} ở nữ và \qty{0.0039}{L/s} ở nam. Khi làm việc nhẹ ở bàn giấy thì là \qty{0.0044}{L/s} và \qty{0.0056}{L/s} [@persily2017]. Các thể tích này tính ở \qty{0}{°C} và áp suất ở mực nước biển.

*Một ngày.* Một ngày có 86 400 giây. Giá trị nhỏ nhất cho $0.0031 \times 86400 \approx 268$ lít.

*Ra mol.* Trong điều kiện ấy một mol khí chiếm 22,4 lít, nên đó là $268/22.4 \approx 12$ mol.

*Ra gam.* Một mol carbon dioxide có khối lượng 44 gam. Vậy cả ngày nặng khoảng \qty{530}{g}. Với giá trị lớn nhất thì là \qty{950}{g}.

*Carbon trong đó.* Cứ 44 gam thì có mười hai gam là carbon. Như vậy mỗi ngày có 140 đến 260 gam carbon, cỡ khối lượng của một quả táo.
:::

Vậy hơn nửa kilôgam rời khỏi bạn dưới dạng một chất khí không nhìn thấy, trong lúc bạn ngồi. Hãy xem lại câu trả lời thứ nhất trong phần dự đoán.

Tất cả chỗ carbon này từng là thức ăn, hôm nay hoặc một lúc nào đó trước đây. Phổi chỉ thả nó ra, như ống khói thả ra thứ mà ngọn lửa bên dưới đã tạo thành. Ngọn lửa cháy trong gần như mọi tế bào của cơ thể bạn, bên trong [[mitochondrion>|ti thể]].

## Một nguyên tử carbon bị cắt rời như thế nào

Một nguyên tử carbon trong chuỗi được giữ bằng những liên kết mạnh. Muốn biến nó thành khí, tế bào phải phá liên kết cuối cùng của nó với một carbon khác. Tập M1 đã nói vì sao việc này khó (@sec:thiamine-takes-the-pair). Khi carbon dioxide rời đi, hai electron của liên kết bị phá không đi cùng. Chúng ở lại trên nguyên tử carbon bên cạnh, và ở đó một cặp electron khó mà đứng một mình.

Vậy liên kết chỉ dễ đứt ở nơi cặp electron có chỗ để tới. Hãy nhìn ba acid của tế bào.

::: compare cmp:m2-06-places-for-a-pair (Nhóm acid có rời đi thành carbon dioxide được không?)
| | Cặp electron có thể tới đâu | Carbon dioxide có rời đi không? |
| --- | --- | --- |
| Acetate, hai carbon | không đâu cả: carbon bên cạnh chỉ mang hydrogen | không, ở tế bào của ta thì không |
| Một acid có nhóm C=O ở carbon thứ hai kể từ nhóm acid | vào nhóm C=O ấy, dọc theo chuỗi | có, dễ dàng |
| Một acid có nhóm C=O ngay cạnh nhóm acid, như pyruvate | tự nó thì không đâu cả, nhưng thiamine diphosphate nhận được cặp này | có, nhờ kẻ trợ giúp ấy |
:::

Hàng thứ hai là trường hợp của [[enolate]]: cặp electron trải ra trên carbon láng giềng và oxygen (Tập F3). Hàng thứ ba cần một kẻ trợ giúp tới ngồi trên nhóm C=O và đưa ra chỗ của chính nó cho cặp electron.

Hàng thứ nhất là hàng khó, mà nó lại quan trọng nhất. Gần như mọi thức ăn bạn đốt đều được cắt trước thành những mẩu hai nguyên tử carbon, tức là các nhóm acetyl của [[acetyl-coa|acetyl-CoA]]. Một nhóm acetyl không có chỗ cho cặp electron. Vậy tế bào phải làm một việc khác trước đã, và Mục 3 cho thấy việc gì.

## Hai chỗ, ba phản ứng

Bây giờ bạn có thể đi tìm các phản ứng. Trên con đường chính của sự đốt cháy, carbon dioxide rời đi ở hai chỗ.

*Ở cửa.* Pyruvate có ba nguyên tử carbon. Nhờ thiamine, nó mất nhóm acid và trở thành một nhóm acetyl. Đó là phản ứng của pyruvate dehydrogenase ở Mục 2.

*Trong vòng.* Nhóm acetyl đi vào chu trình Krebs, và mỗi lượt có hai phân tử carbon dioxide rời đi, ở bước 3 và ở bước 4.

Điều này nghĩa là gì với một lát bánh mì và một miếng bơ?

::: example ex:m2-06-bread-and-butter (Bánh mì và bơ)
*Glucose có sáu nguyên tử carbon.* [[glycolysis|Đường phân]] cắt một glucose thành hai pyruvate và không mất carbon nào. Hai carbon dioxide rời đi ở cửa, mỗi pyruvate một phân tử. Còn lại hai nhóm acetyl, và mỗi nhóm cho cái vòng quay một lượt. Thêm bốn phân tử nữa. Vậy trong sáu phân tử có hai từ cửa và bốn từ vòng.

*Palmitate là một [[fatty-acid|acid béo]] có mười sáu nguyên tử carbon.* Nó được cắt thành tám nhóm acetyl, và dọc đường không mất carbon nào (Chương 11). Cả mười sáu phân tử carbon dioxide đều từ vòng mà ra.

*Vậy với một hơi thở từ chất béo,* câu trả lời cho câu hỏi của chúng ta là: bước 3 và bước 4 của vòng. *Với một hơi thở từ đường* thì cũng thế trong hai trên ba trường hợp.
:::

Những phản ứng khác cũng thải ra carbon dioxide, chẳng hạn khi phá amino acid và trên con đường của Chương 10. Với các nhiên liệu chính của một cơ thể đang nghỉ, ba phản ứng này làm phần lớn công việc.

::: example ex:m2-06-turns-in-a-second (Trong người bạn, cái vòng quay bao nhiêu lượt?)
*Hãy lấy ngày nhỏ nhất của ước lượng,* 12 mol carbon dioxide, và cho rằng tất cả đến từ glucose. Một glucose cho sáu phân tử, nên 2 mol glucose đã bị đốt.

*Số lượt.* Mỗi glucose cho hai nhóm acetyl, nên trong ngày cái vòng đã quay $2 \times 2 = 4$ mol lượt.

*Trong một giây.* Bốn mol là $2.4 \times 10^{24}$ lượt, và $2.4 \times 10^{24}/86400 \approx 2.8 \times 10^{19}$.

*Nói bằng lời.* Đó là 28 tỉ tỉ lượt mỗi giây, trong một người ngồi trên ghế. Nếu nhiên liệu là chất béo thì con số còn lớn hơn, vì khi ấy mọi khí đều từ vòng mà ra.
:::

::: check chk:m2-06-water-on-the-glass
Hơi thở của bạn trên cửa kính để lại nước và không để lại carbon dioxide nào nhìn thấy được. Vì sao bạn vẫn chắc chắn rằng carbon đã rời cơ thể? Hãy nghĩ tới cái cân nhà bếp.
:::

::: check chk:m2-06-which-acid-lets-go
Acetoacetate có một nhóm C=O ở carbon thứ hai kể từ nhóm acid. Succinate là một chuỗi bốn carbon với một nhóm acid ở mỗi đầu và không có gì khác. Chất nào mất carbon dioxide dễ hơn, và vì sao?
:::

Cánh cửa đến trước. Nó là một cỗ máy khổng lồ với một cánh tay nhỏ biết đung đưa.
