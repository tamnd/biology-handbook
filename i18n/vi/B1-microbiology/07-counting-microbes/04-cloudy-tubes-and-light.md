---
title: Ống nước đục và ánh sáng
source: content/B1-microbiology/07-counting-microbes/04-cloudy-tubes-and-light.md
source_hash: "d4235799"
translator: agent:b1-ch07
reviewed_by: ""
---

Hãy nhỏ một giọt sữa vào một cốc nước và giơ cốc lên trước cửa sổ. Nước đục đi, như có một tấm màn sáng. Không có gì trong đó màu xám. Các giọt mỡ gần như trong suốt, và nước giữa chúng cũng vậy. Nhưng ánh sáng gãy hướng khi đi từ nước vào mỡ rồi lại ra ngoài. Vì vậy mỗi giọt hắt một ít ánh sáng ra khỏi đường đi của nó.

Một mẻ cấy vi khuẩn cũng làm như thế. Lúc chín giờ sáng cái bình còn trong, đến trưa nó có một tấm màn, và buổi chiều bạn không còn đọc được tờ báo qua nó nữa. Ánh sáng là một người đếm không bắt ta đợi.

## Một chùm sáng đếm thế nào

::: definition def:b1-07-turbidity (Độ đục) {lean="none: a term of optics and of the laboratory"}
**Độ đục** là mức độ không trong của một chất lỏng: các hạt trong nó hắt ánh sáng ra khỏi đường đi. Số đo trong phòng thí nghiệm là *mật độ quang* (OD). Nếu một chùm sáng có cường độ $I_0$ đi vào và $I$ đến được ngay phía sau ống, thì
$$ \text{OD} = \log_{10}(I_0/I). $$
:::

Ở OD 1, một phần mười ánh sáng đến nơi, ở OD 2 thì một phần trăm. Phần còn lại không biến mất trong tế bào. Phần lớn nó đã rời ống ở phía bên, như phần (a) của @fig:b1-07-cloudy cho thấy. Vì thế số đọc phụ thuộc vào máy: một đầu dò rộng đặt sát ống bắt được một ít ánh sáng chỉ lệch đi chút ít, còn một đầu dò hẹp ở xa thì không.

Chừng nào chất lỏng còn loãng, số tế bào gấp đôi hắt ra ánh sáng gấp đôi, và OD tăng gấp đôi. Vậy một mẻ cấy mà bạn đã đếm trên lưới cho bạn hệ số cho mọi lần đọc về sau. Người ta quen dùng ánh sáng màu cam có bước sóng \qty{600}{nm}, và khi đó số đọc được gọi là OD600.

::: figure fig:b1-07-cloudy {fig=b1-07-cloudy width=1 alt="Hai phần. Phần a: một cái đèn ở bên trái gửi năm tia song song vào một ống có các que. Hai tia đi qua giữa các tế bào và đến một đầu dò ở bên phải. Ba tia gặp tế bào và rời ống theo một góc, lên hoặc xuống, vượt ngoài đầu dò. Phần b, một đồ thị: trục ngang là thể tích của một tế bào tính bằng femtolit, từ 1 đến 5, và trục đứng là số tế bào trong một mililit ở mật độ quang 1, theo đơn vị một trăm triệu, từ 0 đến 30. Mười chấm có thanh sai số giảm từ khoảng 22 ở 1,5 femtolit xuống khoảng 8 ở 4,4. Một đường cong ứng với tổng thể tích bằng nhau chạy qua chúng."}
Một ống nước đục cho biết gì. (a) Ánh sáng gặp một tế bào thì rời đường đi và trượt khỏi đầu dò. (b) Bao nhiêu tế bào *E. coli* tạo nên OD bằng 1, trong mười cách nuôi [@volkmer2011]. Các thanh sai số là độ lệch chuẩn. Đường cong nối những điểm có cùng tổng thể tích của mọi tế bào, 3,6 microlit trong một mililit.
:::

## Cùng một đám mây từ ít tế bào hơn

Hệ số ấy có luôn như nhau không? Câu hỏi này đã được đặt ra một cách cẩn thận cho một chủng phòng thí nghiệm vô hại.

::: evidence ev:b1-07-size-of-a-cloud (OD bằng 1 có luôn nghĩa là cùng một con số không?)
*Câu hỏi.* OD đếm số tế bào, hay nó đo một thứ khác đi cùng với con số ấy?

*Phương pháp.* Benjamin Volkmer và Matthias Heinemann nuôi *E. coli* theo nhiều cách: với thức ăn giàu, với một loại đường, với thức ăn nghèo, và trong những mẻ cấy đã ngừng mọc. Với mỗi cách, họ đọc OD, đếm tế bào trong một thể tích đã biết, và đo thể tích của từng tế bào [@volkmer2011].

*Đối chứng.* Vi khuẩn và các máy đo vẫn là một, nên chỉ có cách nuôi thay đổi.

*Kết quả.* Trong nước canh giàu tên là LB, OD 1 là 780 triệu tế bào trong một mililit. Với một thức ăn nghèo là pyruvate, nó là 2 100 triệu. Các tế bào trong nước canh thì lớn, mỗi tế bào 4,4 femtolit, còn các tế bào sống bằng pyruvate thì nhỏ, 2,1 femtolit.

*Loại trừ.* Rằng một hệ số từ tế bào sang OD dùng được cho cả một loài. Giữa hai bình này nó thay đổi $2100/780 = 2.7$ lần.

*Còn bỏ ngỏ.* Tổng thể tích của mọi tế bào thay đổi ít hơn số lượng của chúng, và vào khoảng 3,6 microlit trong một mililit ở OD 1. Hình dạng và phần bên trong của tế bào làm ánh sáng thay đổi ra sao thì bảng này không cho biết.
:::

Vậy ánh sáng không thấy con số cũng không thấy tên gọi. Nó gần với việc thấy có bao nhiêu chất tế bào nằm chắn đường. Trong một mẻ cấy đang cạn thức ăn, các tế bào còn phân chia thêm một lúc và nhỏ dần. Số lượng tăng, còn OD hầu như không theo.

## Quá loãng và quá đặc

::: example ex:b1-07-invisible-million (Bao nhiêu vi khuẩn thì không nhìn thấy được?)
*Một triệu.* Trong một ống có 1 000 000 tế bào *E. coli* trong một mililit, nuôi trong nước canh, OD là
$$ 10^6 / (7.8 \times 10^8) = 0.0013. $$
Trong 1 000 phần ánh sáng, $1000 \times 10^{-0.0013} = 997$ phần đến nơi. Không mắt nào thấy được là thiếu ba phần.

*Cái máy.* Một máy đo đơn giản cho thấy từng bậc 0,01. Một bậc là $0.01 \times 7.8 \times 10^8 = 7.8$ triệu tế bào trong một mililit.

*Cái cốc của ta.* Nó có 1 200 000 tế bào trong một mililit, phần lớn nhỏ hơn *E. coli* trong nước canh. Màn hình hiện 0,00. Vậy câu trả lời thứ tư của ta là: ít hơn khoảng 10 000 000.
:::

Đó cũng là một câu trả lời, dưới dạng một giới hạn. Nó còn giải quyết xong dự đoán thứ hai: một triệu vi khuẩn trong một mililit để cho nước vẫn trong như trước. Trong không có nghĩa là trống.

Đầu kia cũng có một cái bẫy. Trong một mẻ cấy đặc, ánh sáng gặp tế bào thứ hai rồi thứ ba, và một phần bị hắt trở lại hướng cũ. Nhiều ánh sáng đến nơi hơn mức đáng có, và số đọc quá thấp. Keiran Stevenson và cộng sự thấy rằng OD chỉ đi theo số lượng trên một đường thẳng đến khoảng 0,2 [@stevenson2016]. Trên mức ấy đường cong xuống. Cách chữa thì đơn giản: pha loãng, đọc, rồi nhân lên. Giả sử một mẻ cấy đặc đọc được 1,20, và một phần của nó với chín phần nước canh trong đọc được 0,18 (số đặt ra). Khi đó $0.18 \times 10 = 1.80$ là con số tốt hơn, và lần đọc trực tiếp đã mất một phần ba.

Hai phòng thí nghiệm vẫn có thể không khớp nhau, vì mỗi máy có đèn riêng, đường đi riêng và đầu dò riêng. Một nghiên cứu với 244 nhóm đã thử nhiều cách để đưa các con số về với nhau. Cách tốt nhất lại rẻ: đọc OD của những hạt silica nhỏ xíu đã biết số lượng, rồi cho kết quả của mẻ cấy là "bằng bấy nhiêu hạt" [@beal2020].

Ánh sáng còn đếm cả những thứ không phải tế bào và những thứ không còn sống. Bụi, đất sét và tế bào chết cũng hắt ánh sáng. Vì vậy độ đục hợp với một chủng thuần khiết trong nước canh trong, theo dõi từng giờ, và ít có ích cho một cốc nước ao. Chương 6, "Vi sinh vật sinh trưởng thế nào", dùng nó cho các đường cong của mình.

::: check chk:b1-07-od-half
OD đi từ 0,05 lên 0,10. Điều gì có lẽ đã xảy ra với số tế bào? Quan sát nào sẽ làm bạn nghi ngờ điều ấy?
:::

::: check chk:b1-07-which-factor
Bạn biết rằng OD 1 là 780 triệu tế bào với *E. coli* trong nước canh. Một người bạn dùng hệ số này cho những tế bào đã đói ba ngày. Số tế bào mà người bạn ấy tính ra quá cao hay quá thấp?
:::

Năm câu trả lời cho cái cốc của ta bắt đầu giống một câu chuyện: 1 200 000 được nhìn thấy, 780 000 còn nguyên vẹn, 4 000 mọc lên, và quá ít đối với ánh sáng. Khoảng cách giữa câu thứ hai và câu thứ ba là lớn nhất. Ai là những kẻ vắng mặt?
