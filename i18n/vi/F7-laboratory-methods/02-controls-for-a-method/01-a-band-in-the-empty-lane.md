---
title: Một vạch trong làn trống
source: content/F7-laboratory-methods/02-controls-for-a-method/01-a-band-in-the-empty-lane.md
source_hash: "fa76f7a6"
translator: agent:f7-ch02
reviewed_by: ""
---

Hãy trở lại bản gel của lò bánh ở @fig:f7-02-opening-plate và hỏi xem bạn thấy gì. Mỗi vạch sáng là một đống mảnh DNA cùng một độ dài. Phương pháp đứng sau nó là [[polymerase-chain-reaction>|PCR]], và Chương 9, Nhân bản DNA, kể nó hoạt động ra sao. Ở đây bạn chỉ cần một điều. Trong mỗi vòng, mỗi mảnh thuộc loại được chọn trong ống có thể được chép một lần. Vậy số mảnh có thể tăng gấp đôi, vòng này sang vòng khác. Cuối cùng các mảnh được xếp theo độ dài trên một bản gel, đó là chuyện của Chương 7, Điện di trên gel.

*Cái gì được đo?* Ánh sáng của một vạch, tức là khối lượng DNA của một độ dài. *Cái gì được giả định?* Rằng mảnh đầu tiên, tổ tiên của mọi bản chép, nằm trong bột. Trong vạch không có gì cho bạn biết điều đó có đúng không. Một bản chép trông vẫn thế, dù tổ tiên của nó đến từ bột, từ không khí hay từ găng tay của người đứng ở bàn.

## Một mảnh lạc là đủ

::: example ex:f7-02-stray-piece (Một mảnh đi được bao xa)
Giả sử mỗi vòng làm số mảnh tăng gấp đôi. Một mảnh DNA lúa mì đi lạc rơi vào ống nước. Sau 30 vòng có
$$ 2^{30} = 1073741824 $$
bản, hơn một nghìn triệu.

Một ống có bột bắt đầu với 1 000 mảnh. Nó đi trước bao xa? Mười vòng nhân đôi biến một thành $2^{10} = 1024$. Vậy ống có mảnh lạc đạt cùng con số ấy muộn hơn khoảng mười vòng, và chỉ thế thôi.

Nếu một vạch nhìn thấy được từ một trăm triệu bản trở lên (một giới hạn tự đặt), thì mảnh lạc hiện ra sau 27 vòng, vì $2^{27} = 134217728$.
:::

Việc nhân đôi không thể kéo dài mãi, vì các viên gạch trong ống cạn dần. Ống đi trước chậm lại, và ống đi sau đuổi kịp. Sau nhiều vòng, hai vạch có thể gần bằng nhau. Đó là câu trả lời cho câu thứ nhất của phần Dự đoán. Vạch của nước yếu hơn, nhưng độ sáng của nó không phải là số đo của chất bẩn. Bạn không thể trừ nó đi. Một ống nước thứ hai, rót trong cùng giờ ấy, có thể đã không dính mảnh nào, hoặc dính ba mảnh.

Năm 1989, Shirley Kwok và Russell Higuchi cảnh báo rằng một chút DNA lạc có thể phá hỏng cả một thí nghiệm, và kể cách giữ nó ở ngoài [@kwok1989].

## Đối chứng đã bắt được nó

Bạn đã biết ý này từ Tập F4. Một [[blank|mẫu trắng]] nhận toàn bộ cách làm, trừ thứ đang được thử. Khi chép DNA, thứ đang được thử là DNA đem đi chép. Nó có tên là *khuôn*, như tấm rập mà người thợ may dựa vào để cắt vải.

::: definition def:f7-02-no-template (Đối chứng không khuôn) {lean="none: a term of laboratory practice"}
Một **đối chứng không khuôn** là một ống nhận mọi thứ mà các ống khác nhận, từ cùng những chai ấy và bởi cùng bàn tay ấy, trừ mẫu có chứa DNA. Thay vào đó nó nhận nước sạch. Nó không được cho vạch nào.
:::

Nó phải đi cùng các mẫu. Một ống nước rót ở phòng khác, hay vào ngày khác, gặp những chai khác và không khí khác. Nó sẽ ra sạch, và chẳng nói gì cho bạn về bản gel của bạn.

Lời nói dối mà nó bắt được gói trong một câu ngắn: *có thứ đã được chép, và thứ đó không đến từ mẫu*. Khi nó có vạch, không ai được dùng các làn kia, và phải làm lại lần chạy với những chai mới. Tệ hơn nữa là bản gel không có làn nước, nơi chính cái vạch ấy đã bị gọi là lúa mì.

## Một làn sạch không nói điều gì

Giờ đến trường hợp tốt. Làn nước tối. Vậy vạch của bột yến mạch B chắc chắn là lúa mì rồi chứ? Chưa. Các mảnh lạc thì hiếm, và chúng rơi đâu thì rơi.

::: example ex:f7-02-clean-by-luck (Sạch nhờ may)
Giả sử, như một trường hợp tự đặt, cứ mười ống thì một ống dính mảnh lạc, mỗi ống theo sự may rủi của riêng nó. Một ống nước ra sạch với xác suất 0,9. Vậy mười lần thì chín lần bạn thấy một đối chứng sạch, dù phòng của bạn bẩn.

Ba ống nước để lộ chất bẩn thường hơn. Cả ba cùng sạch với xác suất
$$ 0.9^3 = 0.729 $$
và ít nhất một ống có vạch với xác suất $1 - 0.729 = 0.271$.
:::

Vậy một làn nước tối làm cho một trận lụt DNA lạc trở nên khó xảy ra, loại nằm sẵn trong một chai và tới mọi ống. Nó không loại trừ được một ống không may. Chống lại chuyện đó có cách khác: một phần thứ hai của cùng thứ bột, được làm riêng ngay từ đầu.

Một làn nước tối cũng không nói gì về chính gói bột. Nếu nhà xay buổi sáng xay lúa mì và buổi chiều xay yến mạch, thì lúa mì nằm trong bột, và phương pháp nói đúng.

## Một mẫu trắng cho không khí

Mẹo này dùng được cả ở nơi chẳng dính gì tới DNA. Những người đếm sợi nhựa li ti trong cá cũng gặp một rắc rối cùng loại: sợi từ quần áo bay trong mọi căn phòng. Charlotte Wesch và cộng sự đặt những tờ giấy lọc sạch, ẩm trong đĩa mở, đúng bằng thời gian mổ một con cá. Không có con cá nào ở đó. Mỗi tờ giấy bắt được từ 0 đến 11 sợi, và trong một phòng thí nghiệm trên bánh xe, 24 trong 27 tờ có ít nhất một sợi. Trên một bàn chỉ có không khí đã lọc, họ chỉ tìm thấy một sợi duy nhất [@wesch2017].

Các tác giả nói rằng con số của họ chỉ đúng cho phòng thí nghiệm của họ. Vậy mỗi phòng thí nghiệm cần cái đĩa mở của riêng mình. Giống như ống nước, nó không hỏi lí do. Len, bụi, một tiếng ho, một cánh cửa: thứ gì lọt vào thì sẽ hiện ra.

::: check chk:f7-02-only-c-dark
Trong một lần chạy khác, các làn A, B và nước có vạch, còn C thì không. Bột lúa mì có vạch. Bạn có được nói rằng gói C không chứa lúa mì không?
:::
