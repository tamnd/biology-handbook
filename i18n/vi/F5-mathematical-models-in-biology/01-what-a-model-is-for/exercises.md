---
title: Bài tập
source: content/F5-mathematical-models-in-biology/01-what-a-model-is-for/exercises.md
source_hash: "b0d2e4d6"
translator: agent:f5-ch01
reviewed_by: ""
---

Hãy vẽ trước khi tính. Một máy tính bỏ túi là đủ cho mọi bài.

::: exercise exr:f5-01-name-the-part {level=1 kind=context}
Bạn dựng mô hình một tổ ong mật trong một mùa hè. Các con số là bịa ra. Với mỗi câu, hãy nói nó cho một biến trạng thái, một mũi tên liền, một mũi tên đứt nét, một tham số, hay một điều mà mô hình có thể bỏ ra ngoài.

1. "Hôm nay trong tổ có 12 000 ong thợ."
2. "Ong non chui ra khỏi lỗ tổ và nhập vào đàn ong thợ."
3. "Cứ 100 ong thợ thì mỗi ngày 3 con chết."
4. "Trong bánh tổ càng nhiều mật hoa thì ong chúa đẻ càng nhiều trứng."
5. "Tổ được sơn màu xanh."
:::

::: exercise exr:f5-01-tell-the-story {level=1 kind=context}
Một sơ đồ có ba ô xếp hàng, *trứng*, *nòng nọc* và *ếch*. Các mũi tên liền đi từ trứng sang nòng nọc và từ nòng nọc sang ếch. Mỗi ô có một mũi tên liền đi ra, không dẫn đến đâu cả.

1. Hãy kể câu chuyện của sơ đồ trong hai ba câu.
2. Không có gì đi vào ô trứng. Mũi tên nào còn thiếu? Nó liền hay đứt nét, và có dấu gì?
3. Sơ đồ nói gì về những con ếch chuyển sang một cái ao khác?
:::

::: exercise exr:f5-01-day-five {level=1 kind=computation}
Hãy làm tiếp @tbl:f5-01-four-days. Lấy $S = 72.54$, $I = 14.46$ và $R = 13.00$ cho ngày 4.

1. Tính số người mới mắc và số người khỏi của ngày kế tiếp, và dòng của ngày 5.
2. Phép kiểm tra nào cho bạn biết bạn không làm mất ai?
3. Vào ngày 5, số người bệnh tăng nhanh hơn hay chậm hơn so với ngày 4? Hãy so hai thay đổi.
:::

::: exercise exr:f5-01-as-large-as-the-land {level=1 kind=estimation}
Hãy vẽ bản đồ của một thị trấn nhỏ lên giấy. Thị trấn rộng một kilômét vuông, và một mét vuông giấy nặng 80 gam.

1. Bản đồ nặng bao nhiêu nếu theo tỉ lệ trong truyện của Carroll, một dặm trên một dặm?
2. Ở tỉ lệ 1 trên 10 000 thì nó nặng bao nhiêu, và lớn chừng nào?
3. Trên bản đồ thứ hai bạn không còn tìm thấy gì? Đó là mất mát đối với ai?
:::

::: exercise exr:f5-01-two-lines-six-counts {level=1 kind=data}
Đây là sáu chấm của @fig:f5-01-crickets, đọc từ đồ thị của nhà Bessey [@bessey1898].

| Nhiệt độ theo °C | 15,3 | 18,2 | 20,0 | 22,2 | 25,1 | 28,1 |
| --- | --- | --- | --- | --- | --- | --- |
| Tiếng kêu mỗi phút | 97 | 112 | 128 | 150 | 167 | 197 |

1. Hãy tính xem mỗi đường trong hai đường, $C = 40 + 7.2(T-10)$ và $C = 45 + 8.5(T-10)$, cho gì ở sáu nhiệt độ ấy.
2. Với mỗi đường, hãy lấy hiệu, số đếm trừ giá trị của đường, và trung bình của các hiệu.
3. Hiệu trung bình của đường thứ hai gần bằng không. Điều này có cho thấy đường ấy tốt không? Hãy nhìn từng hiệu.
4. Đường thứ hai hợp hơn ở đây, điều đó có đáng ngạc nhiên không?
:::

::: exercise exr:f5-01-half-a-day {level=2 kind=computation}
Bước một ngày là một lựa chọn. Hãy thử nó.

1. Bắt đầu với $S = 95$, $I = 5$, $R = 0$, và $\beta$ với $\gamma$ của con tàu. Tính hai bước, mỗi bước *nửa* ngày.
2. So kết quả với dòng của ngày 1 trong @tbl:f5-01-four-days. Số người bệnh lệch về phía nào, và vì sao?
3. Bảng cho thấy máy tính cho ra gì với cả trận dịch. Độ dài của bước là chuột hay hổ? Hãy trả lời cho hai câu hỏi do bạn đặt.

| Bước | Không hề mắc | Nhiều người bệnh nhất cùng lúc |
| --- | --- | --- |
| một ngày | 16,0 | 19,8 |
| nửa ngày | 17,4 | 18,8 |
| vài giây | 18,7 | 17,9 |
:::

::: exercise exr:f5-01-mice-and-tigers {level=2 kind=data}
Có người đã chạy con tàu nhiều lần, mỗi lần đổi một điều. Các con số là bịa ra.

| Điều đã đổi | Không hề mắc | Nhiều người bệnh nhất cùng lúc |
| --- | --- | --- |
| không gì cả | 16 | 20 |
| hai nửa ít gặp nhau | 16 | 15 |
| lúc đầu một người bệnh chứ không phải năm | 17 | 17 |
| người bệnh ốm 2 ngày chứ không phải 2,5 | 29 | 12 |

1. Bác sĩ của tàu hỏi: "Tôi phải có sẵn bao nhiêu giường?" Hãy xếp ba thay đổi theo mức quan trọng của chúng với câu hỏi này.
2. Thuyền trưởng hỏi: "Bao nhiêu người sẽ thoát bệnh?" Hãy xếp lại.
3. Tàu có sáu giường. Bạn sẽ đo đại lượng nào trước, và vì sao?
:::

::: exercise exr:f5-01-nobody-gets-lost {level=2 kind=derivation}
1. Từ @eq:f5-01-ship-rates, hãy chỉ ra rằng $S + I + R$ không thay đổi khi thời gian trôi. Nói bằng lời xem những gì triệt tiêu nhau.
2. Bây giờ tàu đậu trong cảng. Mỗi ngày có $a$ người khoẻ lên tàu, và không ai rời đi. Phương trình nào trong ba phương trình có thêm một số hạng? Hãy viết nó ra kèm đơn vị.
3. Bây giờ $S + I + R$ thay đổi ra sao? Kiểm tra với $a = 0$.
:::

::: exercise exr:f5-01-the-circle-at-rest {level=2 kind=derivation}
Trong @ex:f5-01-where-it-settles, trận dịch có mất sức bảo vệ dừng lại ở $I = 10$. Hãy làm điều đó bằng chữ.

1. Viết các phương trình cho $\mathrm{d}I/\mathrm{d}t$ và $\mathrm{d}R/\mathrm{d}t$ với mũi tên $\omega R$ từ $R$ về $S$.
2. Cho cả hai bằng không, với $I$ lớn hơn 0, và chỉ ra rằng khi đứng yên thì
$$ I = \frac{\omega}{\gamma + \omega} \, \Bigl( N - \frac{\gamma N}{\beta} \Bigr). $$
3. Đưa các con số của con tàu vào. Rồi thử $\omega = 0$. Bạn gặp lại kết quả cũ nào?
4. Với những $\beta$ nào thì công thức cho một số nhỏ hơn không, và điều ấy có nghĩa gì?
:::

::: exercise exr:f5-01-your-garden {level=2 kind=computation}
Khu vườn của bạn có dế riêng. Trong hai buổi tối, bạn đếm được 70 tiếng kêu mỗi phút ở 14 độ và 160 ở 24 độ. Các con số là bịa ra.

1. Tìm đường thẳng đi qua hai điểm ấy ở dạng $C = C_0 + b\,(T - 14)$. Đơn vị của $C_0$ và $b$ là gì?
2. Dự đoán số tiếng kêu ở 20 độ.
3. Ở nhiệt độ nào thì đường của bạn về đến không? Bạn có tin điều đó không?
4. Vào tối thứ ba bạn đếm được 125 ở 20 độ. Bây giờ bạn nói gì về mô hình của mình, và bạn *không* nói gì?
:::

::: exercise exr:f5-01-a-hundred-newcomers {level=2 kind=data}
Hôm nay là ngày 14 trên tàu: $S = 19.4$, $I = 6.1$ và $R = 74.5$. Ở một cảng, 100 người khoẻ chưa hề bị cảm lên tàu. Hai lời giải thích còn để ngỏ. Theo lời của bạn, bệnh cảm vẫn mạnh như trước và chỉ thiếu nạn nhân mới. Theo lời của một người bạn khác, nó đã yếu đi, và bây giờ mỗi người bệnh lây cho 0,155 người khác trong một ngày, dù họ là ai. Mọi con số đều là bịa ra.

1. Tính số người bệnh một ngày sau đó theo mỗi câu chuyện.
2. Sau một tuần, phép tính cho 8,0 người bệnh theo câu chuyện của bạn và 0,9 theo câu chuyện của người kia. Sổ ghi của tàu nói 9. Bạn kết luận gì?
3. Vì sao 14 ngày đầu không phân định được điều này?
4. Nếu sổ ghi nói 4 thì sao?
:::

::: exercise exr:f5-01-a-headline {level=2 kind=context}
Một tờ báo viết: "Máy tính đã tìm ra: diệc là thủ phạm khiến ếch biến mất." Nghiên cứu đằng sau đó có một mô hình hai ô, diệc và ếch. Đường cong của nó khớp tốt với số ếch đếm được trong mười năm.

1. Tít báo đòi cách dùng nào của mô hình, và đến nay nghiên cứu chống đỡ được cách dùng nào?
2. Hãy nêu một lời giải thích khác có thể cho cùng đường cong ấy.
3. Phép đo nào sẽ phân biệt được hai lời giải thích?
4. Hãy viết một tít báo công bằng.
:::

::: exercise exr:f5-01-green-pond {level=2 kind=context}
Bèo tấm nổi trên mặt ao. Những cánh bèo nhỏ sinh ra cánh bèo mới. Chúng chết đi, và chúng lấy mất ánh sáng của tảo ở nước bên dưới. Tảo và bèo tấm đều sống nhờ nitrogen hoà tan trong nước, và cây chết thì trả nó lại.

1. Câu hỏi của bạn là "khi nào mặt ao bị phủ kín?" Hãy vẽ một sơ đồ với ít ô nhất có thể.
2. Bây giờ câu hỏi của bạn là "vì sao nước lại trong?" Bạn thêm những ô và mũi tên nào?
3. Trong sơ đồ thứ hai, hãy đánh dấu của từng tác động.
4. Hãy chọn một bước thời gian cho mỗi sơ đồ, và nêu lí do.
:::

::: exercise exr:f5-01-six-boxes {level=3 kind=computation}
Chia tàu thành hai nửa, A và B, mỗi nửa 50 người. Cứ 20 cuộc gặp của một người thì 19 cuộc là với người cùng nửa và một cuộc với người ở nửa kia. Lúc đầu năm người của nửa A bị bệnh và không ai khác, còn $\beta$ và $\gamma$ là của con tàu.

1. Vẽ sơ đồ với sáu ô và mọi mũi tên liền và đứt nét.
2. Viết quy tắc cho số người mới mắc trong một ngày ở nửa A và ở nửa B.
3. Tính ngày đầu tiên. So số người mới mắc của cả tàu với 3,8 của mô hình đơn giản, và giải thích sự khác nhau.
4. Thử quy tắc của bạn: phải ra kết quả gì khi cứ 20 cuộc gặp thì mười cuộc ở nửa kia?
:::

::: exercise exr:f5-01-three-models-one-tree {level=3 kind=context}
Hãy chọn một sinh vật mà bạn đến thăm được: một cái cây, một cái ao, một đường kiến, một máng cho chim ăn.

1. Viết ra ba câu hỏi về nó, trong đó một câu đòi mô tả, một câu đòi dự đoán và một câu đòi giải thích.
2. Vẽ sơ đồ nhỏ nhất có thể trả lời mỗi câu. Ba sơ đồ có thể khác nhau.
3. Với sơ đồ thứ ba, viết danh sách các giả định và đánh dấu con hổ.
4. Nói phép đo nào sẽ cho thấy mô hình thứ ba của bạn sai. Hãy giữ tờ giấy cho chương cuối của tập sách này.
:::
