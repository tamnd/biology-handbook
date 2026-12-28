---
title: Điểm ấy chắc đến đâu?
source: content/L5-field-biology/04-time-and-place/06-how-sure-is-the-point.md
source_hash: "0620375b"
translator: agent:l5-ch04
reviewed_by: ""
---

An đứng dưới ngọn đèn của Góc phố 1 và mở bản đồ trên điện thoại. Một chấm xanh nằm giữa lòng đường, chỗ An không hề đứng. Quanh cái chấm là một vòng tròn nhạt. An đi một vòng quanh dãy phố rồi trở lại đúng viên đá ấy. Bây giờ cái chấm ở trên một mái nhà.

## Điện thoại biết gì

Điện thoại nghe các vệ tinh, chúng nói mình đang ở đâu và mấy giờ. Từ thời gian đi đường của ít nhất bốn tín hiệu, nó tính ra chỗ của chính nó [@chapman2020]. Cây cối làm tín hiệu yếu đi. Tường hắt tín hiệu trở lại, và một tín hiệu đi đường vòng thì đặt điện thoại vào một chỗ khác.

Vòng tròn là điều điện thoại tự đoán về sai số của nó. Điện thoại Android định nghĩa vòng này rất cẩn thận: khả năng chỗ thật nằm bên trong là 68 trên 100 [@androidlocation]. Vậy cứ khoảng ba lần thì một lần bạn ở ngoài vòng. Một tài liệu hướng dẫn chuẩn khuyên ít nhất nên nhân đôi con số mà máy hiện ra [@chapman2020].

## Người ta đã thử nó ra sao

Cơ quan đứng sau các vệ tinh của Mỹ nói rằng dưới trời thoáng, điện thoại thường sai không quá \qty{4.9}{m}, và tệ hơn khi ở gần nhà, cầu và cây [@gpsgov]. Tệ hơn bao nhiêu?

::: evidence ev:l5-04-six-points (Hai mươi lần đến sáu điểm)
*Câu hỏi.* Trong một thành phố có cây và nhà cao, điện thoại sai so với chỗ thật bao xa?

*Phương pháp.* Krista Merry và Pete Bettinger mang một chiếc điện thoại, một chiếc iPhone 6, đến sáu điểm ở Athens, bang Georgia. Người đo đạc đã đo các điểm này từ trước. Trong mỗi đợt của tám đợt, điện thoại đến mỗi điểm hai mươi lần và cho một vị trí khi có và một vị trí khi không có mạng không dây [@merry2019].

*Đối chứng.* Chỗ mà người đo đạc đã đo là sự thật để so từng vị trí, và ở mọi điểm chỉ dùng một chiếc điện thoại.

*Kết quả.* Sai số căn quân phương là một độ sai trung bình trong đó những lần sai xa nặng cân hơn. Tính trên mọi điểm, nó là 7 đến \qty{13}{m}. Ở hai điểm thoáng nhất, nó là 2,4 đến \qty{6.3}{m}. Ở ba điểm cạnh nhà cao hoặc cây lớn, nó là 7,4 đến \qty{18.9}{m}. Từng lần sai riêng lẻ đi từ \qty{0.05}{m} đến \qty{99.7}{m}. Ở vài điểm, phần lớn các lần sai lệch về cùng một hướng.

*Loại trừ.* Kết quả loại trừ một sai số duy nhất cho mọi nơi. Nó cũng loại trừ ý cho rằng đọc nhiều lần thì luôn có ích: trung bình vẫn giữ nguyên độ sai nếu nó luôn nghiêng về một phía.

*Còn bỏ ngỏ.* Đây là một chiếc điện thoại của năm 2014 ở một thành phố. Chúng tôi không tìm thấy phép thử nào với điện thoại mới hơn ở các điểm này.
:::

Đây là câu trả lời cho dự đoán thứ hai của bạn: khoảng mười mét, và đôi khi xa hơn nhiều.

## Mười lần đọc và một vòng tròn

Trong @fig:l5-04-ten-readings, một lần đọc (a) trông rất tự tin. Mười lần đọc (b) cho thấy độ tản. Ở (c), An đánh dấu trung bình và vẽ một vòng tròn đủ rộng.

::: figure fig:l5-04-ten-readings {fig=l5-04-ten-readings width=1 alt="Ba ô cùng một tỉ lệ. (a) Một điểm trong một vòng tròn nhạt 5 mét. (b) Mười điểm thành một đám thưa. (c) Một dấu thập đỏ ở trung bình của mười điểm, một vòng tròn đỏ 10 mét quanh nó, và một hình vuông rỗng, chỗ thật, nằm trong vòng tròn nhưng không ở giữa."}
Một chỗ, mười lần đọc, một ví dụ với các con số bịa. Hình vuông rỗng ở (c) là chỗ thật, điều mà ngoài đời bạn không biết.
:::

::: example ex:l5-04-mean-of-ten (Trung bình và độ tản)
Mười điểm nằm cách viên đá thật 3, 5, 2, 7, −2, 4, 6, 1, 9 và 5 mét về phía đông. Tổng là 40, nên trung bình lệch $40 / 10 = 4$ mét về phía đông. Về phía bắc, mười giá trị là 2, −1, 6, 3, 1, −4, 5, −2, 1 và 9. Tổng là 20, và trung bình lệch $20 / 10 = 2$ mét về phía bắc.

Vậy trung bình trượt khỏi viên đá $\sqrt{4^2 + 2^2} = 4.5$ mét. Độ tản cho biết các lần đọc khớp nhau đến đâu. Nó không cho biết rằng tất cả đều nghiêng về phía đông, có thể vì một bức tường ở phía tây.
:::

::: definition def:l5-04-coordinate-uncertainty (Độ không chắc chắn của toạ độ) {lean="none: a definition in words; no formal statement is made"}
**Độ không chắc chắn của toạ độ** của một bản ghi là một khoảng cách tính bằng mét đứng cạnh điểm của nó. Đó là bán kính của một vòng tròn quanh điểm ấy, đủ rộng để chứa trọn nơi mà bản ghi nói đến.
:::

Vòng tròn phải che được mọi thứ có thể đặt chỗ thật ra xa điểm của bạn. Hãy cộng ba phần.

1. *Thiết bị.* Lấy hai lần bán kính mà điện thoại hiện ra, hoặc hơn nữa khi ở giữa nhà cao.
2. *Kích thước của nơi ấy.* Bạn ngồi trên ghế và nhìn một ngọn đèn cách \qty{5}{m}, hoặc bạn đi dọc \qty{200}{m} đường. Con vật ở đâu đó trong khoảng ấy.
3. *Bản đồ.* Nếu bạn đặt điểm bằng ngón tay, hãy cộng bề rộng của ngón tay tính trên mặt đất.

::: example ex:l5-04-write-the-radius (Bạn ghi con số nào?)
Điện thoại hiện một vòng tròn \qty{8}{m}. Bạn đã xem bướm đêm ở một ngọn đèn cách bạn \qty{5}{m}. Độ không chắc chắn là $2 \times 8 + 5 = 21$ mét. Hãy làm tròn lên và ghi \qty{25}{m}. Một người bạn không có tín hiệu đã đặt ngón cái lên bản đồ. Ngón cái ấy che \qty{8}{mm} ở tỉ lệ 1 trên 25 000, tức là $8 \times 25000 / 1000 = 200$ mét.
:::

Một bán kính \qty{200}{m} không có gì đáng ngượng. Nó trả lời được "công viên nào?" chứ không trả lời được "bờ nào của cái ao?"

## Đường số không nào? Hệ quy chiếu

Khách tham quan đứng mỗi chân một bên vạch đồng cũ ở Greenwich. Điện thoại của họ không hiện số không ở đó: đường số không của các vệ tinh nằm cách khoảng \qty{102}{m} về phía đông [@wikireferencemeridian]. *Hệ quy chiếu* là hình dạng Trái Đất đã được thoả thuận cùng với các đường số không của nó, và có rất nhiều hệ như thế. Điện thoại dùng hệ có tên WGS84. Bản đồ giấy cũ thường dùng hệ khác, và khi ấy cùng hai con số có thể chỉ những nơi cách nhau vài mét, hoặc tệ nhất là \qty{5359}{m} [@chapman2020]. Vậy hãy ghi "WGS84" một lần ở đầu cuốn sổ, và chép tên hệ quy chiếu của mỗi bản đồ giấy.

## Những chữ số không ai đo

Điện thoại có thể cho 21,028889; 105,852500. Chữ số lẻ thứ sáu là bề rộng của một bàn tay, trong khi điện thoại đã sai mười mét. Những chữ số như thế là *độ chính xác giả*: chúng nói quá điều mà phép đo nắm được.

Dù vậy đừng cắt bớt nhiều chữ số, vì làm tròn sẽ dời điểm đi. Hãy giữ năm chữ số lẻ, và để bán kính lên tiếng.

Trường hợp tệ nhất là một điểm không có bán kính. Ai đó gõ "Hải Phòng" cho một mẫu vật cũ, và một chương trình đặt điểm vào giữa thành phố, với sáu chữ số lẻ. Cái cây thì mọc cách đó mười kilômét. Điểm ấy không sai nếu bán kính vươn từ giữa thành phố đến mép xa nhất.

Chuyện này xảy ra thường xuyên. Tháng 3 năm 2021, khoảng 104 triệu mẫu vật bảo tàng trong một cơ sở dữ liệu thế giới có toạ độ, và khoảng 33 triệu trong số đó có độ không chắc chắn [@marcer2022]. Tức là $33 / 104 = 0.32$, chưa đến một phần ba.

Một bán kính ghi cẩn thận là một phần của một [[biological-record>|bản ghi sinh học]], và Chương 15, Những bản ghi bền lâu, dùng đến nó. Chương ấy cũng nói khi nào phải cố ý giấu một nơi, vì một loài cây hay con vật hiếm.

::: lab lab:l5-04-where-am-i (Tôi đang ở đâu?) {kind=home kit=phone hazard=1 minutes=40 days=2 replicates=10 people=none control="cùng chiếc điện thoại ở một điểm thứ hai dưới trời thoáng, mười lần đọc trong cùng ngày"}
*Câu hỏi.* Mười lần đọc của một điểm cách nhau bao xa, và vòng tròn của điện thoại có nói thật không?

*Dự đoán của bạn.* Viết khoảng cách giữa hai lần đọc xa nhau nhất, cạnh một ngôi nhà hoặc dưới một cái cây, và ở chỗ thoáng. Viết xem trong mười lần đọc có bao nhiêu lần nằm trong vòng tròn.

::: safety
Chọn hai điểm công cộng mà bạn có thể đứng yên: không phải lòng đường, không phải mép sân ga, mái nhà hay mép nước. Không nhìn điện thoại khi đang đi. Hãy đi ban ngày, và trẻ em thì đi cùng người lớn. Dừng lại khi có dông hoặc nắng nóng gay gắt, và mang nước và mũ. Coi chừng chó thả rông, và ở bãi cỏ thì coi chừng rắn và ve. Che kín tay chân để tránh muỗi. Không dùng nhà bạn, trường bạn hay nhà một người bạn làm điểm đo.
:::

*Bạn cần.* Một chương trình trên điện thoại hiện vĩ độ và kinh độ với năm chữ số lẻ, một cây bút chì, một cuốn sổ, và một vạch phấn đánh dấu điểm.

*Chọn một trong ba nơi.* Thành phố nhiệt đới: cổng một khu chợ và giữa một quảng trường. Ruộng lúa: một trạm bơm bên lối đi chung và chỗ thoáng trên lối ấy cách đó \qty{100}{m}. Khu vườn ôn đới: dưới một cây lớn trong công viên và trên bãi cỏ cạnh nó.

*Các bước.*

1. Đứng ở điểm thứ nhất, cầm điện thoại nằm ngang, và chờ một phút.
2. Ghi giờ, vĩ độ, kinh độ và bán kính mà chương trình hiện ra.
3. Đóng chương trình, đi ra xa \qty{30}{m}, trở lại vạch phấn, và mở nó lên lần nữa. Nhờ vậy lần đọc sau là một lần đọc mới.
4. Làm tiếp cho đến khi có năm lần đọc. Làm như thế ở điểm thứ hai.
5. Quay lại vào một ngày khác, một giờ khác, và đọc thêm năm lần ở mỗi điểm.

*Từ các lần đọc đến một câu trả lời.* Lấy vĩ độ trung bình và kinh độ trung bình của mười lần. Lấy từng lần đọc trừ đi trung bình. Một bước của chữ số lẻ thứ năm là \qty{1.1}{m} về phía bắc. Về phía đông nó là \qty{1.1}{m} nhân với cosin của vĩ độ nơi bạn. Với mỗi lần đọc, $d = \sqrt{x^2 + y^2}$ là khoảng cách của nó đến trung bình, với $x$ là số mét về phía đông và $y$ là số mét về phía bắc.

| Lần đọc (số bịa) | Về phía đông so với trung bình, m | Về phía bắc so với trung bình, m | Khoảng cách, m | Bán kính hiện ra, m |
| --- | --- | --- | --- | --- |
| 1 | −1 | 0 | 1,0 | 5 |
| 2 | 1 | −3 | 3,2 | 5 |
| 3 | −2 | 4 | 4,5 | 6 |
| 4 | 3 | 1 | 3,2 | 5 |
| 5 | −6 | −1 | 6,1 | 5 |
| 6 | 0 | −6 | 6,0 | 5 |
| 7 | 2 | 3 | 3,6 | 6 |
| 8 | −3 | −4 | 5,0 | 5 |
| 9 | 5 | −1 | 5,1 | 6 |
| 10 | 1 | 7 | 7,1 | 6 |

Ở đây bảy trong mười khoảng cách không lớn hơn bán kính bên cạnh. Các lần đọc 5, 6 và 10 thì lớn hơn. Như thế gần với 68 trên 100. Rồi vẽ đám điểm lên giấy kẻ ô, mỗi ô một mét. Ghi độ không chắc chắn: khoảng cách lớn nhất, hoặc hai lần bán kính thường gặp nếu số ấy lớn hơn.

*Điều gì có thể sai.* Độ tản được đo từ trung bình chứ không từ chỗ thật. Nếu điểm của bạn là một mốc có trên một bản đồ tốt, chẳng hạn góc một cây cầu, hãy so trung bình với cả bản đồ. Bản đồ cũng có sai số riêng.

*Để nơi ấy như cũ.* Lau vạch phấn đi, và chỉ đi trên lối đi.

*Hai phiên bản.* Bản riêng ở lại trong sổ. Chỉ chia sẻ những điểm công cộng. Dưới 13 tuổi thì giữ bản riêng, và không bao giờ gửi nơi bạn sống.

*Tiếp theo.* Thử hai chiếc điện thoại cạnh nhau, hoặc thử điểm thoáng vào giữa trưa và lúc hoàng hôn.
:::

::: check chk:l5-04-circle
Điện thoại hiện một vòng tròn \qty{10}{m} ở một chỗ giữa những ngôi nhà cao. Chỗ thật có nằm bên trong không? Bạn ghi gì vào sổ cho một cái cây mà bạn đang đứng dưới gốc, với tán có bán kính \qty{4}{m}?
:::

::: check chk:l5-04-six-decimals
Hai bản ghi của một loài: (a) 21,028889; 105,852500, không có bán kính, lấy từ một cuốn sách năm 1930 ghi "Hà Nội". (b) 21,03; 105,85, bán kính \qty{800}{m}, kèm bản đồ. Bạn dùng bản ghi nào để hỏi loài ấy có sống gần hồ không?
:::
