---
title: Một chiếc điện thoại đo màu xanh
source: content/F7-laboratory-methods/08-light-as-a-ruler/04-a-phone-that-measures-blue.md
source_hash: "bf540fe8"
translator: agent:f7-ch08
reviewed_by: ""
---

Bạn không cần cái hộp xám nào để thử định luật này. Một chiếc điện thoại có hàng triệu đầu dò nhỏ sau ống kính, và khoảng một phần tư số đó đứng sau kính lọc đỏ. Giấy trắng làm cái đèn. Tập F6, ở chương nói về hình ảnh như dữ liệu, cho thấy một chương trình đọc giá trị đỏ của một mảng trên bức ảnh như thế nào.

Một tệp ảnh không lưu lượng ánh sáng. Điện thoại uốn các con số đi để những chỗ tối trông đúng trên màn hình. Với một phép thử đầu tiên, điều này ít gây hại. Ở nơi phép uốn gần với một luỹ thừa của ánh sáng, nó nhân mọi độ hấp thụ với cùng một thừa số. Đường thẳng bớt dốc đi và vẫn là đường thẳng. Vậy hãy so các cốc trong cùng một bức ảnh với nhau, và đừng bao giờ so với một cái máy.

::: lab lab:f7-08-phone-colorimeter (Điện thoại làm máy đo màu xanh) {kind=home kit=phone adult=true hazard=1 minutes=120 days=1 replicates=5 people=none control="một cốc nước thường thứ hai trong mỗi bức ảnh, tức mẫu trắng" number=29}
*Câu hỏi.* Độ hấp thụ mà điện thoại đo ở nước xanh có tỉ lệ thuận với lượng phẩm và với độ sâu không, nó thấy được ít phẩm đến mức nào, và trong một cốc do người khác pha có bao nhiêu phẩm?

*Dự đoán của bạn.* Cốc có 2 thìa dung dịch gốc xanh cho một giá trị nào đó. Cũng thứ nước ấy với độ sâu gấp đôi sẽ cho bao nhiêu? Hãy viết ra dưới dạng gấp mấy lần.

::: safety
Phẩm màu thực phẩm làm bẩn quần áo, da và gỗ, nên hãy làm trên một cái khay và mặc quần áo cũ. Dùng cốc nhựa, và lau ngay nước đổ ra, vì sàn ướt thì trơn. Không ai uống từ các cốc trong lúc làm. Có người lớn ở bên khi trẻ em tham gia.
:::

*Bạn cần.* Bộ đồ điện thoại của loạt sách này, phẩm màu thực phẩm xanh, nước, một thìa cà phê, giấy trắng, và tám cốc nhựa trong cùng một loại, thành thẳng.

*Các bước.*

1. Pha dung dịch gốc màu xanh trong một cái ly. Bạn vẫn phải đọc được chữ in to qua nó.
2. Chuẩn bị sáu cốc với 0, 0, 1, 2, 3 và 4 thìa dung dịch gốc, và thêm nước vào mỗi cốc cho đủ 10 thìa. Cốc thứ nhất là cốc tham chiếu, và cốc thứ hai là mẫu trắng.
3. Một người giúp pha cốc 7 với 1 đến 4 thìa, kể cả phần lẻ của thìa, và ghi lại lượng ấy trong bí mật.
4. Cốc 8 nhận 4 thìa dung dịch gốc và 16 thìa nước. Nó chứa cùng màu xanh như cốc có 2 thìa, với độ sâu gấp đôi. Kiểm tra độ sâu bằng thước.
5. Đặt các cốc lên giấy trắng cạnh cửa sổ, tránh nắng chiếu thẳng. Chụp một bức ảnh của cả tám cốc từ thẳng phía trên, không dùng đèn chớp.
6. Đọc giá trị đỏ của một mảng ở giữa mỗi cốc. Độ hấp thụ của điện thoại là logarit của giá trị đỏ của cốc 1 chia cho giá trị đỏ của cốc đang xét.
7. Đổ hết các cốc và pha lại tất cả, năm lần. Người giúp giữ nguyên con số bí mật. Mỗi lần hãy đổi chỗ các cốc.

| Vòng | 0 | 1 | 2 | 3 | 4 | chưa biết | 2, sâu gấp đôi |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | -0,010 | 0,115 | 0,237 | 0,367 | 0,473 | 0,319 | 0,485 |
| 2 | 0,002 | 0,118 | 0,255 | 0,378 | 0,503 | 0,320 | 0,474 |
| 3 | 0,010 | 0,126 | 0,255 | 0,382 | 0,487 | 0,323 | 0,491 |
| 4 | 0,009 | 0,126 | 0,260 | 0,363 | 0,490 | 0,305 | 0,504 |
| 5 | 0,007 | 0,128 | 0,235 | 0,373 | 0,491 | 0,335 | 0,488 |

Bảng này chứa dữ liệu mô phỏng: chưa ai làm thí nghiệm này với bộ đồ của chúng ta. Hãy thay chúng bằng dữ liệu của bạn. Một mẫu trắng có thể cho số âm, vì nó và cốc tham chiếu là hai cốc nước.

*Từ số đọc đến câu trả lời.* Hãy vẽ cả 25 điểm của năm cột đầu và đặt đường bình phương tối thiểu qua chúng, như trong Tập F4, Đường thẳng. Đó là [[calibration-line|đường chuẩn]] của bạn. @fig:f7-08-calibration-line cho thấy nó, và ví dụ tiếp theo tính phần còn lại.

*Điều gì có thể sai.* Một cái bóng, hay hình cửa sổ phản chiếu trong nước, làm một chỗ tối đi, nên các cốc đổi chỗ ở mỗi vòng. Nếu điểm cuối nằm dưới đường thẳng, các con số của điện thoại bị uốn ở đó: hãy pha loãng dung dịch gốc.

*Tiếp theo.* Hãy thử một phẩm màu vàng. Bây giờ bạn phải đọc giá trị nào trong ba giá trị của bức ảnh?
:::

::: figure fig:f7-08-calibration-line {fig=f7-08-calibration-line width=1 alt="Biểu đồ của độ hấp thụ với ánh sáng đỏ theo số thìa dung dịch gốc xanh trong cốc, từ 0 đến 4. Năm điểm đứng sát nhau trên mỗi số nguyên, gần một đường thẳng đi từ 0 đến khoảng 0,5. Một đường đứt nét dẫn từ độ hấp thụ 0,32 của cốc chưa biết đến đường thẳng rồi xuống 2,6 thìa."}
Đường thẳng của thí nghiệm với dữ liệu mô phỏng. Năm điểm trên mỗi con số được vẽ cạnh nhau để bạn thấy hết chúng. Thanh ngang trên trục dưới là khoảng của cốc chưa biết.
:::

::: example ex:f7-08-unknown-cup (Đọc cốc chưa biết, với dữ liệu mô phỏng)
*Đường thẳng.* Phép bình phương tối thiểu cho độ dốc $b = 0.122$ với mỗi thìa và tung độ gốc $a = 0.003$. Các điểm phân tán quanh đường thẳng với độ lệch chuẩn $s = 0.0088$.

*Cốc chưa biết.* Năm giá trị của nó có trung bình 0,320, nên
$$ x = \frac{0.320 - 0.003}{0.122} = 2.60 $$
thìa.

*Khoảng.* Độ phân tán 0,0088 của độ hấp thụ ứng với độ phân tán $0.0088/0.122 = 0.072$ tính theo thìa. Trung bình của 5 lần đọc cốc chưa biết có độ không chắc chắn, và đường thẳng cũng thế: nó dựa trên 25 điểm và chắc nhất ở gần 2 thìa. Gộp lại, chúng cho
$$ 2.07 \times 0.072 \times \sqrt{\frac{1}{5} + \frac{1}{25} + \frac{(2.60 - 2)^2}{50}} = 0.07. $$
Thừa số 2,07 biến nó thành khoảng 95 phần trăm cho 25 điểm, và 50 là tổng bình phương khoảng cách của 25 giá trị lượng phẩm đến điểm giữa của chúng. Vậy cốc chứa từ 2,53 đến 2,67 thìa.

*Lượng nhỏ nhất.* Năm mẫu trắng có độ lệch chuẩn 0,0082. Một tín hiệu khác nước một cách an toàn khi nó nằm trên mẫu trắng khoảng ba lần giá trị này. Đó là $3 \times 0.0082/0.122 = 0.20$ thìa, tức [[limit-of-detection|giới hạn phát hiện]].

*Độ sâu gấp đôi.* Cốc 8 có trung bình 0,488, và cốc có 2 thìa có 0,248. Tỉ số là 1,97. Mệnh đề nói là 2, và chỗ chênh lớn vừa bằng mức mà độ phân tán cho phép.
:::

Khoảng này chứa độ phân tán của việc pha và việc đọc. Nó không chứa một sai số mà mọi cốc cùng mang, chẳng hạn một dung dịch gốc quá loãng. Muốn thấy điều đó bạn cần một đối chứng khác: một cốc có lượng đã biết, do một người khác pha.

::: check chk:f7-08-outside-the-line
Một cốc mới có độ hấp thụ của điện thoại là 0,80. Đường thẳng cho $(0.80 - 0.003)/0.122 = 6.5$ thìa. Vì sao bạn không nên ghi con số này, và bạn làm gì thay vào đó?
:::
