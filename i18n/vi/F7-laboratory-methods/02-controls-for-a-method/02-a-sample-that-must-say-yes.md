---
title: Một mẫu phải nói có
source: content/F7-laboratory-methods/02-controls-for-a-method/02-a-sample-that-must-say-yes.md
source_hash: "288560dd"
translator: agent:f7-ch02
reviewed_by: ""
---

Một làn không có gì có khi lại là kết quả nguy hiểm hơn. Hãy hình dung một bản gel mà A, B và C đều tối. Lò bánh mừng. Nhưng một làn tối có hai cách đọc: không có lúa mì, hoặc phương pháp đã ngủ quên. Một chai bị bỏ sót hay một ngọn đèn đã tắt cũng cho bạn ba làn tối.

Tập F4 có câu trả lời đầu tiên, [[positive-control|đối chứng dương]]. Đó là một mẫu mà bạn biết chắc nó phải nói có. Ở lò bánh, đó là bột lúa mì. Nếu lúa mì có vạch, phương pháp đã thức. Nếu lúa mì cũng tối, bản gel không nói gì cả, và không ai được mừng.

*Cái gì được đo* trong một làn phải nói có? Cũng là thứ được đo ở các làn khác. *Cái gì được giả định?* Rằng nó cũng khó thấy như thứ thật. Ở đây một kế hoạch cẩu thả có thể đi sai. Bột lúa mì nguyên chất chứa nhiều lúa mì gấp nghìn lần bột yến mạch chỉ lẫn một chút. Một phương pháp đã mỏi vẫn có thể thấy trận lụt và bỏ sót dấu vết. Vậy một mẫu tốt cho chỗ này là một mẫu yếu: bột yến mạch được cố ý trộn thêm một ít lúa mì, gần với lượng nhỏ nhất còn đáng kể.

## Khi chính mẫu chặn phương pháp

Có một kẽ hở mà bột lúa mì không lấp được. Nó nằm trong một ống khác. Biết đâu có thứ gì đó trong bột yến mạch C chặn enzyme. Khi ấy ống lúa mì chạy tốt, ống của C tối, và C vẫn có thể đầy lúa mì.

Nhiều mẫu mang theo những chất làm ngừng việc chép: mẫu máu, mẫu đất, thức ăn, cây cỏ. Một bài tổng quan về các chất ấy cảnh báo hậu quả: một mẫu bị gọi là không có thứ mà nó đang chứa [@schrader2012]. Lối ra là đặt câu hỏi ngay bên trong cái ống đáng ngờ.

::: definition def:f7-02-spike (Đối chứng thêm chuẩn) {lean="none: a term of laboratory practice"}
Một **đối chứng thêm chuẩn** là một phần thứ hai của mẫu, được thêm một lượng đã biết của thứ cần đo. Số đọc của phần này, trừ đi số đọc của mẫu, cho biết phương pháp tìm lại được bao nhiêu của lượng đã thêm *trong chính mẫu này*.
:::

Đối chứng này làm được nhiều hơn là nói có hay không. Nó cho một con số.

::: example ex:f7-02-spike (Bốn mươi đáng lẽ là sáu mươi)
Một trường hợp tự đặt. Một mẫu đọc được 40 đơn vị. Bạn chia đôi mẫu và thêm 100 đơn vị của cùng chất ấy vào nửa thứ hai. Đáng lẽ nó phải đọc 140. Nó đọc 105.

Trong 100 đơn vị đã thêm, bạn tìm lại được $105 - 40 = 65$. Vậy phương pháp tìm thấy phần
$$ 65/100 = 0.65 $$
của những gì có ở đó. Nếu chất vốn có trong mẫu từ đầu cũng chịu cảnh như vậy, thì số đọc 40 ứng với
$$ 40/0.65 = 61.5 $$
đơn vị.
:::

Câu cuối có một chữ "nếu", và đó là chỗ yếu của việc thêm chuẩn. Chất thêm vào nằm tự do trong ống. Thứ mà bạn tìm có thể nằm trong một tế bào có vách chắc. Khi một nửa số tế bào không mở, phần thêm vào vẫn được tìm lại trọn vẹn, đối chứng nói 100 phần trăm, và một nửa của thứ thật vẫn ở trong tế bào. Lượng thêm vào chỉ thử những bước đến sau nó. Vì vậy một kế hoạch cẩn thận thêm nó càng sớm càng tốt.

## Một cái cây nhỏ cho một làn tối

Dùng hai đối chứng cùng nhau, và một làn tối có một nghĩa rành mạch.

::: example ex:f7-02-dark-lane (Một làn tối có nghĩa gì)
Làn của mẫu tối. Hãy hỏi hai câu, câu này sau câu kia.

1. Mẫu phải nói có có vạch không? Nếu không, dừng lại. Phương pháp đã ngủ quên trong lần chạy này, và không được đọc làn nào.
2. Nó có vạch. Giờ hãy nhìn phần mẫu đã thêm chuẩn. Nếu phần này tối, có thứ gì đó trong mẫu chặn phương pháp. Hãy làm sạch mẫu hoặc pha loãng nó, rồi đo lại.
3. Cả hai đều có vạch. Khi ấy làn tối có nghĩa là: ít hơn mức mà phương pháp tìm thấy được. Nó không có nghĩa là bằng không.
:::

Dòng cuối đáng nhìn lại lần nữa. Một phương pháp có một [[limit-of-detection|giới hạn phát hiện]], mà Chương 1 giải thích. "Không tìm thấy" là một câu nói về cả phương pháp lẫn mẫu. Một báo cáo trung thực viết "ít hơn chừng này", và một người đọc cẩn thận hỏi con số ấy khi nó vắng mặt.

::: check chk:f7-02-weak-or-strong
Bạn tìm một dấu vết protein trong sữa. Cho mẫu phải nói có, bạn có thể lấy protein tinh sạch với lượng lớn, hoặc sữa có thêm một ít protein ấy. Bạn chọn mẫu nào, và mẫu kia không cho thấy điều gì?
:::

::: check chk:f7-02-spike-too-high
Một mẫu đọc 20 đơn vị, và khi thêm 50 đơn vị thì đọc 90. Bao nhiêu phần của lượng thêm vào được tìm lại? Vì sao lại có thể có một con số như thế?
:::
