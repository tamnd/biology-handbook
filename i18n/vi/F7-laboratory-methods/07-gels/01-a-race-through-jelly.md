---
title: Cuộc đua xuyên qua thạch
source: content/F7-laboratory-methods/07-gels/01-a-race-through-jelly.md
source_hash: "b75194cc"
translator: agent:f7-ch07
reviewed_by: ""
---

Thạch agar lấy từ rong biển đỏ, và người nấu bếp dùng nó để làm đông các món tráng miệng. Khuấy một gam agar vào 99 gam nước, đun sôi rồi để nguội. Bây giờ nước đứng yên, và bạn cắt được nó bằng dao. Thế nhưng 99 phần trăm của miếng thạch là nước. Một phần trăm còn lại là một tấm lưới của những chuỗi đường dài, và nước nằm trong các mắt lưới.

Một giọt thuốc nhuộm lan qua miếng thạch gần như thể không có tấm lưới nào, vì phân tử thuốc nhuộm nhỏ hơn mắt lưới rất nhiều. Một sợi DNA thì không như vậy. Đó là chỗ dùng của gel.

## Cùng một sức đẩy cho mọi độ dài

DNA mang hai điện tích âm trên mỗi cặp base, mỗi mạch một điện tích. Vì thế trong điện trường nó bị kéo về phía cực dương. Một đoạn 2 000 cặp base có điện tích gấp đôi đoạn 1 000 cặp base, nên bị kéo mạnh gấp đôi.

Vậy nó có chạy nhanh gấp đôi không? Nước giữ nó lại, và lực cản này cũng tăng. Trong nước tự do, khúc nào của sợi cũng cọ vào lớp nước quanh nó. Dài gấp đôi thì lực cản gấp đôi. Lực kéo gấp đôi chống lại lực cản gấp đôi cho ra cùng một tốc độ.

Người ta đã đo điều này. Trong một dung dịch muối ở 25 °C, DNA từ khoảng 400 đến 48 500 cặp base có cùng một tốc độ ứng với mỗi đơn vị của điện trường, \qty{3.75e-4}{cm^2 V^{-1} s^{-1}} [@stellwagen1997]. Các nhà hoá học gọi giá trị này là *độ linh động*. Những đoạn ngắn hơn thì chậm hơn một chút.

::: example ex:f7-07-no-sorting (Không có gel, DNA chạy được bao xa trong một giờ?)
Điện trường là \qty{5}{V.cm^{-1}}, nghĩa là mỗi xentimét đường đi chiếm 5 vôn. Một giờ có 3 600 giây.

*Tốc độ* là độ linh động nhân với điện trường: $3.75 \times 10^{-4} \times 5 = 1.875 \times 10^{-3}$ xentimét trong một giây.

*Quãng đường* là $1.875 \times 10^{-3} \times 3600 = 6.75$ xentimét.

*Điều cần giữ lại.* Độ dài của DNA không có mặt trong phép tính. Đoạn 1 000 và đoạn 10 000 cặp base đều đứng ở 6,75 cm. Đây là câu trả lời cho tiên đoán thứ nhất: không đoạn nào chạy trước.
:::

## Tấm lưới thêm vào điều gì

Trong gel, sợi DNA phải tìm lối đi giữa các sợi của lưới. Một đoạn ngắn lách qua được phần lớn các khe. Một đoạn dài chạm vào nhiều sợi lưới cùng một lúc và mắc quanh chúng. Vì thế lực cản bây giờ tăng nhanh hơn lực kéo, và đoạn dài tụt lại phía sau.

:::: mechanism mech:f7-07-race (Từ một vạch xuất phát đến một thứ tự độ dài)
1. Mỗi sợi DNA bị kéo bằng một lực tăng theo độ dài của nó. Trong nước tự do, lực cản tăng theo cùng một cách (phần a).
2. Vì thế trong nước mọi độ dài chạy ngang nhau. Sau bao lâu chúng vẫn đứng trên một hàng, và không có gì được phân loại (phần b).
3. Trong lưới, các sợi lưới giữ một sợi DNA dài lại nhiều hơn một sợi ngắn. Sợi ngắn chạy trước, và quãng đường cho biết độ dài (phần c).

@fig:f7-07-race cho thấy ba bước này.

::: figure fig:f7-07-race {fig=f7-07-race width=1 alt="Ba phần với một sợi DNA ngắn, một sợi vừa và một sợi dài. Phần a: các sợi mang một, hai và bốn dấu trừ, còn các mũi tên của lực kéo và của lực cản dài ra theo cùng một cách. Phần b: trong nước, ba sợi đã đi xa như nhau tính từ vạch xuất phát. Phần c: giữa các sợi của tấm lưới, vẽ bằng các chấm xám, sợi ngắn ở xa phía trước, sợi vừa theo sau, và sợi dài ở gần vạch xuất phát."}
Ba độ dài của DNA. (a) Lực kéo và lực cản trong nước. (b) Sau khi chạy trong nước. (c) Sau khi chạy qua lưới. Các sợi và các mắt lưới không vẽ theo tỉ lệ.
:::
::::

::: definition def:f7-07-gel-electrophoresis (Điện di trên gel) {lean="none: a term of laboratory work"}
**Điện di trên gel** dùng điện trường kéo các phân tử mang điện đi qua một miếng gel. Điện trường tạo ra sức đẩy, còn tấm lưới của gel giữ các phân tử lớn lại nhiều hơn các phân tử nhỏ.
:::

Với DNA, tấm lưới phần lớn là agarose, thành phần đông tốt nhất của agar. Với protein và với DNA ngắn, đó là polyacrylamide, một tấm lưới mịn hơn được làm ra trong phòng thí nghiệm. Gel càng nhiều chất rắn thì mắt lưới càng nhỏ, và lưới mịn hơn phân loại được những đoạn ngắn hơn.

::: evidence ev:f7-07-hooks (Một phân tử DNA làm gì trong gel?)
*Câu hỏi.* Một phân tử DNA dài trượt qua lưới như một búi tròn, hay nó mắc quanh các sợi lưới?

*Phương pháp.* Steven Smith, Paul Aldridge và James Callis làm cho từng phân tử DNA phát sáng và quay phim chúng dưới kính hiển vi trong lúc một điện trường kéo chúng qua agarose [@smithaldridge1989].

*Đối chứng.* Bản tóm tắt, phần duy nhất chúng tôi đọc được, không nêu đối chứng nào. Người đọc nên hỏi về chính những phân tử ấy khi điện trường tắt.

*Kết quả.* Các phân tử đi theo chiều dọc. Chúng lần lượt duỗi dài ra rồi co lại. Nhiều khi một phân tử vắt quanh một vật cản thành hình chữ U cho đến khi một nhánh thắng.

*Loại trừ.* Hình dung rằng DNA luôn là một quả bóng chui qua các lỗ.

*Còn bỏ ngỏ.* Rất nhiều lần mắc như thế cộng lại thành quãng đường trên bản gel ra sao. Muốn biết điều này phải có một mô hình.
:::

::: check chk:f7-07-same-speed
Một đoạn 3 000 cặp base bị kéo mạnh gấp ba một đoạn 1 000. Vì sao trong nước nó không nhanh gấp ba, và vì sao trong gel nó chậm hơn?
:::

::: check chk:f7-07-turned-round
Có người nối hai dây vào nhầm cực. Điều gì xảy ra với DNA?
:::

## Vôn và phút trên bàn bếp

Tốc độ bằng độ linh động nhân với điện trường, nên quãng đường phải tăng đều theo thời gian và theo hiệu điện thế. Một thứ phẩm màu thực phẩm có thể kiểm tra điều này. Nó mang điện, mắt nhìn thấy được, và vài viên pin nhỏ là đủ. Cuộc chạy chậm, nhưng không cần đến thứ gì nguy hiểm.

::: lab lab:f7-07-volts-and-minutes (Thời gian gấp đôi, số vôn gấp đôi) {kind=home kit=extras number=37 adult=true hazard=2 minutes=180 days=1 replicates=5 people=none organisms="" control="a third gel from the same pot, with the same dye in five holes and no battery"}
*Câu hỏi.* Phẩm màu thực phẩm có đi xa gấp đôi trong gel agar khi thời gian gấp đôi không? Còn khi 18 V thay cho 9 V?

*Dự đoán của bạn.* Hãy viết ra hai con số, một cho thời gian và một cho hiệu điện thế, kèm một lí do lấy từ mục này.

::: safety
Người lớn đun và rót agar, vì nó gây bỏng như mứt nóng. Dùng nhiều nhất ba viên pin 9 V, tổng cộng 27 V, và không bao giờ dùng bộ sạc hay điện lưới. Pha baking soda vào nước, không bao giờ pha muối ăn, vì muối ăn có thể sinh ra khí chlorine. Ở các dây có những bọt nhỏ hydrogen và oxygen: hãy mở cửa sổ và để lửa ở xa. Nối pin sau cùng và tháo pin trước tiên. Không bao giờ để hai cực của pin chạm nhau, và không chạm vào chất lỏng khi pin đang nối. Đặt mọi thứ trên một cái khay, có khăn lau bên cạnh. Đếm số pin lúc bắt đầu và lúc kết thúc, vì trẻ nhỏ có thể nuốt pin. Phẩm màu làm bẩn vải, nên hãy mặc áo cũ. Các hộp và miếng gel không dùng cho thức ăn nữa.
:::

*Bạn cần* bột agar, baking soda, một loại phẩm màu thực phẩm màu lam hoặc lục và ba hộp nhựa dẹt giống nhau dài khoảng 10 cm. Bạn còn cần ba viên pin 9 V, dây điện có kẹp, bốn đoạn dây thép không gỉ, một ống hút, một cái thước và một cái đồng hồ.

*Các bước.*

1. Khuấy một thìa cà phê gạt bằng baking soda vào hai lít nước. Người lớn đun sôi nửa lít nước này với 5 g agar cho đến khi trong, rồi rót vào ba hộp, mỗi hộp dày 5 mm.
2. Khi gel đã chắc, cắt bỏ một dải 1 cm ở cả hai đầu của mỗi hộp. Dùng ống hút khoét năm lỗ thành một hàng ngang ở giữa.
3. Đổ nước baking soda vào hai khoảng trống của mỗi hộp. Chất lỏng chạm vào gel mà không phủ lên gel. Treo một dây thép vào mỗi khoảng trống của hai trong ba hộp.
4. Làm đặc một ít phẩm màu bằng đường để nó nằm yên dưới đáy, rồi nhỏ một giọt vào mỗi lỗ. Đặt thước bên cạnh hàng lỗ.
5. Rút thăm xem hộp nào nhận 9 V (một viên pin), hộp nào 18 V (hai viên nối tiếp) và hộp nào không có pin. Nối pin và bấm giờ.
6. Sau 30 phút và sau 60 phút, đo ở mỗi làn từ giữa lỗ đến giữa vệt màu. Rồi tháo pin.

| Hộp | Phút | Làn 1 | Làn 2 | Làn 3 | Làn 4 | Làn 5 | Trung bình (mm) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| không pin | 30 | | | | | | |
| không pin | 60 | | | | | | |
| 9 V | 30 | | | | | | |
| 9 V | 60 | | | | | | |
| 18 V | 30 | | | | | | |
| 18 V | 60 | | | | | | |

*Từ bảng tới câu trả lời.* Chia trung bình sau 60 phút cho trung bình sau 30 phút. Rồi chia trung bình ở 18 V cho trung bình ở 9 V. Mỗi tỉ số gần 2 hay gần 1 hơn? Hộp không pin cho thấy phẩm màu tự lan ra thế nào.

*Điều gì có thể sai.* Năm làn của một hộp dùng chung một miếng gel và một nguồn pin, nên chúng không phải là năm lần chạy riêng biệt. Hãy lặp lại toàn bộ cuộc chạy vào một ngày khác trước khi tin tỉ số của hiệu điện thế. Điện trường trong gel nhỏ hơn số vôn của pin chia cho khoảng cách, vì một phần số vôn mất ở các dây. Chất lỏng còn trở nên acid ở một dây và kiềm ở dây kia, và một số phẩm màu đổi theo.

*Dọn dẹp.* Chất lỏng đổ xuống bồn cùng nhiều nước. Miếng gel bỏ vào rác nhà bếp.

*Tiếp theo.* Phẩm màu vàng hay đỏ chạy về phía nào? Nếu có một màu đi về phía ngược lại, điều đó nói gì về điện tích của nó?
:::
