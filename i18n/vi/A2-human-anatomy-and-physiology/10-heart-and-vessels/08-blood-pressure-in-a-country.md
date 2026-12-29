---
title: Huyết áp của một đất nước
source: content/A2-human-anatomy-and-physiology/10-heart-and-vessels/08-blood-pressure-in-a-country.md
source_hash: "54f6810a"
translator: agent:a2-ch10
reviewed_by: ""
---

Một điều dưỡng quấn vòng băng quanh cánh tay bạn và đọc hai con số. Chúng cao hay thấp? Bạn chỉ nói được điều đó khi biết số của những người khác. Làm sao đo cả một đất nước hơn 300 triệu người? Ta hỏi vài nghìn người trong số họ, và ta chọn họ một cách cẩn thận.

## Bảy nghìn cánh tay cho 287 triệu người

Cuộc khảo sát NHANES cử các đội đi khắp Hoa Kì. Họ mời những người được chọn theo một kế hoạch, nói chuyện với họ và đo họ. Từ tháng 8 năm 2021 đến tháng 8 năm 2023, họ đo huyết áp bằng vòng băng tự động, ba lần sau năm phút ngồi yên [@nhanes2023bpxo]. Các tệp dữ liệu miễn phí cho mọi người và không chứa tên ai. Bộ dữ liệu `nhanes-pressure` của chúng ta có 7 518 người từ 8 tuổi trở lên, với giới tính, tuổi, chiều cao và trung bình các lần đo của họ. Cuộc khảo sát có hai nhóm giới tính, nữ và nam, và bảng của ta cũng vậy.

Một cột cần được giải thích. Kế hoạch không chọn mọi người với cùng một cơ hội. Nó cố ý mời một số nhóm thường xuyên hơn, chẳng hạn người già, vì nếu không sẽ có quá ít người của nhóm ấy để nói được điều gì. Vậy một hàng không thay cho một người. *Trọng số khảo sát* cho biết hàng ấy thay cho bao nhiêu người của đất nước [@nhanesweights]. Trong tệp của ta, có hàng thay cho chỉ 4 600 người, và có hàng thay cho đến 227 000 người.

::: example ex:a2-10-weights (Hai người và trọng số của họ)
Giả sử một cuộc khảo sát chỉ có hai người. Một người 25 tuổi, có 112 mmHg và thay cho 200 nghìn người. Người kia 75 tuổi, có 130 mmHg và thay cho 50 nghìn. Trung bình thường là $(112 + 130)/2 = 121$. Đất nước có số người giống người thứ nhất nhiều gấp bốn lần, nên trung bình có trọng số là $(200 \times 112 + 50 \times 130)/250 = 115.6$. Trung bình thường trả lời câu hỏi "trung bình của những người đã đến là bao nhiêu?". Trung bình có trọng số trả lời câu hỏi "trung bình của đất nước là bao nhiêu?".
:::

## Đến lượt bạn

Bạn có thể làm bài thực hành này bằng giấy bút với bảng nhỏ, hoặc bằng một chương trình với cả tệp.

::: lab lab:a2-10-pressure-in-a-country (Huyết áp và tuổi trong một đất nước) {kind=data data=nhanes-pressure minutes=60}
*Câu hỏi.* Huyết áp tâm thu và tâm trương của người lớn thay đổi theo tuổi ra sao, và trọng số khảo sát làm thay đổi trung bình của đất nước bao nhiêu?

*Tiên đoán của bạn.* Hãy phác hai đường theo tuổi từ 18 đến 80, mỗi con số một đường. Cả hai có đi lên không? Rồi đoán: trung bình có trọng số của mọi người lớn cao hơn hay thấp hơn trung bình thường?

*Làm.*

1. Bảng cho trung bình của từng nhóm tuổi, có trọng số, gồm cả phụ nữ và đàn ông.

| Tuổi | Số người được đo | Thay cho (triệu) | Tâm thu (mmHg) | Tâm trương (mmHg) |
| --- | --- | --- | --- | --- |
| 18 đến 29 | 882 | 48,4 | 112,1 | 69,9 |
| 30 đến 39 | 868 | 42,7 | 114,5 | 74,8 |
| 40 đến 49 | 769 | 38,0 | 118,9 | 77,5 |
| 50 đến 59 | 913 | 41,9 | 123,9 | 78,1 |
| 60 đến 69 | 1 448 | 39,1 | 127,2 | 75,8 |
| 70 đến 79 | 923 | 24,5 | 130,3 | 71,7 |
| từ 80 trở lên | 320 | 10,7 | 135,2 | 69,8 |

2. Vẽ cả hai cột theo tuổi, trên cùng một tờ giấy.
3. Ở mỗi hàng, lấy số tâm thu trừ số tâm trương. Hiệu này là *hiệu áp*. Vẽ nó thành đường thứ ba.
4. Tính trung bình huyết áp tâm thu của mọi người lớn theo hai cách: một lần lấy số người được đo làm trọng số, và một lần lấy số triệu người.
5. Nếu dùng chương trình: đọc `extract/people.csv` và làm bước 4 với từng hàng và trọng số riêng của nó. Rồi vẽ lại cho phụ nữ và cho đàn ông.

*Phân tích.* Hãy nói mỗi điều bằng một câu: số nào tăng suốt, số nào quay đầu, và ở tuổi nào. So hai trung bình của bước 4, và giải thích dấu của hiệu từ hai cột đầu.

*Điều bạn sẽ thấy.* Huyết áp tâm thu tăng từ nhóm này sang nhóm kế tiếp, từ 112 lên 135. Huyết áp tâm trương tăng cho đến khoảng 50 đến 60 tuổi rồi giảm. Vì vậy hiệu áp rộng ra từ 42 lên 65 mmHg. Lấy số người làm trọng số thì trung bình là 122,6 mmHg, và lấy số triệu thì là 120,8. Cuộc khảo sát đã mời nhiều người trên 60 tuổi, nên trung bình thường quá cao so với đất nước.

*Điều có thể sai.* Đây là những người khác nhau trong cùng một thời gian, không phải cùng những người ấy khi họ già đi. Một số người uống thuốc huyết áp, và họ nằm trong bảng với con số đã thấp hơn. Việc đến gặp đội đo có thể làm huyết áp tăng. Và ba lần đo trong một ngày không phải là huyết áp của cả một đời.

*Tiếp theo.* Hãy xem các em từ 8 đến 17 tuổi trong tệp. Em cao hơn có huyết áp tâm thu cao hơn, khoảng 2,6 mmHg cho mỗi 10 cm. Đó là do chiều cao, hay do tuổi? Hãy chỉ so những em cùng tuổi.
:::

## Các đường ấy nói gì

@fig:a2-10-nhanes vẽ hai con số cho phụ nữ và đàn ông. Đàn ông trẻ có huyết áp tâm thu cao hơn phụ nữ trẻ, khoảng 11 mmHg ở tuổi 18 đến 29. Sau 70 tuổi thứ tự đã đảo ngược.

::: figure fig:a2-10-nhanes {fig=a2-10-nhanes width=1 alt="Hình a: huyết áp tâm thu trung bình của phụ nữ và đàn ông theo tuổi, có trọng số. Phụ nữ bắt đầu ở 101 milimét thuỷ ngân lúc 8 đến 12 tuổi, có 107 ở 18 đến 29 tuổi, và tăng lên 140 từ 80 tuổi trở lên. Đàn ông bắt đầu ở 103, có 117 ở 18 đến 29 tuổi, và đi ngang ở khoảng 129 từ 60 tuổi trở đi. Hai đường cắt nhau ở khoảng 70 tuổi. Hình b: huyết áp tâm trương trung bình. Cả hai đường tăng từ khoảng 60 lên 77 ở phụ nữ và 79 ở đàn ông lúc 40 đến 59 tuổi, rồi giảm xuống khoảng 70 từ 80 tuổi trở lên."}
Huyết áp trung bình theo tuổi và giới tính ở Hoa Kì, 2021 đến 2023, có trọng số khảo sát: 7 518 người [@nhanes2023bpxo]. (a) Tâm thu. (b) Tâm trương. Điểm cho nhóm từ 80 tuổi trở lên được vẽ ở 83. Mỗi điểm là một trung bình, và từng người nằm xa nó về cả hai phía.
:::

Vì sao ở tuổi già số dưới giảm, trong khi số trên leo lên? Hãy nghĩ đến động mạch chủ đàn hồi. Khi thành của nó cứng dần theo năm tháng, nó nhường ít hơn khi nhát đẩy đến, nên đỉnh cao hơn. Và giữa hai nhát đẩy nó bật về ít hơn, nên đáy thấp hơn. Một nghiên cứu ở thị trấn Framingham theo dõi 2 036 người qua nhiều năm, không ai trong số họ dùng thuốc. Nghiên cứu thấy cùng khúc ngoặt ấy ở cùng những con người ấy, sau 50 đến 60 tuổi [@franklin1997].

Còn từng người nằm cách trung bình bao xa? Trong số đàn ông từ 18 đến 29 tuổi, cứ mười người có một người dưới 105 và một người trên 131 mmHg tâm thu. Trung bình không phải là quy tắc cho một cơ thể. Con số của riêng bạn có nghĩa gì là câu hỏi dành cho bác sĩ hoặc điều dưỡng, những người có thể đo nó nhiều hơn một lần.

::: check chk:a2-10-weights-without
Một người bạn lấy trung bình thường của các tuổi trong tệp và nói: "Người lớn trung bình ở nước này 52 tuổi". Với trọng số thì là 48. Người bạn ấy đã bỏ sót điều gì?
:::
