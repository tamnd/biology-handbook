---
title: Kiểm định khi bình phương cho một bảng
source: content/F4-experiments-and-statistics/12-counts/04-the-chi-square-test-of-a-table.md
source_hash: 043c54aa
translator: agent:f4-ch12
reviewed_by: ""
---

Thử nghiệm thuốc để lại cho bạn hai tập số đếm trên cùng bốn ô: các số đếm quan sát 45, 5, 30, 20, và các số đếm kì vọng theo không liên kết, 37,5, 12,5, 37,5, 12,5. Khoảng chênh giữa chúng là điều phân biệt một liên kết thật với một dao động ngẫu nhiên. Bạn cân khoảng chênh đó bằng thống kê từ @sec:against-an-expected-share, thống kê khi bình phương, chạy từng ô một qua bảng. Dùng nó để kiểm định một bảng liên hợp xem có liên kết là kiểm định khi bình phương cho một bảng.

Công thức là công thức bạn đã có. Với mỗi ô trong bốn ô, lấy khoảng chênh giữa số đếm quan sát và số đếm kì vọng, bình phương nó, và chia cho số đếm kì vọng. Rồi cộng bốn số hạng. Không có gì mới được thêm; thay đổi duy nhất so với kiểm định mức độ phù hợp là các nhóm giờ là các ô của một bảng và các số đếm kì vọng đến từ các lề. @fig:f4-12-chi-square-idea cho thấy phép cộng ấy, từng ô một, và chỗ tổng rơi trên đường cong.

::: figure fig:f4-12-chi-square-idea {fig=f4-12-chi-square-idea width=0.9 alt="Một sơ đồ của tổng khi bình phương cho thử nghiệm thuốc. Bốn khối nhỏ ngồi thành một hàng, một khối cho mỗi ô bảng. Mỗi khối cho thấy số đếm quan sát, số đếm kì vọng và khoảng chênh giữa chúng, và số hạng nó đóng góp nằm bên dưới. Các khối đọc: bốn mươi lăm so với ba mươi bảy phẩy năm cho một phẩy năm, năm so với mười hai phẩy năm cho bốn phẩy năm, ba mươi so với ba mươi bảy phẩy năm cho một phẩy năm, hai mươi so với mười hai phẩy năm cho bốn phẩy năm. Một dấu cộng ngồi giữa các số hạng và một dấu bằng ở cuối, nơi bốn số hạng cộng về mười hai. Bên dưới, đường cong khi bình phương cho một bậc tự do hạ dốc từ bên trái và nằm sát trục từ lâu trước mười hai. Một vạch đứng ở mười hai, xa ngoài đuôi, và diện tích phía ngoài nó, quá mỏng để nhìn thấy, được ghi p dưới không phẩy không không một."}
Thống kê khi bình phương cho bảng, từng ô một. Mỗi ô cho một khoảng chênh bình phương trên số đếm kì vọng của nó. Bốn số hạng, 1,5, 4,5, 1,5 và 4,5, cộng về 12. Trên đường cong khi bình phương cho một bậc tự do, một giá trị 12 nằm xa ngoài đuôi, nên giá trị p bé xíu.
:::

::: example ex:f4-12-table-chi-square (Khi bình phương cho thử nghiệm thuốc)
Các số đếm quan sát là 45, 5, 30, 20 và các số đếm kì vọng là 37,5, 12,5, 37,5, 12,5. Mỗi khoảng chênh có độ lớn 7,5. Thống kê khi bình phương là
$$ \chi^2 = \frac{(45 - 37.5)^2}{37.5} + \frac{(5 - 12.5)^2}{12.5} + \frac{(30 - 37.5)^2}{37.5} + \frac{(20 - 12.5)^2}{12.5}. $$
Mỗi khoảng chênh bình phương là $7.5^2 = 56.25$, nên các số hạng là $56.25 / 37.5 = 1.5$, $56.25 / 12.5 = 4.5$, $1.5$ lần nữa và $4.5$ lần nữa. Chúng cộng về
$$ \chi^2 = 1.5 + 4.5 + 1.5 + 4.5 = 12.0. $$
:::

Để đọc một giá trị p bạn cần bậc tự do của bảng. Với kiểm định mức độ phù hợp chúng là số nhóm trừ một. Một bảng có hai lề để giữ, không phải một, nên số đếm là một tích. Bậc tự do của một bảng liên hợp là số hàng trừ một, nhân số cột trừ một.

::: definition def:f4-12-table-df (Bậc tự do của một bảng)
Với một bảng liên hợp, bậc tự do là
$$ (\text{số hàng} - 1) \times (\text{số cột} - 1). $$ {#eq:f4-12-table-df}
Lí do là các lề bị dữ liệu cố định. Một khi các tổng hàng và các tổng cột được đặt, bạn tự do chọn các số đếm trong tất cả trừ hàng cuối và cột cuối; phần còn lại bị ép để giữ các lề. Một bảng hai nhân hai có $(2 - 1) \times (2 - 1) = 1$ bậc tự do.
:::

Với một bậc tự do, đường cong khi bình phương là đúng đường cong mà kiểm định mức độ phù hợp đã đọc, nên mốc 3,84 vẫn đứng cho một giá trị p 0,05. Thử nghiệm thuốc cho $\chi^2 = 12.0$, xa trên 3,84. Xác suất của một khoảng chênh lớn thế này, nếu điều trị và sự sống sót không liên kết, là dưới 0,001. Nên điều trị và sự sống sót liên kết: thuốc đã đổi tỉ lệ sống sót nhiều hơn điều ngẫu nhiên tự thân giải thích được. Cách đọc là cách từ Chương 10. Một thống kê lớn nằm xa ngoài đuôi đường cong của nó, diện tích đuôi là giá trị p, và một giá trị p bé xíu nói câu chuyện không liên kết không đứng vững.

Giữ lấy điều kiểm định nói và không nói. Một giá trị p nhỏ nói hai cách phân nhóm liên kết, rằng sự sống sót và điều trị đi cùng nhau. Nó không nói thuốc gây ra sự sống sót, và nó không nói hiệu ứng lớn thế nào. Nguyên nhân đến từ thiết kế, phép thử công bằng của các chương trước, không đến từ bảng. Độ lớn đến từ chính các tỉ lệ: 0,90 sống sót được điều trị so với 0,60 không điều trị. Báo cáo các tỉ lệ và khoảng chênh của chúng bên cạnh kiểm định, như bạn đã báo cáo một cỡ hiệu ứng cùng một giá trị p ở Chương 10. Kiểm định cho bạn biết liên kết có đó; các tỉ lệ cho bạn biết nó quan trọng bao nhiêu.

::: check chk:f4-12-table
Một bảng 200 cây liên hợp hình lá, rộng hoặc hẹp, với một bệnh, nhiễm hoặc sạch. Các số đếm quan sát cho một thống kê khi bình phương 2,9. Một bảng hai nhân hai có bao nhiêu bậc tự do? 2,9 nằm trên hay dưới mốc 3,84, và điều đó nói gì về một liên kết giữa hình lá và bệnh?
:::

Kiểm định khi bình phương, dù so với một tỉ lệ cố định hay qua một bảng, dựa trên một giả thiết lặng lẽ: rằng các số đếm kì vọng không quá nhỏ. Khi một ô kì vọng chỉ một nhúm, đường cong khi bình phương không còn khớp với các xác suất thật, và giá trị p nó cho là sai. Mục cuối nói nhỏ thế nào là quá nhỏ, và dùng gì thay vào.
