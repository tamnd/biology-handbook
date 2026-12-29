---
title: Diện tích và thời gian
source: content/L1-ecology/13-diversity/03-diversity-of-a-larger-square.md
source_hash: "f84a8609"
translator: agent:l1-ch13
reviewed_by: ""
---

Hãy đặt một khung vuông rộng một gang tay lên bãi cỏ và đếm số loài cây bên trong. Có thể bạn thấy cỏ và cỏ ba lá. Gấp đôi cái khung, và một cây cúc dại lọt vào. Gấp đôi lần nữa, và có thêm rêu. Mỗi lần bạn thêm một phần đất bằng phần đã có. Số loài mới có bằng số loài đã có không?

Ô rừng ở Barro Colorado trả lời bằng cây cối. Nó gồm 50 hình vuông một hecta, và @fig:l1-13-area-doubling cho thấy các ô ghép từ chúng lồng vào nhau ra sao. Với mỗi kích thước, chúng tôi lấy trung bình trên các ô ghép phủ kín khu rừng ấy. Hãy điền cột cuối trước khi đọc tiếp.

| Ô, hecta | Số loài, trung bình | Loài mới ở lần gấp đôi này |
| --- | --- | --- |
| 1 | 91 | |
| 2 | 118 | 27 |
| 4 | 144 | ? |
| 8 | 169 | ? |
| 16 | 193 | ? |
| 32 | 216 | ? |

::: figure fig:l1-13-area-doubling {fig=l1-13-area-doubling width=1 alt="Ô a: một hình chữ nhật gồm mười nhân năm hình vuông, mỗi hình vuông một hecta. Ở góc dưới bên trái, một ô 1 hình vuông nằm trong một ô 2 hình vuông, ô này nằm trong ô 4, rồi 8, 16 và 32. Ô b: một đồ thị với số lần gấp đôi từ 0 đến 5 và số loài từ 0 đến 250. Sáu chấm, ở 91, 118, 144, 169, 193 và 216 loài, nằm sát một đường thẳng đứt nét."}
Gấp đôi diện tích rồi đếm lại. (a) Một bộ ô lồng nhau trong khu rừng. (b) Số loài trung bình của cây dày hơn 10 cm với mỗi kích thước ô. Đường đứt nét là quy tắc trong bài. Số đếm do chúng tôi tự tính từ dữ liệu mở [@condit2002].
:::

Số loài mới là 27, 26, 25, 24 và 23. Đất tăng gấp đôi, thế mà mỗi lần gấp đôi thêm khoảng 25 loài, không bao giờ thêm 91. Hecta thứ nhất đã có các loài cây phổ biến. Hecta thứ hai lại mang chúng đến, và chỉ những loài hiếm là mới. Vậy quy tắc cho khu rừng này là

$$ S \approx 91 + 25\,k $$ {#eq:l1-13-doublings}

trong đó $k$ đếm số lần bạn đã gấp đôi một hecta.

::: example ex:l1-13-fifty-hectares (Quy tắc có đúng cho cả ô rừng không?)
Cả ô rừng có 50 hecta. Năm lần gấp đôi cho 32 và sáu lần cho 64, nên 50 nằm ở giữa, tại $k = 5.64$. Quy tắc cho $S = 91 + 25 \times 5.64 = 232$. Cuộc điều tra có 225. Sai số là 7 loài, tức 3 phần trăm.

Bây giờ hãy đi theo chiều ngược lại. Một mét vuông thấp hơn một hecta khoảng 13,3 lần chia đôi, nên $k = -13.3$. Quy tắc cho $S = 91 + 25 \times (-13.3) = -242$. Không mét vuông nào có âm 242 loài. Quy tắc mô tả ô rừng này từ 1 đến 50 hecta, và nó đổ vỡ khi ra xa khoảng đó.
:::

Vùng nào cũng có một [[species-area-relationship>|quan hệ giữa số loài và diện tích]] như thế, với những con số khác và thường với một dạng đường cong khác. Tập L8 có những đường cong ấy.

## Hai lí do trong một đường cong

Vì sao một ô vuông lớn hơn có nhiều loài hơn? Hai lí do trộn vào nhau. Lí do thứ nhất nằm ở phép đếm: nhiều đất hơn có nhiều cá thể hơn, và nhiều cá thể hơn thì gặp nhiều loài hiếm hơn. Điều này vẫn đúng ngay cả khi khu rừng giống nhau ở mọi chỗ. Lí do thứ hai là ô vuông lớn hơn bao gồm cả những kiểu chỗ sống khác, chẳng hạn một con suối hay một sườn dốc khô. @sec:many-places-in-one-forest đi tìm những chỗ sống ấy.

Diện tích cũng quan trọng với việc mất loài. Một loài có vùng phân bố rộng thì có nhiều cây, và một trận bão không với tới tất cả. Chương 14, Những mảnh vá trên bản đồ, đưa ý nghĩ này đến những mảnh rừng nhỏ.

## Cùng một khí hậu, một quá khứ khác

Bây giờ đến thời gian. Châu Âu, miền đông Bắc Mỹ và miền đông châu Á có những vùng ấm và mưa gần như nhau. Rừng ở đó có cùng số loài không? Một nghiên cứu so sánh 47 ô rừng và tách ra tác động của khí hậu và của số thân cây. Với cùng khí hậu, các ô ở châu Âu có khoảng một phần năm số loài so với các ô ở vùng ôn đới châu Á. Các ô ở Bắc Mỹ có khoảng hai phần năm [@ricklefs2016]. Những tỉ lệ này do chúng tôi tính từ bảng in trong nghiên cứu.

Khí hậu ngày nay không thể là nguyên nhân của một khác biệt còn lại khi khí hậu bằng nhau. Quá khứ là một nghi can đáng xét. Châu Âu từng có nhiều chi cây gỗ mà nay không còn, và một số chi ấy vẫn mọc ở châu Á và châu Mỹ cho đến hôm nay. Chúng mất khỏi châu Âu trong những thời kì lạnh của vài triệu năm qua. Những chi vượt qua được chịu lạnh giỏi hơn những chi không vượt qua [@svenning2003].

Nhưng ba lục địa chỉ là ba trường hợp. Chúng còn khác nhau về kích thước, về dáng của các dãy núi và về mức độ bị chia cắt. Các tác giả của phép so sánh nêu những nguyên nhân này cùng với băng, và ba trường hợp không đủ để tách chúng ra.

## Hãy làm: gấp đôi ô vuông

::: lab lab:l1-13-double-the-square (Gấp đôi ô vuông thì thêm bao nhiêu loài?) {kind=home kit=kitchen hazard=1 minutes=60 replicates=3 people=none control="góc thứ hai và góc thứ ba của cùng bãi cỏ, đếm theo cùng một cách"}
*Câu hỏi.* Trên một bãi cỏ, một lề đường hay một mảnh sân, mỗi lần gấp đôi diện tích thì có thêm bao nhiêu loài cây mới?

*Dự đoán của bạn.* Hãy ghi ra số loài mà bạn chờ đợi trên một phần tư mét vuông và trên 4 mét vuông.

::: safety
Hãy làm trên một bãi cỏ hay mảnh sân mà bạn được phép vào, xa xe cộ và tránh cái nóng giữa trưa. Hãy vào nhà khi nghe tiếng sấm. Nhìn trước khi đặt tay xuống: trong cỏ có kiến, rắn, mảnh thuỷ tinh và phân chó. Sau đó hãy xem trên da có con ve nào không. Không ăn thứ gì bạn tìm thấy.
:::

*Các bước.*
1. Căng một hình vuông 50 cm nhân 50 cm bằng dây và bốn cái que. Đếm số loài cây trong đó. Bạn không cần biết tên: hãy ghi "lá tròn, có lông" hoặc vẽ cái lá.
2. Gấp đôi thành 50 cm nhân 100 cm và chỉ ghi những loài mới.
3. Gấp đôi tiếp thành 1, 2 rồi 4 mét vuông.
4. Làm như thế từ hai góc khác, và lấy trung bình ba số đếm cho mỗi kích thước.
5. Vẽ số loài trung bình theo số lần gấp đôi.
6. Không nhổ cây nào. Khi về, hãy mang dây và que theo.

*Điều gì có thể sai.* Hai loài có thể trông giống nhau khi còn non, và một loài có thể có hai dáng lá. Khi đó số đếm của bạn quá thấp hoặc quá cao, nhưng dáng của đường cong ít bị ảnh hưởng hơn.

*Tiếp theo.* Hãy đếm một bãi cỏ được cắt và một rìa cỏ không ai cắt. So sánh ô vuông đầu tiên và số loài thêm ở mỗi lần gấp đôi: cả hai có thay đổi không?
:::

::: check chk:l1-13-next-doubling
Giả sử ô rừng trên đảo có 64 hecta. Quy tắc tiên đoán $S$ bằng bao nhiêu? Hãy nêu một lí do khiến con số thật có thể thấp hơn và một lí do khiến nó có thể cao hơn.
:::

::: check chk:l1-13-europe-and-asia
Vì sao việc phép so sánh châu Âu với châu Á tách tác động của khí hậu ra trước lại quan trọng?
:::
