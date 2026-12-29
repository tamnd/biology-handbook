---
title: Hai base có lượng bằng nhau
source: content/G2-molecular-biology/02-the-double-helix/01-equal-amounts-of-two-bases.md
source_hash: "b625b9c5"
translator: agent:g2-ch02
reviewed_by: ""
---

Một dải giấy lọc treo trong một bình thuỷ tinh ở New York. Đó là khoảng năm 1950. Ở đầu trên ai đó đã chấm xuống một giọt, và một dung môi bò qua giọt ấy đi xuống theo tờ giấy. Tờ giấy vẫn trắng, chẳng có gì để nhìn. Nhưng hãy giơ nó trước một ngọn đèn phát tia tử ngoại, và bốn vệt tối hiện ra, vệt này dưới vệt kia. Chúng là adenine, guanine, cytosine và thymine, và chúng đến từ DNA của một con bê.

## Cân bốn chữ cái

Erwin Chargaff, Ernst Vischer, Charlotte Green và những người khác dùng các dải giấy ấy để hỏi một câu giản dị: trong DNA có bao nhiêu mỗi loại base? Công việc có ba bước. Acid nóng cắt các base khỏi đường. [[chromatography|Sắc kí]] trên giấy tách bốn loại ra. Rồi từng vệt được cắt rời và rửa vào một ngăn thuỷ tinh nhỏ, và độ hấp thụ tia tử ngoại của nó cho biết lượng.

Trước đó, phần lớn các nhà hoá học có một hình dung đơn giản. Họ nghĩ DNA lặp đi lặp lại một nhóm bốn, mỗi loại base một lần. Đó là *giả thuyết tetranucleotide*. Nếu nó đúng, mỗi base phải chiếm một phần tư, trong mọi DNA. Và một phân tử lặp lại mãi bốn chữ cái ấy thì không mang được thông điệp nào.

Các con số không đồng ý với nó, như một vi khuẩn cho thấy: trực khuẩn lao gia cầm, loài làm chim mắc bệnh.

::: example ex:g2-02-share-of-each-base (Từ lượng đo được đến tỉ lệ)
Chargaff cho các lượng dưới dạng số mol base trên mỗi mol phosphorus. Với trực khuẩn lao gia cầm, bảng ghi A 0,12, G 0,28, C 0,26 và T 0,11 [@chargaff1950]. Mỗi loại chiếm tỉ lệ nào trong mọi base?

Mỗi nucleotide có một phosphorus và một base, nên bốn con số phải cộng lại thành 1. Chúng cộng lại thành
$$ 0.12 + 0.28 + 0.26 + 0.11 = 0.77. $$
Khoảng một phần tư số base đã mất dọc đường. Nếu cả bốn loại mất theo cùng một mức, bạn tìm được các tỉ lệ khi chia cho tổng:

| Base | Lượng | Tỉ lệ |
| --- | --- | --- |
| A | 0,12 | $0.12/0.77 = 0.156$ |
| G | 0,28 | $0.28/0.77 = 0.364$ |
| C | 0,26 | $0.26/0.77 = 0.338$ |
| T | 0,11 | $0.11/0.77 = 0.143$ |

Bốn phần bằng nhau thì mỗi phần phải là 0,25. A và T khác nhau khoảng một phần mười, G và C cũng vậy. Nhưng G nhiều hơn gấp đôi A.
:::

## Hai con số đi cùng nhau

@fig:g2-02-ratios cho thấy các tỉ số của mười một nguồn, từ bò và lúa mì đến vi khuẩn. Tỉ số của A và G chạy từ 0,4 đến 1,74. Trong hai hàng trên, các chấm đứng thành một đám hẹp quanh số 1.

::: figure fig:g2-02-ratios {fig=g2-02-ratios width=1 alt="Một biểu đồ chấm có ba hàng, mỗi hàng mười một chấm, trên một thang từ 0,4 đến 2. Trong hàng A trên T, mọi chấm nằm giữa 0,95 và 1,12, và trong hàng G trên C, giữa 0,86 và 1,20. Trong hàng A trên G chúng trải từ 0,4, ghi là trực khuẩn lao gia cầm, đến 1,74. Một đường thẳng đứng ở số 1."}
Tỉ số giữa lượng của hai base trong DNA của mười một loại sinh vật. Đường gạch đứng ở chỗ hai lượng bằng nhau. Các giá trị là những số Chargaff in năm 1951 [@chargaff1951; @nelson2013].
:::

::: definition def:g2-02-chargaff-rules (Quy tắc Chargaff) {lean="none: rules read from measured amounts, not a statement of mathematics"}
**Quy tắc Chargaff** nói về DNA hai mạch: lượng A bằng lượng T, và lượng G bằng lượng C. Tỉ lệ của G và C cộng lại thì khác nhau giữa các loài.
:::

Từ quy tắc thứ nhất suy ra quy tắc thứ ba: purin và pyrimidin có mặt với lượng bằng nhau, vì A + G bằng T + C. Vậy một con số mô tả cả thành phần. Nếu G là 0,36 thì C cũng là 0,36, và phần còn lại, 0,28, chia đều cho A và T, mỗi loại 0,14. Đó là câu trả lời cho câu hỏi đầu trong các tiên đoán của bạn. Ta gọi tỉ lệ của G và C cộng lại là *tỉ lệ GC*. Với vi khuẩn này nó là 0,72, còn với người nó vào khoảng 0,41.

::: evidence ev:g2-02-base-amounts (Bốn base có mặt với lượng bằng nhau không?)
*Câu hỏi.* DNA có phải là một chuỗi lặp lại mãi cùng một nhóm bốn base không?

*Mỗi ý tưởng tiên đoán gì.* Một nhóm lặp lại cho 25 phần trăm mỗi loại base. Một chuỗi có thứ tự tự do có thể có những lượng bất kì, và chúng có thể khác nhau giữa các loài.

*Phương pháp.* Erwin Chargaff và cộng sự giải phóng các base bằng acid, tách chúng trên giấy và đo từng loại bằng tia tử ngoại [@chargaff1950].

*Đối chứng.* Những hỗn hợp đã biết của các base tinh sạch đi qua cùng các bước ấy. Và DNA từ những cơ quan khác nhau của cùng một con vật được đem so sánh.

*Kết quả.* Các tỉ lệ khác nhau nhiều giữa các loài, và gần như giống nhau ở gan, lách và tuyến ức của bò. Trong mỗi DNA, A gần bằng T, và G gần bằng C với độ tản mát lớn hơn.

*Loại trừ.* Một nhóm lặp lại có mỗi loại base một lần, trong mọi DNA đã đo.

*Còn bỏ ngỏ.* Vì sao hai cặp ấy bằng nhau. Năm 1950 Chargaff viết rằng các tỉ số ấy đáng chú ý, và chưa ai nói được chúng có hơn một sự tình cờ hay không [@chargaff1950].
:::

Các con số nằm trên mặt giấy in suốt ba năm. Bảng nói *rằng* A bằng T. Nó không nói *vì sao*. Có ít nhất hai cách giải thích. A và T có thể là láng giềng dọc theo một chuỗi, cái này luôn đứng cạnh cái kia. Hoặc chúng có thể đứng đối diện nhau trên hai chuỗi. Để quyết định, ta cần một manh mối về hình dạng.

## Bằng nhau đến mức nào?

Ít tỉ số nào đúng bằng 1,00. Lúa mì cho 1,00 và 0,97, còn nấm men cho 1,20 với G trên C. Đó có còn là quy tắc không? Như bạn đã thấy, có thể mất đến một phần tư số base, và mức mất khác nhau giữa các base. Pyrimidin rời khỏi đường chỉ trong acid mạnh hơn so với purin, mà acid mạnh thì phá huỷ một phần những gì nó giải phóng. Vậy một tỉ số 1,1 có thể do phương pháp mà ra. Một tỉ số 0,4, như của A trên G ở vi khuẩn kia, thì không thể. Ngày nay hệ gene được đọc từng chữ cái, và trong DNA của một nhiễm sắc thể hai mạch, số A bằng số T đến chữ cái cuối cùng.

Phép thử tốt nhất cho một quy tắc là một trường hợp *không* được tuân theo nó, nếu bạn đã hiểu quy tắc. Năm 1959 Robert Sinsheimer khảo sát DNA của phage $\phi$X174, một virus tí hon của vi khuẩn. Các base của nó hoàn toàn không khớp: T nhiều hơn A khoảng một phần ba. Điều này và những thói lạ khác của DNA ấy trở nên hợp lí nếu nó có một mạch chứ không phải hai [@sinsheimer1959]. Vậy sự bằng nhau đến từ việc có hai chuỗi, và với một chuỗi thì nó mất.

::: check chk:g2-02-one-number
Trong DNA của một vi khuẩn, 31 phần trăm số base là A. Hãy cho tỉ lệ của ba base kia. Bạn đã giả định điều gì về DNA ấy?
:::

::: check chk:g2-02-single-strand
Một virus có 24 phần trăm A, 31 phần trăm T, 24 phần trăm G và 21 phần trăm C, đo chính xác đến 1 phần trăm. Bạn kết luận gì về DNA của nó?
:::
