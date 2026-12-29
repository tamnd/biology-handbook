---
title: Khi nào nên nhìn thay vì đếm
source: content/F7-laboratory-methods/15-one-cell-at-a-time/05-when-to-look-instead.md
source_hash: "e2a1d3e0"
translator: agent:f7-ch15
reviewed_by: ""
---

Sáu bình nấm men làm bánh. Trong chủng này protein Hsp104 mang một protein huỳnh quang lục ở đuôi. Ba bình lớn lên ở 25 °C, và ba bình được chuyển sang 37 °C. Mỗi bình cho một biểu đồ tần số, và mỗi biểu đồ có một đỉnh.

Đây là câu chuyện xuyên suốt của tập này, với số liệu tự đặt. Trung vị ánh sáng của các tế bào là 210, 190 và 230 ở các mẻ mát. Ở các mẻ ấm là 610, 680 và 630.

## Ở đây trung bình là trung thực

Hãy nhìn @fig:f7-15-look-instead (a). Cả đỉnh dời sang phải. Không có nhóm tối nào ở lại phía sau, và không có nhóm thứ hai nào xuất hiện. Vậy các tế bào dời đi cùng nhau, và một con số cho cả mẻ cấy đại diện cho một tế bào mà bạn có thể tìm thấy trong đó.

::: figure fig:f7-15-look-instead {fig=f7-15-look-instead width=1 alt="Hai hình vẽ. (a) Sáu biểu đồ tần số của ánh sáng xanh, mỗi mẻ cấy một biểu đồ. Ba mẻ ở 25 độ có đỉnh ở 210, 190 và 230, ba mẻ ở 37 độ ở 610, 680 và 630. Biểu đồ nào cũng có một đỉnh. (b) Ba tế bào nấm men có cùng lượng ánh sáng: trải đều, tụ trong nhân, và ở sáu đốm. Bên dưới là một biểu đồ tần số có một đỉnh, và mũi tên từ cả ba tế bào dẫn đến cùng một chỗ."}
Đếm và nhìn. (a) Câu chuyện xuyên suốt: sáu mẻ cấy, sáu đỉnh đơn. (b) Ba tế bào phát ra cùng một lượng ánh sáng. Trong biểu đồ tần số chúng là một chỗ, còn dưới kính hiển vi chúng là ba. Số liệu tự đặt và hình vẽ.
:::

::: example ex:f7-15-honest-mean (Trung bình trung thực có phải là do may mắn?)
Trung bình của ba mẻ mát là $(210 + 190 + 230)/3 = 210$, và của ba mẻ ấm là $(610 + 680 + 630)/3 = 640$. Thương của chúng là
$$ \frac{640}{210} = 3.0. $$
Bản thấm của tập này cũng cho 3,0, và các giếng có kháng thể cũng cho 3,0.

Bây giờ hãy hình dung một thế giới khác. Ở đó mỗi tế bào có 30 hoặc 930 đơn vị. Theo @eq:f7-15-share, trung bình 210 nghĩa là
$$ \frac{210 - 30}{930 - 30} = 0.20 $$
số tế bào là tế bào sáng, và trung bình 640 nghĩa là 68 phần trăm. Một bản thấm từ tế bào vỡ sẽ cho thấy cùng một mức tăng ba lần ở cả hai thế giới. Biểu đồ tần số phân biệt được chúng, vì thế giới kia có hai đỉnh và một khoảng trống ở 210 cũng như ở 640.
:::

Ta đã đo cái gì? Ánh sáng, chứ không phải protein. Muốn đi từ cái này sang cái kia, bạn giả định ba điều. Cái đuôi không làm thay đổi lượng protein mà tế bào làm ra và giữ lại. Cái đuôi phát sáng ở mọi bản; mà một bản mới thì cần một thời gian mới sáng. Và tế bào có ít ánh sáng riêng. Điều thứ ba dễ thử: lấy chủng không có đuôi lục, ở cả hai nhiệt độ. Giả sử nó cho 30 đơn vị. Khi đó mức tăng là $(640 - 30)/(210 - 30) = 3.4$, chứ không phải 3,0. Một bản thấm của cả hai chủng thì thử giả định thứ nhất.

Những chủng như thế có thật. Hai nhóm ở San Francisco đã gắn đuôi lục cho hết protein này đến protein khác của nấm men, mỗi protein một chủng [@huh2003]. Với các chủng ấy, hơn 2 500 protein đã được đo trong từng tế bào bằng cách đo theo dòng chảy [@newman2006].

Có bao nhiêu phép đo ở đây? Có thể là 10 000 tế bào trong mỗi bình, tổng cộng 60 000. Nhưng các tế bào của một bình chung nhau thức ăn, hơi ấm và quá khứ. Câu hỏi là về hơi ấm, mà hơi ấm được trao cho từng bình. Vậy $n$ là ba ở mỗi bên. Coi các tế bào như 30 000 nhân chứng là [[pseudoreplication|giả lặp]], và nó sẽ làm cho khác biệt nhỏ nào trông cũng như chắc chắn.

## Cùng ánh sáng, khác chỗ

Bây giờ hãy nhìn @fig:f7-15-look-instead (b). Trong tế bào thứ nhất, protein trải đều. Trong tế bào thứ hai, nó nằm trong nhân. Trong tế bào thứ ba, nó tụ thành đốm. Cả ba phát ra cùng một lượng ánh sáng, nên trong dòng chảy chúng là cùng một chấm, ba lần. Cái máy cộng ánh sáng của một tế bào lại trong lúc tế bào bay ngang. Nó không biết ánh sáng đến từ đâu.

Với Hsp104 thì đây không phải chuyện nhỏ. Protein này tác động lên những protein khác đã vón lại vì nóng, và một nhóm nghiên cứu đã quan sát nó làm việc ấy.

::: evidence ev:f7-15-spots (Hsp104 ở đâu sau một cú sốc nhiệt?)
*Câu hỏi.* Các cục protein vón trong nấm men sẽ ra sao sau một cú sốc nhiệt mạnh?

*Phương pháp.* Chuankai Zhou và cộng sự nhìn các tế bào nấm men sống có Hsp104 mang đuôi lục. Họ chụp ảnh nhiều lần, ở nhiều độ sâu, trong lúc các tế bào hồi phục sau 42 °C [@zhou2011hsp104].

*Đối chứng.* Các tế bào không bị sốc hầu như không bao giờ có đốm. Ảnh ở nhiều độ sâu cho thấy một đốm biến mất không phải chỉ vì đã ra ngoài mặt phẳng nét. Và ở một chủng có Hsp104 bị thay đổi, không làm được việc của nó, thì các đốm ở lại.

*Kết quả.* Sau cú sốc có những đốm sáng. Chúng đi lang thang không theo hướng nào. Trong khoảng một tiếng rưỡi, phần lớn các đốm yếu dần rồi mất, còn ánh sáng lại trải ra khắp tế bào.

*Loại trừ.* Rằng các đốm rời khỏi tế bào hoặc chỉ bị đẩy sang một bên. Chúng tan ngay tại chỗ.

*Còn bỏ ngỏ.* Tổng ánh sáng của các tế bào không được nêu. Vì thế từ bài báo này ta không biết một biểu đồ tần số sẽ cho thấy gì.
:::

Có ba điều mà một dòng tế bào đi hàng một không cho được. *Chỗ*: ánh sáng ở đâu trong tế bào. *Hình dạng*: tế bào có chồi, có đốm, có một nhánh dài hay không. *Thời gian*: chính tế bào ấy làm gì tiếp theo, vì tế bào đã qua tia sáng thì đi mất. Muốn có những điều này, bạn chụp ảnh. Won-Ki Huh và cộng sự nhìn các chủng mang đuôi lục bằng kính hiển vi, và xếp ba phần tư số protein của nấm men vào 22 loại chỗ [@huh2003].

::: compare cmp:f7-15-count-or-look (Đếm trong dòng chảy, hay nhìn ảnh?)
| | Đếm trong dòng chảy | Nhìn dưới kính hiển vi |
| --- | --- | --- |
| Số tế bào | mười nghìn trong một giây | từ hàng chục đến hàng nghìn, tuỳ máy |
| Bạn biết được | mỗi tế bào có bao nhiêu ánh sáng | ánh sáng ở đâu, và hình dạng của tế bào |
| Thời gian | nhiều tế bào, mỗi tế bào một lần | cùng một tế bào, lần này đến lần khác |
| Quyết định ẩn mình | cái cổng | chụp vùng nào, và cái gì được tính là một tế bào |
| Đối chứng | tế bào không có gene, mỗi màu một loại | như bên kia, và ảnh chụp mà không biết mẫu nào là mẫu nào |
:::

Kính hiển vi cũng có một cái cổng, dù không ai vẽ nó ra. Có người đã chọn vùng để chụp, và một chương trình hay một người đã quyết định tế bào này kết thúc ở đâu. Tập F13 có những chương về cả hai việc, về [[fluorescence-microscopy>|hiển vi huỳnh quang]] và về [[image-segmentation>|cách tìm tế bào trong một bức ảnh]].

::: example ex:f7-15-rare-cell (Một tế bào trong một trăm)
Giả sử cứ một trăm tế bào thì có một tế bào đã bật một gene. Bạn nhìn 50 tế bào dưới kính hiển vi. Khả năng bạn không thấy tế bào sáng nào là
$$ 0.99^{50} = 0.61. $$
Trong hơn một nửa số trường hợp, bạn sẽ viết "không tế bào nào bật gene ấy". Trong dòng chảy, 10 000 tế bào có khoảng 100 tế bào sáng. Bạn thấy chúng, nếu vạch của cổng để lọt ít hơn một phần trăm số tế bào tối rất nhiều.
:::

Vậy hai cách cần đến nhau. Khi một bài báo chỉ có một cách, hãy hỏi cách kia đáng lẽ đã cho thấy điều gì.

::: check chk:f7-15-nucleus
Sau một xử lí, một protein dời từ bào tương vào nhân, còn lượng của nó giữ nguyên. Biểu đồ tần số cho thấy gì? Bạn viết gì nếu không có ảnh?
:::

::: check chk:f7-15-three-flasks
Một chú thích hình viết: "n = 30 000 tế bào, P < 0,0001". Các tế bào lấy từ một bình ở mỗi nhiệt độ. Sai ở đâu, và bạn sẽ yêu cầu gì?
:::
