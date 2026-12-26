---
title: Thống kê F
source: content/F4-experiments-and-statistics/13-many-groups/03-the-f-statistic.md
source_hash: 35bafdbe
translator: agent:f4-ch13
reviewed_by: ""
---

Hai độ trải của phần trước giờ là hai con số, mỗi cái một phương sai: trung bình bình phương giữa nhóm và trung bình bình phương trong nhóm. Một thống kê kiểm định mang trọn cuộc so sánh, và nó là tỉ số của chúng.

::: definition def:f4-13-f-statistic (Thống kê F)
**Thống kê F** là tỉ số của trung bình bình phương giữa nhóm trên trung bình bình phương trong nhóm,
$$ F = \frac{s^2_\mathrm{B}}{s^2_\mathrm{W}}, $$
trong đó $s^2_\mathrm{B}$ là phương sai của các trung bình nhóm quanh trung bình chung và $s^2_\mathrm{W}$ là phương sai của các số đo quanh trung bình nhóm của chính chúng. Nó đo độ trải giữa các nhóm lớn đến đâu bên cạnh độ trải trong chúng. Thống kê được đặt tên theo Ronald Fisher.
:::

Hãy đọc tỉ số qua hai trường hợp giới hạn của nó. Khi phân bón chẳng làm gì, các trung bình nhóm chỉ tản bởi cái lắc mà biến thiên trong nhóm vốn ép lên chúng, nên độ trải giữa nhóm cỡ bằng độ trải trong nhóm, và tỉ số gần một. Khi phân bón tác động, chúng đẩy các trung bình nhóm ra xa trên cái lắc đó, nên độ trải giữa nhóm lớn lên trong khi độ trải trong nhóm đứng yên, và tỉ số leo trên một. Một giá trị gần một nói các nhóm trông không tản hơn mức biến thiên trong nhóm do tình cờ sẽ làm. Một giá trị lớn nói các nhóm cách xa nhau hơn biến thiên trong nhóm tự nó giải thích nổi.

::: example ex:f4-13-work-out-f (Tính F cho bốn nhóm)
Trong mỗi nhóm năm độ lệch khỏi trung bình nhóm là $-2, -1, 0, 1, 2$, nên mỗi nhóm góp $(-2)^2 + (-1)^2 + 0^2 + 1^2 + 2^2 = 10$ vào tổng bình phương trong nhóm, và bốn nhóm cho $4 \times 10 = 40$ tất cả. Trung bình bình phương trong nhóm là tổng này trên bậc tự do của nó, $40 / 16 = 2.5$. Với phần giữa nhóm, các trung bình nhóm 13, 17, 15 và 21 lệch khỏi trung bình chung 16.5 các lượng $-3.5, 0.5, -1.5$ và $4.5$; bình phương, cân mỗi cái theo cỡ nhóm 5 và cộng cho ra $5 \times (12.25 + 0.25 + 2.25 + 20.25) = 175$. Trung bình bình phương giữa nhóm là $175 / 3 = 58.3$. Vậy thống kê F là $F = 58.3 / 2.5 = 23$.
:::

Một F bằng 23 là xa trên một. Độ trải giữa bốn loại phân lớn hơn hai mươi lần độ trải trong một loại phân, nên biến thiên trong nhóm tự nó không giải thích nổi những khoảng cách rộng thế. Mắt đã đọc ra điều này trong bản mở đầu, nơi các trung bình nhóm ngồi cách xa nhau bên cạnh cụm chặt của mỗi nhóm; thống kê F là cách đọc đó trong một con số. Chú ý rằng thống kê là một tỉ số thuần của hai phương sai cùng đơn vị, xentimét vuông trên xentimét vuông, nên nó không mang đơn vị của riêng nó. Đó là vì sao một F có thể so sánh qua các nghiên cứu đo những thứ khác nhau.

::: check chk:f4-13-read-f
Hai nghiên cứu mỗi cái chạy một phân tích phương sai. Cái thứ nhất báo một F bằng 1.1, cái thứ hai một F bằng 9.0. Trong một câu mỗi cái, hãy nói hai giá trị gợi ý gì về việc các nhóm trong mỗi nghiên cứu có khác nhau hay không.
:::

Một F lớn là một gợi ý mạnh, nhưng nó chưa phải một giá trị p. Lớn đến đâu là đủ lớn phụ thuộc bạn có bao nhiêu nhóm và bao nhiêu cây, vì một tỉ số của hai ước lượng lắc nhiều hơn khi mỗi ước lượng tựa trên ít số hơn. Để biến F thành một xác suất bạn cần hai bậc tự do, đó là phần tiếp theo.
