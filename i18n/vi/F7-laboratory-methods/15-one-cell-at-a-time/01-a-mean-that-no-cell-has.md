---
title: Một trung bình không tế bào nào có
source: content/F7-laboratory-methods/15-one-cell-at-a-time/01-a-mean-that-no-cell-has.md
source_hash: "a674f1a4"
translator: agent:f7-ch15
reviewed_by: ""
---

Hai ống đứng trên giá. Cả hai chứa nấm men, và cả hai cho 505 đơn vị ánh sáng xanh trên mỗi tế bào. Trong ống thứ nhất, tế bào nào cũng có khoảng 505. Trong ống thứ hai, một nửa số tế bào có 1 000 và nửa kia có 10. Không máy đo nào nhìn cả ống mà phân biệt được hai ống này.

Khác biệt ấy không nhỏ. Ống thứ nhất nói: gene này vặn to vặn nhỏ được, như cái đèn có núm xoay. Ống thứ hai nói: mỗi tế bào hoặc bật hoặc tắt, và ở giữa không có gì.

## Một công tắc trong nấm men làm bánh

Nấm men làm bánh (*Saccharomyces cerevisiae*) sống bằng glucose khi có thể. Khi có galactose mà ít glucose, nó bật một nhóm gene dành cho loại đường mới. Gene đầu tiên trong nhóm tên là *GAL1*. Một mẻ cấy đi từ tắt sang bật ra sao khi lượng hai loại đường thay đổi từng bước? Stephen Biggar và Gerald Crabtree đã đo việc này theo cả hai cách [@biggar2001].

::: evidence ev:f7-15-all-or-none (Mỗi tế bào tăng dần, hay ngày càng nhiều tế bào bật lên?)
*Câu hỏi.* Một mẻ nấm men nhận galactose, còn glucose đi kèm thì ít dần, và gene *GAL1* của nó hoạt động ngày càng mạnh. Từng tế bào thì làm gì?

*Phương pháp.* Công tắc của *GAL1* được nối với gene của protein huỳnh quang lục. Ở mỗi mẻ cấy, ánh sáng của ít nhất 10 000 tế bào được đo, hết tế bào này đến tế bào khác [@biggar2001]. Song song với việc ấy, nhóm đo sản phẩm của công tắc trong cả mẻ cấy.

*Đối chứng.* Những tế bào không có gene của protein phát sáng. Chúng cho biết tự một tế bào nấm men đã có bao nhiêu ánh sáng.

*Kết quả.* Cả mẻ cấy cho một đường tăng trơn tru, cuối cùng tăng ít nhất 500 lần. Từng tế bào thì cho hai đỉnh, một tối và một sáng. Khi glucose ít đi, đỉnh sáng không dời chỗ bao nhiêu. Nó cao lên, còn đỉnh tối thấp xuống.

*Loại trừ.* Một cái núm xoay. Nếu mỗi tế bào tăng dần thì sẽ có một đỉnh duy nhất đi sang phải.

*Còn bỏ ngỏ.* Vì sao lại bật hoặc tắt mà không có gì ở giữa? Ở loại nấm men thiếu một protein của chuỗi này, Gal80, chính phương pháp ấy cho một đỉnh duy nhất đi dần. Vậy phương pháp nhìn được núm xoay khi có núm xoay, và hai đỉnh là do cách mắc mạch của những tế bào này.
:::

Một chủng có đỉnh đi dần là [[positive-control|đối chứng dương]] cho câu trả lời kia. Không có nó, người hoài nghi có thể nói rằng cái máy lúc nào cũng vẽ ra hai đỉnh.

Năm 1957 Aaron Novick và Milton Weiner đặt cho một bài báo về vi khuẩn *Escherichia coli* một nhan đề mà nay đã thành câu cửa miệng: sự cảm ứng enzyme "như một hiện tượng tất cả hoặc không" [@novickweiner1957].

## Đọc một biểu đồ tế bào

Bên phải của @fig:f7-15-opening-plate là kiểu biểu đồ thường dùng cho loại số liệu này, một *biểu đồ tần số*. Trục nằm ngang cho biết ánh sáng của một tế bào. Chiều cao cho biết có bao nhiêu tế bào có chừng ấy ánh sáng. Có hai điều nên nhìn lại lần nữa.

Thang đo tăng theo bội số: từ 1 đến 10, từ 10 đến 100. Ánh sáng của các tế bào thường chênh nhau cả nghìn lần, và trên một thang chia đều thì mọi tế bào tối sẽ dồn vào một điểm ở mép trái.

Còn vạch đứt của trung bình, 505, nằm sát đỉnh sáng, dù giữa hình là số 100. Các tế bào sáng góp gần như toàn bộ ánh sáng, nên chúng làm chủ cái tổng.

## Trung bình trở thành gì trong một hỗn hợp

::: derivation der:f7-15-mixture (Trung bình của hai loại tế bào) {lean="none: the mean of a mixture, one line of algebra"}
Gọi $p$ là tỉ lệ tế bào sáng, mỗi tế bào có ánh sáng $h$. Các tế bào còn lại, với tỉ lệ $1 - p$, có ánh sáng $l$. Trong một mẻ cấy $N$ tế bào, ánh sáng cộng lại là
$$ N p\, h + N (1 - p)\, l. $$
Chia cho số tế bào thì $N$ biến mất:
$$ m = p\,h + (1 - p)\,l. $$ {#eq:f7-15-mixture}
Giải phương trình này để tìm tỉ lệ:
$$ p = \frac{m - l}{h - l}. $$ {#eq:f7-15-share}
:::

Nói bằng lời: khi tỉ lệ tế bào sáng tăng, trung bình trượt từ giá trị tối đến giá trị sáng. Đường đi là một đường thẳng. Vì thế một trung bình tăng trơn tru đúng là điều mà một mẻ cấy toàn công tắc cho ta.

::: example ex:f7-15-three-means (Ba mẻ cấy, hai loại tế bào)
Hãy lấy các tế bào tự đặt của chúng ta, tối với $l = 10$ và sáng với $h = 1000$. Khi mười tế bào có một tế bào sáng, trung bình là
$$ 0.1 \times 1000 + 0.9 \times 10 = 109. $$
Với bốn phần mười, nó là $0.4 \times 1000 + 0.6 \times 10 = 406$, và với sáu phần mười là 604. Trung bình đi từ 109 đến 604 mà không tế bào nào đổi độ sáng. Chỉ có thêm tế bào sáng.

*Trung vị* là giá trị của tế bào đứng giữa hàng khi mọi tế bào xếp hàng theo ánh sáng của chúng. Ở hai mẻ đầu, tế bào đứng giữa là tế bào tối, khoảng 10. Ở mẻ thứ ba nó là tế bào sáng, khoảng 1 000. Vậy trung vị nhảy một trăm lần trong khoảng từ 40 đến 60 phần trăm. Nó là con số tốt cho một đỉnh, và là con số tồi cho hai đỉnh.
:::

@eq:f7-15-share chỉ dùng được khi bạn biết $h$ và $l$, mà cả ống thì không cho biết hai số ấy. Trung bình 505 có thể là một nửa số tế bào ở 1 000, hoặc mọi tế bào ở 505, hoặc một phần mười số tế bào ở gần 5 000. Muốn chọn, bạn phải nhìn từng tế bào một. Sau đó bạn lại dùng trung bình được, vì bạn đã biết nó đại diện cho cái gì.

## Cái bẫy ấy ở những nơi khác

Một mẻ nấm men đang lớn, và bạn đo DNA của nó. Trung bình nói mỗi tế bào có một bộ rưỡi nhiễm sắc thể. Trước khi sao chép DNA, tế bào có một bộ, và sau đó có hai bộ. Ít khi bắt gặp một tế bào ở mức một bộ rưỡi. Trung bình cho biết thời gian của chu kì tế bào được chia ra sao, chứ không cho biết một tế bào trông thế nào.

Thời gian cũng trốn được trong một trung bình. Bản thấm của một mẻ cấy cho thấy một vạch đậm dần trong hai giờ. Có thể mỗi tế bào làm ra protein ấy một cách chậm rãi. Cũng có thể mỗi tế bào làm xong trong mười phút, tế bào này sớm, tế bào kia muộn. Vạch trông vẫn như nhau.

Bạn hỏi gì khi một bài báo vẽ một cột cho cả triệu tế bào? Hãy hỏi lời khẳng định nói về mẻ cấy hay về tế bào. "Mẻ cấy làm ra enzyme nhiều gấp ba" thì không cần đến từng tế bào. "Các tế bào đáp ứng yếu" thì cần.

::: check chk:f7-15-half-the-light
Một mẻ cấy có trung bình 208 đơn vị. Tế bào sáng của nó có 1 000 và tế bào tối có 10. Tỉ lệ tế bào sáng là bao nhiêu?
:::

::: check chk:f7-15-one-peak
Một gene được bật ngày càng mạnh. Ở mỗi bước, biểu đồ tần số có một đỉnh, và đỉnh ấy nằm xa hơn về bên phải. Từng tế bào làm gì? Ở đây trung bình của cả mẻ cấy có làm bạn hiểu lầm không?
:::
