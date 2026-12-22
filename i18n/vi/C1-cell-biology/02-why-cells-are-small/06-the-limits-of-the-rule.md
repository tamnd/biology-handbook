---
title: Giới hạn của quy tắc
source: content/C1-cell-biology/02-why-cells-are-small/06-the-limits-of-the-rule.md
source_hash: 414b8d77
translator: agent:vi-c1-02
reviewed_by: ""
---

Một quy tắc chỉ hữu ích khi bạn biết nó dừng ở đâu. Ở @sec:what-diffusion-can-feed, một tế bào người có thể rộng gấp 27 lần trước khi nó thiếu oxygen. Vậy giới hạn là có thật, nhưng phần lớn tế bào của bạn sống thấp hơn nó rất nhiều. Quy tắc nói một tế bào có thể lớn đến đâu. Nó không nói một tế bào lớn đến đâu.

Còn gì khác giữ một tế bào ở kích thước của nó? Ta hỏi hai câu, một về voi và một về nấm men.

## Nguồn cung thức ăn có quy định kích thước ở voi không?

Hãy so sánh hai con vật sống nhanh đến đâu. Lúc nghỉ, mỗi gam của một con chuột tiêu thụ khoảng \qty{0.0151}{W}, và mỗi gam của một con voi châu Á khoảng \qty{0.00064}{W} [@tacutu2018]. Con voi sống trên một ngọn lửa chậm.

::: example ex:slow-fire (Quy tắc thức ăn tiên đoán gì cho một con voi)
Con chuột dùng nhiều hơn cho mỗi gam so với con voi theo hệ số
$$ k = \frac{\qty{0.0151}{W}}{\qty{0.00064}{W}} = \qty{24}{}. $$
Theo @thm:largest-fed-cell, bán kính lớn nhất biến thiên theo $1/\sqrt{m}$. Nếu mức dùng $m$ nhỏ hơn $24$ lần, bán kính có thể lớn hơn $\sqrt{24} \approx 4.9$ lần. Vậy nếu nguồn cung thức ăn quy định kích thước, tế bào voi có thể rộng gần năm lần tế bào chuột.
:::

Chúng không như vậy. Theo @ev:cell-size-mammals, phần lớn chúng có cùng kích thước. Vậy trong các tế bào này, một cái gì khác quy định kích thước, từ rất lâu trước khi thức ăn làm điều đó. Một mô hình trượt một phép thử như thế này thì không vô dụng. Nó đã cho ta biết nên nhìn vào đâu tiếp theo.

## Điều gì trục trặc trong một tế bào quá lớn?

Phép thử tốt nhất là lấy một loại tế bào và làm cho nó quá lớn. Nấm men cho phép điều đó, vì một số chủng nấm men ngừng phân chia khi chúng ấm, nhưng không ngừng lớn lên.

::: evidence ev:large-yeast (Tự kích thước có hại cho một tế bào không?)
*Câu hỏi.* Một tế bào làm việc kém vì nó lớn, hay vì khoảng thời gian nó trải qua mà không phân chia?

*Phương pháp.* Một chủng nấm men nảy chồi (*Saccharomyces cerevisiae*) có một protein cho việc phân chia bị hỏng ở \qty{37}{°C}. Trong môi trường ấm, các tế bào ngừng phân chia và tiếp tục lớn lên. Trong sáu giờ, thể tích của chúng đi từ khoảng 65 tới khoảng \qty{600}{\micro m^3}. Rồi các nhà nghiên cứu làm nguội các tế bào, để chúng có thể phân chia lại, và quan sát.

*Đối chứng.* Các tế bào khác của cùng chủng bị dừng trong cùng khoảng thời gian, nhưng được giữ nhỏ. Chúng nhận ít đường, hoặc một liều thấp của một loại thuốc làm chậm việc tạo protein.

*Kết quả.* Các tế bào lớn chậm bắt đầu phân chia lại. Các tế bào nhỏ, bị dừng lâu bằng ngần ấy, thì gần như bình thường. Từ giờ 1 tới giờ 6, thể tích của tế bào, không kể không bào, tăng 8 lần. Protein hoà tan và RNA chỉ tăng 3,6 lần, nên tế bào chất trở nên loãng hơn. Các tế bào có hai bộ nhiễm sắc thể vẫn khoẻ tới khoảng gấp đôi kích thước [@neurohr2019].

*Loại trừ.* Thời gian không phân chia không phải là nguyên nhân chính của sự tổn hại, vì các tế bào nhỏ đã trải qua cùng khoảng thời gian.

*Còn bỏ ngỏ.* Kết quả chỉ về phía DNA: một bộ gene chỉ có thể nuôi được chừng ấy tế bào chất. Nó không kiểm tra khuếch tán hay diện tích bề mặt. Một bài báo về nấm men và vài loại tế bào từ động vật có vú không nói thay cho mọi tế bào.
:::

@fig:neurohr cho thấy thiết kế và kết quả cạnh nhau.

::: figure fig:neurohr {fig=c1-02-neurohr width=1 alt="Bên trái, hai hàng tế bào nấm men qua sáu giờ ở 37 độ. Ở hàng trên, các tế bào phồng lên tới chín lần thể tích, ở hàng dưới chúng vẫn nhỏ. Bên phải, một biểu đồ cột về sự tăng trưởng từ giờ 1 tới giờ 6: thể tích không kể không bào 7,9 lần, toàn bộ protein 5,5 lần, protein hoà tan và RNA 3,6 lần."}
Bên trái: cả hai hàng bị dừng trong cùng khoảng thời gian, và chỉ hàng trên lớn lên. Bên phải: mỗi thứ tăng bao nhiêu trong các tế bào lớn. Các cột lẽ ra phải cùng một chiều cao nếu tế bào chỉ lớn hơn. Chúng không như vậy, nên tế bào đã trở nên loãng hơn.
:::

Vậy có một quy tắc thứ ba bên cạnh các quy tắc về hình dạng và thời gian. Một tế bào có một hoặc hai bản sao của phần lớn các gene, và mỗi bản sao chỉ có thể được đọc với tốc độ chừng ấy. Khi thể tích lớn lên mà DNA thì không, tế bào thiếu các bộ phận mới. Hãy nhìn lại những gã khổng lồ với điều này trong đầu. *Caulerpa* có nhiều nhân. *Thiomargarita magnifica* có hàng trăm nghìn bản sao hệ gene của nó. Một tế bào cơ dài có hàng trăm nhân.

## Những tế bào lớn chờ đợi

Tế bào trứng là loại ngoại lệ còn lại. Một trứng người rộng khoảng \qty{120}{\micro m}, và một trứng ếch hơn một milimét [@milo2015]. Theo các con số của ta, một protein cần gần hai giờ để đi từ tâm một trứng ếch tới da của nó. Nhưng một quả trứng là một kho chứa. Phần lớn thể tích của nó là thức ăn để dành, nó thu nhận rất ít, và nó có hàng tháng để nạp đầy. Khi trứng ếch bắt đầu sống nhanh, nó phân chia, mười hai lần, và trở thành các tế bào nhỏ.

Tế bào thần kinh và tế bào mỡ phá vỡ quy tắc về con voi theo một cách nhẹ hơn: chúng có lớn lên cùng con vật. Một tế bào thần kinh trong một bộ não lớn phải vươn xa hơn. Một tế bào mỡ là một giọt mỡ với một lớp áo sống mỏng.

Còn vi khuẩn gắp bằng nhíp thì sao? Ngay cả phần sống của nó, không kể không bào, cũng lớn hơn nhiều so với kích thước mà các tính toán trước đây đã đưa ra làm giới hạn cho vi khuẩn [@volland2022]. Các tính toán không sai về khuếch tán. Chúng coi một vi khuẩn là một cái túi đầy với một bộ máy móc trong đó. Tế bào này được xây dựng theo một cách khác.

## Tế bào trông chừng kích thước của mình

Các tế bào cùng một loại ở cùng một nơi thì gần cùng một kích thước. Một tế bào sinh ra nhỏ thì lớn lâu hơn, hoặc lớn nhanh hơn, trước khi nó phân chia, còn một tế bào sinh ra lớn thì phân chia sớm hơn. Vậy kích thước được kiểm soát, và sự kiểm soát nằm ở tăng trưởng và phân chia. Một tế bào động vật đo kích thước của chính mình thế nào vẫn là một câu hỏi bỏ ngỏ [@liu2022]. Bạn sẽ gặp lại sự kiểm soát này ở [[cell-size-control>|kiểm soát kích thước tế bào]] trong Tập C5.

Vậy vì sao tế bào nhỏ? Đây là câu trả lời trung thực trong ba câu. Một tế bào lớn, tròn, đầy và đứng yên sẽ thiếu da, và phần bên trong của nó sẽ quá chậm. Các tế bào có hình dạng khác, có dòng chảy, có động cơ hoặc có nhiều nhân thì có thể vượt qua kích thước đó. Phần lớn tế bào ở thấp hơn giới hạn rất nhiều, ở một kích thước mà tăng trưởng, phân chia và DNA quy định.

::: check chk:rule-or-cause
Một sách giáo khoa nói: "Tế bào nhỏ vì khuếch tán chậm." Hãy viết lại câu đó sao cho nó chỉ khẳng định những gì chương này đã cho thấy.
:::

::: check chk:why-control
Trong @ev:large-yeast, vì sao so sánh các tế bào lớn với các tế bào chưa từng bị dừng là không đủ?
:::
