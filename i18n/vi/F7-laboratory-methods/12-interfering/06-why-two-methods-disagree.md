---
title: Vì sao hai phương pháp không khớp nhau
source: content/F7-laboratory-methods/12-interfering/06-why-two-methods-disagree.md
source_hash: "457b6111"
translator: agent:f7-ch12
reviewed_by: ""
---

Hai nhóm lấy đi cùng một bộ phận. Một nhóm báo rằng tế bào ngừng lớn, còn nhóm kia không thấy gì. Cả hai đều làm việc cẩn thận, và cả hai đều có đối chứng. Đây là hai trường hợp như thế, và không trường hợp nào có người thắng.

## Trường hợp MELK

MELK là một protein kinase, một enzyme gắn các nhóm phosphate lên những protein khác. Nó có nhiều trong những tế bào hay phân chia, và vì thế có nhiều trong nhiều khối u. Năm 2014, Yubao Wang và cộng sự vặn nhỏ nó bằng các RNA nhỏ trong những tế bào nuôi cấy lấy từ một loại ung thư vú. Tế bào lớn kém đi. Các tác giả kết luận rằng những tế bào này cần MELK [@wang2014melk]. Đến năm 2018, hơn ba mươi bài báo đã gọi MELK là một điểm có thể nhắm tới của một loại thuốc [@settleman2018].

Năm 2017, Ann Lin và cộng sự dùng Cas9 loại bỏ gene ấy. Họ dùng bảy RNA dẫn đường nhắm vào MELK và ba RNA dẫn đường nhắm vào một chỗ vô hại, mỗi cái trong ba dòng tế bào. Ở một dòng, tế bào với RNA dẫn đường vô hại tăng gấp đôi trong 16,9 giờ, còn tế bào với RNA dẫn đường nhắm vào MELK trong 16,8 giờ. Đối chứng dương của họ là những RNA dẫn đường nhắm vào các gene lo việc chép DNA, và những tế bào này trở nên hiếm trong mẻ cấy. Một loại thuốc được làm ra để chống MELK vẫn chặn được những tế bào không có MELK. Vậy thuốc ấy hẳn cũng đánh vào một thứ khác [@lin2017].

Làm sao các RNA nhỏ của năm 2014 và các nhát cắt của năm 2017 cùng đúng được? Ngay trong năm ấy, một nhóm thứ ba đem chính các RNA nhỏ ra hỏi, và @fig:f7-12-hairpin-test cho thấy phép thử của họ.

::: evidence ev:f7-12-hairpins-without-target (RNA nhỏ không còn đích)
*Câu hỏi.* Các RNA nhỏ chống MELK làm tế bào chậm lại có phải vì mất MELK không?

*Phương pháp.* Hai-Tsang Huang và cộng sự lấy một dòng tế bào ung thư vú và một dòng con không có gene của MELK. Họ cho cả hai dòng nhận cùng những RNA nhỏ chống MELK.

*Đối chứng.* Một RNA nhỏ không khớp với gene nào, và dòng con, nơi không có MELK nào để mà mất.

*Kết quả.* Các RNA nhỏ làm tế bào không có MELK chậm lại gần bằng những tế bào kia.

*Loại trừ.* Rằng việc mất MELK giải thích sự chậm lại này ở những tế bào này.

*Còn bỏ ngỏ.* Các RNA nhỏ đánh vào thứ gì thay cho nó. Các tác giả viết rằng họ ngạc nhiên khi ba RNA khác nhau cùng gây ra một chuyện [@huang2017].
:::

::: figure fig:f7-12-hairpin-test {fig=f7-12-hairpin-test width=1 alt="Bốn chiếc đĩa vẽ thành hai hàng. Hàng trên, tế bào có MELK: với một RNA nhỏ không khớp gì thì đĩa đầy, với một RNA nhỏ chống MELK thì đĩa thưa. Hàng dưới, tế bào mất gene của MELK: với RNA không khớp gì thì đĩa đầy, và với RNA chống MELK thì đĩa cũng thưa. Một dòng ghi: không có đích, vậy sự chậm lại là do thứ khác."}
Phép thử một dụng cụ trong những tế bào không có đích của nó. Các đĩa được vẽ theo kết quả của Huang và cộng sự, và không phải là ảnh chụp.
:::

Bạn có thể dùng đối chứng này ở bất cứ đâu. *Nếu không có đích, dụng cụ phải không làm gì cả.*

Nhóm của Lin trở lại vào năm 2018 với thêm nhiều dòng tế bào đã mất gene. Christopher Giuliano và cộng sự thấy chúng lớn lên như những dòng khác, trong đĩa, khi bị căng thẳng và trong chuột. Họ cũng đưa ra một lí do cho mối nghi ngờ cũ. Lượng MELK đi cùng với sự phân chia tế bào. Một khối u lớn nhanh có nhiều MELK hơn, cũng như một con đường ướt có nhiều vũng nước hơn [@giuliano2018].

Vụ việc đã khép lại chưa? Nhóm đầu tiên trả lời ngay trong năm ấy. Wang và cộng sự cho thấy số tế bào trong đĩa là điều đáng kể. Khi gieo nhiều tế bào và đo sau vài ngày, việc mất MELK chẳng gây ra bao nhiêu. Khi gieo ít tế bào, khiến mỗi tế bào phải tự lập một khuẩn lạc, việc mất nó làm giảm khoảng 80 phần trăm sự sinh trưởng trong mười ngày. Họ thấy điều này cả với RNA nhỏ lẫn với Cas9 [@wang2018melk].

Nhưng Giuliano và cộng sự cũng đã gieo ít tế bào, và các dòng không có MELK của họ vẫn mọc khuẩn lạc như những dòng khác. Một điểm khác nhau giữa hai nhóm là thời gian. Mỗi dòng của Giuliano bắt nguồn từ một tế bào duy nhất đã sống và phân chia hàng tuần liền mà không có gene ấy. Tế bào của Wang là một hỗn hợp, được xem vài ngày sau nhát cắt. Trong những tuần ấy, một dòng có thể quen dần với sự mất mát, hoặc số ít tế bào chịu được nó là số còn lại. Chưa ai nói được với bạn đó là chuyện nào. Chừng này thì đứng vững: trong cách nuôi thông thường, những tế bào này lớn được mà không có MELK, và loại thuốc kia có một đích khác. Còn chuyện gì xảy ra khi từng tế bào đơn lẻ phải lập một khuẩn lạc thì người ta vẫn đang tranh luận.

Tất cả những điều này nói về tế bào trong đĩa. Chúng không nói gì về việc chữa bệnh.

## Trường hợp cá ngựa vằn

Cá ngựa vằn, *Danio rerio*, nằm trong đĩa như một quả trứng trong suốt, và bạn có thể nhìn mạch máu của nó lớn lên. Nhiều năm liền, người ta vặn nhỏ các gene của nó bằng *morpholino*. Morpholino là một chuỗi ngắn giống DNA mà tế bào không phân huỷ được. Nó ngồi lên một RNA thông tin và chặn RNA ấy lại. Rồi các nhát cắt đến, và cùng với chúng là những thể đột biến thật.

Fatma Kok và cộng sự tạo ra thể đột biến của 24 gene. Với mười gene trong đó, thể đột biến không cho thấy điều mà RNA thông tin bị chặn đã cho thấy. Họ cũng so các kết quả cũ với một bộ sưu tập thể đột biến công khai rất lớn, và khoảng 80 phần trăm các khuyết tật thấy với morpholino không thấy ở đó. Ở một gene, chỗ mà morpholino ngồi vào đã không còn, vậy mà morpholino vẫn gây ra đúng khuyết tật ấy [@kok2015]. Đó lại là đối chứng của trường hợp MELK: không có đích, mà vẫn có tác động.

Vậy mọi kết quả cũ đều sai ư? Cũng trong năm ấy, có một câu trả lời mà ít người chờ đợi.

::: evidence ev:f7-12-egfl7 (Những con cá bù cho một gene bị mất)
*Câu hỏi.* Vì sao cá có gene egfl7 bị đột biến trông khoẻ mạnh, trong khi một morpholino chống chính gene ấy làm hỏng mạch máu của cá?

*Phương pháp.* Andrea Rossi và cộng sự đưa morpholino vào cả các thể đột biến. Rồi họ so protein và RNA thông tin của các thể đột biến với của những con cá có RNA thông tin bị chặn.

*Đối chứng.* Cùng morpholino ấy ở cá có gene bình thường.

*Kết quả.* Các thể đột biến ít nhạy với morpholino hơn. Ở thể đột biến, những gene khác có công việc gần giống đã được vặn to lên. Ở cá có RNA thông tin bị chặn thì không.

*Loại trừ.* Rằng các tác động phụ của morpholino giải thích toàn bộ sự khác nhau trong trường hợp này.

*Còn bỏ ngỏ.* Điều này xảy ra ở bao nhiêu gene [@rossi2015]. (Chỉ đọc phần tóm tắt.)
:::

Vậy một thể đột biến khoẻ mạnh có thể là một con cá đã *bù* cho sự mất mát của mình. Bốn năm sau, cũng phòng thí nghiệm ấy tìm ra một cái cò khởi động việc này (@fig:f7-12-making-up).

::: mechanism mech:f7-12-making-up (Tế bào bù cho một gene hỏng như thế nào)
1. Ở một con cá bình thường, gene được chép thành RNA thông tin, và protein được làm ra. Gene của một họ hàng được chép ít.
2. Một morpholino ngồi trên RNA thông tin. Không có protein nào được làm ra. RNA thông tin vẫn nguyên vẹn, và gene họ hàng vẫn như cũ.
3. Ở một thể đột biến, RNA thông tin mang một lỗi. Tế bào nhận ra lỗi và phân huỷ RNA ấy. Do sự phân huỷ này, gene họ hàng được chép nhiều hơn, và protein của nó làm một phần công việc.

::: figure fig:f7-12-making-up {fig=f7-12-making-up width=1 alt="Ba phần, mỗi phần có một gene và họ hàng của nó. Phần a: gene cho RNA thông tin và protein, họ hàng cho ít. Phần b: một cái kẹp màu cam ngồi trên RNA thông tin, không có protein, và họ hàng cho ít. Phần c: gene có một lỗi, RNA thông tin của nó vỡ thành mảnh, một mũi tên dẫn sang họ hàng, và họ hàng cho nhiều protein."}
Ba con cá và một gene. (a) Bình thường. (b) RNA thông tin bị chặn. (c) Gene bị hỏng, RNA thông tin có lỗi bị phân huỷ, và một gene họ hàng được vặn to lên.
:::
:::

Phép thử là một loại thể đột biến thứ ba. Khi gene bị thay đổi đến mức không RNA thông tin nào được làm ra, thì chẳng có gì để phân huỷ. Các gene họ hàng ở nguyên mức thấp, và những con cá này có khuyết tật *nặng hơn* [@elbrolosy2019]. Vậy hai lần loại bỏ cùng một gene có thể khác nhau. Vì thế, gặp chữ "knockout" trong bất cứ bài báo nào, hãy nhìn nó thêm lần nữa.

Điều còn bỏ ngỏ là phần của mỗi nguyên nhân. Với một gene cho trước, khoảng cách giữa morpholino và thể đột biến có thể đến từ một đích sai, từ sự bù lại, hoặc từ cả hai. Phải thử từng gene một.

## Sáu lí do và sáu phép thử

| Vì sao hai phương pháp không khớp nhau | Cách nào dẫn ta đi lạc | Cái gì thử được điều đó |
| --- | --- | --- |
| dụng cụ đánh trúng thứ khác | cách nào cũng có thể | dụng cụ ấy trong tế bào không có đích; một từ thứ hai |
| phần protein còn lại đã đủ | giảm biểu hiện gene | đo phần còn lại, trong cùng ngày |
| các gene khác bù cho sự mất mát | loại bỏ gene | dụng cụ giảm biểu hiện trong chủng mất gene; nhìn các họ hàng |
| chỉ còn lại những tế bào chịu được sự mất mát | loại bỏ gene | vài dòng, và một hỗn hợp tế bào mới |
| mẹ đã gói sẵn một ít sản phẩm vào trứng | loại bỏ gene | con của một cá mẹ không có gene |
| hai bên hỏi hai câu khác nhau | không cách nào | cùng tế bào, cùng số lượng, cùng số ngày |

Hãy đọc cột thứ hai. Cụm từ "loại bỏ gene" nghe như lời cuối cùng, vậy mà nó dẫn ta đi lạc ở ba trong sáu hàng. Những báo cáo tốt nhất dùng cả hai phương pháp, và khi chúng không khớp nhau, họ hỏi đó là hàng nào của bảng.

::: check chk:f7-12-no-target
Người ta nói một loại thuốc chặn nấm men bằng cách khoá protein T. Một chủng không có gene của T mọc tốt, và thuốc cũng chặn được nó. Bạn kết luận gì về thuốc, và gì về T?
:::

::: check chk:f7-12-which-row
Cá có đột biến ở gene S trông khoẻ mạnh khi một ngày tuổi và đổ bệnh khi năm ngày tuổi. Cá nhận morpholino chống S thì bệnh ngay ngày đầu. Những hàng nào của bảng có thể giải thích điều này?
:::
