---
title: Hai kiểu sai lầm
source: content/F4-experiments-and-statistics/10-the-p-value/04-two-kinds-of-mistake.md
source_hash: c8fbbe6e
translator: agent:f4-ch10
reviewed_by: ""
---

Một khi bạn quyết định bằng một vạch, bạn có thể sai theo hai cách, và chúng không như nhau. Bạn có thể gây một báo động giả: gọi một kết quả là có ý nghĩa khi phép điều trị chẳng làm gì, nên bạn đuổi theo một hiệu ứng không có ở đó. Hoặc bạn có thể bỏ sót một hiệu ứng thật: gọi một kết quả là không có ý nghĩa khi phép điều trị thật sự có tác dụng, nên bạn bỏ đi một thứ đáng ra đã giúp ích. Một phép thử không thể loại trừ cả hai cùng lúc. Vạch bạn vẽ đánh đổi cái này lấy cái kia, và biết mình đang phòng kiểu sai lầm nào là một nửa của việc dùng một phép thử cho khéo.

Đặt sự thật cạnh quyết định của bạn và hai sai lầm rơi ra khỏi cái lưới. Sự thật là một trong hai trạng thái bạn không thấy được: phép điều trị chẳng làm gì, hay nó làm điều gì đó. Quyết định của bạn là một trong hai lời gọi bạn đưa ra từ giá trị p: có ý nghĩa, hay không có ý nghĩa. Bốn ô theo đó, hai đúng và hai sai. @fig:f4-10-truth-decision gọi tên từng ô.

::: figure fig:f4-10-truth-decision {fig=f4-10-truth-decision width=0.9 alt="Một bảng hai nhân hai. Hai cột là sự thật không thấy được: không có hiệu ứng thật bên trái, một hiệu ứng thật bên phải. Hai hàng là quyết định của bạn từ giá trị p: gọi là có ý nghĩa ở hàng trên, gọi là không có ý nghĩa ở hàng dưới. Ô trên bên trái, không có hiệu ứng thật nhưng gọi là có ý nghĩa, được tô bóng và mang nhãn sai lầm loại một, một báo động giả. Ô dưới bên phải, một hiệu ứng thật nhưng gọi là không có ý nghĩa, được tô bóng và mang nhãn sai lầm loại hai, một hiệu ứng bị bỏ sót. Ô trên bên phải, một hiệu ứng thật gọi là có ý nghĩa, đọc đúng, một phát trúng. Ô dưới bên trái, không có hiệu ứng gọi là không có ý nghĩa, đọc đúng. Một ghi chú dưới bảng đọc một vạch chặt hơn cắt bớt báo động giả nhưng bỏ sót nhiều hiệu ứng thật hơn."}
Sự thật đặt cạnh quyết định của bạn. Hai ô tô bóng là hai sai lầm: một báo động giả khi bạn gọi một phép điều trị đã chết là có ý nghĩa, và một hiệu ứng bị bỏ sót khi bạn gọi một phép điều trị còn sống là không có ý nghĩa. Một vạch chặt hơn làm báo động giả hiếm hơn và hiệu ứng bị bỏ sót thường hơn; một vạch lỏng hơn làm điều ngược lại.
:::

Báo động giả có một cái tên và một mức trần đã biết.

::: definition def:f4-10-type-i-error (Sai lầm loại I)
**Sai lầm loại I** là một báo động giả: bạn gọi một kết quả là có ý nghĩa khi phép điều trị chẳng làm gì. Mức ý nghĩa $\alpha$ bạn đã chọn là mức trần cho tỉ lệ của nó. Với $\alpha = 0.05$, nếu phép điều trị chẳng làm gì, nhiều nhất khoảng 1 phép thử trên 20 sẽ vượt vạch do ngẫu nhiên và gây một báo động giả. Mức vừa là vạch bạn vẽ vừa là tỉ lệ cao nhất của sai lầm này mà bạn chấp nhận.
:::

Với phép thử hoán vị ở Chương 9 bạn có thể chứng minh rằng cái vạch giữ được lời hứa. Chứng minh không cần dữ liệu có hình dạng mang tên nào. Nó chỉ cần các nhãn là tùy ý khi phép điều trị chẳng làm gì.

::: proposition prop:f4-10-false-alarms (Báo động giả của một phép thử hoán vị)
Cho phép điều trị chẳng làm gì, nên một lần xáo các nhãn không đổi xác suất của các phép đo. Tính giá trị p hoán vị từ mọi lần xáo, và gọi một kết quả là có ý nghĩa khi giá trị p của nó nhiều nhất bằng $\alpha$. Khi đó xác suất của một báo động giả nhiều nhất bằng $\alpha$.
:::

::: proof
Giữ cố định các phép đo gộp và gọi $N$ là số lần xáo. Cho mỗi lần xáo một hạng: số lần xáo có thống kê ít nhất lớn bằng thống kê của nó. Giá trị p của một lần xáo là hạng của nó chia cho $N$. Hãy nhìn các lần xáo có hạng nhiều nhất bằng $\alpha N$, và lấy trong đó một lần có thống kê nhỏ nhất. Hạng của nó đếm tất cả các lần ấy, kể cả các lần bằng nhau, nên có nhiều nhất $\alpha N$ lần như thế. Vậy nhiều nhất một tỉ lệ $\alpha$ của các lần xáo rơi vào phía có ý nghĩa của vạch. Phép điều trị chẳng làm gì, nên kết quả thật của bạn có khả năng là lần xáo này ngang với lần xáo khác. Vậy xác suất để nó ở phía ấy nhiều nhất bằng $\alpha$, dù các phép đo gộp là gì.
:::

::: lean prop:f4-10-false-alarms
:::

Cụm từ "nhiều nhất" quan trọng trong một nghiên cứu nhỏ. Ba rễ so với ba rễ cho 20 lần chia, nên một giá trị p hai phía ở đó không thể xuống dưới 2 trên 20, tức 0,10. Ở vạch 0,05 phép thử ấy không gây báo động giả nào, nhưng nó cũng không thể tìm ra hiệu ứng nào.

Hiệu ứng bị bỏ sót cũng có một cái tên, và một tỉ lệ bạn có thể uốn chứ không đọc thẳng khỏi một con số duy nhất.

::: definition def:f4-10-type-ii-error (Sai lầm loại II)
**Sai lầm loại II** là một hiệu ứng bị bỏ sót: bạn gọi một kết quả là không có ý nghĩa khi phép điều trị thật sự có tác dụng. Tỉ lệ của nó tùy hiệu ứng thật lớn đến đâu, các phép đo biến thiên bao nhiêu, và bạn đã đo bao nhiêu đơn vị. Cơ hội bắt được một hiệu ứng thật thay vì bỏ sót nó, điều ngược với một sai lầm loại II, được gọi là lực của phép thử. Một nghiên cứu nhỏ về một hiệu ứng nhỏ có lực thấp và bỏ sót các hiệu ứng thật thường xuyên.
:::

Hai tỉ lệ kéo nhau qua cái vạch. Dời vạch chặt hơn, tới $\alpha = 0.01$, và báo động giả hiếm hơn, bởi ngẫu nhiên vượt cái vạch chặt hơn ít lần hơn. Nhưng cùng cái vạch chặt hơn ấy cũng khó cho một hiệu ứng thật vượt qua, nên hiệu ứng bị bỏ sót thường hơn và lực giảm. Dời vạch lỏng hơn và cuộc đánh đổi chạy theo chiều ngược lại. Bạn không thể làm cả hai sai lầm đều hiếm bằng cách dời vạch; bạn chỉ có thể chuyển trọng lượng từ cái này sang cái kia. Cách trung thực duy nhất để cắt cả hai cùng lúc là thu thêm dữ liệu, điều làm sắc cả phép thử và đẩy các hiệu ứng thật ra khỏi vạch mà không nâng tỉ lệ báo động giả.

::: example ex:f4-10-which-mistake (Sai lầm nào tốn kém hơn?)
Một màn sàng thử một nghìn hợp chất để tìm vài cái làm chậm một tế bào ung thư, và mỗi phát trúng sẽ đi tiếp tới một phép thử thứ hai khó hơn. Ở đây một báo động giả rẻ, bởi phép thử thứ hai sẽ bỏ nó, nhưng một hiệu ứng bị bỏ sót đắt, bởi một loại thuốc thật bị vứt đi bây giờ thì mất luôn. Nên bạn đặt một vạch lỏng để giữ lực cao và để vài báo động giả lọt qua. Giờ hãy hình dung thử nghiệm cuối trước khi một loại thuốc tới tay bệnh nhân. Một báo động giả ở đây đưa một loại thuốc vô dụng vào dùng, điều này đắt, nên bạn đặt một vạch chặt và chấp nhận rằng một hiệu ứng thật yếu có thể bị bỏ sót. Cùng một phép thử, hai vạch ngược nhau, bởi giá phải trả của hai sai lầm đã tráo chỗ.
:::

Đây là lí do một báo cáo cho nhiều hơn một giá trị p duy nhất. Một kết quả không có ý nghĩa không nói rằng phép điều trị chẳng làm gì; nó có thể nói rằng nghiên cứu quá nhỏ để bắt một hiệu ứng thật, một hiệu ứng bị bỏ sót chứ không phải một ô trống thật. Để phân biệt hai cái bạn nhìn cỡ hiệu ứng và khoảng của nó. Một khoảng hẹp quanh một hiệu ứng nhỏ nói rằng phép điều trị làm được ít. Một khoảng rộng chạy từ một hiệu ứng lớn xuống tới số không nói rằng nghiên cứu không thể phân định, và cách đọc đúng là chưa chứng minh được theo bên nào, không phải chứng minh là không có. Chương 15 quay lại điều này khi nó hỏi bạn cần bao nhiêu đơn vị để cho một phép thử đủ lực.

::: check chk:f4-10-name-mistakes
Một phép thử gọi một kết quả là có ý nghĩa. Hai trạng thái của thế giới có thể nằm sau lời gọi đó: hãy gọi tên cái làm cho lời gọi đúng và cái làm cho nó là một sai lầm loại I. Rồi làm tương tự cho một kết quả gọi là không có ý nghĩa.
:::

::: check chk:f4-10-tighten
Một phòng thí nghiệm dời vạch của nó từ $\alpha = 0.05$ sang $\alpha = 0.01$. Hãy nói điều gì xảy ra với tỉ lệ báo động giả và với tỉ lệ hiệu ứng bị bỏ sót, và gọi tên một thay đổi duy nhất sẽ hạ cả hai cùng lúc.
:::
