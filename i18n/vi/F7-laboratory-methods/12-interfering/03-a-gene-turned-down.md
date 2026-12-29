---
title: Một gene bị vặn nhỏ
source: content/F7-laboratory-methods/12-interfering/03-a-gene-turned-down.md
source_hash: "55f4d7fb"
translator: agent:f7-ch12
reviewed_by: ""
---

Hãy nhìn một bản thấm có sáu làn. Ba làn bên trái có những vạch mạnh của một protein, và ba làn bên phải có những vạch yếu. Yếu, chứ không trống. Không ai động đến gene. Nó đứng trên nhiễm sắc thể như trước, và tế bào chép nó thành RNA thông tin như trước. Cái đã đổi là số phận của RNA thông tin ấy.

*Cái gì được đo?* Lượng protein còn lại. *Cái gì được giả định?* Rằng lượng ấy đủ nhỏ để tế bào thấy thiếu, và chỉ một loại RNA thông tin này bị đánh trúng.

::: definition def:f7-12-gene-knockdown (Giảm biểu hiện gene) {lean="none: a term of genetics"}
**Giảm biểu hiện gene** (gene knockdown) làm giảm lượng sản phẩm của một gene và để nguyên chính gene ấy. Nó thường chỉ giảm một phần, và nó hết khi việc xử lí hết.
:::

## Tế bào chặt nhỏ RNA thông tin

Nhiều loài thực vật và động vật có một cách tự vệ trước RNA lạ. Nếu xuất hiện RNA hai mạch, tế bào chặt nó thành những mẩu ngắn khoảng hai mươi chữ cái. Nó dùng một mạch của mỗi mẩu làm từ để tìm, và phá những RNA thông tin mà từ ấy khớp vào. Cách tự vệ này gọi là can thiệp RNA (RNA interference). Con người dùng được nó bằng cách cho tế bào một RNA ngắn mang một từ của gene đã chọn. Tập G2 kể nó hoạt động ra sao.

Năm 1998, Andrew Fire, Craig Mello và cộng sự tiêm RNA vào giun tròn *Caenorhabditis elegans*. RNA hai mạch vặn nhỏ một gene tốt hơn nhiều so với từng mạch riêng lẻ, và vài phân tử cho mỗi tế bào đã đủ [@fire1998].

Không phải tế bào nào cũng có cách tự vệ này. Nấm men bánh mì đã mất nó, còn vài loài họ hàng vẫn giữ. Khi được cho hai gene của một loài họ hàng như thế, nấm men bánh mì lại có cách tự vệ ấy [@drinnenberg2009]. Vì vậy trong ví dụ xuyên suốt của chúng ta, bạn không vặn nhỏ X theo cách này được. Có những cách khác, chẳng hạn một công tắc đặt trước gene và để ở mức thấp. Những câu cần hỏi thì vẫn thế.

## Hãy đo phần còn lại

::: example ex:f7-12-what-is-left (Còn lại bao nhiêu?)
Đây là một ví dụ với số liệu tự đặt. Ba mẻ cấy tế bào giun nhận một RNA nhỏ chống protein Y, và ba mẻ nhận một RNA nhỏ không khớp với gene nào của giun. Các con số là vạch của Y chia cho đối chứng nạp mẫu. Trung bình của ba mẻ đối chứng được lấy làm 100.

| RNA nhỏ | Mẻ 1 | Mẻ 2 | Mẻ 3 | Trung bình |
| --- | --- | --- | --- | --- |
| không khớp gì | 104 | 91 | 105 | 100 |
| khớp Y | 20 | 27 | 19 | 22 |

Vậy còn lại 22 phần trăm, và lượng ấy đã giảm $100 - 22 = 78$ phần trăm. Các bài báo dùng cả hai cách nói, nên hãy đọc hai lần xem người ta muốn nói cách nào.
:::

Đối chứng ở đây là RNA nhỏ không khớp gì, chứ không phải tế bào không xử lí. Chính việc xử lí đã quấy rầy tế bào: có thứ được đưa vào, và bộ máy can thiệp RNA có việc phải làm. RNA không khớp gì cũng gây ra tất cả những điều ấy, và chỉ thiếu cái đích.

## Hai mươi hai phần trăm có phải là ít không?

Điều đó tuỳ vào protein. Có những protein tế bào làm ra dư dả. Một căn nhà có mười ngọn nến vẫn đủ sáng cho bữa ăn khi còn hai ngọn. Những protein khác thì khan hiếm, và một nửa đã là quá ít.

@fig:f7-12-turned-down cho thấy cả hai trong một mô hình nhỏ. Gọi phần việc làm được là
$$ f = \frac{a (1 + K)}{a + K} $$
trong đó $a$ là lượng còn lại, từ 0 đến 1, còn $K$ cho biết cần bao nhiêu. Khi còn đủ lượng, $a = 1$ và $f = 1$. Nếu $K$ nhỏ, tế bào có dư dả.

::: figure fig:f7-12-turned-down {fig=f7-12-turned-down width=1 alt="Phần a: hai nhóm, mỗi nhóm ba chấm, khoảng 100 với RNA không khớp gì và khoảng 22 với RNA khớp Y. Phần b: phần việc làm được theo lượng còn lại. Đường của protein dư dả dốc lên nhanh và ở mức 0,86 khi còn lại 0,22. Đường của protein khan hiếm gần như thẳng và ở mức 0,30 tại đó."}
(a) Lượng protein Y còn lại sau khi giảm biểu hiện gene, trong ví dụ với số liệu tự đặt. (b) Điều đó có nghĩa gì với hai protein trong mô hình. Đường đứt đứng ở 0,22.
:::

::: example ex:f7-12-plenty-or-scarce (Cùng một phần còn lại, hai tế bào)
Lấy $a = 0.22$. Với một protein mà tế bào có dư dả, cho $K = 0.05$. Khi ấy
$$ f = \frac{0.22 \times 1.05}{0.22 + 0.05} \approx 0.86 $$
Phần lớn công việc vẫn được làm, và có thể bạn không thấy thay đổi nào. Với một protein khan hiếm, cho $K = 2$. Khi ấy
$$ f = \frac{0.22 \times 3}{0.22 + 2} \approx 0.30 $$
và chưa đến một phần ba công việc được làm.

Hai protein và các giá trị của $K$ là tự đặt. Việc giảm biểu hiện gene tốt như nhau ở cả hai.
:::

Đó là câu trả lời cho câu thứ hai của phần Dự đoán. "Không có gì thay đổi" có thể nghĩa là không cần protein ấy. Nó cũng có thể nghĩa là 22 phần trăm đã đủ. Hsp104 là một ví dụ. Sau một lần làm ấm nhẹ, nấm men xoay xở được với một lượng thấp của nó [@lindquist1996]. Một lần giảm biểu hiện gene rất dễ bỏ lỡ công việc của nó.

## Protein cũ vẫn còn đó

Còn một cái bẫy nữa, và nó liên quan đến thời gian. RNA nhỏ phá RNA thông tin. Protein làm ra từ hôm qua thì vẫn còn đó.

::: example ex:f7-12-old-protein (Chờ protein cũ đi hết)
Giả sử, trong một trường hợp tự đặt, từ giờ này trở đi tế bào không làm thêm Y nữa. Y bền, nên nó chỉ ít đi vì tế bào lớn lên và chia nhau phần đang có. Mỗi lần phân chia làm lượng Y trong một tế bào còn một nửa. Sau ba lần phân chia còn lại phần $0.5^3 = 0.125$, và sau năm lần còn $0.5^5 = 0.03125$. Nếu tế bào phân chia mỗi ngày một lần và có người nhìn vào ngày đầu tiên, một nửa protein vẫn đang làm việc.
:::

Vì vậy đo RNA thông tin thì chưa đủ, dù dễ hơn. Hãy đo protein, và đo vào chính ngày bạn đánh giá tế bào.

## Vậy làm thế để làm gì?

Nếu loại bỏ gene thì mất hoàn toàn, còn giảm biểu hiện gene để sót lại một phần, vì sao có người chọn cách thứ hai? Có ba lí do tốt. Thứ nhất, một tế bào thiếu gene cần thiết thì chết, và bạn không nghiên cứu được một chủng đã chết. Khi gene chỉ bị vặn nhỏ, tế bào có thể sống và cho thấy nó thiếu gì. Thứ hai, giảm biểu hiện gene thì nhanh, và nó có lúc kết thúc. Thứ ba, thuốc cũng thường để sót lại một phần, và khi ấy mất một phần chính là thí nghiệm đúng.

::: check chk:f7-12-messenger-only
Một bài báo tự đặt cho thấy RNA thông tin của Y giảm còn 15 phần trăm vào ngày 1. Tế bào cũng được đánh giá vào ngày 1, và trông bình thường. Các tác giả viết rằng Y là không cần. Còn thiếu gì?
:::

::: check chk:f7-12-untreated-lane
Trong một nghiên cứu khác, tế bào nhận RNA nhỏ chống Y được so với tế bào không nhận gì. Chúng lớn chậm bằng một nửa. Bạn sẽ đòi đối chứng nào, và bạn kết luận gì nếu các tế bào ở đối chứng ấy cũng lớn chậm bằng một nửa?
:::
