---
title: Ánh sáng mà kẻ khác lấy
source: content/L1-ecology/03-limits/04-light-that-others-take.md
source_hash: "d7262d2b"
translator: agent:l1-ch03
reviewed_by: ""
---

Hai cái ao nằm cạnh nhau gần một ruộng lúa. Bạn đã gặp chúng ở Chương 1. Một ao nước trong, và cây mọc dưới đáy. Ao kia đã chuyển sang màu xanh. Vì sao không có cây nào đứng ở đáy của ao xanh?

## Điều kiện và nguồn sống

Muối, lạnh và nóng có một điểm chung. Một cái cây đứng trong nước mặn không dùng hết muối. Cây bên cạnh vẫn gặp ngần ấy muối như trước. Ánh sáng thì khác. Một chiếc lá bắt được ánh sáng thì lấy mất ánh sáng ấy của chiếc lá bên dưới.

Vì thế các nhà sinh thái học dùng hai chữ. *Điều kiện* là một đặc điểm của nơi sống tác động lên sinh vật mà không bị dùng hết: nhiệt độ, độ mặn, độ chua. *Nguồn sống* là thứ mà sinh vật lấy và dùng, nên phần còn lại cho kẻ khác ít đi: ánh sáng, nước, nitrate, con mồi, một cái hốc để làm tổ.

::: compare cmp:l1-03-condition-resource (Hai loại giới hạn)
| | Điều kiện | Nguồn sống |
| --- | --- | --- |
| Ví dụ | nhiệt độ, độ mặn, độ chua | ánh sáng, nước, chất khoáng, con mồi, hốc làm tổ |
| Có bị dùng hết không? | không | có |
| Kẻ sống bên cạnh thay đổi gì? | thường ít, đôi khi nhiều, như khi một cái cây cho bóng râm | chúng lấy một phần |
| Quá ít | gây hại, như băng giá | đói |
| Quá nhiều | gây hại, như nắng nóng | thường vô ích, và đôi khi gây hại |
| Câu cần hỏi | Giá trị cực đoan nào đến đây, và thường đến đâu? | Ai nữa cũng lấy nó, và còn lại bao nhiêu? |
:::

Ranh giới không phải lúc nào cũng rõ. Nước là nguồn sống khi cây uống nó, và là điều kiện khi nó ngập rễ và ngăn không khí vào.

## Một nửa, rồi một nửa nữa

Ánh sáng tắt dần dưới nước nhanh đến đâu? Nước trong nuốt ít ánh sáng và nước xanh nuốt nhiều, nhưng cả hai theo cùng một quy tắc. Mỗi lớp nước dày như nhau lấy đi cùng một *tỉ lệ* của phần ánh sáng đến được nó. Vậy có một độ sâu mà qua đó ánh sáng giảm còn một nửa. Chúng tôi gọi nó là độ sâu giảm nửa. Sau một lớp như thế nữa, còn lại một nửa của một nửa. Hãy điền bảng, đi dần xuống.

| Số lớp dày một độ sâu giảm nửa | Ánh sáng còn lại, phần trăm |
| --- | --- |
| 0 | 100 |
| 1 | 50 |
| 2 | 25 |
| 3 | 12,5 |
| 4 | 6,25 |

Hãy viết $I_0$ cho ánh sáng ngay dưới mặt nước, $z$ cho độ sâu và $h$ cho độ sâu giảm nửa. Số lớp nằm trên độ sâu $z$ là $z/h$, và mỗi lớp nhân ánh sáng với một nửa.

::: model mod:l1-03-light (Ánh sáng trong nước) {lean="none: a model of a physical law with an assumption about the water, tested by a light meter"}
*Giả thiết.* Nước trong như nhau từ trên xuống dưới. Ánh sáng đi thẳng xuống, và mọi phần của nó tắt dần với cùng một tốc độ.

*Kết quả.* Ánh sáng ở độ sâu $z$ là
$$ I = I_0 \left(\frac{1}{2}\right)^{z/h}. $$ {#eq:l1-03-light}

*Khi nào mô hình sai.* Trong nước trong, ánh sáng đỏ tắt nhanh hơn ánh sáng xanh lam, nên gần mặt nước ánh sáng giảm nhanh hơn ở dưới sâu. Nước xanh thường đặc nhất ở gần mặt. Sóng và mặt trời thấp làm thay đổi đường đi của ánh sáng.
:::

Hãy thử công thức ở hai chỗ. Ở mặt nước $z = 0$, số mũ làm cho thừa số bằng 1, và toàn bộ ánh sáng còn đó. Ở $z = h$ còn lại đúng một nửa.

::: example ex:l1-03-two-ponds (Đáy của hai cái ao)
Các con số của ví dụ này là bịa ra. Ở ao trong, độ sâu giảm nửa là \qty{1.0}{m}. Ở ao xanh, nó là \qty{0.2}{m}. Cả hai ao sâu \qty{1.0}{m} từ mặt nước đến đáy.

*Ao trong.* Đáy nằm dưới $1.0/1.0 = 1$ lớp, nên một nửa ánh sáng đến được đáy.

*Ao xanh.* Đáy nằm dưới $1.0/0.2 = 5$ lớp. Ánh sáng được nhân với một nửa năm lần: $(1/2)^5 = 0.031$. Chỉ có 3 phần trăm ánh sáng đến được đáy.
:::

@fig:l1-03-light-in-ponds cho thấy cả hai ao. Muốn nói 3 phần trăm có đủ không, chúng ta cần biết một cái cây phải có bao nhiêu.

::: figure fig:l1-03-light-in-ponds {fig=l1-03-light-in-ponds width=1 alt="Hai hình vẽ lát cắt của ao và một đồ thị bên cạnh. Ở ao trong bên trái, nước có màu nhạt, và bốn cây lá dài đứng ở đáy. Ở ao xanh ở giữa, nước đầy những chấm xanh nhỏ, và đáy trống trơn. Đồ thị bên phải có trục ngang là ánh sáng tính bằng phần trăm, từ 0 đến 100, và trục đi xuống là độ sâu, từ 0 đến 1 mét. Đường của ao trong giảm còn 50 phần trăm ở đáy. Đường của ao xanh giảm nhanh, cắt một đường đứt nét ở 11 phần trăm tại độ sâu 0,64 mét, và ở đáy thì gần 3 phần trăm."}
Ánh sáng trong một ao trong và một ao xanh, một ví dụ với những con số được đặt ra. Các đường cong là @eq:l1-03-light với độ sâu giảm nửa 1,0 m và 0,2 m. Đường đứt nét đánh dấu 11 phần trăm ánh sáng, mức trung bình mà ở đó cỏ biển dừng lại [@duarte1991].
:::

## Cây sống được xuống sâu đến đâu?

Cỏ biển là những loài cây có hoa sống hoàn toàn dưới biển. Năm 1991 Carlos Duarte so sánh các độ sâu mà ở đó thảm cỏ biển chấm dứt, tại nhiều nơi. Ở nước trong, chúng xuống rất sâu, và ở nước đục, chúng dừng lại gần mặt nước. Trung bình, chúng xuống đến chỗ còn khoảng 11 phần trăm ánh sáng của mặt nước [@duarte1991]. Vậy không phải số mét đặt ra giới hạn. Đó là ánh sáng.

11 phần trăm là bao nhiêu lần giảm nửa? Ba lần giảm nửa để lại 12,5 phần trăm, nên câu trả lời là hơn ba một chút. Chính xác hơn là 3,2. Nếu cây trong ao cần cùng phần ánh sáng ấy, chúng sống được xuống đến $3.2 \times 1.0 = 3.2$ m trong ao trong. Ở ao xanh, chúng chỉ xuống được $3.2 \times 0.2 = 0.64$ m, và đáy nằm sâu hơn thế.

Con số 11 phần trăm là một số trung bình. Dọc bờ biển Florida, một loài dừng ở nơi còn 8 đến 10 phần trăm ánh sáng, và một loài khác cần 25 đến 27 phần trăm [@choice2014]. Vậy hãy dùng 11 phần trăm làm phỏng đoán đầu tiên, rồi đo.

Những loài tảo tí hon làm nước có màu xanh. Chúng sống gần mặt nước và bắt ánh sáng trước, còn cây dưới đáy nhận phần còn lại. Một nguồn sống nối những kẻ sống cạnh nhau theo cách ấy, và Chương 8, Cạnh tranh, sẽ theo mối nối này. Vì sao ao này có nhiều tảo đến thế và ao kia ít đến thế là một câu hỏi về chất khoáng, và phần sau nói về chúng.

::: check chk:l1-03-deeper-pond
Ao trong của @ex:l1-03-two-ponds được đào cho đến khi sâu 4 m từ mặt nước đến đáy. Bao nhiêu ánh sáng đến được đó? Bạn có chờ đợi thấy cây không, nếu chúng cần khoảng 11 phần trăm?
:::

::: check chk:l1-03-condition-or-resource
Những thứ nào sau đây là điều kiện, và những thứ nào là nguồn sống? Hãy nêu lí do.

1. Độ chua của một đầm lầy than bùn.
2. Những cái hốc trên một cây già nơi cú làm tổ.
3. Oxygen trong một ao cá đông đúc.
4. Gió trên một đỉnh núi.
:::
