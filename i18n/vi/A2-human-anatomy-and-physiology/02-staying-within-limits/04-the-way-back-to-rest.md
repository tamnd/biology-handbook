---
title: Đường về mức nghỉ
source: content/A2-human-anatomy-and-physiology/02-staying-within-limits/04-the-way-back-to-rest.md
source_hash: "76245c35"
translator: agent:a2-ch02
reviewed_by: ""
---

Bạn vừa chạy lên cầu thang, và bây giờ bạn đứng yên. Tim đập thình thịch trong tai. Vài phút sau bạn đã quên nó. Tải kết thúc trong một khoảnh khắc, nhưng mạch của bạn cần thời gian.

## Thời gian bằng nhau, phần bằng nhau

Ở mục trước, tải kéo dài. Bây giờ nó dừng lại. Trong @eq:a2-02-loop ta đặt $L = 0$, và chỉ còn lại lực kéo về:
$$ \frac{dx}{dt} = -(k + g)\,x. $$ {#eq:a2-02-no-load}

Giá trị trở về với tốc độ tỉ lệ với khoảng cách còn lại. Ở xa, nó đi nhanh, và gần điểm đặt, nó hầu như không nhúc nhích. Mỗi phút lấy đi một phần của những gì còn lại, và lần nào cũng là cùng một phần.

::: proposition prop:a2-02-return-to-rest (Đường về mức nghỉ)
Cho $k + g > 0$, cho $x$ thay đổi như trong @eq:a2-02-no-load, và gọi $x_0$ là khoảng cách vào lúc tải dừng. Khi đó, tại mỗi thời điểm $t$ về sau
$$ x(t) = x_0\,e^{-(k + g)\,t}. $$
Vậy hai quãng thời gian bất kì có cùng độ dài $s$ để lại cùng một phần $e^{-(k + g)\,s}$ của khoảng cách.
:::

::: proof
*Bước 1: một tích.* Hãy xét tích $z(t) = x(t)\,e^{(k + g)\,t}$. Thừa số thứ nhất giảm và thừa số thứ hai tăng. Ta hỏi tích ấy thay đổi ra sao.

*Bước 2: tốc độ thay đổi của nó.* Theo quy tắc đạo hàm của tích, nó là
$$ \frac{dz}{dt} = \frac{dx}{dt}\,e^{(k + g)\,t} + x\,(k + g)\,e^{(k + g)\,t}. $$
Đặt $dx/dt = -(k + g)\,x$ vào số hạng thứ nhất. Hai số hạng bây giờ bằng nhau về độ lớn và trái dấu. Vậy $dz/dt = 0$.

*Bước 3: một hằng số.* Một đại lượng có tốc độ thay đổi bằng không ở mọi lúc thì không thay đổi. Vậy $z(t) = z(0) = x_0\,e^{0} = x_0$.

*Bước 4: giải.* Ta có $x(t)\,e^{(k + g)\,t} = x_0$. Nhân với $e^{-(k + g)\,t}$. Ta được $x(t) = x_0\,e^{-(k + g)\,t}$.

*Bước 5: những phần bằng nhau.* So sánh hai thời điểm cách nhau quãng $s$:
$$ \frac{x(t + s)}{x(t)} = \frac{x_0\,e^{-(k + g)(t + s)}}{x_0\,e^{-(k + g)\,t}} = e^{-(k + g)\,s}, $$
trong đó $x_0$ khác không. Thời gian $t$ đã biến mất. Vậy phần còn lại phụ thuộc vào độ dài của quãng chứ không phụ thuộc vào lúc quãng bắt đầu.
:::

Một phần dễ hình dung là một nửa. Thời gian để một nửa khoảng cách mất đi là *nửa thời gian*. Ta tìm nó từ $e^{-(k + g)\,t} = 1/2$.

::: example ex:a2-02-five-minutes (Một nửa trong năm phút)
*Nửa thời gian.* Người đạp xe dừng lại. Trong mô hình của mục trước, $k = \qty{0.2}{1/h}$ và $g = \qty{7.8}{1/h}$. Vậy
$$ t_{1/2} = \frac{\ln 2}{k + g} = \qty{0.0866}{h}, $$
tức là khoảng 5,2 phút.

*Còn lại gì sau một phần tư giờ.* Với $x_0 = \qty{0.50}{K}$ và $t = \qty{0.25}{h}$,
$$ x = x_0\,e^{-(k + g)\,t} = \qty{0.068}{K}. $$

*Kiểm tra bằng cách chia đôi.* Mười lăm phút gần bằng ba nửa thời gian, và chia đôi ba lần đưa 0,5 xuống 0,06.
:::

Cùng một số $k + g$ quyết định cả hai điều: sai lệch nhỏ đến đâu khi có tải, và nó mất đi nhanh bao nhiêu khi tải kết thúc. Một vòng có đáp ứng mạnh thì có sai lệch nhỏ *và* đường về nhanh.

Nó cũng quyết định đường *lên*. Gọi $u = x - x^{*}$ là khoảng cách đến mức mới khi có tải. Đặt $x = u + x^{*}$ vào @eq:a2-02-loop. Tải và số hạng $(k + g)\,x^{*}$ triệt tiêu nhau, vì $x^{*} = L/(k + g)$. Còn lại $du/dt = -(k + g)\,u$, vẫn là phương trình ấy. Vậy người đạp xe cũng đi được nửa đường đến mức mới sau 5,2 phút. Hãy nhìn các đường cong bên trái của @fig:a2-02-error-that-stays: vòng mạnh đến nơi trước tiên. @fig:a2-02-way-back cho thấy đường xuống.

::: figure fig:a2-02-way-back {fig=a2-02-way-back width=1 alt="Hai đồ thị. Trái: khoảng cách đến mức nghỉ theo thời gian sau khi tải kết thúc, một đường cong đi xuống từ 100 phần trăm còn 50, 25 và 12,5 phần trăm sau 1, 2 và 3 lần nửa thời gian, bên dưới có vẽ các bậc. Phải: số nhịp tim thêm mỗi phút từ 0 đến 5 phút sau khi leo cầu thang, các số đếm đặt ra 48, 29, 19, 13, 10 và 8 là các điểm, cùng đường cong tính từ hai điểm đầu. Đường cong đi dưới ba điểm cuối."}
Đường về. Trái: mỗi nửa thời gian lấy đi một nửa những gì còn lại. Phải: số nhịp thêm so với lúc nghỉ sau khi leo cầu thang, với các số đếm đặt ra của một người. Đường cong được vẽ từ hai số đếm đầu, và các số đếm sau nằm ở trên nó.
:::

## Mạch có phải là một giá trị như thế không?

Phải nói cho cẩn thận. Cơ thể không có cảm biến nào đếm nhịp tim. Nó có cảm biến đo áp suất của máu, và tim là một trong các bộ phận đáp ứng [@modell2015]. Vậy mạch không phải là một giá trị được giữ. Nó là một trong các đáp ứng, và bạn đếm được nó bằng hai ngón tay.

Sau khi leo, nhiều thứ mất cân bằng cùng lúc: một kho dự trữ trong cơ, carbon dioxide trong máu, độ ấm của cơ thể. Mỗi thứ trở về với tốc độ riêng. Vì thế ta không nên chờ đợi một đường cong hoàn hảo duy nhất.

::: evidence ev:a2-02-one-curve (Mạch có trở về theo một đường cong không?)
*Câu hỏi.* Sau khi leo cầu thang, khoảng cách của nhịp tim đến mức nghỉ có giảm theo những phần bằng nhau không?

*Phương pháp.* Daivaras Sokas và cộng sự nhờ 54 người tình nguyện khoẻ mạnh, tuổi trung bình khoảng 25, leo 96 bậc cầu thang. Họ leo ở ba tốc độ, rồi đứng yên năm phút. Các tác giả khớp một đường cong dạng $e^{-t/\tau}$ với mỗi lần giảm [@sokas2019].

*Đối chứng.* Mỗi người leo ở cả ba tốc độ, nên các tốc độ được so sánh trên cùng những con người ấy. Tín hiệu điện của tim cũng được ghi lại.

*Kết quả.* Độ khớp đủ tốt để dùng chỉ trong 61 đến 70 phần trăm số lần giảm.

*Loại trừ.* Một đường cong cho mỗi người và mỗi lần leo là quá đơn giản. Nhưng với hơn một nửa số lần giảm, đó là một mô tả ban đầu tạm được.

*Còn bỏ ngỏ.* Trong một nghiên cứu khác, 17 người đàn ông bước lên bước xuống tám phút với nhịp nặng. Sau 30 phút nghỉ, nhịp tim của họ vẫn chưa về giá trị trước đó [@javorka2002]. Vậy sau phần nhanh còn có một phần chậm.
:::

Bây giờ đến lượt bạn. Trong Tập F12, Chương 12, có thể bạn đã đo thời gian để một nửa số nhịp thêm mất đi. Phần mất đi trong mỗi phút có bằng nhau không?

::: lab lab:a2-02-back-to-rest (Những phần bằng nhau sau khi leo cầu thang?) {kind=home kit=kitchen hazard=2 minutes=25 days=3 replicates=3 people=self control="cũng đếm như thế trong cùng ngày, sau hai phút đứng yên"}
::: safety
*Dành cho ai.* Bài này dành cho người đang khoẻ và được phép vận động. Hãy bỏ qua nếu bác sĩ dặn bạn tránh gắng sức. Hãy bỏ qua nếu bạn có bệnh tim hoặc bệnh phổi, từng đau ngực hoặc ngất, đang sốt hoặc cảm lạnh, khi trời rất nóng, hoặc mới mổ xong. Nếu đang mang thai, hãy hỏi trước. Bạn có thể làm bài này trên giấy với các số đặt ra ở dưới.

*Dừng ngay* và ngồi xuống nếu bạn thấy đau, chóng mặt hoặc hụt hơi hơn mức bạn chờ đợi, và nói cho ai đó biết. Nếu đau ngực không hết hoặc vẫn khó thở, hãy gọi số cấp cứu (115 ở Việt Nam) [@nhs2026heartattack].

*Trên cầu thang.* Hãy đi với nhịp mà bạn vẫn nói chuyện được. Dùng cầu thang khô ráo, đủ sáng, đi giày và giữ một tay trên tay vịn. Đừng nín thở. Trẻ em chỉ làm khi có người lớn bên cạnh.

Đây không phải là xét nghiệm y khoa. Không con số nào ở đây nói một trái tim khoẻ hay bệnh.
:::

*Câu hỏi.* Mỗi phút có lấy đi cùng một phần của số nhịp tim thêm và của số nhịp thở thêm không?

*Dự đoán của bạn.* Sau một phút còn lại bao nhiêu trong số nhịp thêm, và sau một phút nữa còn lại bao nhiêu của *phần đó*?

*Bạn cần.* Cầu thang có tay vịn, một cái ghế, đồng hồ có giây, giấy, và nếu được thì một người giúp đếm nhịp thở của bạn.

*Các bước.*

1. Ngồi yên năm phút. Đếm mạch ở cổ tay trong 30 giây rồi nhân đôi [@medlineplus2025pulse]. Sau đó đếm nhịp thở trong một phút.
2. *Đối chứng.* Đứng yên hai phút. Ngồi xuống và đếm như ở bước 4.
3. Đi lên xuống cầu thang hai phút với nhịp đều. Nếu cầu thang không hợp với bạn, hãy ngồi trên ghế và lần lượt giơ từng tay.
4. Ngồi xuống. Đếm mạch trong 15 giây ở phút 0, 1, 2, 3, 4 và 5, rồi nhân bốn. Giữa các lần đếm, người giúp đếm nhịp thở của bạn trong 30 giây rồi nhân đôi.
5. Lấy mỗi số đếm trừ đi giá trị lúc nghỉ. Sau đó chia mỗi số cho số ngay trước nó. Đó là phần còn lại sau mỗi phút.
6. Làm trong ba ngày, và lấy trung bình cho từng phút.

*Một ví dụ đặt ra.* Mạch lúc nghỉ là 64. Các số đếm sau khi leo là 112, 93, 83, 77, 74 và 72.

| Phút | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Nhịp thêm | 48 | 29 | 19 | 13 | 10 | 8 |
| Phần so với phút trước | | 0,60 | 0,66 | 0,68 | 0,77 | 0,80 |

*Từ con số đến câu trả lời.* Nếu mệnh đề đúng, hàng cuối phải có cùng một số ở mọi chỗ. Ở đây số ấy tăng dần: những phút đầu lấy đi phần lớn hơn những phút sau. Một quá trình nhanh tắt trước, và một quá trình chậm ở lại. Sau đó hãy làm như vậy với nhịp thở. Thứ nào trong hai thứ trở về sớm hơn?

*Điều gì có thể sai.* Đếm sót một nhịp trong 15 giây là sai bốn nhịp mỗi phút. Khi chỉ còn 8 nhịp thêm thì đó là một nửa. Vì thế hãy tin các phần đầu hơn phần cuối.
:::

::: example ex:a2-02-predict-minute-three (Từ hai số đếm đến số thứ ba)
Trong ví dụ đặt ra, lúc đầu có $b_0 = \qty{48}{1/min}$ nhịp thêm và sau $s = \qty{1.0}{min}$ còn $b_1 = \qty{29}{1/min}$.

*Tốc độ.* Mệnh đề nói rằng phần còn lại là $b_1/b_0$, và phần ấy bằng $e^{-r s}$. Vậy
$$ r = \frac{\ln(b_0/b_1)}{s} = \qty{0.504}{1/min}. $$

*Dự báo.* Sau $t = \qty{3.0}{min}$, mệnh đề chờ đợi
$$ b = b_0\,e^{-r t} = \qty{10.6}{1/min}. $$

*Số đếm.* Đếm được 13. Chênh lệch 2,4 nhỏ hơn một nhịp đếm sót trong 15 giây. Nhưng ở phút 4 và phút 5, số đếm là 10 và 8, còn dự báo là 6,4 và 3,9. Lần nào chênh lệch cũng cùng dấu, và điều này chỉ về một quá trình thứ hai, chậm hơn.
:::

::: check chk:a2-02-three-halves
Một khoảng cách có nửa thời gian là 4 phút. Sau 12 phút còn lại bao nhiêu? Sau bao nhiêu phút thì còn chưa đến 1 phần trăm?
:::

Cho đến đây, đáp ứng nào cũng đẩy ngược nguyên nhân của nó. Có những lúc trong đời, cơ thể làm điều ngược lại.
