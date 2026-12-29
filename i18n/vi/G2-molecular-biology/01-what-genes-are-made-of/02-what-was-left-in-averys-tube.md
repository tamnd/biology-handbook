---
title: Thứ còn lại trong ống
source: content/G2-molecular-biology/01-what-genes-are-made-of/02-what-was-left-in-averys-tube.md
source_hash: "7bf6542c"
translator: agent:g2-ch01
reviewed_by: ""
---

Hãy trở lại với cốc thuỷ tinh. Chất lỏng là dịch chiết của tế bào típ III, và nó biến tế bào R sống thành tế bào S típ III. Mọi thứ có trong một tế bào đều có thể ở trong đó: protein, đường, chất béo, hai loại nucleic acid. Một trong số chúng làm việc này. Làm sao tìm ra chất nào?

Bạn có thể tinh sạch chất có hoạt tính rồi hỏi nó là gì. Bạn cũng có thể đi đường ngược lại: phá huỷ lần lượt từng loại phân tử, và xem khi nào hoạt tính mất. Avery, MacLeod và McCarty làm cả hai, trong nhiều năm, tại bệnh viện của Viện Rockefeller [@avery1944].

Hãy nghĩ tới một ngọn đèn tắt đi khi bạn thả vào nhà một con chuột chỉ gặm dây điện. Bạn biết được rằng đèn cần một sợi dây, dù bạn chưa bao giờ nhìn thấy nó. Enzyme là những con chuột như thế. Enzyme có tính đặc hiệu, như Tập M1 đã cho thấy: nó khớp với một loại liên kết trong một loại phân tử, và để yên phần còn lại.

::: definition def:g2-01-nuclease (Nuclease) {lean="none: a term of biochemistry"}
Một **nuclease** là một enzyme cắt chuỗi của nucleic acid. Một *deoxyribonuclease* (DNase) cắt DNA, và một *ribonuclease* (RNase) cắt RNA.
:::

## Làm sạch trước, hỏi sau

Quá trình tinh sạch loại bỏ phần lớn protein và đường của lớp vỏ, và ở cuối là cồn. Những sợi đã quấn quanh đũa được hoà tan trở lại rồi đem thử.

Chúng hành xử như DNA. Các phép thử protein đều âm tính. Phép thử màu với DNA cho màu đậm. Dung dịch đặc và ánh lên như lụa khi khuấy, như dung dịch của những phân tử dài và mảnh vẫn thế. Nó hấp thụ tia tử ngoại mạnh nhất ở bước sóng \qty{260}{nm}, như các nucleic acid. Trong máy li tâm nhanh, mọi thứ di chuyển thành một ranh giới sắc nét, và hoạt tính di chuyển cùng với nó.

Và chỉ cần một chút là đủ.

::: example ex:g2-01-how-little (Bao nhiêu là đủ, và vì sao điều đó chưa kết thúc câu chuyện)
Trong một loạt thử, chất đã tinh sạch có tác dụng ở 4 trên 4 ống, xuống tới 0,01 µg. Ở 0,003 µg nó vẫn có tác dụng ở 2 trên 4 ống, và ở 0,001 µg thì không ống nào. Bốn ống không có chất này vẫn không đổi.

*0,003 µg là bao nhiêu phân tử?* Bài báo cho một khối lượng phân tử cỡ 500 000. Vậy có
$$ \frac{\qty{3e-9}{g}}{\qty{5e5}{g/mol}} \times \const{N_A} = 3.6 \times 10^{9} $$
phân tử trong ống, gần bốn tỉ.

*Bây giờ hãy đóng vai người hoài nghi.* Giả sử một phần nghìn của mẫu là protein, với khối lượng phân tử 50 000. Không phép thử hoá học nào thời ấy tìm ra được nó. Lượng protein ấy vẫn có
$$ \frac{\qty{3e-12}{g}}{\qty{5e4}{g/mol}} \times \const{N_A} = 3.6 \times 10^{7} $$
phân tử, 36 triệu trong một ống. Vậy riêng độ tinh sạch, dù tốt đến đâu, không giải quyết được câu hỏi. (Con số một phần nghìn là số đặt ra. Nó ở đây để cho thấy vấn đề lớn cỡ nào.)
:::

Vì thế mới cần tới enzyme. Chúng không hỏi mẫu sạch tới đâu. Chúng hỏi điều gì xảy ra khi một loại phân tử biến mất.

## Enzyme nào để lại hoạt tính, và enzyme nào phá huỷ nó

::: compare cmp:g2-01-enzymes (Các enzyme đã làm gì với hoạt tính)
| | Nó cắt gì | Hoạt tính sau đó |
| --- | --- | --- |
| Trypsin và chymotrypsin | protein | còn |
| Ribonuclease | RNA | còn |
| Các chế phẩm phosphatase từ xương thỏ và thận lợn | các nhóm phosphate đơn lẻ, và không cắt chuỗi DNA | còn |
| Chế phẩm từ niêm mạc ruột chó | DNA, cùng những thứ khác | mất |
| Huyết thanh tươi của chó hoặc thỏ | DNA, cùng những thứ khác | mất |
| Dịch chiết của phế cầu đã tự tan | DNA, cùng những thứ khác | mất |
:::

Hãy đọc bảng từ trên xuống. Bỏ protein đi, hoạt tính vẫn còn. Bỏ RNA đi, nó vẫn còn. Nó chỉ mất với những chế phẩm cắt được DNA. Các tác giả đã thử từng chế phẩm trên DNA từ một nguồn khác, và danh sách vẫn y như vậy.

Bạn sẽ thấy chỗ yếu. Các chế phẩm ở nửa dưới là chế phẩm thô. Huyết thanh chó chứa hàng trăm protein, và "cùng những thứ khác" là một lỗ hổng lớn trong lập luận. Một trong những thứ khác ấy có thể mới là kẻ thật sự làm mất hoạt tính.

Các tác giả cũng thấy điều đó, và họ tìm ra một phép thử đi vòng qua nó: họ dùng nhiệt.

## Hai huyết thanh mất tác dụng ở hai nhiệt độ khác nhau

Một enzyme bị đun nóng thì mất nếp gấp và ngừng làm việc, và mỗi enzyme có nhiệt độ riêng cho chuyện đó. Bây giờ hãy lấy huyết thanh của một con chó và của một con thỏ, ủ nóng từng phần trong nửa giờ, để nguội, rồi hỏi mỗi phần ba câu. Nó còn cắt DNA không? Nó còn phá huỷ hoạt tính không? Và nó còn cắt một ester giống chất béo không, một việc do enzyme khác trong huyết thanh làm? @fig:g2-01-serum-heat cho các câu trả lời.

::: figure fig:g2-01-serum-heat {fig=g2-01-serum-heat width=1 alt="Hai khung, huyết thanh chó bên trái và huyết thanh thỏ bên phải. Mỗi khung có các hàng cho từng trạng thái của huyết thanh: tươi, đun tới 60 độ, và đun tới 65 độ với thỏ. Các cột hỏi: nó có cắt DNA không, có phá hoạt tính không, có cắt ester không. Huyết thanh chó: tươi có, có, có; đun tới 60 độ không, không, có. Huyết thanh thỏ: tươi có, có, có; 60 độ có nhưng chậm hơn, có, gần như không; 65 độ không, không, không nói. Hai cột đầu khớp nhau ở mọi hàng, còn cột thứ ba đi đường riêng."}
Huyết thanh đun nóng còn làm được gì. Hai cột đầu đi cùng nhau ở mọi hàng. Cột thứ ba đi đường riêng, nên enzyme cắt ester không phải là enzyme làm mất hoạt tính. Hình vẽ các kết quả ghi trong bài báo năm 1944.
:::

::: evidence ev:g2-01-serum-heat (Kẻ làm mất hoạt tính là kẻ cắt DNA)
*Câu hỏi.* Thứ phá huỷ hoạt tính là enzyme cắt DNA trong huyết thanh, hay một thứ khác trong đó?

*Phương pháp.* Các phần huyết thanh chó và thỏ được đun 30 phút ở 60 hoặc 65 °C, để nguội, rồi trộn với chất biến nạp. Cũng các huyết thanh ấy được thử trên DNA đã biết.

*Đối chứng.* Các ống không có huyết thanh, trong đó chất biến nạp lần nào cũng có tác dụng.

*Kết quả.* Huyết thanh chó mất cả hai khả năng ở 60 °C. Huyết thanh thỏ còn cả hai ở 60 °C, dù cắt DNA chậm hơn, và mất cả hai ở 65 °C. Enzyme cắt ester thì ngược lại: ở 60 °C nó gần như mất hẳn trong huyết thanh thỏ và vẫn còn trong huyết thanh chó. Fluoride, chất chặn việc cắt DNA, cũng bảo vệ hoạt tính [@avery1944].

*Loại trừ.* Rằng enzyme cắt ester gây ra điều đó. Bất kì thủ phạm nào khác cũng phải mất tác dụng ở đúng hai nhiệt độ ấy và cũng phải bị fluoride chặn.

*Còn bỏ ngỏ.* Một thủ phạm luôn đi cùng enzyme cắt DNA.
:::

Bạn có thấy sức mạnh của điều này không? Đó không phải một kết quả, đó là một khuôn mẫu. Hai thứ cùng còn và cùng mất ở hai loài vật, ở hai nhiệt độ và với một chất độc thì có lẽ là một.

::: pitfall pit:g2-01-dead-enzyme (Một enzyme không làm gì có thể là enzyme đã hỏng)
"Trypsin không phá huỷ hoạt tính" chỉ có giá trị khi trypsin đang làm việc trong chính ống ấy. Vì vậy phép thử này cần một [[positive-control>|đối chứng dương]]: cùng enzyme, cùng điều kiện, trên một thứ mà nó phải cắt được. Bài báo không dùng được pepsin vì một lí do thuộc loại này. Pepsin chỉ làm việc trong acid, và trong acid hoạt tính tự mất.
:::

## Một trang cuối thận trọng

Ba tác giả kết luận gì? Hãy đọc chính lời họ: "Bằng chứng được trình bày ủng hộ niềm tin rằng một nucleic acid thuộc loại desoxyribose là đơn vị cơ bản của nguyên lí biến nạp của Pneumococcus Típ III" [@avery1944]. *Ủng hộ niềm tin*, và chỉ cho một tính trạng của một vi khuẩn.

Trước đó một trang là mối nghi ngờ, được viết ra sắc hơn hầu hết những người phê bình. Họ viết rằng có thể hoạt tính hoàn toàn không thuộc về nucleic acid. Nó có thể là "do những lượng rất nhỏ của một chất khác bám vào nó, hoặc gắn chặt với nó tới mức không phát hiện được".

Mối nghi ngờ có sức nặng vì điều người ta tin về hai chất này. Protein có hai mươi loại đơn vị cấu tạo, và chúng làm gần như mọi việc trong tế bào. DNA có bốn loại, và nhiều nhà hoá học coi nó là sự lặp đi lặp lại buồn tẻ của bốn thứ ấy. Tập F9 kể câu chuyện đó, và ai tranh luận với ai. Chính các tác giả đã rút ra hệ quả táo bạo, trong một câu có chữ *nếu*. Nếu các kết quả được xác nhận, "phải coi các nucleic acid là có tính đặc hiệu sinh học, mà cơ sở hoá học của nó đến nay chưa được xác định".

Hai năm sau McCarty và Avery lấp lỗ hổng lớn nhất. Họ đã tinh sạch được deoxyribonuclease. Những lượng cực nhỏ của nó làm mất hoạt tính, hoàn toàn và vĩnh viễn [@mccarty1946]. Vẫn có thể có một vết protein trong mẫu. Nhưng bây giờ protein ấy phải là thứ bị phá huỷ bởi một enzyme cắt DNA.

::: check chk:g2-01-rnase-too
Giả sử ribonuclease đã phá huỷ hoạt tính còn deoxyribonuclease thì không. Bạn sẽ kết luận gì, và bạn sẽ đòi đối chứng nào trước tiên?
:::

::: check chk:g2-01-one-temperature
Hãy hình dung người ta chỉ thử huyết thanh chó, lúc tươi và ở 60 °C. Kết luận nào sẽ yếu hơn, và vì sao huyết thanh thỏ giúp được?
:::

::: check chk:g2-01-whose-doubt
Hãy nêu một mối nghi ngờ mà bài báo năm 1944 để lại, và nói công trình năm 1946 có xoá được nó không.
:::
