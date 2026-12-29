---
title: Cái giếng ngả vàng
source: content/F7-laboratory-methods/13-antibodies/03-a-well-that-turns-yellow.md
source_hash: "40567780"
translator: agent:f7-ch13
reviewed_by: ""
---

Một bản thấm mất cả một ngày dài và cho bạn mười làn. Nếu bạn có hai trăm mẫu và một câu hỏi thì sao: trong mỗi mẫu có bao nhiêu X? Khi ấy hãy bỏ bản gel. Hãy để protein ngồi dưới đáy một cái giếng nhỏ, và để enzyme trên kháng thể làm ra một chất lỏng có màu.

Hai nhóm có ý tưởng này cùng lúc mà không biết về nhau. Ở Stockholm, Eva Engvall và Peter Perlmann công bố nó năm 1971 [@engvall1971]. Ở Hà Lan, Bauke van Weemen và Anton Schuurs công bố nó cùng năm ấy [@vanweemen1971; @lequin2005]. Trước đó, những lượng nhỏ như vậy được đo bằng nhãn phóng xạ. Enzyme không cần tường chì, và nó không tự phai dần trên kệ theo một chiếc đồng hồ riêng.

::: definition def:f7-13-elisa (ELISA) {lean="none: a term of laboratory practice"}
Trong phép **ELISA**, một protein được giữ trên thành của một cái giếng nhỏ và được tìm ra bằng một kháng thể mang enzyme. Enzyme làm ra màu, và người ta đo màu. Các chữ cái viết tắt cho "enzyme-linked immunosorbent assay", phép đo hấp phụ miễn dịch gắn enzyme.
:::

## Một cái giếng cắt dọc

Dạng tốt nhất dùng hai kháng thể nhắm vào hai mảng của cùng một protein. Một cái bắt, và cái kia làm cho thấy. @fig:f7-13-well (a) cắt dọc một cái giếng như thế.

::: mechanism mech:f7-13-from-protein-to-yellow (Từ một protein đến một giếng vàng)
1. Kháng thể thứ nhất dính vào nhựa. Nó là cái bẫy.
2. Chỗ nhựa còn trống được phủ bằng một protein vô hại, như tờ màng lúc trước.
3. Mẫu được cho vào. X bị bắt ở một mảng, và mọi thứ không bị bắt đều được rửa ra.
4. Bàn tay thứ hai đến, một kháng thể nhắm vào một mảng *khác* của X. Nó mang enzyme, và phần nào còn lỏng thì được rửa ra.
5. Một chất không màu được cho vào, và các enzyme làm nó ngả vàng. Càng nhiều X thì càng nhiều enzyme và càng vàng.

::: figure fig:f7-13-well {fig=f7-13-well width=1 alt="Phía trên, một cái giếng cắt dọc trong năm bước: các kháng thể đứng dưới đáy, protein xám phủ lớp nhựa, X bị bắt, một kháng thể thứ hai mang enzyme ngồi trên X, chất lỏng màu vàng. Phía dưới, một đường cong của số đọc theo nồng độ X trên thang lũy thừa của mười. Nó hình chữ S, dốc ở giữa và phẳng ở hai đầu. Hai đường dẫn từ số đọc 0,21 và 0,63 đến 3 và 9."}
(a) Một cái giếng, cắt dọc. (b) Đường cong của các mẫu đã biết, ví dụ với số liệu tự đặt. Đường cong uốn là đúng, và một cái thước kẻ sẽ sai.
:::
:::

Hai mảng tốt hơn một. Giả sử lọ B là kháng thể mang enzyme và lọ A là cái bẫy. B vẫn sẽ bám vào protein 60 kDa. Nhưng protein này chưa bao giờ bị bắt, và nước đã cuốn nó đi. Giờ một protein sai phải lừa được hai bàn tay cùng lúc.

## Đường cong không phải là đường thẳng

Một cái máy chiếu ánh sáng qua giếng và cho biết [[absorbance|độ hấp thụ]]. Để đổi nó thành một lượng, bạn đổ vào vài giếng những lượng X đã biết, như ở Chương 1. Ở đó các mẫu đã biết nằm trên một [[calibration-line|đường chuẩn]] thẳng. Ở đây thì không.

::: example ex:f7-13-read-the-curve (Đọc đường cong)
*Ví dụ với số liệu tự đặt.* Sáu giếng có lượng đã biết:

| X, ng/mL | 1 | 3 | 10 | 30 | 100 | 300 |
| --- | --- | --- | --- | --- | --- | --- |
| Số đọc | 0,06 | 0,21 | 0,69 | 1,48 | 2,20 | 2,47 |

Nấm men mát trong ví dụ xuyên suốt cho 0,21, 0,18 và 0,24 ở ba mẻ cấy, trung bình là 0,21. Nấm men ấm cho 0,60, 0,68 và 0,61, trung bình là 0,63. Từ đường cong ở @fig:f7-13-well bạn đọc được $\qty{3}{ng/mL}$ cho dịch mát và $\qty{9}{ng/mL}$ cho dịch ấm. Vậy X tăng $9/3 = 3.0$ lần. Ở đây các số đọc có cùng tỉ số, $0.63/0.21 = 3.0$, vì cả hai nằm ở phần dưới, nơi đường cong còn gần như thẳng.

*Giờ đến đầu trên.* Từ 100 đến 300 lượng tăng gấp ba, mà số đọc chỉ tăng $2.47/2.20 = 1.12$ lần. Người kẻ một đường thẳng từ số không qua điểm thứ ba có độ dốc $0.69/10 = 0.069$. Họ sẽ đổi số đọc 2,20 thành $2.20/0.069 = 31.9$ thay vì 100.
:::

Vì sao nó uốn? Ở trên cùng, mọi cái bẫy đều đã có chủ. Thêm X nữa thì không còn chỗ, và nó bị rửa ra. Ở dưới cùng, một ít enzyme dính vào thành giếng mà không cần X, và số đọc nhỏ chìm trong phần sót lại ấy. Vậy đường cong có sàn, có dốc và có trần. Bạn chỉ được đọc trên dốc.

Bạn làm gì với một mẫu ở trần? Bạn pha loãng nó, ví dụ mười lần, đo lại rồi nhân với mười.

## Được gì và mất gì

Cái giếng cho một con số cho mỗi mẫu, và làm thế với hàng trăm mẫu trong một ngày. Nhưng trong nó không có thang. Thứ gì giữ enzyme cũng được tính là X.

::: example ex:f7-13-one-colour-for-two (Một màu cho hai protein)
*Ví dụ với số liệu tự đặt.* Hãy để toàn bộ dịch nấm men dính vào nhựa, không có cái bẫy nào, và dùng lọ B. Theo đơn vị của bản thấm ở @ex:f7-13-read-the-sheet, giếng mát nhận 100 từ X và 200 từ protein 60 kDa. Giếng ấm nhận 300 và 200. Màu cộng chúng lại:
$$ (300 + 200)/(100 + 200) = 1.67 $$
Một mức tăng gấp ba có thật trông như chưa đến gấp đôi. Trên bản thấm, cùng cái lọ ấy cho câu trả lời đúng, vì ở đó hai protein đứng ở hai độ cao khác nhau.
:::

Đây là câu trả lời cho câu dự đoán thứ nhất. Một tín hiệu sai mà đều không làm mức tăng lớn hơn. Nó che mức tăng đi.

Còn một lỗi nữa nằm trong mẫu. Dịch của tế bào có thể chứa thứ gì đó quấy rầy enzyme hay làm lỏng các bàn tay. Phép thử cho chuyện này là cách thêm chuẩn của Chương 2: bạn thêm một lượng X đã biết vào một phần của mẫu, rồi xem có tìm lại đủ không.

*Cái gì được đo?* Màu vàng của chất lỏng. *Cái gì được giả định?* Rằng enzyme chỉ đứng trong giếng ở nơi có X, và rằng X trong mẫu xử sự như X trong các giếng đã biết. *Nó hỏng ra sao?* Một protein sai, một cái đáy đã đầy, một thứ dịch quấy rầy. *Người đọc nên đòi xem gì?* Đường cong cùng các điểm của nó, các giếng không có X, dịch của chủng mất gene, và kết quả của phép thêm chuẩn.

::: check chk:f7-13-at-the-ceiling
Hai mẫu cho 2,45 và 2,47. Một báo cáo viết: "Cả hai chứa cùng một lượng X." Hãy dùng đường cong ở @fig:f7-13-well. Sai ở đâu, và nên làm gì?
:::

::: check chk:f7-13-two-patches
Một tế bào cắt X ở giữa. Cái bẫy bám vào nửa trước và kháng thể kia bám vào nửa sau. Cái giếng báo gì? Một bản thấm sẽ cho thấy gì, với một trong hai kháng thể?
:::
