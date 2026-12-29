---
title: Một phân tử từ tuần trước
source: content/F7-laboratory-methods/09-copying/05-one-molecule-from-last-week.md
source_hash: "dec2967b"
translator: agent:f7-ch09
reviewed_by: ""
---

Có người mở một ống của đợt chạy tuần trước. Nó kêu một tiếng nhỏ, và chẳng thấy gì cả. Nhưng một làn sương đã thoát ra, mịn hơn hơi thở trên ô cửa kính lạnh. Nó trôi qua mặt bàn, và một giọt đậu xuống miệng một chai nước sạch.

::: estimate est:f7-09-droplet (Trong một giọt không nhìn thấy có bao nhiêu bản sao?)
Giả sử ống đã chạy xong chứa $10^{12}$ bản sao trong 50 microlít. Một microlít là $10^9$ micrômét khối, vậy ống có $5 \times 10^{10}$ micrômét khối.

Một giọt rộng 10 micrômét, mảnh hơn một sợi tóc, có bán kính 5 micrômét và thể tích $\frac{4}{3} \times 3.1416 \times 5^3 = 520$ micrômét khối. Vậy nó mang $\frac{10^{12}}{5 \times 10^{10}} \times 520 = 10400$ bản sao.
:::

Mười nghìn phân tử, mà một là đủ. Phương pháp không thể biết phân tử này từ đâu đến. Và bản sao của một đợt chạy cũ là thứ bẩn tệ nhất: chúng đã có sẵn độ dài đúng, và cả hai mồi đều khớp.

## Vạch trong làn nước

Chương 2 đã giới thiệu [[no-template-control|đối chứng không khuôn]]: một ống có đủ mọi thứ, và có nước ở chỗ của mẫu. Bây giờ bạn có thể nói nó làm gì. @fig:f7-09-water-lane cho thấy hai bản gel với cùng các mẫu.

::: figure fig:f7-09-water-lane {fig=f7-09-water-lane width=1 alt="Hai bản gel được vẽ, a và b, mỗi bản có sáu làn: một thang gồm các độ dài đã biết, nước, nấm men đã biết, và các mẫu 1, 2 và 3. Các giếng ở phía trên. Trong gel a làn nước trống, nấm men đã biết có một vạch đậm ở 200 cặp base, mẫu 1 và 3 có vạch ở đó còn mẫu 2 thì không. Trong gel b mọi làn đều có vạch ở 200 cặp base, và làn nước cũng có một vạch, yếu hơn các vạch khác."}
Hai bản gel sau 35 vòng, với cùng ba mẫu. Trong (a) làn nước trống. Trong (b) nó có một vạch đúng độ dài. Làn "men" chứa DNA từ một mẻ cấy nấm men thuần. Các gel do một chương trình vẽ từ những lượng đặt ra.
:::

Hãy đọc gel (a) trước. Nấm men đã biết có một vạch, vậy việc sao chép chạy tốt. Nước không có vạch. Mẫu 1 và 3 có vạch, mẫu 2 không có. Bây giờ đến gel (b). Vạch của nước yếu hơn vạch của các mẫu. Bạn có được nói "các mẫu có nhiều hơn, vậy chúng là thật" không? Không. Sau 35 vòng nhiều ống đã gần đoạn bình nguyên, và một phân tử đi lạc có mặt từ vòng đầu thì gần như đã đuổi kịp. Trong (b) không dùng được làn nào, kể cả làn của mẫu 2, vốn trống trong (a).

Các phòng thí nghiệm giữ làn sương ở ngoài bằng cách nào? Ý tưởng là một con đường một chiều. Việc sạch, trước khi sao chép, có phòng riêng và dụng cụ riêng. Cái gì đã được sao chép thì không bao giờ quay lại đó. Shirley Kwok và Russell Higuchi đã nói điều này với mọi người năm 1989, khi phương pháp còn trẻ [@kwok1989]. PCR định lượng cũng giúp thêm, vì các ống của nó đóng kín luôn.

## Điều mà một làn sạch không nói

Ống nước kiểm tra các chai và bàn tay ở bước cuối cùng. Nhưng mẫu đã có một lịch sử trước đó. Có người đã cắt nó, mở các tế bào của nó và rửa DNA của nó. Ở mỗi bước đều có thể lẫn thứ bẩn, và nước thì không trải qua bước nào trong số ấy.

Vì vậy có một mẫu trắng thứ hai, bắt đầu sớm hơn. Đó là một ống hoàn toàn không có mẫu, đi trọn con đường: mở tế bào, rửa và sao chép. Nó được gọi là *mẫu trắng chiết*. Người đọc đi tìm cả hai.

Và có thứ bẩn mà không mẫu trắng nào cho thấy, vì nó nằm ngay trong mẫu. Câu chuyện sau đây xoay quanh điều ấy.

## DNA của một con khủng long

Năm 1994 Scott Woodward và các cộng sự công bố một điều mà nhiều người từng mơ tới. Họ đã lấy những mảnh xương từ trần một mỏ than ở Utah, trong lớp đá thuộc thời khủng long, khoảng 80 triệu năm tuổi. Họ sao chép một đoạn của một gene và đọc các chữ của nó.

::: evidence ev:f7-09-old-bone (Xương có giữ được DNA sau 80 triệu năm không?)
*Câu hỏi.* Những mảnh DNA ngắn có thể tồn tại trong xương hàng triệu năm không?

*Phương pháp.* DNA được rút ra từ các mảnh xương. PCR sao chép một phần của gene cytochrome *b*, gene mà ở động vật nằm trong vòng DNA nhỏ của ti thể. Các bản sao được giải trình tự [@woodward1994].

*Đối chứng.* Các trình tự được so với mọi trình tự đã biết. Không cái nào giống hệt. Chúng tôi chỉ đọc được bản tóm tắt của bài báo này, nên không thể nói những mẫu trắng nào đứng cạnh nó.

*Kết quả.* Các tác giả coi những trình tự mới là DNA của xương cổ. Năm sau có bốn lá thư. Blair Hedges và Mary Schweitzer đặt các trình tự vào một cây họ hàng, và chúng chỉ về một nguồn đang sống ngày nay, có lẽ là người [@hedges1995]. Steven Henikoff, và Marc Allard cùng các cộng sự, cũng viết thư [@henikoff1995; @allard1995]. Hans Zischler và các cộng sự làm một thí nghiệm. Họ lấy DNA người từ nhân, đã bỏ ti thể đi, và sao chép nó bằng cùng cặp mồi. Họ được những trình tự rất giống các trình tự của xương [@zischler1995].

*Loại trừ.* Rằng một trình tự chưa ai từng thấy thì ắt phải cổ. Nhân tế bào của chúng ta chứa những bản sao cũ đã biến đổi của các gene ti thể, và năm 1994 ít người đã nhìn đến chúng.

*Còn bỏ ngỏ.* Woodward trả lời trong cùng số báo [@woodward1995]. Không ai có thể quay lại ống ấy để xem phân tử nào là phân tử đầu tiên. Điều có thể nói là chỉ vài tế bào của một người cũng đủ để giải thích kết quả.
:::

Ai đã hỏi điều gì? Nhóm thứ nhất hỏi: *trình tự này đã được biết chưa?* Cái cây hỏi: *họ hàng của nó là ai?* Một con khủng long phải đứng gần chim và cá sấu, vì đó là những họ hàng gần nhất còn sống của nó. Còn thí nghiệm hỏi: *nó có thể đến từ chúng ta không?* Câu hỏi cuối là mạnh nhất, vì nó thử tạo ra cùng kết quả ấy mà không cần một mẩu xương nào. @fig:f7-09-whose-dna vẽ ba câu hỏi này.

::: figure fig:f7-09-whose-dna {fig=f7-09-whose-dna width=1 alt="Bên trái là một cây họ hàng có cá sấu, chim, chuột và người. Một nhánh đứt nét giữa cá sấu và chim được ghi: khủng long phải đứng ở đây. Một mũi tên cạnh nhánh người được ghi: các trình tự đứng ở đây. Bên phải là hai hàng ống. Xương cộng với mồi cho một vạch. DNA nhân của người cộng với cùng cặp mồi cũng cho một vạch, với các chữ gần giống hệt."}
Hình vẽ, không có khoảng cách nào được đo. Bên trái: chỗ mà DNA của một con khủng long phải đứng trong cây họ hàng, và chỗ mà các lá thư tìm thấy các trình tự. Bên phải: phép thử hỏi xem cùng cặp mồi ấy có đưa ra một trình tự như thế khi hoàn toàn không có xương hay không.
:::

Đối chứng nào sẽ cho biết? Một mình làn nước thì không. Một ống không có xương đi trọn con đường có thể đã cho thấy, nếu DNA người đến từ các chai. Nếu nó đến từ những bàn tay đã cầm khúc xương thì mẫu trắng vẫn sạch. Chống lại điều đó thì có một phòng thí nghiệm thứ hai với một mảnh khác của cùng khúc xương, và có cái cây. Và tốt nhất là câu hỏi của lá thư cuối cùng, hỏi trước khi kết quả được in: *cặp mồi này tìm thấy gì ở những người trong căn phòng này?*

## DNA có thể già đến đâu?

Các công trình về sau cho thêm một lí do để nghi ngờ. Morten Allentoft và các cộng sự đo DNA trong 158 khúc xương cổ của chim moa, một loài chim lớn của New Zealand nay không còn nữa. Tỉ lệ các đoạn còn nguyên giảm một nửa trong 521 năm, với những đoạn 242 cặp base ở khoảng 13 °C [@allentoft2012].

::: example ex:f7-09-half-lives (Tám mươi triệu năm tính bằng thời gian bán huỷ)
Nếu cũng [[half-life|thời gian bán huỷ]] ấy áp dụng cho khúc xương trong mỏ, thì đã có $80000000/521 = 154000$ thời gian bán huỷ trôi qua.

Sau mười thời gian bán huỷ, một nghìn đoạn còn lại một, vì $2^{10} = 1024$. Sau 154 000 lần thì không còn gì, từ bất kì khúc xương nào, to đến đâu cũng vậy.

*Tính như thế có công bằng không?* Cái lạnh làm DNA bền hơn. Các tác giả tính rằng ở 5 °C dưới không, liên kết cuối cùng sẽ gãy sau khoảng 6,8 triệu năm. Ngay cả con số ấy cũng kém xa 80 triệu.
:::

Dù vậy, DNA cổ là có thật. Từ răng của voi ma mút trong đất đóng băng ở Siberia, người ta đã lấy được DNA hơn một triệu năm tuổi [@vandervalk2021]. Những người làm việc này giữ khúc xương xa mọi DNA khác, mang các mẫu trắng đi suốt con đường, và tìm những hư hại mà thời gian để lại trong DNA cổ thật sự.

::: check chk:f7-09-which-blank
Với mỗi trường hợp, hãy nói cái gì sẽ cho thấy lỗi: làn nước, mẫu trắng chiết, cả hai hay không cái nào. (a) Một chai enzyme có lẫn chút DNA nấm men. (b) Chất lỏng dùng để mở tế bào có lẫn chút DNA nấm men. (c) Một vụn bánh mì rơi lên chiếc lá trước khi lá đến phòng thí nghiệm.
:::
