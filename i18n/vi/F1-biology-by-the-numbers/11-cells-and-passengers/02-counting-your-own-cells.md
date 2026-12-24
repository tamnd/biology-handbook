---
title: Đếm tế bào của chính bạn
source: content/F1-biology-by-the-numbers/11-cells-and-passengers/02-counting-your-own-cells.md
source_hash: 77df3ef9
translator: agent:f1-ch11
reviewed_by: ""
---

Có bao nhiêu tế bào trong một cơ thể người? Nước đi trung thực đầu tiên, trước khi tra một lời đáp, là ước tính một con số, theo cách của @sec:counting-your-own-cells và các chương trước nó. Bạn biết khối lượng của mình, khoảng 70 kilôgam, và bạn biết kích thước thô của một tế bào. Một tế bào cơ thể thường rộng khoảng 10 đến 20 micrômét, nên thể tích của nó cỡ $10^{-15}$ mét khối và, vì cơ thể phần lớn là nước, khối lượng của nó cỡ $10^{-12}$ kilôgam, chừng một picôgam. Chia khối lượng cơ thể cho khối lượng tế bào và bạn ra một số đếm.

::: estimate est:f1-11-cell-count (Bao nhiêu tế bào trong một cơ thể, chỉ từ khối lượng?)
Lấy một khối lượng cơ thể $m = \qty{70}{kg}$ và một khối lượng tế bào thường khoảng $m_\mathrm{cell} = \qty{1e-12}{kg}$, một tế bào rộng chừng 15 micrômét làm chủ yếu từ nước. Số tế bào là khoảng
$$ N \approx \frac{m}{m_\mathrm{cell}} = \frac{\qty{70}{kg}}{\qty{1e-12}{kg}} \approx 7 \times 10^{13}. $$
Nên một cơ thể chứa cỡ $10^{13}$ đến $10^{14}$ tế bào, hàng chục nghìn tỷ. Phép tính đơn giản này, khối lượng cơ thể chia cho khối lượng tế bào, đã rơi trong khoảng một hệ số vài lần của số đếm cẩn thận, dấu của một ước tính bao thư tốt.
:::

Bao thư cho hàng chục nghìn tỷ, và nó đúng trong khoảng một hệ số vài lần. Số đếm cẩn thận, do Sender, Fuchs và Milo dựng theo từng loại tế bào, ra khoảng $3.0 \times 10^{13}$, ba mươi nghìn tỷ, cho một người đàn ông tham chiếu nặng 70 kilôgam [@senderfuchs2016]. Bao thư đọc hơi cao vì nó coi mỗi tế bào là một mức trung bình 15 micrômét, và, như phần sau cho thấy, phần lớn tế bào của bạn nhỏ hơn thế nhiều. Dù vậy, phép tính thô và số đếm cẩn thận hợp nhau về thang bậc: cơ thể bạn dựng từ hàng chục nghìn tỷ tế bào, một con số với mười ba số không, không phải hàng tỷ và không phải hàng triệu tỷ.

Số đếm cẩn thận đáng nhìn như một mẩu phương pháp, vì nó cho thấy một con số thế này thực sự được dựng thế nào. Bạn không thể đếm ba mươi nghìn tỷ tế bào từng cái một. Thay vào đó bạn chia cơ thể thành các mô của nó, mỗi mô có một khối lượng đã biết, và với mỗi mô bạn tìm khối lượng hay thể tích của một tế bào của nó, rồi chia. Não cho các nơ-ron và tế bào thần kinh đệm của nó, máu cho hồng cầu và bạch cầu và tiểu cầu, lớp lót ruột cho các tế bào của nó, cơ cho các sợi của nó, và cứ thế xuống danh sách. Cộng các mô và bạn có cơ thể. Số đếm chỉ tốt như các số hạng lớn nhất của nó, nên các mô có nhiều tế bào nhất quan trọng nhất, và một sai số nhỏ ở số hạng lớn nhất nhấn chìm một con số cẩn thận cho một số hạng nhỏ.

Điểm cuối đó là chìa khóa của cả số đếm, và nó dẫn thẳng tới điều bất ngờ của phần sau. Khi bạn sắp các tế bào của cơ thể theo số lượng, một loại vượt lên trên mọi loại khác, và nó không phải loại bạn đoán. Nó không phải cơ, thứ là phần lớn khối lượng của bạn. Nó không phải thần kinh, thứ cảm thấy như chỗ ngồi của chính bạn. Nó là hồng cầu, nhỏ, đơn giản và gần như vô số. @fig:f1-11-human-cells, mà phần sau đọc đầy đủ, cho thấy số đếm đã sắp, và thanh trên cùng làm lu mờ phần còn lại.

::: lab lab:f1-11-count-yourself (Bạn là bao nhiêu tế bào?) {kind=home kit=extras hazard=0 minutes=20 replicates=2 control="ước tính số đếm theo hai lối, từ khối lượng cơ thể và từ phần hồng cầu, và kiểm rằng hai con số hợp nhau trong khoảng một hệ số vài lần" people=none}
*Câu hỏi.* Từ những con số bạn có thể tra hay nhớ, cơ thể bạn chứa khoảng bao nhiêu tế bào, và một ước tính thô có rơi gần con số cẩn thận khoảng 30 nghìn tỷ không?

*Dự đoán của bạn.* Trước khi làm, hãy đoán lũy thừa của mười: bạn chứa khoảng $10^{10}$, $10^{13}$, hay $10^{16}$ tế bào? Viết nó ra.

::: safety
Không có mối nguy vật lý nào trong bài này. Nó chỉ dùng bút chì, giấy và những con số bạn đã biết. Lưu ý duy nhất là về chính bạn: đây là một bài đếm về cơ thể, không phải một phán xét nó, nên đừng đọc bất kỳ ý nghĩa sức khỏe nào vào con số.
:::

*Bạn cần.* Một cây bút chì, giấy, và khối lượng cơ thể của bạn. Không dụng cụ và không lấy gì từ cơ thể.

*Các bước.*

1. Viết khối lượng cơ thể bạn theo kilôgam, và một khối lượng tế bào thường khoảng $10^{-12}$ kilôgam. Chia số đầu cho số sau cho một ước tính đầu của số đếm tế bào của bạn.
2. Giờ lấy lối thứ hai. Một hồng cầu có thể tích khoảng 90 micrômét khối, nên khối lượng khoảng $9 \times 10^{-14}$ kilôgam. Bạn chứa khoảng 5 lít máu, và mỗi lít chứa khoảng $5 \times 10^{12}$ hồng cầu. Nhân để ra số đếm hồng cầu của bạn.
3. Hồng cầu là khoảng 84 phần trăm của mọi tế bào của bạn, nên chia số đếm hồng cầu cho 0,84 cho một ước tính thứ hai của tổng.
4. So hai ước tính và con số cẩn thận khoảng $3.0 \times 10^{13}$.

*Phân tích.* Lối khối lượng cho khoảng $7 \times 10^{13}$, hơi cao vì nó coi mỗi tế bào là một kích thước trung bình. Lối hồng cầu cho khoảng $5 \times 10^{12}$ hồng cầu nhân $5$, khoảng $2.5 \times 10^{13}$ hồng cầu, và chia cho 0,84 cho khoảng $3 \times 10^{13}$ tổng, đúng con số cẩn thận. Hai lối từ những con số khác nhau rơi trong khoảng một hệ số vài lần là dấu của một ước tính vững.

*Có thể sai gì.* Lối khối lượng đọc cao bất cứ khi nào hỗn hợp tế bào thật nhỏ hơn 15 micrômét trung bình, mà nó đúng là thế, vì hồng cầu nhỏ và nhiều. Nếu hai lối của bạn lệch nhau nhiều hơn một hệ số vài lần, hãy kiểm rằng bạn giữ đúng đơn vị, lít và micrômét khối và kilôgam, qua từng bước.

*Tiếp theo.* Giữ con số hồng cầu, khoảng $2.5 \times 10^{13}$. @sec:the-red-cell-majority cho thấy loại này là phần lớn số đếm tế bào của bạn, và @sec:the-ratio-is-about-one đặt tổng cạnh số đếm vi khuẩn của bạn.
:::

::: check chk:f1-11-estimate-count
Ước tính số tế bào trong một cơ thể 60 kilôgam từ khối lượng của nó và một khối lượng tế bào thường khoảng $10^{-12}$ kilôgam. Lời đáp của bạn có rơi trong khoảng một hệ số vài lần của con số cẩn thận 30 nghìn tỷ không?
:::

::: check chk:f1-11-how-counted
Bạn không thể đếm ba mươi nghìn tỷ tế bào từng cái một. Trong một hay hai câu, nói số đếm cẩn thận thực sự được dựng từ các mô của cơ thể thế nào.
:::
