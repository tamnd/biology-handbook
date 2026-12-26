---
title: Nó không là gì
source: content/F4-experiments-and-statistics/10-the-p-value/02-what-it-is-not.md
source_hash: 291ec6f0
translator: agent:f4-ch10
reviewed_by: ""
---

Một giá trị p bằng 0,03 bị đọc to theo bốn cách sai mỗi ngày. Người ta nói nó nghĩa là thuốc có 97 phần trăm cơ hội có tác dụng. Người ta nói có 3 phần trăm cơ hội kết quả là may rủi. Người ta nói hiệu ứng lớn, hoặc nhỏ, vì con số thấp. Người ta nói kết quả đã ngã ngũ, vì nó đã vượt vạch. Mỗi cách đọc biến giá trị p thành câu trả lời cho một câu hỏi chưa bao giờ được đặt ra cho nó. Phần này lần lượt xử lí bốn cái, bởi một con số bạn đọc sai còn tệ hơn không có con số.

Gốc của hai lỗi đầu là một phép tráo. Giá trị p là xác suất của dữ liệu của bạn, với điều kiện phép điều trị không làm gì. Người ta đọc nó như xác suất phép điều trị không làm gì, với điều kiện dữ liệu của bạn. Hai xác suất này không như nhau, và chúng có thể cách nhau xa. Tráo hai vế của một xác suất có điều kiện là một lỗi logic đơn thuần, và nó có một ví dụ đơn thuần.

Hãy nghĩ về một phép thử cho một bệnh hiếm dương tính ở 99 trong mỗi 100 người có bệnh. Xác suất một phép thử dương tính, với điều kiện có bệnh, là 0,99. Không suy ra được rằng một người có phép thử dương tính có 0,99 cơ hội mắc bệnh. Nếu bệnh hiếm, hầu hết các kết quả dương tính đến từ nhiều người khỏe mạnh, và cơ hội mắc bệnh với điều kiện dương tính có thể thấp. Hai xác suất đọc theo hai chiều ngược nhau. Giá trị p là loại thứ nhất, xác suất của kết quả với điều kiện không có hiệu ứng. Điều người ta muốn là loại thứ hai, xác suất không có hiệu ứng với điều kiện kết quả, và giá trị p không phải là nó [@cohen1994].

::: pitfall pit:f4-10-not-prob-null
Một giá trị p bằng 0,03 không phải xác suất phép điều trị không làm gì. Nó là xác suất của một kết quả cực đoan ít nhất bằng cái này nếu phép điều trị không làm gì. Để biến cái thứ nhất thành cái thứ hai bạn sẽ cần biết thuốc có khả năng có tác dụng đến đâu trước khi bạn chạy phép thử, và giá trị p không giữ điều gì như thế. @sec:the-base-rate cho thấy mảnh còn thiếu ấy làm gì.
:::

Lỗi thứ hai, rằng giá trị p là cơ hội kết quả của bạn là may rủi, là cùng phép tráo ấy mặc áo khác. Giá trị p đã giả định kết quả là may rủi rồi, theo nghĩa nó giả định không có hiệu ứng thật và hỏi dữ liệu khi đó sẽ hành xử thế nào. Nó không thể đồng thời là xác suất của giả định ấy. Một giá trị p nhỏ nói dữ liệu sẽ là một kiểu may rủi ít gặp nếu không có hiệu ứng. Nó không nói khả năng là bao nhiêu rằng may rủi, chứ không phải một hiệu ứng thật, đã tạo ra chúng.

::: pitfall pit:f4-10-not-chance
Một giá trị p không phải xác suất kết quả của bạn được tạo ra bởi ngẫu nhiên. Phép tính bắt đầu bằng việc giả sử rằng ngẫu nhiên, không có hiệu ứng thật, là cái bạn có, rồi đo dữ liệu kì lạ đến đâu dưới giả sử ấy. Một xác suất tính bên trong một giả định không thể đo tính đúng của chính giả định ấy.
:::

Lỗi thứ ba coi giá trị p như một thước đo cỡ. Nó không phải. Giá trị p trộn hai thứ mà bạn nên giữ tách rời: hiệu ứng lớn bao nhiêu, và bạn có bao nhiêu dữ liệu. Một hiệu ứng nhỏ xíu chẳng quan trọng vẫn có thể cho một giá trị p nhỏ nếu mẫu đủ lớn, bởi một mẫu lớn ghim được cả một khoảng cách nhỏ đủ chặt để loại trừ số không. Một hiệu ứng lớn và quan trọng vẫn có thể cho một giá trị p lớn nếu mẫu nhỏ, bởi vài phép đo không thể loại trừ số không dù khoảng cách ra sao. Vậy giá trị p trả lời dữ liệu loại trừ không-hiệu-ứng tốt đến đâu, chứ không phải hiệu ứng lớn bao nhiêu. Đó là hai câu hỏi, và bạn cần cả hai.

::: example ex:f4-10-size-vs-p (Một giá trị p nhỏ và một hiệu ứng nhỏ)
Một thử nghiệm một loại thuốc huyết áp trên 20.000 người tìm thấy một mức giảm trung bình 0,3 milimét thủy ngân, với một giá trị p dưới 0,001. Giá trị p nhỏ xíu, nên dữ liệu loại trừ một mức giảm bằng không một cách dễ dàng. Hiệu ứng cũng nhỏ xíu: một mức giảm 0,3 quá nhỏ để quan trọng với bất kì bệnh nhân nào. Một thử nghiệm thứ hai, trên 20 người, tìm thấy một mức giảm trung bình 9 milimét thủy ngân với một giá trị p bằng 0,2. Ở đây hiệu ứng có thể quan trọng, nhưng mẫu nhỏ không thể loại trừ số không, nên giá trị p lớn. Đọc hai con số cùng nhau và bạn học được rằng hiệu ứng thứ nhất là thật nhưng tầm thường, và cái thứ hai là hứa hẹn nhưng chưa được chứng minh. Giá trị p tự nó sẽ chỉ bạn đi sai hướng ở cả hai.
:::

Đây là lí do bạn báo cáo cỡ hiệu ứng và khoảng của nó, từ Chương 8, bên cạnh giá trị p, không bao giờ chỉ mình giá trị p. Cỡ nói phép điều trị làm bao nhiêu. Khoảng nói bạn đã ghim nó chặt đến đâu. Giá trị p nói dữ liệu loại trừ không-hiệu-ứng tốt đến đâu. Ba câu hỏi, ba con số.

Lỗi thứ tư là đọc một giá trị p như một phán quyết: dưới vạch, hiệu ứng là thật; trên vạch, chẳng có gì. Phần sau vẽ vạch ấy và trao cho nó công dụng hẹp, đúng đắn của nó. Lúc này, hãy giữ rằng vạch là một quy tắc quyết định bạn chọn, không phải một sự thật dữ liệu mang theo, và rằng một giá trị p bằng 0,049 và một giá trị p bằng 0,051 nói gần như cùng một điều về dữ liệu, dù chúng rơi về phía nào của một vạch.

::: check chk:f4-10-swap
Một tờ báo viết rằng một nghiên cứu với một giá trị p bằng 0,01 cho thấy thuốc có 99 phần trăm cơ hội có tác dụng. Hãy gọi tên phép tráo mà tờ báo đã làm, và nêu trong một câu 0,01 thật sự nghĩa là gì.
:::

::: check chk:f4-10-size
Một nghiên cứu trên 50.000 người tìm thấy rằng một món ăn đi kèm với một mức tăng 0,1 phần trăm của một nguy cơ, với một giá trị p bằng 0,0001. Hãy giải thích làm sao giá trị p có thể nhỏ đến vậy trong khi hiệu ứng lại quá nhỏ để thay đổi chế độ ăn của bất kì ai.
:::
