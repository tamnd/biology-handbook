---
title: Một trăm người
source: content/F12-everyday-biology/14-vaccines-and-medicines/04-medicines-one-hundred-people.md
source_hash: 936f3e29
translator: agent:f12-ch14
reviewed_by: ""
---

"Giảm hẳn một phần tư!", tấm áp phích quảng cáo thuốc ở bến xe buýt nói. Một gia đình cười trên bãi biển. Nếu tiền thuê nhà của bạn giảm một phần tư, bạn sẽ nhảy cẫng lên.

Bây giờ hãy hỏi tấm áp phích một câu: một phần tư của cái gì?

## Đếm những người tí hon

@fig:f12-14-hundred cho thấy một trăm người dùng loại thuốc này trong một năm. Các con số là tự đặt, và không thuộc về thuốc nào có thật. Không có thuốc, 4 trong 100 người sẽ mắc bệnh. Có thuốc thì 3.

::: figure fig:f12-14-hundred {fig=f12-14-hundred width=1 alt="Một trăm người tí hon xếp thành mười hàng, mỗi hàng mười người. Chín mươi tư người có màu nhạt, họ vẫn khoẻ dù có thuốc hay không. Ba người màu đậm: có thuốc hay không họ đều mắc bệnh. Một người màu đỏ đứng trong một vòng tròn: người ấy khoẻ nhờ thuốc. Hai người có dấu chéo: họ bị tác dụng phụ. Bên cạnh là bốn số đếm 94, 3, 1 và 2."}
Một trăm người dùng một loại thuốc. Một người được giúp, hai người bị hại đôi chút, còn với những người khác thì chẳng có gì thay đổi. Các con số là tự đặt.
:::

Với 94 người, thuốc không làm gì: không có nó họ cũng khoẻ. Và 3 người vẫn mắc bệnh dù đã dùng thuốc.

Tấm áp phích không sai. Ba ít hơn bốn một phần tư. Cách nói này là *nguy cơ tương đối*: nguy cơ mới lớn bao nhiêu, đo so với nguy cơ cũ? Nhưng còn cách nói thứ hai, và tấm áp phích bỏ nó ra ngoài.

::: definition def:f12-14-absolute-risk-reduction (Mức giảm nguy cơ tuyệt đối) {lean="none: a definition in words; no formal statement is made"}
**Mức giảm nguy cơ tuyệt đối** là số người trong 100, hoặc trong 1 000 người, tránh được bệnh nhờ cách điều trị. Đó là số ca khi không điều trị trừ đi số ca khi có điều trị, với những nhóm có cùng cỡ.
:::

Ở đây nó là $4 - 3 = 1$ trên 100. Nói cách khác, khoảng một trăm người dùng thuốc để một người tránh được bệnh.

Cùng là một phần tư, nhưng có thể nhỏ hoặc lớn. Hãy lấy một bệnh xảy ra ở 40 trong 100 người, và một loại thuốc đưa nó xuống 30. Lại là giảm một phần tư, nhưng giờ 10 trong 100 người tránh được bệnh. Tấm áp phích thì vẫn nói y như thế.

Nhìn hình, không ai nói được với bạn là thuốc có đáng dùng không. Nếu bệnh nặng và tác dụng phụ chỉ là khô miệng, thì một trong một trăm có thể là lí do tốt. Nếu một bên là sổ mũi và bên kia là ngã cầu thang, thì không. Việc này cần một người biết rõ bạn. Nhưng bạn có thể mang theo câu hỏi: *trong 100 người như tôi, thuốc giúp được bao nhiêu người, và làm hại bao nhiêu người?*

## Cùng một thử nghiệm, nghìn lần

Trong hình, ta nhìn thấy cả hai cuộc đời của cùng một trăm người. Một thử nghiệm thật có hai nhóm gồm những người khác nhau, và do tình cờ, một nhóm có thể gặp vận kém hơn.

::: simulation sim:f12-14-hundred (Một trăm người, và những thử nghiệm ở ba cỡ) {sim=hundred}
Chương trình vẽ một trăm người. Rồi nó chơi những thử nghiệm mà trong đó thuốc thật sự đưa nguy cơ từ 4 trong 100 xuống 3 trong 100. Với 100 người mỗi nhóm, thuốc trông tốt hơn trong 59 trên 100 thử nghiệm. Trong 41 thử nghiệm còn lại, nó trông vô dụng hoặc thậm chí có hại. Với 1 000 người mỗi nhóm, nó trông tốt hơn trong 88 trên 100 thử nghiệm, và với 10 000 người thì trong mọi thử nghiệm đã chơi.

*Điều nó bỏ qua.* Người ta ốm nặng đến đâu, và ai bỏ thuốc giữa chừng. Ngoài đời, nguy cơ cũng khác nhau giữa người này và người kia.

*Điều nên thay đổi.* `-without 40 -with 30` là căn bệnh phổ biến ở trên. `-with 4` là một loại thuốc không làm gì cả. Thế mà nó vẫn trông tốt hơn trong 45 trên 100 thử nghiệm nhỏ.
:::

Vậy một thử nghiệm nhỏ về một tác dụng nhỏ không khác tung đồng xu là mấy. Một nghiên cứu nhỏ đơn lẻ không nên làm bạn đổi bữa sáng.

## Một bảng số liệu thật

*Virus rota* làm trẻ nhỏ nôn và tiêu chảy, và điều tệ nhất là mất nước. K. Zaman và các cộng sự thử một vaccine chống virus này ở hai nơi, tại Bangladesh và tại Nha Trang, Việt Nam. Các em bé được rút thăm để nhận vaccine hoặc giả dược, ba lần. Trong khoảng 500 ngày, người ta đếm xem bao nhiêu em bị bệnh nặng do virus này [@zaman2010]. @fig:f12-14-four-numbers ghi các số đếm.

::: figure fig:f12-14-four-numbers {fig=f12-14-four-numbers width=1 alt="Một bảng hai hàng hai cột, vẽ thành bốn ô. Vaccine: 38 bé bệnh nặng, tổng số 991 bé. Giả dược: 71 bé bệnh nặng, tổng số 978 bé. Bên phải mỗi hàng là một khối một trăm chấm nhỏ: 4 chấm đỏ đậm ở hàng vaccine và 7 chấm ở hàng giả dược."}
Bốn con số của một thử nghiệm thật [@zaman2010], và cũng các số ấy tính trên 100 bé, đã làm tròn.
:::

::: lab lab:f12-14-trial-table (Đọc bảng của một thử nghiệm) {kind=data data=rotavirus-trial minutes=30}
*Câu hỏi.* Trong 100 em bé, vaccine đã giúp bao nhiêu em tránh được bệnh nặng?

*Tiên đoán của bạn.* Trong nhóm giả dược, 71 trên 978 em bị bệnh nặng. Hãy viết ra điều bạn đoán: trong 100 em bé, vaccine giúp được bao nhiêu em?

*Các bước.* Bốn con số nằm trong @fig:f12-14-four-numbers.

1. Lấy số bé bị bệnh chia cho tổng số bé của hàng, rồi nhân với 100. Làm như vậy cho cả hai hàng.
2. Lấy hiệu. Đó là mức giảm nguy cơ tuyệt đối, tính trên 100 bé.
3. Lấy 100 chia cho hiệu ấy. Đó là số bé được cho vaccine ứng với mỗi bé tránh được bệnh.
4. Lấy số trên 100 khi có vaccine chia cho số khi không có. Bệnh còn lại mấy phần?
5. Bây giờ đến cái hại. Trong vòng 14 ngày sau một liều, 25 trên 1 017 bé có vaccine và 20 trên 1 018 bé dùng giả dược gặp một biến cố nặng thuộc bất kì loại nào, chẳng hạn viêm phổi. Hãy làm cùng phép tính ấy.

*Điều bạn sẽ thấy.* Có vaccine, 3,8 trên 100 bé bị bệnh nặng, không có thì 7,3. Vậy 3,4 trên 100 bé tránh được bệnh (3,5 nếu bạn làm tròn trước), và cứ khoảng 29 bé có vaccine thì một bé tránh được. Bệnh còn lại khoảng một nửa. Tấm áp phích sẽ nói: "Giảm gần một nửa!" Các biến cố nặng là 2,5 và 2,0 trên 100. Sự tình cờ thường tạo ra một chênh lệch nhỏ như vậy.

*Điều gì có thể sai.* Bài báo ghi giảm 48 phần trăm chứ không phải 47, vì nó còn tính mỗi bé được theo dõi bao nhiêu ngày. Theo bài báo, giá trị thật có thể nằm giữa 22 và 66 phần trăm. Tiền cho thử nghiệm đến từ một tổ chức y tế và từ hãng làm ra vaccine, và bản báo cáo nói rõ điều đó.
:::

::: check chk:f12-14-two-ways
Mỗi năm một bệnh xảy ra ở 10 trong 100 người. Có thuốc thì ở 5 trong 100 người. Hãy nói kết quả theo cả hai cách.
:::

::: check chk:f12-14-small-trial
Anh họ bạn gửi cho bạn một nghiên cứu về một loại trà trên hai mươi người. Những người uống trà ít bị cảm hơn. Mô phỏng ở trên gợi cho bạn hỏi điều gì?
:::

*Ở nhà.* Lần tới, khi một quảng cáo đưa cho bạn một phần, như "một nửa" hay "giảm 30 phần trăm", hãy tìm dòng chữ nhỏ và tìm xem đó là phần của con số nào.

Trong bài thực hành, cái hại quá nhỏ để nhìn thấy. Nhưng một cái hại xảy ra ở một trong mười nghìn em bé thì sao? Trong thử nghiệm này nó sẽ lẩn mất. Đã có lần nó lẩn mất thật.
