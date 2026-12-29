---
title: Nhiễu và thiên lệch
source: content/F7-laboratory-methods/01-from-sample-to-number/05-noise-and-lean.md
source_hash: "a51d9fe3"
translator: agent:f7-ch01
reviewed_by: ""
---

Hai người ném phi tiêu. Phi tiêu của người thứ nhất nằm khắp tấm bia, nhưng quanh tâm. Phi tiêu của người thứ hai cắm thành một cụm khít, cách tâm một gang tay về phía trên bên phải. Ai trong hai người ném giỏi hơn?

Người thứ nhất cần thêm phi tiêu: điểm giữa của hai mươi mũi sẽ gần tâm bia. Người thứ hai có ném một nghìn mũi thì cụm chỉ dày lên và vẫn ở yên chỗ cũ. Phải có ai đó dời tấm bia, hoặc dời chân.

## Hai cái cân

Bây giờ hãy cất tấm bia đi. Trong một phép đo bạn thấy các mũi phi tiêu, và không ai vẽ cho bạn cái đích. @fig:f7-01-targets-and-balances (b) cho thấy điều này với hai cái cân.

::: figure fig:f7-01-targets-and-balances {fig=f7-01-targets-and-balances width=1 alt="Hình a: trên tấm bia bên trái, mười hai mũi nằm rải quanh tâm; trên tấm bên phải, chúng nằm thành một cụm khít ở phía trên bên phải. Hình b: một đường từ 9,7 đến 10,5 gam với năm điểm cho mỗi cái cân. Cân A: từ 9,83 đến 10,21, trung bình ở 10,00. Cân B: từ 10,28 đến 10,32, trung bình ở 10,30. Một đường đứt đánh dấu quả cân đã biết 10,00 gam."}
(a) Bên trái là nhiễu, bên phải là thiên lệch. (b) Cùng một quả cân \qty{10.00}{g} được đặt lên hai cái cân, mỗi cái năm lần. Cân A run, còn cân B lệch. Các tam giác đánh dấu trung bình. Nếu không có đường đứt thì chẳng ai nói được cái nào trong hai cái là sai. Ví dụ với số đặt ra.
:::

::: example ex:f7-01-two-balances (Bạn chọn cân nào?)
*Ví dụ với số đặt ra.* Một quả cân 10,00 g được đặt năm lần lên mỗi cái cân.

Cân A chỉ 10,21, 9,85, 10,02, 9,83 và 10,09. Trung bình là $50.00/5 = 10.00$ và độ lệch chuẩn là 0,16.

Cân B chỉ 10,31, 10,29, 10,30, 10,32 và 10,28. Trung bình là $51.50/5 = 10.30$ và độ lệch chuẩn là 0,016.

Cân B lặp lại chính nó tốt gấp mười lần, và lần nào cũng sai 0,30 g. *Bạn làm gì?* Với A bạn cân nhiều lần hơn: sau 25 lần cân, sai số chuẩn là $0.16/\sqrt{25} = 0.032$. Với B bạn tìm ra chỗ lệch một lần, bằng một quả cân đã biết, rồi trừ 0,30 khỏi mỗi lần đọc. Sau đó B là cái cân tốt hơn.
:::

Hai loại sai số này có tên riêng. Trong công việc hằng ngày người ta gọi chúng là nhiễu và thiên lệch.

::: definition def:f7-01-random-error (Sai số ngẫu nhiên) {lean="none: a name for a part of a measurement error"}
**Sai số ngẫu nhiên** của một phép đo là phần sai số thay đổi từ lần lặp này sang lần lặp khác mà không theo quy tắc nào, nên trong một trung bình nó nhỏ dần đi.
:::

::: definition def:f7-01-systematic-error (Sai số hệ thống) {lean="none: a name for a part of a measurement error"}
**Sai số hệ thống** của một phép đo là phần sai số giữ nguyên, hoặc đi theo một quy tắc, khi bạn lặp lại phép đo theo cùng một cách. Nó ở lại trong trung bình, dù bạn lặp lại bao nhiêu lần.
:::

Tập F4 đã gặp loại thứ hai dưới tên [[sampling-bias|thiên lệch lấy mẫu]]. Ở đây nó nằm trong một cái ống, một bản gel hay một cái máy ảnh.

## Thứ nhiễu mà cẩn thận mấy cũng không hết

Luyện tập làm nhỏ đi thứ nhiễu của đôi tay vụng. Có thứ nhiễu đến từ chính việc đếm, và luyện tập không giúp gì được.

Năm 1907 một nhà hoá học kí tên là "Student" đếm nấm men dưới kính hiển vi. Một phép đếm như thế chắc đến đâu? Student dàn nấm men trong một lớp mỏng gelatin ấm, để nó đông lại cho không tế bào nào bơi được, rồi đếm 400 ô vuông nhỏ [@student1907]. Các ô chứa 1 872 tế bào, tức 4,68 cho mỗi ô. Nhưng 20 ô có một tế bào, 86 ô có bốn, và hai ô có mười hai. @fig:f7-01-yeast-squares cho thấy tất cả.

::: figure fig:f7-01-yeast-squares {fig=f7-01-yeast-squares width=1 alt="Hình a: một vùng 20 nhân 20 ô vuông, các chấm là tế bào. Hình b: các cột cho biết bao nhiêu ô chứa từ 0 đến 12 tế bào: 0, 20, 43, 53, 86, 70, 54, 37, 18, 10, 5, 2, 2. Các điểm nằm gần đỉnh cột đánh dấu cái mà ngẫu nhiên cho ra."}
(a) Một vùng 400 ô với các số đếm của Student theo một trật tự bịa ra: bài báo cho biết bao nhiêu ô chứa mỗi con số, còn chỗ nằm của các tế bào thì được rút thăm. (b) Bao nhiêu ô chứa 0, 1, 2 tế bào và nhiều hơn. Các điểm là cái mà riêng ngẫu nhiên sẽ cho ra. Số liệu của Student, 1907 [@student1907].
:::

Nếu tế bào rơi vào đâu thì nằm ở đó, có ô sẽ được nhiều và có ô được ít. Student đã tính xem ngẫu nhiên sẽ cho những con số nào, và hình (b) vẽ chúng thành các điểm. Chúng nằm sát các số đếm được. Vậy độ tản này là độ tản của ngẫu nhiên, và một kính hiển vi tốt hơn cũng không làm nó nhỏ lại.

Trong đó có một quy tắc. Với những thứ rơi xuống một cách ngẫu nhiên và từng cái một, độ lệch chuẩn của một số đếm gần bằng căn bậc hai của trung bình của nó.

::: example ex:f7-01-brewery-count (Một phép đếm nấm men chắc đến đâu?)
Trong 400 ô của Student, trung bình là $1872/400 = 4.68$ tế bào. Căn bậc hai là $\sqrt{4.68} = 2.16$. Độ lệch chuẩn của 400 số đếm là 2,11, gần như bằng nhau.

*Với tất cả các ô gộp lại,* số đếm 1 872 có độ bất định gần $\sqrt{1872} = 43$, và $43/1872 = 0.023$, tức 2,3 phần trăm.

*Với chỉ 20 ô,* khoảng 94 tế bào, nó sẽ gần $\sqrt{94} = 9.7$, một phần mười của số đếm. Muốn một số đếm chắc hơn bốn lần thì cần số tế bào nhiều hơn mười sáu lần.
:::

Ở đầu bài báo Student nêu hai nguồn sai số. Tế bào không bao giờ nằm đều trên các ô, và giọt chất lỏng có thể không giống phần còn lại [@student1907]. Nguồn thứ nhất là nhiễu, và thêm ô thì chống lại được nó. Nguồn thứ hai là thiên lệch. Nếu nấm men đã lắng xuống trước khi giọt được lấy thì mười nghìn ô sẽ cho một con số vừa chắc chắn vừa sai.

## Thiên lệch thì im lặng

Hãy trở lại tấm áp phích. Các thanh của nó cho thấy nhiễu, vì thanh được làm ra từ những khác nhau giữa các lần lặp. Thiên lệch không tạo ra khác nhau như thế, nên không thanh nào cho thấy nó.

Cũng không phải thiên lệch nào cũng làm hại một phép so sánh. Hãy xem hai loại.

*Thiên lệch nhân.* Máy ảnh cho mỗi vạch đậm hơn thật 1,3 lần. Khi ấy mát và ấm đều quá lớn với cùng một thừa số, và tỉ số không cảm thấy gì. Đây lại là @prop:f7-01-equal-loss.

*Thiên lệch cộng.* Bản thân tấm màng hơi xám, và cái xám ấy được đếm cùng với mỗi vạch. Giả sử 100 và 300 là các giá trị thật và tấm màng thêm 50 vào cả hai. Bạn đọc được 150 và 350, và tỉ số là $350/150 = 2.33$ thay vì 3. Phần xám cộng thêm kéo mọi tỉ số về phía 1. Vậy người đọc hỏi phần xám của tấm màng đã được trừ đi bằng cách nào, và câu trả lời tốt nhất là một làn không có protein, một [[blank|mẫu trắng]].

Làm sao tìm ra một thiên lệch, nếu lặp lại không cho thấy nó? Có hai cách, và cả hai đều mang vào một thứ từ bên ngoài.

- *Một mẫu đã biết.* Đó là một quả cân đã biết đặt lên cân, hay một làn có lượng đã biết của protein tinh khiết. Mục sau làm ra một cái thước từ đó.
- *Một phương pháp khác.* Hãy hỏi cùng những tế bào ấy cùng câu hỏi ấy bằng một phương pháp không chung bước nào với phương pháp thứ nhất. Hai phương pháp có thể đều lệch, nhưng hiếm khi lệch giống nhau.

::: check chk:f7-01-sort-the-errors
Nhiễu hay thiên lệch? (a) Cái pipette, dụng cụ để đong giọt, lần nào cũng cho ít hơn 2 phần trăm so với số nó ghi. (b) Tay của người cầm pipette run. (c) Bản gel của các mẫu ấm chạy hôm thứ hai, bản gel của các mẫu mát chạy hôm thứ sáu với phẩm nhuộm mới pha. (d) Một bình tình cờ đứng ở góc ấm của máy lắc.
:::
