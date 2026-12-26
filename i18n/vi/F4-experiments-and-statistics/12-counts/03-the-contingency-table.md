---
title: Bảng liên hợp
source: content/F4-experiments-and-statistics/12-counts/03-the-contingency-table.md
source_hash: 156550ac
translator: agent:f4-ch12
reviewed_by: ""
---

Kiểm định mức độ phù hợp cần một tỉ lệ ấn định trước khi dữ liệu tới. Nhiều câu hỏi số đếm không cho bạn một tỉ lệ như thế. Bạn điều trị 50 con vật bằng một thuốc và để 50 con không điều trị, rồi ghi cho mỗi con nó sống hay chết. Giờ bạn có hai cách phân nhóm của cùng 100 con vật: nó ở nhánh nào, và nó có sống sót không. Câu hỏi là hai cái có đi cùng nhau không, sự sống sót có phụ thuộc vào điều trị không. Không tỉ lệ nào được trao cho bạn. Bạn phải tìm kì vọng bên trong dữ liệu.

Bước đầu là bày các số đếm ra. Một bảng với một cách phân nhóm chạy dọc bên cạnh và cách kia chạy dọc theo đỉnh, một số đếm trong mỗi ô, là một bảng liên hợp. Với thử nghiệm thuốc, bên cạnh là nhánh, được điều trị hoặc không điều trị, và đỉnh là kết cục, sống hoặc chết.

::: definition def:f4-12-contingency-table (Một bảng liên hợp)
Một **bảng liên hợp** xếp một tập cá thể theo hai cách phân nhóm cùng một lúc. Một cách phân nhóm gán nhãn cho các hàng, cách kia gán nhãn cho các cột, và mỗi ô giữ số đếm cá thể có cặp nhãn đó. Tổng của một hàng hoặc một cột là một tổng lề, và tổng của tất cả các ô là tổng chung. Một bảng với hai hàng và hai cột là một bảng hai nhân hai.
:::

@fig:f4-12-contingency-table bày thử nghiệm thuốc ra. Bốn ô trong giữ các số đếm, và các lề giữ các tổng hàng, các tổng cột và tổng chung.

::: figure fig:f4-12-contingency-table {fig=f4-12-contingency-table width=0.9 alt="Một bảng liên hợp hai nhân hai cho một thử nghiệm thuốc. Các hàng là được điều trị và không điều trị, các cột là sống và chết. Các ô trong đọc: được điều trị và sống bốn mươi lăm, được điều trị và chết năm, không điều trị và sống ba mươi, không điều trị và chết hai mươi. Một cột lề bên phải cho các tổng hàng, năm mươi cho được điều trị và năm mươi cho không điều trị. Một hàng lề bên dưới cho các tổng cột, bảy mươi lăm sống và hai mươi lăm chết. Góc dưới phải giữ tổng chung, một trăm. Hàng được điều trị nghiêng về sống trong khi hàng không điều trị đều hơn, điều mắt có thể thấy nhưng không thể cân."}
Thử nghiệm thuốc dưới dạng một bảng hai nhân hai. Các hàng là nhánh điều trị, các cột là kết cục. Các ô trong là các số đếm, cột bên phải và hàng dưới cùng là các tổng lề, và góc là tổng chung của 100 con vật.
:::

Đọc bảng trước khi kiểm định nó. Trong hàng được điều trị, 45 trong 50 sống, một tỉ lệ sống sót 0.90. Trong hàng không điều trị, 30 trong 50 sống, một tỉ lệ 0.60. Hai tỉ lệ khác nhau, điều này gợi ý một liên kết. Nhưng một khác biệt về tỉ lệ là điều đôi khi bạn sẽ thấy từ ngẫu nhiên ngay cả khi không có liên kết nào, như một đồng xu tung cho những chuỗi mặt ngửa. Mắt không thể phân biệt một liên kết thật với một dao động ngẫu nhiên. Bạn cần kì vọng theo không liên kết, rồi thống kê khi bình phương để cân khoảng chênh.

Đây là ý tưởng cho ra kì vọng. Nếu điều trị không ảnh hưởng gì đến sự sống sót, thì tỉ lệ sống sót nên như nhau trong cả hai nhánh, và bằng tỉ lệ chung. Qua tất cả 100 con vật, 75 con sống, một tỉ lệ 0.75. Theo không liên kết, 0.75 đó nên giữ trong nhánh được điều trị và trong nhánh không điều trị như nhau. Nên nhánh được điều trị, với 50 con vật, sẽ được kì vọng cho $0.75 \times 50 = 37.5$ con sống, và nhánh không điều trị cũng vậy. Số đếm kì vọng trong một ô là tỉ lệ chung cho cột của nó, nhân với cỡ của hàng của nó.

Quy tắc đó có một dạng gọn. Tỉ lệ chung cho một cột là tổng cột chia cho tổng chung. Nhân với tổng hàng, số đếm kì vọng trong một ô là tổng hàng nhân tổng cột, chia cho tổng chung.

::: definition def:f4-12-expected-count (Số đếm kì vọng theo không liên kết)
Với một ô của một bảng liên hợp, số đếm kì vọng nếu hai cách phân nhóm không liên kết là
$$ E = \frac{(\text{tổng hàng}) \times (\text{tổng cột})}{\text{tổng chung}}. $$ {#eq:f4-12-expected}
Mỗi hàng giữ tổng của nó và mỗi cột giữ tổng của nó, nhưng các số đếm bên trong được trải sao cho mọi hàng cho cùng các tỉ lệ. Khoảng chênh giữa các số đếm kì vọng này và các số đếm quan sát là điều kiểm định cân.
:::

::: example ex:f4-12-expected (Các số đếm kì vọng cho thử nghiệm thuốc)
Thử nghiệm thuốc có các tổng hàng 50 và 50, các tổng cột 75 sống và 25 chết, và một tổng chung 100. Số đếm kì vọng cho được điều trị và sống là
$$ E = \frac{50 \times 75}{100} = 37.5. $$
Các ô khác theo cùng cách: được điều trị và chết, $50 \times 25 / 100 = 12.5$; không điều trị và sống, $50 \times 75 / 100 = 37.5$; không điều trị và chết, $50 \times 25 / 100 = 12.5$. Bốn số đếm kì vọng giữ cả hai lề: các hàng vẫn cộng về 50 và 50, các cột vẫn cộng về 75 và 25. Lưu ý một số đếm kì vọng không nhất thiết là một số nguyên, dù mọi số đếm quan sát thì là.
:::

Các số đếm quan sát là 45, 5, 30, 20. Các số đếm kì vọng theo không liên kết là 37.5, 12.5, 37.5, 12.5. Nhánh được điều trị cho nhiều con sống hơn điều không liên kết sẽ cho, và nhánh không điều trị thì ít hơn. Những khoảng chênh đó có lớn hơn điều ngẫu nhiên tạo ra không là việc của mục tiếp, nơi chạy thống kê khi bình phương qua bảng.

::: check chk:f4-12-expected
Một bảng ghi 60 con côn trùng đực và 40 con cái, mỗi con có cánh hoặc không cánh. Qua tất cả 100 con, 70 con có cánh. Theo không liên kết giữa giới tính và dạng cánh, bạn sẽ kì vọng bao nhiêu con đực có cánh? Dùng tổng hàng cho đực, tổng cột cho có cánh, và tổng chung.
:::

Một bảng liên hợp biến một câu hỏi về một liên kết thành một tập số đếm quan sát và một tập số đếm kì vọng, các số đếm kì vọng dựng từ các lề theo không liên kết. Đó là cùng phép so quan sát với kì vọng mà kiểm định mức độ phù hợp đã làm, giờ với kì vọng rút ra từ dữ liệu. Thống kê cân khoảng chênh là thống kê bạn đã có.
