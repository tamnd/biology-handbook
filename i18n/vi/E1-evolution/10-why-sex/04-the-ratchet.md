---
title: Bánh cóc
source: content/E1-evolution/10-why-sex/04-the-ratchet.md
source_hash: dc988a33
translator: agent:e1-ch10
reviewed_by: ""
---

Hãy chép tay một trang giấy, đưa bản chép cho một người bạn chép lại, và cứ thế năm mươi lần. Lỗi sẽ lọt vào. Giả sử không ai được nhìn một trang cũ hơn. Một dòng đã sai thì cứ sai, và lỗi mới chồng lên lỗi cũ. Bây giờ hãy đổi luật. Ở mỗi bước, hai bản chép do hai người khác nhau làm nằm trên bàn, và trang tiếp theo được lấy từng dòng từ bản nào cũng được. Những trang không lỗi có thể xuất hiện trở lại, vì hai trang dở ít khi dở ở cùng một dòng.

Đột biến có hại là những lỗi như thế, và chúng phổ biến hơn đột biến có ích. Năm 1964 Hermann Muller mô tả điều gì theo sau đó với một quần thể không sinh sản hữu tính [@muller1964]. Bánh cóc là bánh răng của cái kích hay của moay-ơ xe đạp: nó quay theo một chiều, và một cái chốt không cho nó quay lại. @fig:e1-10-ratchet-strip cho thấy bánh xe ấy với sinh vật.

::: mechanism mech:e1-10-ratchet (Một quần thể vô tính mất nhóm tốt nhất của mình như thế nào)
1. Hãy xếp các cá thể theo số đột biến có hại mà chúng mang: không, một, hai, ba và cứ thế. Chọn lọc giữ cho các nhóm có nhiều đột biến nhỏ. Đột biến mới đẩy một số con non sang phải một nhóm ở mỗi thế hệ.
2. Nhóm không có đột biến có hại nào thường nhỏ. Vì không may, ở một thế hệ nào đó không thành viên nào của nó để lại một đứa con không mang đột biến mới. Bây giờ nhóm ấy trống. Bước này chỉ cần sự tình cờ.
3. Một đứa con có mọi đột biến của mẹ, và hiếm có đột biến nào đổi ngược lại đúng như cũ. Vì thế nhóm trống vẫn trống. Nhóm có một đột biến bây giờ là nhóm tốt nhất hiện có. Về sau nó cũng mất theo cách ấy, và cả quần thể đã dịch thêm một bước sang phải.
4. Khi có trộn gene, hai bố mẹ của nhóm có một đột biến có thể sinh một đứa con không có đột biến nào, nếu đột biến của chúng nằm ở những chỗ khác nhau. Nhóm đã mất được tạo ra trở lại.

::: figure fig:e1-10-ratchet-strip {fig=e1-10-ratchet-strip width=1 alt="Bốn biểu đồ cột nhỏ, đều có số đột biến có hại từ 0 đến 6 dọc phía dưới và chiều cao là số cá thể. Ô a, mọi nhóm: một ngọn đồi gồm các cột với một cột ngắn có màu ở 0. Ô b, nhóm tốt nhất mất: chỗ ở 0 trống và được đánh dấu chéo, và ngọn đồi bắt đầu ở 1. Ô c, thêm một bước: các chỗ ở 0 và 1 trống, và ngọn đồi đã dịch sang phải. Ô d, có trộn gene: ngọn đồi bắt đầu ở 1, và một mũi tên cong dẫn từ cột 1 trở lại một cột ngắn có màu ở 0."}
Bánh cóc trong bốn bức tranh, dưới dạng hình vẽ. Mỗi cột là một nhóm cá thể có cùng số đột biến có hại. (a) Nhóm không có đột biến nào thì nhỏ. (b) Nó mất đi vì tình cờ. (c) Khi không trộn gene, nhóm tiếp theo cũng mất, và không có đường quay lại. (d) Khi có trộn gene, bố mẹ mang những đột biến khác nhau có thể sinh con mang ít đột biến hơn.
:::
:::

::: definition def:e1-10-mullers-ratchet (Bánh cóc Muller) {lean="none: a definition of life science with no formal content"}
**Bánh cóc Muller** là sự mất đi, vì tình cờ và lần lượt từng nhóm một, của những nhóm có ít đột biến có hại nhất trong một quần thể vô tính. Một nhóm đã mất thì không trở lại.
:::

Lực làm quay bánh xe là sự tình cờ, mà Chương 7 mô tả dưới tên [[genetic-drift>|phiêu bạt di truyền]]. Bạn có thể nghĩ rằng tình cờ chỉ quan trọng trong những quần thể nhỏ. Nhà toán học người Anh John Haigh cho thấy năm 1978 rằng nhóm tốt nhất có thể nhỏ ngay cả trong một quần thể lớn [@haigh1978].

::: example ex:e1-10-five-in-a-hundred-thousand (Năm con trong một trăm nghìn)
Hãy lấy một quần thể vô tính với $N = 100\,000$. Mỗi con non có trung bình $U = 0.2$ đột biến có hại mới, và mỗi đột biến làm giảm cơ hội sinh sản đi $s = 0.02$, tức là 2 trên 100. Khi đột biến và chọn lọc cân bằng nhau, nhóm không có đột biến nào chứa khoảng
$$ N\, e^{-U/s} = 100\,000 \times e^{-10} \approx 5 $$
cá thể. Đây là ví dụ mà Curtis Lively đưa ra trong cuốn sách của ông [@lively2024]. Nói bằng lời: đột biến đến càng nhiều, và chọn lọc chống lại mỗi đột biến càng yếu, thì nhóm tốt nhất càng nhỏ. Năm cá thể có thể cùng thất bại trong một năm xấu. Vậy bánh xe có thể quay trong một quần thể đông như một thành phố.

Với những đột biến gây hại nhiều hơn, chẳng hạn $s = 0.1$, cùng công thức ấy cho $100\,000 \times e^{-2} \approx 13\,500$, và bánh xe gần như đứng yên. Ở đây chính các đột biến yếu mới nguy hiểm, vì chọn lọc hầu như không nhìn thấy chúng.
:::

## Đã ai thấy bánh xe quay chưa?

Dan Andersson và Diarmaid Hughes cho vi khuẩn *Salmonella enterica*, thuộc kiểu gọi là Typhimurium, đi qua giai đoạn một tế bào duy nhất hết lần này đến lần khác. Một tế bào là quần thể nhỏ nhất có thể có, nên tình cờ quyết định gần như tất cả. Họ theo dõi 444 dòng trong khoảng 1700 thế hệ. Cuối cùng năm dòng lớn chậm hơn dòng gốc, và không dòng nào lớn nhanh hơn [@andersson1996]. Vi khuẩn không có giảm phân, và trong thí nghiệm này chúng không có bạn nào để trao đổi gene.

Trong tự nhiên bánh xe quay chậm, nên bạn so các họ hàng với nhau. Rận nước *Daphnia pulex* có những con cái sinh sản hữu tính được và có những dòng đã mất khả năng đó. Trong DNA của ti thể, các dòng vô tính đã tích tụ những thay đổi có hại ở protein nhanh gấp bốn lần các dòng kia [@paland2006]. Ở năm cặp bọ que miền tây Bắc Mĩ, chi *Timema*, một loài trong mỗi cặp sinh sản hữu tính và loài kia thì không. Ở loài vô tính, tỉ số giữa những thay đổi làm đổi protein và những thay đổi không làm đổi protein lớn gấp khoảng hai lần, từ 1,1 đến 2,4 lần tuỳ cặp [@bast2018].

::: evidence ev:e1-10-pairs (Các dòng vô tính có mang nhiều thay đổi có hại hơn không?)
*Câu hỏi.* Đời sống vô tính, tự nó, có đi cùng với nhiều đột biến có hại hơn không?

*Phương pháp.* So mỗi dòng vô tính với một họ hàng hữu tính sống gần như giống nó. Đọc nhiều gene ở cả hai, và đếm hai loại thay đổi: loại làm đổi một protein và loại không [@paland2006; @bast2018].

*Quan sát.* Không ai có thể lấy một loài, bỏ đi sinh sản hữu tính của nó rồi chờ một triệu năm, nên đây là một phép so sánh, không phải một thí nghiệm. Họ hàng hữu tính đóng vai đối chứng. Năm cặp bọ que riêng biệt khiến khó có chuyện một dòng lạ nào đó tạo ra kết quả.

*Kết quả.* Ở rận nước và ở bọ que, những thay đổi làm đổi protein phổ biến hơn khi không có sinh sản hữu tính, gấp khoảng bốn lần và khoảng hai lần.

*Loại trừ.* Nó loại trừ việc sinh sản hữu tính không tạo ra khác biệt nào trong cách chọn lọc loại bỏ những thay đổi có hại ở các loài vật này.

*Còn bỏ ngỏ.* Các tác giả của công trình về bọ que chưa thấy dấu hiệu nào rằng các con cái vô tính có ít con hơn [@bast2018]. Người ta đã thấy nhiều chữ cái có hại hơn trong DNA. Việc chúng đưa một dòng đến chỗ kết thúc là suy luận, và khó kiểm tra.
:::

Bánh cóc cho một lí do tốt để hiểu vì sao các dòng vô tính có thể không bền. Nó cho một lí do kém để hiểu vì sao một dòng vô tính mới phải thất bại ngay năm nay. Bánh xe quay chậm, qua hàng trăm hay hàng nghìn thế hệ, còn @ex:e1-10-one-in-half-a-million chỉ cần 19. Chọn lọc không nhìn về phía trước, nên một thua thiệt xa xôi không kìm được một dòng đang tăng gấp đôi ngay bây giờ. Cần một thứ nhanh hơn, và để tìm nó ta trở lại cái hồ.

::: lab lab:e1-10-dice-ratchet (Quay bánh cóc bằng súc sắc) {kind=activity kit=kitchen hazard=0 minutes=60 days=1 replicates=3 people=none control="cùng trò chơi ấy với hai bố mẹ cho mỗi con non, để việc trộn gene là khác biệt duy nhất giữa hai tờ giấy"}
*Câu hỏi.* Số đột biến có hại nhỏ nhất trong một quần thể nhỏ có bao giờ giảm không, khi không trộn gene và khi có trộn?

*Dự đoán của bạn.* Sáu cá thể bắt đầu không có đột biến nào, và trò chơi kéo dài 12 thế hệ. Hãy ghi số nhỏ nhất và số lớn nhất mà bạn chờ đợi lúc cuối, một lần cho trường hợp không trộn gene và một lần cho trường hợp có trộn.

*Bạn cần.* Bộ dụng cụ 0, nhà bếp: một con súc sắc, một đồng xu, hai tờ giấy và một cây bút. Vẽ sáu ô vuông thành một hàng trên mỗi tờ, chừa chỗ cho 12 hàng nữa ở dưới.

*Các bước.*

1. Đánh số sáu ô từ 1 đến 6. Một ô là một cá thể. Lúc đầu ô trống, vì chưa ai mang đột biến nào.
2. Chọn lọc: gạch bỏ ô có nhiều đột biến nhất. Nếu nhiều ô cùng có nhiều nhất, hãy chọn một ô bằng súc sắc. Nếu tất cả bằng nhau, không gạch ô nào.
3. Không trộn gene: với mỗi ô mới trong sáu ô, gieo súc sắc để chọn một bà mẹ. Gieo lại nếu bà mẹ ấy đã bị gạch. Chép lại mọi chữ cái của bà mẹ.
4. Đột biến: gieo súc sắc một lần cho mỗi ô mới. Nếu ra 1, 2 hoặc 3, viết vào ô một chữ cái mới mà chưa ai dùng. Nếu ra 4, 5 hoặc 6, không viết gì.
5. Ghi số chữ cái nhỏ nhất và lớn nhất trong hàng. Trở lại bước 2 cho đến khi có 12 hàng mới.
6. *Đối chứng.* Trên tờ thứ hai, chơi có trộn gene. Gieo để chọn một bà mẹ và một ông bố khác bà mẹ. Chữ cái mà cả hai cùng có thì truyền cho con. Với mỗi chữ cái chỉ một trong hai có, tung đồng xu: mặt ngửa thì nó truyền cho con. Các bước 2, 4 và 5 giữ nguyên.

*Từ số đếm đến đồ thị.* Vẽ số chữ cái nhỏ nhất theo thế hệ, mỗi tờ một đường. Hãy chơi lại, hoặc góp các tờ của bạn với các tờ của hai người bạn. Trong 6000 ván do máy tính chơi theo luật này, số nhỏ nhất sau 12 thế hệ trung bình là 3,3 khi không trộn gene và 2,1 khi có trộn. Khi không trộn, đường ấy không bao giờ đi xuống. Khi có trộn, nó đi xuống ít nhất một lần trong khoảng 8 trên mỗi 10 ván.

*Điều gì có thể sai.* Sáu cá thể là ít, và ba trên sáu con non mang một đột biến mới là nhiều. Cả hai điều làm bánh xe quay đủ nhanh cho một buổi tối. Một ván duy nhất cũng có thể đi theo hướng ngược lại, vì trò chơi này nói về chính sự tình cờ. Vậy một cặp tờ giấy cho thấy bánh xe quay thế nào, và nhiều cặp cho thấy sự khác biệt.

*Tiếp theo.* Hãy đổi bước 4 để chỉ mặt 1 cho một chữ cái mới. Bánh xe có còn quay trong 12 thế hệ không? Sau đó hãy chơi với 12 cá thể.
:::

::: check chk:e1-10-why-not-back
Hãy giải thích trong hai câu vì sao đường của số nhỏ nhất không bao giờ đi xuống trên tờ không trộn gene, và nó đi xuống nhờ sự kiện nào trên tờ kia.
:::

::: check chk:e1-10-fast-and-slow
Một đàn vô tính nhân đôi tỉ số của mình ở mỗi thế hệ, còn bánh cóc quay một nấc trong 2000 thế hệ. Bánh cóc có thể bảo vệ quần thể hữu tính sống bên cạnh đàn ấy lúc này không? Thay vào đó nó có thể giải thích điều gì?
:::
