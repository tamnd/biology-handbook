---
title: Hai tiên đoán
source: content/E1-evolution/04-where-variation-comes-from/02-two-predictions.md
source_hash: 9b1e0776
translator: agent:e1-ch04
reviewed_by: ""
---

Hãy nghĩ tới hai mươi ống. Trong mỗi ống, một mẻ cấy lớn lên từ vài tế bào thành nhiều triệu tế bào, tách khỏi mọi ống khác. Chưa ai cho phage vào. Bây giờ mỗi mẻ cấy gặp phage trên đĩa riêng của nó, và bạn đếm các khuẩn lạc đề kháng. Hai mươi số đếm sẽ trông như thế nào?

Nếu thuyết tiếp xúc đúng, chẳng có gì đáng chú ý xảy ra trong các ống. Hai mươi mẻ cấy là hai mươi đám đông tế bào mẫn cảm như nhau. Khi ấy mỗi tế bào có cùng một xác suất nhỏ trở nên đề kháng. Con số trên một đĩa là số tế bào may mắn hiếm hoi trong một đám đông lớn, và nó chỉ thay đổi do tình cờ. Những số đếm như vậy nằm gần giá trị trung bình của chúng. Nếu trung bình là 10, phần lớn các đĩa có từ 4 đến 16.

Nếu thuyết sinh trưởng đúng, các ống có lịch sử. Một đột biến có thể đến ở bất kì lần phân chia nào, sớm hay muộn, và thời điểm ấy tạo ra khác biệt lớn. Hãy theo dõi một tế bào đột biến qua các bước dưới đây.

::: mechanism mech:e1-04-jackpot (Một đột biến sớm tạo ra cú trúng lớn như thế nào)
1. Một tế bào mẫn cảm khởi đầu mẻ cấy. Mọi hậu duệ của nó đều mẫn cảm, chừng nào chưa có lỗi sao chép nào làm thay đổi protein mà phage bám vào.
2. Ở một lần phân chia, một lỗi xảy ra, và một trong hai tế bào mới là tế bào đề kháng. Trong @fig:e1-04-jackpot-strip đó là vòng phân chia thứ hai, khi mẻ cấy có bốn tế bào.
3. Cả hai loại tế bào tiếp tục phân chia. Tế bào đề kháng có các tế bào con đề kháng, nên gia đình tế bào đột biến nhân đôi sau mỗi vòng, không cần thêm đột biến nào.
4. Khi mẻ cấy đã đầy, gia đình ấy đông, vì nó đã có nhiều vòng để lớn lên. Phage loại bỏ các tế bào mẫn cảm, và cái đĩa cho thấy một đám đông khuẩn lạc. Nếu cũng lỗi ấy đến ở vòng cuối cùng, cái đĩa chỉ cho thấy một khuẩn lạc.

::: figure fig:e1-04-jackpot-strip {fig=e1-04-jackpot-strip width=1 alt="Bốn khung của một cây gia đình tế bào mọc từ trên xuống. Khung 1, một tế bào mẫn cảm: một vòng tròn rỗng ở trên cùng. Khung 2, một lỗi: hai vòng phân chia cho bốn tế bào, và một trong bốn là một hình tròn đặc bằng màu nhấn. Khung 3, gia đình nhân đôi: vòng thứ ba cho tám tế bào, trong đó hai tế bào cạnh nhau là hình tròn đặc. Khung 4, số đếm: vòng thứ tư cho mười sáu tế bào, trong đó bốn tế bào cạnh nhau là hình tròn đặc, và các tế bào rỗng được vẽ bằng màu nhạt."}
Một đột biến, theo dõi qua một mẻ cấy đang sinh trưởng. Vòng tròn rỗng là tế bào mẫn cảm và hình tròn đặc là tế bào đề kháng. Các khung (a) đến (d) cho thấy các bước 1 đến 4. Một đột biến ở vòng thứ hai trong bốn vòng cho bốn tế bào đề kháng trong mười sáu.
:::
:::

Một mẻ cấy có đột biến đến sớm chứa một gia đình lớn các tế bào đột biến. Nó có một cái tên lấy từ máy đánh bạc.

::: definition def:e1-04-jackpot (Mẻ cấy trúng lớn) {lean="none: a definition of life science with no formal content"}
**Mẻ cấy trúng lớn** là một mẻ cấy có nhiều tế bào đột biến hơn hẳn phần lớn các mẻ cấy cùng cỡ, vì một đột biến đã xảy ra sớm trong quá trình sinh trưởng của nó và tế bào đột biến ấy để lại một gia đình lớn.
:::

Các cú trúng lớn phải hiếm, và lí do nằm trong các con số. Một mẻ cấy nhân đôi có ít lần phân chia lúc đầu và nhiều lần lúc cuối. Vòng thứ nhất có một lần phân chia, vòng thứ hai có hai, vòng thứ ba có bốn, và một nửa số lần phân chia xảy ra ở vòng cuối cùng. Vì vậy phần lớn đột biến đến muộn và để lại gia đình nhỏ. Một đột biến sớm thì ít khả năng xảy ra, nhưng khi nó đến thì nó đóng góp rất nhiều. Do đó thuyết sinh trưởng tiên đoán nhiều đĩa không có hoặc có ít khuẩn lạc, và thỉnh thoảng một đĩa đông nghịt.

::: example ex:e1-04-family-tree (Đọc một cây gia đình tế bào)
Một mẻ cấy lớn lên từ một tế bào qua năm vòng phân chia thành $2^5 = 32$ tế bào. Cuối cùng 8 trong 32 tế bào đề kháng, và cả 8 đều là hậu duệ của một tế bào đột biến. Đột biến đã đến ở vòng nào?

Gia đình ấy nhân đôi sau mỗi vòng kể từ khi bắt đầu. Nó đạt 8 tế bào, và $8 = 2^3$, nên có ba vòng sau đột biến. Có tất cả năm vòng, nên tế bào đột biến ra đời ở vòng $5 - 3 = 2$. Sau vòng 2 mẻ cấy có bốn tế bào, và một trong bốn là tế bào đột biến. Tỉ lệ cũng khớp: 1 trong 4 bằng 8 trong 32.

Bây giờ hãy đổi một điều. Nếu cũng có 8 tế bào đề kháng nhưng từ 8 đột biến riêng rẽ ở vòng cuối, số đếm như nhau mà lịch sử khác nhau. Một mẻ cấy không thể phân biệt hai lịch sử ấy. Nhiều mẻ cấy thì có thể, vì tám đột biến riêng rẽ trong một mẻ cấy chỉ thường gặp khi một mẻ cấy không có đột biến nào là hiếm.
:::

Giờ bạn cần một con số cho độ phân tán. Tập F4 đã cho bạn phương sai $s^2$: trung bình của bình phương khoảng cách từ các số đếm đến giá trị trung bình của chúng. Với số đếm các sự kiện hiếm có một thước đo tiện dụng. Khi nhiều đơn vị đều có cùng một xác suất nhỏ, và không đơn vị nào ảnh hưởng đến đơn vị khác, phương sai của số đếm gần bằng trung bình của nó. Các số đếm có trung bình 10 khi đó có phương sai gần 10. Vậy hãy chia số này cho số kia.

::: definition def:e1-04-variance-to-mean (Tỉ số phương sai trên trung bình) {lean="none: a ratio of two statistics, with no claim to prove"}
**Tỉ số phương sai trên trung bình** của một bộ số đếm là phương sai của chúng chia cho trung bình của chúng, $s^2 / \bar{x}$. Nó gần 1 khi các số đếm là của những sự kiện hiếm xảy ra độc lập, mỗi đơn vị có cùng một xác suất nhỏ. Một tỉ số lớn hơn 1 nhiều lần cho biết các sự kiện đến thành cụm, hoặc các đơn vị không giống nhau.
:::

Vì sao là 1? Hãy nghĩ tới một đám đông $N$ tế bào, mỗi tế bào đề kháng với cùng một xác suất. Số tế bào đề kháng tuân theo [[binomial-distribution]], phân phối có phương sai bằng trung bình nhân với xác suất để một tế bào *không* đề kháng. Khi tính đề kháng hiếm, xác suất sau cùng này gần bằng 1, nên phương sai gần bằng trung bình.

::: example ex:e1-04-ratio-of-ten (Tỉ số cho mười số đếm)
Mười mẫu cho các số đếm 4, 2, 2, 1, 5, 2, 4, 2, 4 và 7. Đó là các số đếm thật, và mục sau sẽ nói chúng đến từ đâu. Tổng là 33, nên trung bình là $\bar{x} = 3.3$. Bình phương khoảng cách đến trung bình cộng lại được 30,1. Chia cho số mẫu bớt đi một:
$$ s^2 = \frac{30.1}{9} = 3.34, \qquad \frac{s^2}{\bar{x}} = \frac{3.34}{3.3} = 1.01. $$
Tỉ số gần 1. Các số đếm này thay đổi như các sự kiện hiếm và độc lập, và chúng không cho dấu hiệu nào của các gia đình.
:::

Vậy hai thuyết đồng ý với nhau về từng đĩa một, nhưng bất đồng về một bộ đĩa. Bảng dưới đây đặt các tiên đoán cạnh nhau.

::: compare cmp:e1-04-two-accounts (Mỗi thuyết tiên đoán gì)
| | Tiếp xúc | Sinh trưởng |
| --- | --- | --- |
| Thay đổi xảy ra khi nào | Khi phage đến | Ở một lần phân chia trước đó |
| Một tế bào đề kháng đại diện cho gì | Một sự kiện | Một thành viên của một gia đình, nhỏ hay lớn |
| Nhiều mẫu của một mẻ cấy | Tỉ số gần 1 | Tỉ số gần 1 |
| Nhiều mẻ cấy riêng | Tỉ số gần 1 | Tỉ số lớn hơn 1 nhiều lần |
| Đĩa không có khuẩn lạc, khi trung bình từ 10 trở lên | Gần như không bao giờ | Thường gặp |
:::

Hàng thứ ba đáng để nhìn lại lần nữa. Các mẫu của *một* mẻ cấy đến từ một đám đông với một lịch sử, nên cả hai thuyết đều tiên đoán một tỉ số gần 1. Nếu tỉ số của các mẫu lại lớn, vấn đề nằm ở việc đếm hay việc trải, và thí nghiệm sẽ không nói lên điều gì. Hàng này là đối chứng.

::: check chk:e1-04-which-row
Hai bộ, mỗi bộ mười đĩa, đều có trung bình 8. Bộ A có phương sai 9, và bộ B có phương sai 300. Hãy cho tỉ số phương sai trên trung bình của mỗi bộ. Bộ nào có thể là mười mẫu của một mẻ cấy?
:::

::: check chk:e1-04-early-late
Một mẻ cấy lớn lên qua 20 vòng phân chia. Hãy so sánh số tế bào đột biến lúc cuối khi một tế bào đột biến ra đời ở vòng 12 và khi một tế bào ra đời ở vòng 20.
:::

::: check chk:e1-04-why-jackpots-rare
Vì sao thuyết sinh trưởng tiên đoán rằng các mẻ cấy trúng lớn là hiếm, dù đột biến có xác suất như nhau ở mỗi lần phân chia?
:::
