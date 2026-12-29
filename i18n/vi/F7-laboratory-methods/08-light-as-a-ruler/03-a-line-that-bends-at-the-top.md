---
title: Một đường thẳng cong đi ở phía trên
source: content/F7-laboratory-methods/08-light-as-a-ruler/03-a-line-that-bends-at-the-top.md
source_hash: "ecc473f8"
translator: agent:f7-ch08
reviewed_by: ""
---

Có người đo tế bào nấm men trong một ống, giờ này qua giờ khác. Các con số tăng: 0,2, 0,4, 0,8. Rồi chúng dừng ở gần 1,5. Các tế bào đã ngừng lớn lên chưa? Có thể. Hoặc cái máy đã thôi theo kịp chúng.

Một cái máy in ra con số cho mọi ống, kể cả một ống mực. Nó có thể sai theo ba cách.

## Tối quá nên không đếm được

Ở $A = 1$ một phần mười ánh sáng đến nơi. Ở $A = 3$ là một phần nghìn, và ở $A = 4$ là một phần mười nghìn. Chính đầu dò cũng tạo ra một dòng điện nhỏ trong bóng tối. Ở độ hấp thụ cao, dòng tối này lớn bằng tín hiệu, và kết quả nhảy từ lần đọc này sang lần đọc khác. Sai số này là nhiễu: bạn thấy nó khi đo hai lần.

Ở đầu kia, gần $A = 0.01$, mẫu và mẫu trắng khác nhau hai phần trăm, và một dấu vân tay cũng làm được chừng ấy. Vậy các số đọc tốt nhất nằm trong khoảng từ 0,1 đến 1.

## Ánh sáng đi đường vòng

Sai số thứ hai tệ hơn, vì nó không nhảy. Trong máy nào cũng có một ít ánh sáng tới đầu dò mà không đúng màu hoặc không đi qua mẫu. Nó đến từ vết xước, bụi và các mép, và được gọi là *ánh sáng lạc*. Một chất màu lấy hết màu đỏ cũng không thể lấy thứ ánh sáng chưa hề gặp nó. Vì vậy đầu dò không bao giờ thấy tối hoàn toàn.

Giả sử ánh sáng lạc bằng 1 phần trăm ánh sáng của mẫu trắng. Mẫu có đen đến đâu thì phần đi qua cũng không thể xuống dưới khoảng 0,01, và vì vậy màn hình không thể lên quá 2 bao nhiêu. @fig:f7-08-line-that-bends cho thấy cái trần này.

::: figure fig:f7-08-line-that-bends {fig=f7-08-line-that-bends width=1 alt="Biểu đồ của độ hấp thụ máy hiện theo độ hấp thụ thật, cả hai từ 0 đến 4. Một đường thẳng đứt nét ứng với không có ánh sáng lạc. Đường cong cho 0,1 phần trăm phẳng ra gần 3, và đường cong cho 1 phần trăm phẳng ra ở 2. Một chấm trên đường ấy nằm ở giá trị thật 3 và giá trị hiện ra 1,96. Một dải xám từ 0,1 đến 1 được ghi là đọc được."}
Thứ mà màn hình hiện ra với một độ hấp thụ thật, tính cho ánh sáng lạc bằng 0,1 và 1 phần trăm ánh sáng của mẫu trắng. Cái chấm là trường hợp của ví dụ.
:::

::: example ex:f7-08-stray-light (Một mẫu đen cho ra 1,96 như thế nào)
Một mẫu có độ hấp thụ thật là 3, và ánh sáng lạc bằng 1 phần trăm ánh sáng trong mẫu trắng. Lấy 1 cho phần ánh sáng đi qua mẫu trắng đúng đường.

*Mẫu trắng* cho $1 + 0.01 = 1.01$. *Mẫu* cho $10^{-3} + 0.01 = 0.011$. Máy làm phép chia:
$$ T = \frac{0.011}{1.01} = 0.0109. $$
Màn hình hiện $-\log_{10} 0.0109 = 1.96$. Con số ấy đứng yên, và nó sai mất một phần ba. Với độ hấp thụ thật là 1, cùng cái máy ấy hiện 0,96.
:::

Kết quả sai này có một dấu hiệu rõ: *đường nằm ngang ra*. Đối chứng thì rẻ như nước. Hãy pha loãng mẫu còn một nửa bằng chính chất lỏng ấy và đo lại. Nếu số đọc giảm còn một nửa, bạn đang ở phần thẳng. Nếu nó hầu như không giảm, con số đầu tiên là giới hạn của máy chứ không phải tính chất của mẫu.

::: check chk:f7-08-dilute-once
Một mẫu cho 1,9. Pha loãng còn một phần mười, nó cho 0,31. Độ hấp thụ của mẫu chưa pha loãng là bao nhiêu, và số đọc đầu tiên sai ở đâu?
:::

## Một cái ống đục

Tế bào nấm men trong nước hầu như không có màu. Vậy mà một ống đầy chúng trông như sữa, và máy hiện 0,8. Ánh sáng đã đi đâu?

Nó đã bị hất sang bên. Một tế bào bẻ ánh sáng khác với nước quanh nó, và một phần ánh sáng rời chùm theo một hướng mới. Đó là sự *tán xạ*. Hầu như không có gì bị hấp thụ. Ánh sáng đã trượt khỏi đầu dò, như @fig:f7-08-take-or-turn-aside cho thấy.

::: figure fig:f7-08-take-or-turn-aside {fig=f7-08-take-or-turn-aside width=1 alt="Ba cái cốc với năm tia đỏ song song từ bên trái và một đầu dò ở bên phải. Ở a, chất màu, ba tia dừng ở các chấm sẫm và hai tia tới đầu dò. Ở b, ít tế bào, ba tia bị hất sang bên ở các tế bào và hai tia tới đầu dò. Ở c, nhiều tế bào, một tia đi thẳng, và một tia bị hất hai lần rồi tới đầu dò."}
Ánh sáng bị lấy đi và ánh sáng bị hất sang bên. Đây là hình vẽ, và các tế bào to hơn thật rất nhiều. Đầu dò không phân biệt được a với b. Ở c một tia gặp tế bào thứ hai và bị hất trở lại.
:::

Vì thế với tế bào, con số trên màn hình được gọi là *mật độ quang*, thường đo ở bước sóng \qty{600}{nm}. Khi ít tế bào, nó tăng tỉ lệ thuận với số tế bào. Trong một ống đặc, ánh sáng đã rời chùm có thể bị một tế bào thứ hai hất trở lại, và đường thẳng cong đi. Quan trọng hơn cả, giá trị phụ thuộc vào cái máy. Đầu dò này đứng xa phía sau cuvette và bắt được ít ánh sáng tán xạ, đầu dò khác đứng gần và bắt được nhiều hơn. Vậy 0,8 trên máy này có thể là 0,5 trên máy kia, với cùng những tế bào ấy.

::: evidence ev:f7-08-counting-with-beads (Các phòng thí nghiệm có thống nhất được về số tế bào không?)
*Câu hỏi.* Một vật chuẩn rẻ tiền có thể biến mật độ quang thành một số đếm tế bào mà các phòng thí nghiệm khác so sánh được không?

*Phương pháp.* Jacob Beal và các cộng sự nhờ 244 đội sinh viên đo cùng tám chủng *Escherichia coli* vô hại. Mỗi đội cũng đo các độ pha loãng của những hạt thuỷ tinh tí hon, to cỡ vi khuẩn. Số hạt đã được biết [@beal2020].

*Đối chứng.* Trong mỗi đĩa có một chủng không có protein màu lục và một chủng có một protein đã biết. Cách đếm khuẩn lạc cũng được thử bên cạnh các hạt.

*Kết quả.* Với các hạt, 95,5 phần trăm giá trị của các đội nằm trong khoảng một thừa số 1,2 quanh đường thẳng của chính đội ấy. Số đếm khuẩn lạc khác nhau giữa các đội nhiều hơn hẳn.

*Loại trừ.* Rằng những khác biệt lớn giữa các phòng thí nghiệm chủ yếu đến từ việc làm cẩu thả. Cũng những đội ấy thống nhất với nhau tốt hơn nhiều khi có vật chuẩn tốt hơn.

*Còn bỏ ngỏ.* Một cái hạt không phải là một tế bào, và các tế bào dài tán xạ theo cách khác.
:::

::: pitfall pit:f7-08-bigger-not-more (Mật độ quang cao hơn chưa phải là nhiều tế bào hơn)
Một hình cho thấy mẻ cấy có thuốc có mật độ quang gấp đôi mẻ cấy không có thuốc. Tác giả viết "thuốc làm tăng trưởng gấp đôi". Nhưng ở cùng một mật độ quang, ống chứa hạt nhỏ có nhiều hạt hơn ống chứa hạt lớn [@stevenson2016]. Vậy tế bào to hơn cũng cho hình này, và một thứ thuốc tự nó đục cũng thế. Hãy đòi một số đếm dưới kính hiển vi, và một mẫu trắng có thuốc mà không có tế bào.
:::
