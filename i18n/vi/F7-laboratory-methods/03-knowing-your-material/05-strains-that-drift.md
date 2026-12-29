---
title: Những chủng trôi dạt
source: content/F7-laboratory-methods/03-knowing-your-material/05-strains-that-drift.md
source_hash: "c5728d22"
translator: agent:f7-ch03
reviewed_by: ""
---

Hai con chuột đen ở trong hai cái lồng. Cả hai đến từ một nhà nhân giống tốt, cả hai được mười một tuần tuổi, và trên cả hai tấm thẻ ghi C57BL/6. Hãy nhìn vào mắt chúng bằng một ngọn đèn và một thấu kính. Ở một con, đáy mắt đều đặn. Ở con kia có những đốm trắng, mà chưa ai làm gì nó cả.

## Một con chuột là bản sao

Nhiều phòng thí nghiệm dùng chuột cùng một loại, để khác biệt giữa hai nhóm đến từ cách xử lí chứ không từ cha mẹ. Nếu bạn cho anh em ruột giao phối với chị em ruột, rồi con của chúng cũng lại như thế, hai bản sao của mỗi gene ngày càng giống nhau. Sau hai mươi thế hệ, gần như mọi cặp đều bằng nhau, và các con vật giống nhau gần như sinh đôi.

::: definition def:f7-03-inbred-strain (Chủng cận huyết) {lean="none: a term of laboratory work"}
Một **chủng cận huyết** là một dòng động vật bắt nguồn từ ít nhất hai mươi thế hệ giao phối giữa anh em và chị em ruột, nên các con vật của nó có DNA gần như nhau.
:::

C57BL/6 là chủng được dùng nhiều nhất, một con chuột đen nhỏ, *Mus musculus*. Câu "mọi con chuột đều là C57BL/6" có mặt trong hàng nghìn bài báo.

"Gần như nhau" đúng vào ngày dòng được tạo ra. Nhưng mỗi lần một tế bào chép DNA của mình, vài chữ cái bị đổi, và một thay đổi trong trứng hay trong tinh trùng thì có mặt ở mọi tế bào của người con.

Một thay đổi mới, nếu không hại cũng không lợi, sẽ đi về đâu? Một cặp chuột có tổng cộng bốn bản sao của mỗi gene, và sớm hay muộn thì mọi bản sao trong dòng cũng bắt nguồn từ *một* trong bốn bản này. Mỗi bản có cơ hội như nhau. Vậy ba lần trong bốn lần thay đổi ấy biến mất, và một lần trong bốn lần thì mọi con chuột của chủng đều có nó.

Đây là việc của ngẫu nhiên, và Tập E2 gọi nó là [[genetic-drift>|phiêu bạt di truyền]]. Một chủng bị chia cho hai nhà nhân giống sẽ trôi dạt theo hai hướng. Cái tên trên lồng thì đứng yên.

## Chữ cái đằng sau cái tên

The Jackson Laboratory ở Hoa Kì đã giữ con chuột đen từ năm 1948. Năm 1951 một số con đến Viện Y tế Quốc gia (National Institutes of Health), và từ đó đến nhiều nhà nhân giống. Dòng thứ nhất nay được viết là C57BL/6J, dòng thứ hai là C57BL/6N. Một chữ cái ở cuối. Đến năm 2013 hai dòng cách nhau khoảng 220 thế hệ, đếm dọc theo cả hai nhánh [@simon2013].

::: definition def:f7-03-substrain (Chủng phụ) {lean="none: a term of laboratory work"}
Một **chủng phụ** là một nhánh của một chủng cận huyết đã được nhân giống tách khỏi các nhánh khác lâu đến mức DNA của nó khác với DNA của chúng ở những vị trí đã biết.
:::

Năm ấy Simon và cộng sự đọc hệ gene của cả hai và liệt kê những khác biệt [@simon2013]. Trong các phần gene mã hoá protein, họ tìm thấy 34 vị trí có chữ cái khác. Với một hệ gene 2,7 tỉ chữ cái, như thế gần như không là gì. Cho câu chuyện của chúng ta, hai khác biệt là đủ.

Chuột J đã mất một mẩu của gene *Nnt*, gene mang bản thiết kế của một enzyme trong ti thể. Chúng dọn đường khỏi máu chậm hơn những con chuột khác. Năm 2006 Freeman và cộng sự đưa một gene *Nnt* nguyên vẹn trở lại vào chuột J, và đường được dọn đi như bình thường [@freeman2006].

Chuột N có một thay đổi trong gene *Crb1*, gene cần cho võng mạc. Nó gây ra những đốm trắng. @fig:f7-03-mouse-strains cho thấy hai nhánh.

::: figure fig:f7-03-mouse-strains {fig=f7-03-mouse-strains width=1 alt="Một trục thời gian kết thúc ở năm 2013. Dòng C57BL/6 chia nhánh năm 1951. Nhánh trên, C57BL/6J, mất một mẩu của Nnt: ở con chuột này đường huyết giảm chậm. Nhánh dưới, C57BL/6N, có một thay đổi trong Crb1: đốm trên võng mạc. Giữa hai đầu nhánh: khoảng 220 thế hệ."}
Một cái tên, hai nhánh. Người ta không biết chính xác thời điểm của hai dấu, và chỗ của chúng trên đường kẻ chỉ cho biết nhánh nào.
:::

## Gene chịu tội oan

Bây giờ bạn có thể thấy một bài báo đi sai như thế nào. Mattapallil và cộng sự nghiên cứu những con chuột bị tắt gene này hay gene khác, và mắt của nhiều con trong số đó có đốm [@mattapallil2012]. Nhưng các gene đã được tắt trong tế bào của chuột N, và trong mọi trường hợp, đốm đi theo *Crb1*.

::: example ex:f7-03-design-the-control (Thiết kế: đặt con chuột nào bên cạnh chúng?)
Một nhóm đã tắt một gene G trong tế bào của một con chuột N, và nhân lên một dòng từ đó. Câu hỏi là G có quan trọng cho mắt không. Họ so với chuột C57BL/6J từ một nhà nhân giống, vì những con này có sẵn.

*Hai nhóm khác nhau ở điểm nào?* Gene G. Và mọi vị trí mà N và J khác nhau, trong đó có *Crb1*. Và lồng, thức ăn và cha mẹ.

*Đối chứng nào khác ở G và không khác ở gì nữa?* Cho giao phối hai con vật mà mỗi con có một bản G nguyên vẹn và một bản hỏng. Theo ngẫu nhiên, một phần tư đàn con có hai bản hỏng, và một phần tư có hai bản nguyên vẹn. Chúng là anh chị em, sinh cùng ngày, ở cùng lồng. *Crb1* của N có trong tất cả chúng. Nếu tất cả đều có đốm thì G vô can.

*Còn gì giúp được nữa?* Đưa một gene G nguyên vẹn trở lại, như Freeman đã làm với *Nnt*. Nếu mắt khỏi thì lí lẽ quy cho G là mạnh.
:::

Những anh chị em như thế gọi là con cùng lứa. "Đối chứng là con cùng lứa" là một câu nên tìm trong một bài báo về chuột.

## Nấm men cũng có lịch sử

Có một bộ sưu tập nổi tiếng các chủng nấm men bánh mì, mỗi chủng bị lấy đi một gene. Khoảng mười năm sau khi chúng được tạo ra, Teng và cộng sự xem lại những chủng này [@teng2013]. Phần lớn có một gene *thứ hai* bị thay đổi, và gene ấy làm khác đi cách chúng đáp lại thức ăn hay hơi nóng. Những tế bào có thay đổi thứ hai đã chiếm lấy cái ống, như một dòng nhanh chiếm lấy một cái đĩa.

Hãy nghĩ đến protein đi cùng chúng ta qua cả tập này, Hsp104. Chủng thiếu gene của nó không học được cách sống sót qua hơi nóng. Đây là do Hsp104, hay do một thay đổi thứ hai mà không ai thấy? Yolanda Sanchez và Susan Lindquist kiểm tra điều đó năm 1990. Họ đưa gene trở lại, và tế bào lại làm được [@sanchez1990]. Một thay đổi thứ hai thì vẫn sẽ còn ở đó.

## Dòng tế bào cũng trôi dạt

Năm 2018 Ben-David và cộng sự gom 27 mẫu của một dòng, MCF-7, từ các phòng thí nghiệm khác nhau, và đọc gene của chúng [@bendavid2018]. Theo hồ sơ, tất cả đều là MCF-7. Chúng khác nhau về nhiễm sắc thể, về hình dạng và về tốc độ. Trong những thuốc chặn mạnh một số mẫu, ít nhất ba phần tư không làm gì những mẫu khác.

Vì vậy một phòng thí nghiệm đông lạnh nhiều ống tế bào nhỏ trong cùng một ngày, từ sớm. Cứ vài tháng, họ rã đông một ống mới và bỏ mẻ cấy cũ đi. Tế bào trong tủ đông không phân chia, nên chúng không trôi dạt. Số lần một mẻ cấy được làm thưa và chuyển đi gọi là số lần cấy chuyển, và một bài báo cẩn thận ghi nó ra.

Bạn đòi xem tên đầy đủ với những chữ cái cuối cùng, nguồn, số thế hệ hay số lần cấy chuyển, và một đối chứng có cùng lịch sử.

::: check chk:f7-03-two-breeders
Một nhóm mua chuột được xử lí và chuột không xử lí từ cùng một nhà nhân giống. Một nhóm khác giữ dòng được xử lí của riêng mình, làm ra từ chuột N, và mua chuột J không xử lí. Nhóm nào có phép so sánh an toàn hơn, và ở nhóm kia cái gì bị trộn lẫn với cách xử lí?
:::

::: check chk:f7-03-same-profile-different-cells
Hai mẫu MCF-7 có độ khớp 97 phần trăm, và một mẫu phân chia nhanh gấp đôi mẫu kia. Một đồng nghiệp nói rằng một trong hai hồ sơ hẳn phải sai. Bạn trả lời thế nào?
:::
