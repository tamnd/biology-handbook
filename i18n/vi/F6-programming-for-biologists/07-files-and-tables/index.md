---
title: Tệp và bảng
source: content/F6-programming-for-biologists/07-files-and-tables/index.md
source_hash: "cd905054"
translator: agent:f6-ch07
reviewed_by: ""
---

::: figure fig:f6-07-opening-plate {fig=f6-07-opening-plate width=1 alt="Hai con chim cánh cụt Adélie có nhãn N2A1 và N2A2 đứng bên một chiếc tổ bằng sỏi có một quả trứng. Bảng nhỏ phía dưới ghi cánh chèo 195 mm và khối lượng 3 250 g cho N2A1, và NA ở cả hai ô của N2A2."}
Một chiếc tổ, hai con chim, hai hàng của một bảng. Con thứ nhất đã được đo, con thứ hai thì chưa. NA là viết tắt của "not available", nghĩa là không có. Hình vẽ cho chương này, với các giá trị lấy từ dữ liệu [@horst2020].
:::

Tháng 11 năm 2007, hai con chim cánh cụt Adélie (*Pygoscelis adeliae*) giữ một chiếc tổ bằng sỏi trên Torgersen, một hòn đảo nhỏ cạnh bán đảo Nam Cực. Những người nghiên cứu đợi đến khi trong tổ có quả trứng đầu tiên, rồi bắt cả hai con trưởng thành trong vài phút. Họ đo mỏ bằng thước kẹp, đo cánh chèo bằng thước thẳng, cho chim vào túi rồi cân bằng cân lò xo, lấy một ít máu, và thả nó đi [@gorman2014].

Ở tổ số 2, một con có đủ số liệu: cánh chèo dài \qty{195}{mm} và khối lượng \qty{3250}{g}. Bạn đời của nó thì không có số nào. Bảng ghi "Adult not sampled.", tức là con trưởng thành này chưa được lấy mẫu, và không nói vì sao.

Toàn bộ chim của ba mùa hè đi vào một bảng có 344 hàng và 17 cột, và các tác giả tặng bảng đó cho mọi người [@horst2020]. Bạn mở được nó, và bạn sẽ mở nó. Nó giống một ngăn kéo mẫu vật thật hơn là những danh sách gọn gàng trong sách giáo khoa: có dấu phẩy ở chỗ lạ, có ghi chú bên lề, và có những lỗ hổng như ở tổ số 2.

Một chương trình đọc một bảng như thế bằng cách nào, và nó nên làm gì với một con chim mà không ai đo? Lấp lỗ hổng bằng số không, và một con chim cánh cụt không có khối lượng bước vào số trung bình của bạn. Lặng lẽ vứt hàng ấy đi, và sẽ không ai biết nó từng ở đó. Chương này tìm một lối thứ ba.

## Mục tiêu

Sau chương này bạn có thể:

- mở một tệp văn bản trong một chương trình, đọc nó từng dòng, và dừng lại với một thông báo rõ ràng khi không có tệp;
- nói vì sao cắt một dòng ở mọi dấu phẩy lại cho ra sai cột, và đọc một bảng bằng một bộ đọc tôn trọng dấu ngoặc kép;
- xoay một bảng có mỗi ngày một cột thành một bảng gọn có mỗi quan sát một hàng;
- phân biệt giá trị khuyết với số không, và chỉ ra mỗi thứ làm gì với số trung bình;
- viết một chương trình làm sạch một bảng và để lại một dòng chữ cho mỗi quyết định của nó.

## Bạn đã sẵn sàng chưa?

Bốn câu hỏi này nhìn lại các chương vừa rồi và Tập F4. Đáp án nằm ở đầu phần lời giải.

::: check chk:f6-07-ready
1. Một hàm trả về một giá trị và một lỗi. Bạn nhìn vào cái nào trước, và vì sao? (Chương 4, Hàm.)
2. Bạn hỏi một *map* về một cái tên không có trong nó. Bạn nhận được gì? (Chương 5, Danh sách, map và bản ghi.)
3. Ba con chim nặng 3 000 g, 3 500 g và 4 000 g. Trung bình của chúng là bao nhiêu, và nó thay đổi ra sao khi bạn thêm giá trị thứ tư bằng 0?
4. Một mẫu có [[sampling-bias|thiên lệch chọn mẫu]]. Điều đó nghĩa là gì? (Tập F4, Chương 5.)
:::

## Bản đồ của chương

@fig:f6-07-chapter-map cho thấy con đường, từ một hàng chữ cái trên đĩa đến một câu nói về chim cánh cụt.

::: figure fig:f6-07-chapter-map {fig=f6-07-chapter-map width=1 alt="Một con đường có sáu trạm được đánh số: một tờ giấy có chữ, một dòng chữ với cái kéo, một cây con cạnh một bảng, một bảng có một ô nền sẫm hơn, một danh sách với bút chì, và ba con chim cánh cụt có ba cỡ khác nhau."}
Sáu trạm, mỗi mục một trạm, từ @sec:what-is-inside-a-data-file đến @sec:penguins-in-three-groups.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp.

1. Một chương trình cắt mỗi dòng của bảng chim cánh cụt ở mọi dấu phẩy rồi lấy cột khối lượng cơ thể. Nó sẽ dừng với một lỗi, cho đúng số trung bình, hay cho một số trung bình sai?
2. Trong 344 ô, có một ô chứa hai chữ NA thay cho khối lượng. Một chương trình biến NA thành 0 rồi làm tiếp. Khối lượng trung bình sẽ thành quá lớn, quá nhỏ, hay không đổi?

@sec:commas-quotes-and-columns trả lời câu thứ nhất, và @sec:the-empty-cell-of-a-table trả lời câu thứ hai.
