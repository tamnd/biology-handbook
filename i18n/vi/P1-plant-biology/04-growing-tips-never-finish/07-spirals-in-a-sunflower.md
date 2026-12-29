---
title: Những đường xoắn trong một bông hướng dương
source: content/P1-plant-biology/04-growing-tips-never-finish/07-spirals-in-a-sunflower.md
source_hash: "90cbf030"
translator: agent:p1-ch04
reviewed_by: ""
---

Hãy lấy một đầu hoa hướng dương đã tàn và xoa cho các hoa con khô rụng đi. Dưới chúng, các quả nằm chen sát nhau, quả nào cũng quay đầu nhọn xuống. Mắt bạn thấy ngay những hàng cong trong đó. Một số hàng cong sang trái và một số cong sang phải. Hãy đánh dấu một hàng bằng cái ghim và đếm các hàng cùng loại quanh mép cho đến khi bạn trở lại cái ghim. Rồi đếm loại kia. Thường bạn được 34 theo một chiều và 55 theo chiều kia.

Đó là những con số lạ. Trong dãy 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, mỗi số là tổng của hai số đứng trước nó. Dãy ấy gọi là dãy Fibonacci. Một cái cây làm sao đi đến dãy ấy? Không gene nào biết đếm đến 34.

## Một quy tắc

Câu trả lời là không ai đếm cả. Trong đầu hoa hướng dương, mỗi bông hoa nhỏ, gọi là một *hoa con*, bắt đầu ở một cái vòm như một chiếc lá, và quay một góc gần như nhau so với hoa trước. Góc quay ấy gần bằng \ang{137.5}, gọi là *góc vàng*.

Năm 1979, Helmut Vogel viết ra một quy tắc để vẽ một đầu hoa như thế [@vogel1979]. Nói bằng lời: mỗi hoa con quay thêm một góc vàng so với hoa trước, và khoảng cách từ nó đến tâm tăng theo căn bậc hai của số thứ tự. Viết bằng kí hiệu, hoa con $n$ đứng cách tâm một khoảng
$$ r = c\sqrt{n} $$
trong đó $c$ là một chiều dài cố định, và ở góc $n \times 137.508$ độ. Có căn bậc hai là vì chỗ chứa. Một cái đĩa có bán kính gấp đôi thì có diện tích gấp bốn, nên nó phải chứa số hoa con cùng cỡ nhiều gấp bốn.

::: example ex:p1-04-vogel-places (Ba hoa con đứng ở đâu?)
Hãy lấy bước $c$ bằng 2 milimét.

- Hoa con 100 đứng ở $2 \times \sqrt{100} = 20$ milimét.
- Hoa con 400 đứng ở $2 \times \sqrt{400} = 40$ milimét. Số thứ tự gấp bốn, khoảng cách gấp đôi.
- Hoa con 1600 đứng ở $2 \times \sqrt{1600} = 80$ milimét, trong một đầu hoa rộng 16 cm.
:::

@fig:p1-04-sunflower cho thấy đầu hoa mà quy tắc này tạo ra. Không có chỗ nào trong quy tắc nói đến 34 hay 55. Vậy mà bạn hãy đếm thử.

::: figure fig:p1-04-sunflower {fig=p1-04-sunflower width=1 alt="Hình a: một cái đĩa gồm 700 chấm được đặt theo quy tắc với góc vàng. Chúng lấp đầy cái đĩa một cách đều đặn. Một hàng gồm các chấm có số thứ tự cách nhau 34 được tô một màu và cong về một phía, và một hàng gồm các chấm cách nhau 55 được tô màu khác và cong về phía kia. Hình b: một cái đĩa nhỏ hơn gồm 300 chấm được đặt với góc quay 135 độ, tức là ba phần tám vòng tròn. Các chấm đứng thành tám tia thẳng với những khoảng trống hình nêm ở giữa."}
(a) Một đầu hoa vẽ gồm 700 hoa con với góc quay \ang{137.508}. Trong hàng ghi "cách 34", mỗi hoa con có số thứ tự lớn hơn hoa trước 34, còn trong hàng kia là 55. (b) Cũng quy tắc ấy với 300 hoa con và góc quay \ang{135}, tức là 3/8 vòng tròn.
:::

## 34 và 55 từ đâu mà ra

Hãy nhìn một hoa con ở gần mép, hoa số 500. Những hoa nào là hàng xóm của nó? Đó là những hoa đứng gần như cùng một hướng, vì khoảng cách từ chúng đến tâm gần bằng nhau. Vậy ta hỏi: sau bao nhiêu bước thì bạn trở lại gần đúng hướng cũ?

::: example ex:p1-04-near-returns (Những lần góc vàng gần trở lại chỗ cũ)
Sau 34 bước, góc đã tăng $34 \times 137.508 = 4675.272$ độ. Mười ba vòng tròn đầy là $13 \times 360 = 4680$ độ. Vậy hoa con 534 chỉ đứng *trước* hướng của hoa con 500 một góc $4680 - 4675.272 = 4.728$ độ.

Sau 55 bước, góc đã tăng $55 \times 137.508 = 7562.94$ độ. Hai mươi mốt vòng tròn đầy là $21 \times 360 = 7560$. Vậy hoa con 555 đứng *quá* hướng ấy $7562.94 - 7560 = 2.94$ độ.

Sau 21 bước, độ lệch là \ang{7.7} quá hướng, sau 13 bước là \ang{12.4} trước hướng, sau 8 bước là \ang{20.1} quá hướng. Các số bước có độ lệch nhỏ là 8, 13, 21, 34, 55, 89, và mỗi lần độ lệch lại đổi phía.
:::

Các con số nằm ở đó. Hoa con 534 và hoa con 555 là hai trong số những hàng xóm gần nhất của hoa con 500, mỗi bên một hoa. Mắt bạn nối các hàng xóm lại. Nếu bạn đi tiếp theo từng bước 34, bạn đi dọc một hàng cong về một phía. Có 34 hàng như thế: mỗi hoa con từ 1 đến 34 có một hàng đi qua, và hoa con 35 lại nằm trên hàng đầu tiên. Theo từng bước 55, bạn đi dọc một hàng cong về phía kia, và có 55 hàng như thế.

Gần tâm của đầu hoa, một độ lệch nhiều độ cũng chỉ là một quãng ngắn. Vì thế ở đó bạn thấy 13 và 21 hàng, xa hơn là 21 và 34, rồi 34 và 55. Hãy tìm sự thay đổi ấy trong một đầu hoa thật.

Còn với \ang{135} thì sao? Khi ấy độ lệch sau 8 bước bằng không, theo mệnh đề ở mục trước. Hoa con 9 đứng đúng phía sau hoa con 1, và bạn được tám tia với khoảng trống bỏ phí ở giữa. Một góc quay là phân số đơn giản thì xếp chỗ kém.

Quy tắc cho thấy một góc quay là *đủ* để tạo ra các con số, chứ không cho thấy cây làm ra góc quay ấy như thế nào.

::: simulation sim:p1-04-vogel (Một góc, lặp đi lặp lại) {sim=vogel}
Chương trình `vogel` đặt lần lượt 500 hạt, theo một mô hình của Helmut Vogel [@vogel1979]. Hạt $n$ đứng ở góc bằng $n$ lần một góc cố định, cách tâm một khoảng $\sqrt{n}$. Với mỗi hạt, chương trình tìm hạt gần nhất và lấy hiệu của hai số thứ tự. Nó ghi các hạt vào `sims/P1/vogel/out/`. Với góc vàng, 137,508 độ, hiệu ấy ở nửa ngoài là 55 với 172 hạt và 34 với 78 hạt. Cả hai đều là số Fibonacci, và mắt ta thấy 34 đường xoắn theo một chiều và 55 đường theo chiều kia. Với 138 độ, các hiệu là 60 và 13, và hai hạt gần nhau nhất cách nhau 1,17 thay vì 1,60.

*Điều nó bỏ qua.* Các hạt cùng một cỡ và không lớn lên, và hạt số 1 luôn ở tâm. Trong một đầu hoa thật, những phần non nhất ở tâm, còn những phần già hơn dời ra ngoài. Góc được cho sẵn bằng tay. Không cây nào đo góc, và chương trình không nói đỉnh sinh trưởng đạt tới góc ấy bằng cách nào.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./P1/vogel -angle 2/5`. Bây giờ góc là hai phần năm vòng, và các hạt đứng thành 5 hàng thẳng với khoảng trống ở giữa. Sau đó hãy chạy với `-angle 3/8`. Trước hết hãy nói sẽ có bao nhiêu hàng.
:::

## Hoa hướng dương thật có theo quy tắc không?

::: evidence ev:p1-04-count-the-heads (657 bông hướng dương từ các khu vườn)
*Câu hỏi.* Bao nhiêu đầu hoa hướng dương có các số thuộc dãy Fibonacci?

*Phương pháp.* Năm 2012, Bảo tàng Khoa học và Công nghiệp ở Manchester nhờ công chúng trồng hướng dương và gửi ảnh kèm số đếm của mình. Jonathan Swinton, Erinma Ochu và một nhóm cộng tác đã kiểm tra ảnh của 657 đầu hoa [@swinton2016].

*Quan sát.* Không ai xử lí các cây. Sự kiểm tra nằm ở việc đếm: số đếm của người trồng được so với số đếm trên ảnh. Trong 768 trường hợp, người ta xác định được số hàng.

*Kết quả.* Trong 565 trường hợp, tức là 74 trên 100, con số thuộc dãy Fibonacci. Thêm 67 trường hợp thuộc các loại họ hàng, chẳng hạn các số Fibonacci nhân đôi. Còn lại 136 trường hợp, tức là 18 trên 100, không thuộc loại nào.

*Loại trừ.* Khả năng mọi bông hướng dương đều có số Fibonacci. Kết quả cũng loại trừ sự ngẫu nhiên: chỉ có mười số không quá 100 nằm trong dãy, mà chúng chiếm ba phần tư các số đếm.

*Còn bỏ ngỏ.* Một mô hình tốt phải tạo ra cả những đầu hoa lạ, và với tỉ lệ đúng.
:::

Suy ngược lại cũng phải cẩn thận. Với góc quay \ang{137}, quy tắc vẫn cho một số Fibonacci, số 21, ở gần mép của một đầu hoa có 500 hoa con. Vậy một số Fibonacci trong đầu hoa không chứng minh được góc vàng.

Cái cây có được lợi gì từ góc vàng không? Góc ấy xếp các hoa con cùng cỡ mà không phí chỗ, như @fig:p1-04-sunflower cho thấy. Nhưng một cái vòm mà mỗi hoa con mới đi vào khoảng trống rộng nhất thì dù sao cũng đi đến gần góc ấy. Câu hỏi còn bỏ ngỏ [@okabe2015].

::: check chk:p1-04-count-again
Bạn đếm các hàng của một đầu hoa và được 33 theo một chiều. Một người bạn nói: "Bạn nhầm rồi, phải là 34." Bạn làm gì, và các số đếm từ Manchester nói gì?
:::
