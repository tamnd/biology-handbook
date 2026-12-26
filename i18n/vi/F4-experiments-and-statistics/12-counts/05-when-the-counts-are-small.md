---
title: Khi số đếm nhỏ
source: content/F4-experiments-and-statistics/12-counts/05-when-the-counts-are-small.md
source_hash: f07ca72b
translator: agent:f4-ch12
reviewed_by: ""
---

Thống kê khi bình phương là một số đếm các khoảng chênh bình phương, thế mà đường cong bạn đọc giá trị p từ đó thì trơn. Đường cong đó là một xấp xỉ. Nó đứng thay cho các xác suất thật, giật cục của các số đếm nguyên, và nó đứng thay tốt khi các số đếm lớn. Khi các số đếm nhỏ, sự khớp vỡ, và giá trị p từ đường cong sai, thường quá nhỏ, nên kiểm định thấy một liên kết không có ở đó. Mục này nói khi nào không nên tin đường cong và dùng gì thay vào.

Dấu hiệu cảnh báo là một số đếm kì vọng nhỏ, không phải một số đếm quan sát nhỏ. Nhớ lại từ @sec:the-contingency-table rằng các số đếm kì vọng đến từ các lề, và không nhất thiết là số nguyên. Quy tắc thông dụng là không số đếm kì vọng nào nên rơi dưới 5. Nếu mọi ô kì vọng 5 trở lên, đường cong khi bình phương là một chỉ dẫn an toàn. Nếu bất kì ô nào kì vọng ít hơn 5, hãy ngờ giá trị p từ đường cong.

::: definition def:f4-12-small-counts (Quy tắc cho số đếm nhỏ)
Kiểm định khi bình phương dựa vào một xấp xỉ đúng khi các số đếm lớn. Quy tắc làm việc là mọi số đếm kì vọng nên là 5 trở lên. Khi một số đếm kì vọng rơi dưới 5, đường cong khi bình phương cho một giá trị p không đáng tin, và một kiểm định chính xác nên được dùng thay cho nó.
:::

Tại sao là 5, và tại sao là số đếm kì vọng? Đường cong khi bình phương là giới hạn mà phân bố thật của thống kê tiến tới khi các số đếm lớn lên. Xa giới hạn đó, với một ô chỉ kì vọng hai hay ba, các bước thật giữa các số đếm khả dĩ thì thô, và đường cong trơn cắt góc. Một ô có thể kì vọng một phân số như 1.2, điều không một phép thử đơn lẻ nào có thể cho, thế mà đường cong xử lí thống kê như thể mọi giá trị đều đạt tới được. Số đếm quan sát có thể lớn trong khi số đếm kì vọng nhỏ; chính số đếm kì vọng, cái mà xấp xỉ được dựng quanh, là cái quyết định.

::: example ex:f4-12-small (Một bảng quá mỏng cho đường cong)
Một nghiên cứu thí điểm điều trị 12 con vật và để 8 con không điều trị, và ghi sự sống sót. Ba con chết tổng cộng, số còn lại sống. Các tổng hàng là 12 và 8, các tổng cột là 17 sống và 3 chết, tổng chung là 20. Số đếm kì vọng cho được điều trị và chết là
$$ E = \frac{12 \times 3}{20} = 1.8, $$
và cho không điều trị và chết, $8 \times 3 / 20 = 1.2$. Cả hai nằm dưới 5, nên đường cong khi bình phương không đáng tin ở đây. Dù các số đếm này cho khi bình phương bằng bao nhiêu, giá trị p từ đường cong sẽ đánh lạc hướng. Nghiên cứu cần kiểm định chính xác.
:::

Khi một ô quá mỏng, lối ra là bỏ đường cong và đếm các xác suất trực tiếp. Kiểm định chính xác làm việc đó. Nó liệt kê mọi bảng giữ cùng các lề như bảng bạn thấy, tính xác suất của mỗi bảng theo không liên kết, và cộng các xác suất của các bảng xa không liên kết bằng bảng của bạn, hoặc xa hơn. Tổng đó là giá trị p, không đường cong và không xấp xỉ. Phương pháp là phương pháp mang tên Fisher, người đã trình bày nó vào những năm 1930, và nó là bản sinh đôi dạng số đếm của kiểm định hoán vị ở Chương 9: cả hai dựng giá trị p bằng cách liệt kê các kết cục khả dĩ và đếm, thay vì đọc một đường cong.

::: definition def:f4-12-exact-test (Kiểm định chính xác)
Kiểm định chính xác tìm giá trị p của một bảng liên hợp bằng đếm trực tiếp. Giữ các lề cố định, nó liệt kê mọi bảng có thể nảy sinh, cho mỗi bảng xác suất của nó theo không liên kết, và cộng các xác suất của tất cả các bảng ít nhất xa không liên kết bằng bảng đã quan sát. Nó không cần số đếm lớn, vì nó không đọc đường cong nào, nên nó là kiểm định để dùng khi một số đếm kì vọng rơi dưới 5.
:::

Kiểm định chính xác đòi nhiều số học hơn kiểm định khi bình phương, đủ nhiều đến mức nó từng được dành cho các bảng nhỏ nhất và làm bằng tay. Mọi gói thống kê giờ chạy nó trong một khoảnh khắc, nên lựa chọn đơn giản. Khi mọi số đếm kì vọng là 5 trở lên, kiểm định khi bình phương nhanh và tốt. Khi một ô kì vọng ít hơn 5, với tới kiểm định chính xác. Với các bảng mỏng nhất, như một bảng hai nhân hai với các lề một chữ số, ưu tiên kiểm định chính xác dù các số đếm thế nào, vì nó đúng từ cách dựng và không tốn gì thêm.

::: check chk:f4-12-small
Một bảng hai nhân hai có các tổng hàng 15 và 5 và các tổng cột 18 và 2, với một tổng chung 20. Tính số đếm kì vọng cho ô ở hàng 5 và cột 2. Nó nằm trên hay dưới 5, và bạn nên dùng kiểm định nào cho bảng này?
:::

Với lời cảnh báo đó đặt vào chỗ bạn có toàn bộ phương pháp cho số đếm. Bạn tóm tắt một số đếm bằng một tỉ lệ và sai số chuẩn của nó, bạn kiểm định một con đếm so với một tỉ lệ cố định hoặc kiểm định một bảng xem có liên kết bằng thống kê khi bình phương, bạn đếm bậc tự do để đọc giá trị p, và bạn thay vào kiểm định chính xác khi một ô quá mỏng. Phần tóm tắt theo sau gom các mảnh lại, và các bài tập đưa chúng vào việc.
