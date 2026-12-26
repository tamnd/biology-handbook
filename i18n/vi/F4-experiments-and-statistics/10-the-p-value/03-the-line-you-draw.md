---
title: Vạch bạn vẽ
source: content/F4-experiments-and-statistics/10-the-p-value/03-the-line-you-draw.md
source_hash: 4181c78f
translator: agent:f4-ch10
reviewed_by: ""
---

Giá trị p là một con số trên một thang trượt. Đến một lúc nào đó bạn phải hành động: giữ thuốc hay bỏ thuốc, chạy thử nghiệm lớn hơn hay dừng lại. Một quyết định cần một vạch. Bạn chọn một giá trị p đủ nhỏ để bạn sẵn lòng gọi kết quả là đáng ngạc nhiên, và bạn đồng ý từ trước coi một kết quả dưới vạch ấy là một tín hiệu và một kết quả trên nó là không có gì. Vạch ấy là mức ý nghĩa, và nó mang một chữ cái, chữ Hy Lạp alpha.

::: definition def:f4-10-significance-level (Mức ý nghĩa)
**Mức ý nghĩa**, viết $\alpha$, là một vạch bạn vẽ trước khi nhìn dữ liệu: giá trị p lớn nhất bạn sẽ coi là đáng ngạc nhiên. Một kết quả được gọi là có ý nghĩa thống kê khi giá trị p của nó bằng hoặc dưới vạch, $p \le \alpha$. Mức được dùng rộng nhất là $\alpha = 0.05$, gọi một kết quả là có ý nghĩa khi ngẫu nhiên không có hiệu ứng thật sẽ vươn xa bằng dữ liệu trong nhiều nhất 1 lần thử trên 20. Mức là một lựa chọn, không phải một sự thật của dữ liệu, và bạn nên đặt nó cho hợp với giá phải trả cho một tín hiệu giả trong công việc trước mắt.
:::

Từ có ý nghĩa là từ bị đọc sai nhiều nhất trong thống kê, bởi từ tiếng Việt thường ngày và từ kĩ thuật kéo nhau ra hai hướng. Trong lời thường ngày, có ý nghĩa nghĩa là lớn, hoặc quan trọng, hoặc đáng chú ý. Trong thống kê nó nghĩa đúng một điều hẹp: giá trị p đã rơi bằng hoặc dưới vạch bạn chọn. Một kết quả có ý nghĩa có thể nhỏ xíu, như thử nghiệm huyết áp của @sec:what-it-is-not đã cho thấy. Một kết quả có ý nghĩa không phải đã được chứng minh, không phải chắc chắn, và không quan trọng chỉ bởi cái sự thật rằng nó có ý nghĩa. Nó nghĩa là dữ liệu khớp kém đủ mức với không-hiệu-ứng để vượt một vạch bạn vẽ. Không gì hơn thế cưỡi trên từ ấy.

::: pitfall pit:f4-10-significant-word
Có ý nghĩa thống kê không nghĩa là lớn, quan trọng hay chắc chắn. Nó nghĩa là giá trị p đã rơi bằng hoặc dưới mức đã chọn. Một hiệu ứng có ý nghĩa có thể quá nhỏ để quan trọng, và một hiệu ứng thật có thể không đạt mức ý nghĩa trong một nghiên cứu nhỏ. Hãy đọc có ý nghĩa là đã vượt vạch, rồi đi xem cỡ hiệu ứng và khoảng của nó để biết liệu nó có quan trọng hay không.
:::

Mức phải được đặt trước khi bạn nhìn dữ liệu, và đây là phần người ta bỏ qua. Nếu bạn chạy phép thử, thấy một giá trị p bằng 0,06, rồi mới quyết định rằng 0,1 cũng là một vạch tốt chứ sao, thì bạn đã không chọn một mức: bạn đã chọn một kết quả. Toàn bộ sự bảo vệ mà vạch cho bạn đến từ việc cố định nó từ trước, để dữ liệu không thể dụ bạn vào vạch hợp với chúng. Đây là lí do một nghiên cứu viết mức và kế hoạch của nó ra giấy trước khi thu dữ liệu, thói quen của báo cáo trung thực ở Chương 16. Một vạch dời đi để bắt cái kết quả nó đáng ra phải phán xét thì chẳng còn là vạch.

::: example ex:f4-10-set-first (Vì sao vạch phải có trước)
Một phòng thí nghiệm thử mười hai loại thuốc chống một bệnh và đặt $\alpha = 0.05$ từ trước. Một loại ra $p = 0.03$ và những loại còn lại trên 0,2. Vì mức đã cố định trước, cái kết quả duy nhất dưới nó là một tín hiệu công bằng để theo dõi tiếp, đọc cùng với số thuốc đã được thử. Giờ hãy hình dung một phòng thí nghiệm thứ hai chạy cùng mười hai loại, thấy giá trị p thấp nhất là 0,06, rồi mới tuyên bố rằng sẽ tính bất cứ cái gì dưới 0,1 là có ý nghĩa. Nó đã để dữ liệu đặt vạch. Cái kết quả có ý nghĩa duy nhất của nó không mang chút bảo vệ nào mà một mức cố định từ trước sẽ cho, bởi mức đã bị uốn cho hợp với con số nó đáng ra phải kiểm tra.
:::

Vì sao là 0,05, mà không phải một vạch khác? Câu trả lời trung thực là nó là một quy ước, không phải một định luật của tự nhiên. Ronald Fisher, người làm nhiều hơn ai hết để truyền bá giá trị p, đề nghị một trên hai mươi như một vạch tiện tay và nói ngay trong cùng hơi thở rằng người làm việc nên chọn một mức cho hợp với trường hợp [@fisher1925; @fisher1935]. Không gì trong toán học khiến 0,05 đặc biệt. Một kết quả ở 0,04 và một kết quả ở 0,06 khác nhau rất ít về điều chúng nói về dữ liệu, thế mà vạch tách chúng thành có ý nghĩa và không. Coi 0,05 như một bức tường, với sự thật ở một bên và chẳng có gì ở bên kia, là một lạm dụng mà ngành vẫn đang cố gỡ, và @sec:the-base-rate cho thấy vì sao bức tường ấy đánh lừa.

Mức nên hợp với mức độ được mất. Khi một tín hiệu giả rẻ, như trong một màn sàng lọc sớm nhiều loại thuốc nơi một phép thử thứ hai sẽ bắt các lỗi, một vạch lỏng hơn cho nhiều ứng viên đi tiếp. Khi một tín hiệu giả đắt, như trong một tuyên bố sẽ thay đổi cách người ta được điều trị, một vạch chặt hơn, 0,01 hoặc nhỏ hơn, giữ cổng. Điểm mấu chốt là chọn vạch cho giá phải trả khi sai, và chọn nó trước khi dữ liệu đến.

::: check chk:f4-10-significant-means
Một bài báo tường thuật rằng một chế độ ăn cho một mức giảm cân có ý nghĩa thống kê với $\alpha = 0.05$. Một người đọc kết luận rằng chế độ ăn có tác dụng tốt và mức giảm cân lớn. Hãy gọi tên hai điều người đọc đã đọc vào từ có ý nghĩa mà nó không mang.
:::

::: check chk:f4-10-move-line
Hãy giải thích trong hai hoặc ba câu vì sao quyết định mức ý nghĩa sau khi thấy giá trị p lấy đi sự bảo vệ mà mức được dựng để cho.
:::
