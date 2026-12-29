---
title: Phản hồi chặn bước đầu tiên
source: content/M1-proteins-and-enzymes/15-switching-enzymes-on-and-off/01-feedback-stops-the-first-step.md
source_hash: "c695a1e1"
translator: agent:m1-ch15
reviewed_by: ""
---

Vi khuẩn *Escherichia coli* cần isoleucine, một trong hai mươi amino acid của các protein của nó. Trong nước có đường và muối khoáng, nó tự làm ra chất này. Bây giờ hãy cho isoleucine vào nước. Các tế bào lấy nó vào, và chúng ngừng tự làm, dù mọi enzyme vẫn còn đó.

## Sản phẩm cuối kìm enzyme đầu tiên

Tế bào làm isoleucine từ một amino acid khác, threonine, qua năm bước [@nelson2021]. Mỗi bước có một enzyme, và sản phẩm của bước này là cơ chất của bước sau. Enzyme đầu tiên tên là threonine deaminase. Năm 1956, Edwin Umbarger thêm isoleucine vào enzyme này trong ống nghiệm và thấy nó chậm lại [@umbarger1956]. Bốn enzyme ở giữa không cần cho việc này. Phân tử cuối cùng của dãy tác động lên enzyme đầu tiên của dãy, một cách trực tiếp.

Cùng năm ấy, Richard Yates và Arthur Pardee tìm thấy cùng một kiểu trong một dãy khác, dãy làm ra các chữ cái C và U của RNA [@yates1956]. Từ đó, kiểu này xuất hiện trong nhiều con đường chuyển hoá đến mức nó có tên riêng.

::: definition def:m1-15-feedback (Ức chế ngược) {lean="none: a name of a way of control in a cell"}
**Ức chế ngược** là sự làm chậm một enzyme ở gần đầu của một con đường chuyển hoá bởi sản phẩm cuối của chính con đường ấy.
:::

@fig:m1-15-isoleucine-path cho thấy hệ quả của nó. Giả sử tế bào dùng ít isoleucine. Kho isoleucine lớn lên, nhiều phân tử hơn nằm trên enzyme đầu tiên, và ít threonine hơn đi vào dãy. Giả sử tế bào bắt đầu lớn nhanh và dùng nhiều. Kho cạn bớt, các phân tử rời khỏi enzyme, và dãy chạy nhanh lên. Không ai đo đạc gì, và không ai quyết định gì. Chính cái kho là tín hiệu.

::: figure fig:m1-15-isoleucine-path {fig=m1-15-isoleucine-path width=1 alt="Ba ô, mỗi ô có một dãy đi từ threonine ở trên, qua bốn chấm nhỏ, tới một kho isoleucine ở dưới. Enzyme đầu tiên là một hình màu mận ở mũi tên đầu. Ô a, ít isoleucine: hai phân tử trong kho, một mũi tên dày đi qua enzyme. Ô b, nhiều isoleucine: tám phân tử trong kho, một phân tử nằm trên enzyme, và một mũi tên mảnh. Ô c, enzyme quá nhạy: hai phân tử trong kho, một phân tử trên enzyme, và một mũi tên mảnh."}
Sản phẩm cuối làm chậm enzyme đầu tiên. (a) Khi có ít isoleucine, enzyme đầu tiên chạy. (b) Khi có nhiều, isoleucine nằm trên enzyme và ít phân tử đi vào dãy. (c) Một enzyme đã biến đổi giữ isoleucine chặt đến mức một kho nhỏ cũng đủ chặn nó lại. Các chấm là những phân tử nằm giữa threonine và isoleucine. Hình không theo tỉ lệ.
:::

Hãy nhìn xem bước nào bị làm chậm. Đó là bước đầu tiên mà sau nó các phân tử không còn ngả nào khác để đi. Nếu bước cuối bị làm chậm, các phân tử ở trước nó sẽ chất đống lại, và threonine bị tiêu vào chúng một cách vô ích.

::: example ex:m1-15-steady-pool (Kho lớn đến đâu?)
Một ví dụ với các con số tự đặt. Khi kho có cỡ $I$, tốc độ của enzyme đầu tiên là

$$v = \frac{V_\mathrm{max}}{1 + I/K}$$

Bằng lời: khi không có isoleucine, tốc độ là $V_\mathrm{max}$, và khi kho bằng $K$, tốc độ còn một nửa. Cho $V_\mathrm{max}$ là 100 phân tử trong một giây, và $K$ là 0,1 milimol mỗi lít.

*Lớn chậm.* Tế bào dùng 20 phân tử trong một giây. Kho ngừng thay đổi khi số đi vào bằng số được dùng, nên $1 + I/K = 100/20 = 5$. Khi đó $I/K = 4$, và kho là 0,4 milimol mỗi lít.

*Lớn nhanh.* Bây giờ tế bào dùng 40 phân tử trong một giây. Vậy $1 + I/K = 100/40 = 2.5$, và kho là 0,15 milimol mỗi lít.

Lượng dùng tăng gấp đôi, và lượng làm ra cũng vậy. Cái giá là một kho nhỏ hơn, 0,15 thay cho 0,4.
:::

::: check chk:m1-15-food
Trong cùng ví dụ ấy, bây giờ tế bào nhận isoleucine từ bên ngoài, và kho của nó tăng lên 1,9 milimol mỗi lít. Enzyme đầu tiên còn cho bao nhiêu phân tử đi vào trong một giây?
:::

## Một cái phanh nên mạnh đến đâu?

Phanh có thể quá yếu. Trong một dòng tế bào của cây hoa hồng, threonine deaminase đã trở nên kém nhạy với isoleucine. Những tế bào này chứa isoleucine tự do nhiều gấp hai đến ba lần mức thường [@strauss1985].

Phanh cũng có thể quá mạnh, và ở đây phép thử gắt gao hơn. Nếu không có gì khác ngoài cái phanh quyết định tế bào có bao nhiêu isoleucine, thì một enzyme bị hãm quá dễ phải khiến tế bào thiếu chất ấy, dù không có gì hỏng.

::: evidence ev:m1-15-too-sensitive (Một cái phanh quá tốt có thể bỏ đói tế bào không?)
*Câu hỏi.* Một số thể đột biến của vi khuẩn *Salmonella* chỉ lớn khi được cho ăn thêm. Chúng thiếu một enzyme của dãy isoleucine, hay cái phanh của dãy quá mạnh?

*Phương pháp.* W. Springer và các cộng sự đo enzyme đầu tiên trong dịch chiết của những thể đột biến ấy, khi có và khi không có isoleucine. Họ cũng thử xem thức ăn nào giúp tế bào lớn, và họ xem xét những thế hệ con cháu lại lớn được mà không cần giúp [@springer1972].

*Đối chứng.* Vi khuẩn trước khi đột biến, với cùng những phép thử ấy.

*Kết quả.* Các thể đột biến có lượng enzyme đầu tiên bình thường, nhưng một lượng isoleucine ít hơn nhiều đã đủ để chặn nó. Các tế bào lớn khi được cho isoleucine, và chúng cũng lớn khi được cho threonine. Trong số con cháu lớn được mà không cần giúp, chín dòng có lại enzyme bình thường. Bốn dòng vẫn có enzyme quá nhạy và làm ra quá nhiều threonine.

*Loại trừ.* Rằng một bước của dãy bị thiếu. Nếu thiếu một bước, thêm threonine ở đầu dãy sẽ không giúp được gì.

*Còn bỏ ngỏ.* Cái phanh được đo trong ống nghiệm. Nó bị đạp mạnh đến đâu ở mỗi lúc trong một tế bào đang lớn là một câu hỏi khác, và câu hỏi ấy cần biết cỡ của kho bên trong tế bào.
:::

Bốn dòng lạ là phần hay nhất. Chúng giữ nguyên cái phanh hỏng và đẩy mạnh hơn ở phía trước.

::: check chk:m1-15-threonine-helps
Vì sao thêm threonine cứu được một tế bào có enzyme đầu tiên quá nhạy, mà không cứu được một tế bào đã mất enzyme của bước 4?
:::

Có một điều nên làm bạn băn khoăn. Isoleucine làm chậm một enzyme có cơ chất là threonine. Nó có nằm ở chỗ của threonine, giống những chất chặn của Chương 14 không? Mục tiếp theo hỏi câu này với enzyme mà Yates và Pardee đã nghiên cứu.
