---
title: Kẻ làm và kẻ hưởng trong mặt phẳng pha
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/07-makers-and-takers-in-the-phase-plane.md
source_hash: "620e1854"
translator: agent:f5-ch05
reviewed_by: ""
---

Hãy trở lại với nấm men sống bằng đường ăn. Một tế bào làm ra invertase phải trả giá cho việc đó và cho đi phần lớn thức ăn. Bây giờ hãy cho một loại nấm men thứ hai vào cùng giếng ấy. Nó thiếu gene của enzyme này, nên không làm ra enzyme và ăn những gì trôi qua. Ta gọi hai loại là kẻ làm và kẻ hưởng. (Bài báo gọi là kẻ hợp tác và kẻ gian lận. Chúng tôi dùng những từ bình thường, vì tế bào nấm men không có ý định gì.)

Khi có nhiều kẻ làm thì có thức ăn cho tất cả, và kẻ hưởng tăng nhanh hơn vì chúng không trả giá. Vậy tỉ lệ kẻ làm giảm. Nhưng khi có ít kẻ làm và mẻ nấm men loãng, kẻ làm giữ được một ít đường của chính mình, còn kẻ hưởng gần như không có gì. Vậy tỉ lệ kẻ làm tăng. Chuyện sẽ kết thúc ra sao?

Alvaro Sanchez và Jeff Gore theo dõi những mẻ như thế ngày này qua ngày khác. Khi vẽ theo thời gian, mật độ và tỉ lệ kẻ làm lên xuống mà không thấy trật tự nào rõ ràng. Khi vẽ cái này theo cái kia, chúng quay thành những đường xoắn ốc [@sanchezgore2013]. Trật tự vốn đã ở đó. Nó cần đúng hai cái trục.

## Mặt phẳng của thí nghiệm

::: evidence ev:f5-05-yeast-plane (Trong một mặt phẳng pha thật có đường tới hạn không?)
*Câu hỏi.* Số phận của một mẻ hỗn hợp có phụ thuộc vào mật độ và tỉ lệ kẻ làm của nó, như một đường tới hạn nói không?

*Phương pháp.* Các tác giả khởi đầu 60 mẻ hỗn hợp ở nhiều điểm của mặt phẳng và theo dõi chúng trong năm ngày, mỗi ngày pha loãng 667 lần. Họ đếm hai loại tế bào nhờ màu của một protein mà mỗi loại mang [@sanchezgore2013].

*Đối chứng.* Những mẻ chỉ có kẻ làm trải qua cùng những ngày ấy. Chúng dừng lại ở khoảng $5.96 \times 10^4$ tế bào trong một micrôlít.

*Kết quả.* Những mẻ từ một phần của mặt phẳng chết hết. Những mẻ từ phần kia quay vòng và đi vào, tới một điểm nghỉ có $5.78 \times 10^4$ tế bào trong một micrôlít và 8,6 phần trăm kẻ làm. Một đường ngăn hai phần ấy.

*Loại trừ.* Nó loại trừ việc các dao động của từng mẻ chỉ là nhiễu. Những vòng quay ấy lại xuất hiện ở 60 mẻ khác bắt đầu gần điểm nghỉ.

*Còn bỏ ngỏ.* Mặt phẳng có hai con số, còn một mẻ thật có nhiều hơn, chẳng hạn lượng đường còn lại. Kẻ hưởng được tạo ra trong phòng thí nghiệm. Trong tự nhiên một thế cân bằng như vậy gặp thường đến đâu là một câu hỏi khác.
:::

Nếu chỉ đếm số tế bào, một mẻ hỗn hợp lúc nghỉ trông khoẻ như một mẻ thuần. Nhưng hơn chín phần mười số tế bào là kẻ hưởng.

## Một ngày xấu

Mẻ hỗn hợp có an toàn như mẻ thuần không? Các tác giả cho những mẻ đang nghỉ chịu một ngày xấu, với mức pha loãng 32 000 lần. Cả sáu mẻ thuần đều trở lại. Cả sáu mẻ hỗn hợp đều chết [@sanchezgore2013]. Trong mặt phẳng bạn thấy vì sao. Điểm nghỉ của mẻ hỗn hợp nằm gần đường tới hạn. Một cú đẩy sang trái đưa nó qua bên kia.

Trong một phép thử khác, thế giới xấu đi hẳn. Mức pha loãng mỗi ngày đi từ 667 lên 1 739 lần. Điều này làm dịch chuyển đường tới hạn và điểm nghỉ, như bảng trong @sec:a-critical-size-for-yeast-and-moths đã cho thấy với nấm men thuần.

@fig:f5-05-yeast-plane cho thấy hai lối đi tới cùng một mức cuối.

::: figure fig:f5-05-yeast-plane {fig=f5-05-yeast-plane width=1 alt="Hai phần hình với mật độ từ 0 tới 70 000 tế bào trong một micrôlít sang phải và tỉ lệ kẻ làm từ 0 tới 0,9 lên trên. Mọi đường đi bắt đầu gần 60 000 tế bào và 0,07. Phần a: sáu đường đi chạy sang trái và lên trên. Năm đường kết thúc ở mật độ bằng không với tỉ lệ kẻ làm tăng dần, còn một đường quay lại ở khoảng 13 000 tế bào và trở về trên 40 000. Phần b: sáu đường đi chạy sang trái, quay lại và đều trở về khoảng giữa 38 000 và 55 000 tế bào."}
Mười hai mẻ hỗn hợp sau khi thế giới của chúng xấu đi. Mỗi chấm là một ngày. Tất cả bắt đầu ở phía dưới bên phải. Các đường mảnh nối các ngày của một mẻ để cho thấy thứ tự. (a) Mức pha loãng đi từ 667 lên 1 739 lần trong một bước. (b) Nó tới đó trong hai bước. Mật độ và tỉ lệ do chúng tôi đọc từ bản vẽ vectơ của Hình S2 [@sanchezgore2013].
:::

Sau thay đổi đột ngột, năm trong sáu mẻ hỗn hợp chết. Sau thay đổi qua hai bước tới cùng mức ấy, cả sáu mẻ sống. Chỉ lối đi là khác. Tỉ lệ kẻ làm cũng có vai trò. Sau cú nhảy, một mẻ có 11 400 tế bào trong một micrôlít và tỉ lệ kẻ làm 0,089 đã chết, còn một mẻ có 12 710 tế bào và tỉ lệ 0,132 đã sống.

Vì sao lối đi lại quan trọng? Trong một cú nhảy, trạng thái đứng ở chỗ cũ trong khi đường tới hạn dịch chuyển qua nó. Trong hai bước, trạng thái đi theo kịp. Kẻ hưởng mất nhiều hơn kẻ làm, tỉ lệ kẻ làm tăng, và trạng thái đã đi lên và rời xa đường ấy trước khi bước thứ hai tới. Các chấm cũng nói như vậy: tỉ lệ kẻ làm lúc đầu gần 0,07, và vào ngày trước bước thứ hai nó nằm giữa 0,20 và 0,28.

Muốn biết một hệ có sống sót qua một thay đổi không, hãy hỏi trạng thái của nó ở đâu, đường tới hạn ở đâu, và trong hai thứ ấy thứ nào dịch chuyển nhanh hơn.

Điều gì sẽ cho thấy bức tranh này sai? Đó là những mẻ ở cùng một điểm của mặt phẳng, xa đường tới hạn và cùng một mức pha loãng, mà hết lần này đến lần khác có số phận khác nhau.

::: lab lab:f5-05-where-density-stands-still (Mật độ đứng yên ở đâu?) {kind=data data=yeast-phase-plane minutes=45}
*Câu hỏi.* Ở phần nào của mặt phẳng nấm men thì mật độ tăng từ ngày này sang ngày sau?

*Dự đoán của bạn.* Tỉ lệ kẻ làm lớn hơn có giúp một mẻ loãng hơn tăng được không? Hãy phác ranh giới mà bạn chờ đợi.

*Bạn cần.* Bảng `paths.csv` trong thư mục dữ liệu, giấy kẻ ô vuông, một cái thước và một cây bút chì.

*Các bước.*

1. Lấy nhóm `sudden`, các ngày 1 đến 4, và bỏ đi hàng duy nhất không có tế bào nào. Còn lại 23 hàng.
2. Viết dấu cộng bên cạnh một hàng nếu mật độ của ngày sau lớn hơn, và dấu trừ nếu nó nhỏ hơn.
3. Vẽ một mặt phẳng với mật độ từ 0 đến 30 000 sang phải và tỉ lệ kẻ làm từ 0 đến 0,35 lên trên. Đặt mỗi dấu vào chỗ của nó.
4. Dùng thước vẽ một đường thẳng sao cho mọi dấu cộng nằm bên phải nó.
5. *Đối chứng.* Làm như vậy với nhóm `slow`, các ngày 2 đến 4. Ở đây thế giới dịu hơn trong những ngày này, với mức pha loãng 1 333 lần. Bỏ đi ba mật độ trên 30 000. Các dấu cộng phải lan xa hơn về bên trái.

*Điều bạn nên thấy.* Chúng tôi tìm được ba dấu cộng trong nhóm đột ngột, tất cả thuộc mẻ 6. Hai dấu trừ nằm ở mật độ lớn hơn dấu cộng đầu tiên, nhưng ở tỉ lệ dưới 0,1. Vậy ranh giới nằm nghiêng.

*Điều gì có thể sai.* Đường của bạn là một đường nullcline của mật độ, cho các bước một ngày, chứ không phải đường tới hạn. Và ba dấu cộng từ một mẻ thì còn ít.
:::

::: check chk:f5-05-two-close-days
Trong nhóm đột ngột, một mẻ có 13 560 tế bào trong một micrôlít với tỉ lệ kẻ làm 0,172, và một mẻ khác có 5 880 với tỉ lệ 0,169. Mẻ thứ nhất sống và mẻ thứ hai chết. Điều này nói gì về đường tới hạn ở tỉ lệ 0,17?
:::
