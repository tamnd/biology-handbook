---
title: Thức ăn và tốc độ sinh trưởng
source: content/B1-microbiology/06-how-microbes-grow/03-food-and-the-speed-of-growth.md
source_hash: "95b89021"
translator: agent:b1-ch06
reviewed_by: ""
---

Hãy cho một thìa đường vào một cốc nước, và nước ngọt. Hãy cho đúng thìa ấy vào bồn tắm, và bạn không nếm thấy gì. Đường vẫn ở đó, nhưng nó loãng. Một vi khuẩn trong hồ hay trong biển sống trong bồn tắm ấy. Thức ăn loãng đến đâu có quan trọng với tế bào không, miễn là vẫn còn một ít?

Trong Mục 2, thức ăn quyết định sản lượng. Mục này đặt một câu hỏi khác: thức ăn làm gì với *tốc độ*? Hai điều này dễ lẫn với nhau. Một con đường dài cần nhiều nhiên liệu, còn một chiếc xe nhanh cần động cơ khoẻ. Một bên là đi được bao xa, bên kia là đi nhanh đến đâu.

## Những cánh cửa có giới hạn

Đường không tự đi qua màng nếu không có gì giúp, như Chương 6 của Tập C1 đã cho thấy. Một phân tử đường phải gặp một protein trong màng, và protein ấy cho nó vào hoặc bơm nó vào. Hãy nghĩ đến một hội trường có một trăm cánh cửa.

- Khi có ít người đứng ngoài, phần lớn các cửa phải đợi. Số người gấp đôi nghĩa là mỗi phút có số người vào gấp đôi.
- Khi có cả đám đông đứng ngoài, mỗi cửa bận suốt. Thêm người ở ngoài không làm thêm người vào.

Vậy khi thức ăn loãng, tốc độ tăng cùng nhịp với nồng độ, còn khi thức ăn đặc, nó đứng ở mức trần. Giữa hai bên nó uốn cong. Monod đo tốc độ sinh trưởng của *E. coli* ở nhiều nồng độ glucose, và các điểm của ông có hình dạng này [@monod1949]. Ông mô tả chúng bằng một công thức ngắn.

Gọi $c$ là nồng độ của loại thức ăn khan hiếm nhất. Gọi $\mu_\mathrm{max}$ là tốc độ sinh trưởng ở mức trần, và gọi $K_\mathrm{s}$ là nồng độ mà ở đó tế bào mọc với một nửa tốc độ ấy.

::: principle prin:b1-06-monod (Hệ thức Monod) {scope="sự sinh trưởng đều của một loại tế bào với một loại thức ăn khan hiếm và mọi thứ khác đều dư" evidence=ev:b1-06-old-and-new}
Tốc độ sinh trưởng tăng theo nồng độ của loại thức ăn khan hiếm và tiến gần đến một mức trần:
$$ \mu = \mu_\mathrm{max}\, \frac{c}{K_\mathrm{s} + c}. $$
:::

Hãy thử ba giá trị, và bạn thấy công thức và đường cong trong @fig:b1-06-monod-curve nói gì. Nếu $c$ nhỏ hơn $K_\mathrm{s}$ nhiều, mẫu số gần bằng $K_\mathrm{s}$, và tốc độ tỉ lệ thuận với $c$. Nếu $c = K_\mathrm{s}$, phân số bằng một nửa. Nếu $c$ lớn hơn $K_\mathrm{s}$ nhiều, phân số gần bằng 1, và các tế bào mọc ở mức trần.

::: figure fig:b1-06-monod-curve {fig=b1-06-monod-curve width=1 alt="Đồ thị có trục ngang là nồng độ glucose từ 0 đến 200 micromol trong một lít và trục đứng là tốc độ sinh trưởng từ 0 đến 1,5 lần nhân đôi trong một giờ. Một đường cong tăng dốc từ số không, uốn cong và tiến gần đến một mức trần đứt nét ở 1,35. Hai đường phụ đánh dấu một nửa: ở 22 micromol trong một lít, tốc độ là 0,675. Hai hình nhỏ vẽ thành tế bào có cửa đứng ở hai đầu: bên trái có vài phân tử đường và những cánh cửa mở đang đợi, bên phải có nhiều phân tử đường và mọi cửa đều bận."}
Đường cong Monod cho *E. coli* trên glucose, vẽ từ hai con số mà ông đưa ra: mức trần 1,35 lần nhân đôi trong một giờ, và một nửa mức ấy ở \qty{22}{\micro mol/L} [@monod1949]. Đường cong là công thức của ông, còn các điểm đo của ông không được vẽ. Các cánh cửa là hình vẽ.
:::

Dạng này cũng xuất hiện ở enzyme, và Tập M1 bàn về nó ở đó. Ở đó người ta suy ra được nó từ cách một enzyme làm việc. Với cả một tế bào, nó là một quy tắc khớp với các điểm đo. Chính Monod đã viết như thế: vài công thức khác cũng sẽ khớp với các điểm của ông [@monod1949].

::: example ex:b1-06-when-it-matters (Bao nhiêu đường là nhiều?)
Một bình bắt đầu với \qty{1}{g} glucose trong một lít, tức là một phần năm thìa cà phê gạt ngang và khoảng \qty{5550}{\micro mol/L}. Hãy dùng các số của Monod.

*Lúc đầu:* $5550/(22 + 5550) = 0.996$ mức trần.

*Khi 90 trong 100 phần đã hết:* $555/(22 + 555) = 0.962$. Các tế bào hầu như không nhận ra.

*Khi 99 trong 100 phần đã hết:* $55.5/(22 + 55.5) = 0.716$.

*Khi 999 trong 1 000 phần đã hết:* $5.55/(22 + 5.55) = 0.201$.

Vậy các tế bào giữ gần trọn tốc độ cho đến khi gần hết đường, rồi tốc độ tụt xuống ngay.
:::

## Nửa giờ cuối

Điều này giải thích cái kết thúc đột ngột của pha luỹ thừa, cùng với một sự thật thứ hai về việc nhân đôi. Lượng thức ăn bị ăn đi theo số tế bào mới. Trong một thời gian nhân đôi, số tế bào mới sinh ra bằng số tế bào đã có. Vậy lần nhân đôi cuối cùng dùng lượng thức ăn gần bằng tất cả các lần nhân đôi trước đó cộng lại.

Một mẻ cấy đã ăn hết một nửa số đường sau mười giờ, với thời gian nhân đôi nửa giờ, không ở giữa bữa tiệc của nó. Nó còn lại khoảng nửa giờ. Đó là câu trả lời cho tiên đoán thứ hai của bạn. Sự tăng theo kiểu nhân đôi báo trước rất ít.

Cái kết thúc ấy đột ngột đến đâu? Anat Bren và cộng sự đã đo nó ở *E. coli* K-12, cứ vài phút một số đo.

::: evidence ev:b1-06-old-and-new (Cái kết thúc có đột ngột như công thức nói không?)
*Câu hỏi.* Khi thức ăn vơi đi, các tế bào chậm dần trong nhiều giờ, hay giữ tốc độ gần như đến cuối?

*Phương pháp.* Bren và cộng sự nuôi một chủng K-12 trong môi trường xác định ở \qty{37}{°C} với ít glucose, và theo dõi tốc độ sinh trưởng bằng nhiều mẻ cấy nhỏ và các số đo cách nhau vài phút [@bren2013].

*Đối chứng.* Những mẻ cấy khác có đủ mọi chất dinh dưỡng, nên một thứ khác chứ không phải thức ăn đã kết thúc sinh trưởng của chúng. Loại thứ ba cạn nitrogen thay vì cạn glucose.

*Kết quả.* Khi thức ăn dồi dào, các tế bào nhân đôi trong \qty{59}{min}. Khi glucose cạn, sinh trưởng đi từ trọn tốc độ về không trong khoảng \qty{30}{min}, tức là nửa thời gian nhân đôi. Tốc độ còn một nửa khi glucose ở \qty{5}{\micro mol/L}. Khi thiếu nitrogen, cái kết thúc cũng đột ngột. Các mẻ cấy có đủ mọi chất dinh dưỡng thì chậm dần.

*Loại trừ.* Một tốc độ giảm cùng nhịp với thức ăn thì không khớp. Khi ấy các tế bào đã phải chậm lại từ giờ đầu. Một chỗ uốn ở nồng độ thấp thì khớp, như trong hệ thức Monod.

*Còn bỏ ngỏ.* Monod tìm thấy mốc một nửa ở \qty{22}{\micro mol/L}, và các nghiên cứu khác tìm thấy những giá trị khác nữa. Chủng, quá khứ của tế bào và phương pháp đều khác nhau. Vậy $K_\mathrm{s}$ là con số của một chủng trong những điều kiện được nêu rõ, và không phải là một hằng số của tự nhiên. Những tế bào thiếu vài protein điều khiển việc lấy thức ăn thì không dừng đột ngột như thế, nên công thức không chứa trọn câu chuyện.
:::

::: simulation sim:b1-06-growth (Tế bào nhân đôi cho đến khi hết đường) {sim=growth}
Chương trình `growth` theo dõi *E. coli* K-12 trong một bình, từng giây một. Các tế bào chờ 60 phút. Sau đó chúng nhân đôi, và mỗi tế bào mới dùng hết phần glucose của mình. Tốc độ tuân theo hệ thức Monod [@monod1949]. Thời gian nhân đôi là 60 phút, và nửa tốc độ đạt được ở 5 micromol trong một lít, gần với các giá trị đo được ở một chủng K-12 [@bren2013]. Các con số khác là tự đặt ra. Số tế bào trong một mililít tăng từ 1 triệu lên 251 triệu. Đường thẳng qua các logarit tự nhiên có độ dốc 0,01149 mỗi phút, còn $\ln 2/60 = 0.01155$. Vậy đường thẳng cho thời gian nhân đôi là 60,3 phút. Nửa đầu của glucose đủ dùng trong 422 phút. Thêm 60 phút nữa thì 99 phần trong 100 phần đã hết. Kết quả nằm trong `sims/B1/growth/out/`.

*Điều nó bỏ qua.* Mọi tế bào bắt đầu sinh trưởng cùng một lúc. Không có chất thải hay sự thiếu oxygen nào làm chúng chậm lại, và không tế bào nào chết. Chúng không tốn thức ăn để duy trì sự sống.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./B1/growth -sugar 2000`. Trước khi xem, hãy nói với lượng glucose gấp đôi thì lúc kết thúc đến muộn hơn bao lâu. Sau đó hãy chạy với `-double 30`. Độ dốc trở thành 0,02297, lớn gấp đôi, còn số tế bào cuối cùng vẫn như cũ.
:::

::: check chk:b1-06-crop-or-speed
Một bình nhận lượng glucose gấp đôi bình kia, \qty{4}{g} thay vì \qty{2}{g} trong một lít. Điều gì thay đổi: tốc độ lúc đầu, sản lượng, hay cả hai?
:::

::: check chk:b1-06-one-more-doubling
Một mẻ cấy có thời gian nhân đôi 40 phút đã dùng hết một phần tư thức ăn. Phần còn lại đủ dùng trong khoảng bao lâu? (Hãy nghĩ theo số lần nhân đôi.)
:::

::: check chk:b1-06-lake
Trong một cái hồ sạch có khoảng \qty{1}{\micro mol/L} của một loại đường nào đó. Một tế bào có $K_\mathrm{s} = \qty{5}{\micro mol/L}$ đối với nó. Tế bào mọc với bao nhiêu phần của tốc độ cao nhất?
:::
