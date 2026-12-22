---
title: Vào và ra
source: content/C1-cell-biology/06-in-and-out/index.md
source_hash: 10ecf793
translator: agent:vi-c1-06
reviewed_by: ""
---

::: figure fig:c1-06-opening-plate {fig=c1-06-opening-plate width=1 alt="Hai bát dưa chuột đã thái nằm cạnh nhau. Bát bên trái vừa thái, còn khô và các lát dưa cứng. Bát bên phải, một giờ sau khi cho vào một thìa muối, đang ngập trong vũng nước, các lát dưa mềm nhũn và mỏng hơn. Một mũi tên đi từ một lát dưa đến vũng nước, ghi: nước ra ngoài."}
Hai bát cùng một quả dưa chuột. Bát bên trái vừa được thái. Bát bên phải thì một giờ trước có người rắc vào một thìa muối. Muối không hề đi vào các lát dưa, thế mà giờ bát đã ướt. Nước đã đi ra từ các tế bào.
:::

Thái một quả dưa chuột, xếp các lát vào bát, rồi rắc muối lên. Quay lại sau một giờ. Trong bát có một vũng nước, và các lát dưa mềm nhũn. Nước ở đâu ra? Không phải từ muối, vì muối vốn khô. Nước đi ra từ các tế bào của quả dưa, qua màng của chúng, bị muối nằm bên ngoài kéo ra.

Đây cũng chính là động tác muối chua một loại rau, làm một con sên teo lại khi gặp muối, và là điều mà một bình dịch truyền trong bệnh viện phải làm cho đúng, nếu không có thể gây chết người. Trong mỗi trường hợp, nhân vật chính là nước, còn sân khấu là lớp màng mỏng bao quanh mọi tế bào. Màng cho nước đi qua nhưng giữ muối lại, nên khi một bên có nhiều muối hơn, nước sẽ đi sang bên đó cho tới khi hai bên kéo ngang nhau. Tế bào không có tiếng nói gì ở đây. Vật lí mới là thứ làm nước di chuyển.

Màng không chỉ là một bức tường chắn nước. Nó là đường biên của tế bào, và như mọi đường biên, nó có cổng. Một số thứ đi qua tự do, một số đi qua một protein mở ra lối đi, và một số bị cưỡng bức đưa qua, ngược dốc, phải trả bằng nhiên liệu. Trong chương này bạn sẽ tìm ra thứ gì tự mình đi qua được và thứ gì không, vì sao nước đi về phía muối, nước muối làm gì với một hồng cầu và một tế bào thực vật, và vì sao tế bào tiêu gần một phần ba năng lượng của mình để chạy một cái bơm giữ sodium ở ngoài và potassium ở trong.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao muối rút nước ra khỏi tế bào, và kể tên những thứ tự mình đi qua màng được và những thứ không;
- viết được dòng chất qua màng bằng độ thấm nhân với chênh lệch nồng độ, và biết dùng nó;
- giải thích thẩm thấu là sự khuếch tán của nước, và tính được áp suất thẩm thấu bằng định luật van't Hoff;
- dự đoán điều gì xảy ra với một tế bào động vật và một tế bào thực vật khi ở trong nước mặn hơn hay nhạt hơn tế bào, và kể tên ba trường hợp của tính trương;
- phân biệt một kênh, một protein mang và một cái bơm dựa vào cách làm việc và tốc độ của mỗi loại;
- theo dõi được chu trình của bơm sodium-potassium, và dùng số liệu thực cho tốc độ và số ion mà nó chuyển;
- tự mình đo thẩm thấu bằng các thanh khoai tây, và nêu kết quả kèm theo sai số của nó.

## Bạn đã sẵn sàng chưa?

Hãy trả lời bốn câu này trước. Nếu không nghĩ ra câu trả lời, hãy đọc lại chỗ được nêu sau câu hỏi. Đáp án nằm ở đầu phần lời giải.

::: check chk:c1-06-ready
1. Một giọt mực rơi vào nước lặng, và sau một giờ cả cốc nước ngả màu. Cái gì đã làm mực di chuyển, và từ đâu đến đâu? (Chương 2 của tập này, và Tập S17.)
2. Màng của một tế bào được làm bằng gì, và vì sao phần bên trong của nó đẩy nước ra? (Chương 5 của tập này.)
3. Mol là gì, và nói một dung dịch có nồng độ \qty{0.1}{mol/L} nghĩa là sao? (Hoá học phổ thông.)
4. Một phân tử khí đi hết \qty{10}{\micro m} trong một phần trăm giây. Nó cần khoảng bao lâu để đi hết \qty{100}{\micro m}, xa gấp mười lần? (Chương 2 của tập này.)
:::

## Bản đồ của chương

Đường đi qua chương nằm trong @fig:c1-06-chapter-map. Nó bắt đầu từ món rau trộn ướt, tách câu hỏi thành "cái gì tự mình đi qua" và "cái gì cần giúp đỡ", và kết thúc ở cái bơm duy nhất trả giá cho các gradient ion của tế bào. Hãy bắt đầu bài thực hành khoai tây sớm: nó cần vài giờ để các thanh khoai ngâm trong cốc.

::: figure fig:c1-06-chapter-map {fig=c1-06-chapter-map width=0.9 alt="Một con đường có các điểm dừng. Món rau trộn ướt dẫn tới phần đi qua màng, phần này tách thành thẩm thấu và tính trương ở một nhánh và kênh, protein mang và bơm ở nhánh kia. Hai nhánh gặp nhau ở bơm sodium-potassium. Bài thực hành treo ở phía dưới. Các mũi tên chạy từ cái bơm ngược về thẩm thấu và tính trương."}
Từ món rau trộn ướt có hai câu hỏi đi ra: nước di chuyển theo chiều nào, và mọi thứ khác đi qua bằng cách nào? Bơm sodium-potassium trả lời vì sao ngay từ đầu tế bào không ở trạng thái cân bằng với môi trường quanh nó.
:::

## Hãy dự đoán

Hãy viết câu trả lời cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ lại tờ giấy đó. Một phỏng đoán sai cũng có ích: bạn sẽ biết đúng lúc mình đổi ý.

1. Bạn thả một hồng cầu vào nước tinh khiết và một hồng cầu vào nước mặn. Hãy vẽ mỗi tế bào sau vài phút. Tế bào nào phồng lên, tế bào nào co lại, và có tế bào nào vỡ không?
2. Một tế bào thực vật và một tế bào động vật, cùng kích thước, cùng được cho vào một loại nước tinh khiết. Tế bào động vật vỡ. Tế bào thực vật có vỡ không? Nếu không, cái gì giữ nó lại?

@sec:tonicity trả lời cả hai, và bài thực hành cho bạn tự mình quan sát tế bào thực vật.
