---
title: Đơn vị
source: content/F4-experiments-and-statistics/04-the-unit/index.md
source_hash: c7dbc522
translator: agent:f4-ch04
reviewed_by: ""
---

::: figure fig:f4-04-opening-plate {fig=f4-04-opening-plate width=1 alt="Hai ô cạnh nhau dưới câu hỏi đây là 300 hay 3. Ô bên trái cho thấy ba con chuột, vẽ thành ba hình đơn giản, mỗi con có một trăm chấm nhỏ bên trong cho một trăm tế bào đo từ con đó. Các chấm của con chuột thứ nhất một màu, các chấm của con thứ hai màu khác, và các chấm của con thứ ba màu thứ ba, nên mỗi con chuột và các tế bào của nó chung một màu. Một dấu ngoặc dưới ba con chuột ghi ba con chuột, ba đơn vị. Ô bên phải cho thấy cùng ba trăm chấm ấy đổ ra thành một đám mây, tất cả vẽ một màu nên không còn biết mỗi chấm đến từ con chuột nào. Một dấu ngoặc dưới đám mây ghi ba trăm tế bào, đếm như thể ba trăm đơn vị. Một đường giữa hai ô cảnh báo rằng cách đếm thứ hai coi các tế bào từ cùng một con chuột như thể chúng đứng một mình."}
Ba trăm tế bào đo từ ba con chuột. Bên trái mỗi con chuột giữ màu của nó, nên bạn thấy được rằng một trăm tế bào của một con chuột không phải là ba con chuột riêng. Bên phải các màu bị ném đi và các tế bào đổ vào một đống, đếm thành ba trăm trên quyền riêng của chúng. Chương này nói về cách đếm nào đúng, và cách đếm sai làm gì với sự chắc chắn của bạn.
:::

Một phòng thí nghiệm cho một loại thuốc vào ba con chuột và một giả dược vào ba con nữa. Từ mỗi con chuột nó đo một trăm tế bào, nên bản ghi giữ sáu trăm con số, ba trăm từ bên được cho thuốc và ba trăm từ bên giả dược. Bản báo cáo nói rằng thuốc đã đổi các tế bào, và nó chống đỡ lời tuyên bố bằng một khác biệt sắc đến mức ngẫu nhiên không thể tạo ra, một giá trị p gần bằng không. Công việc trông mạnh. Sáu trăm phép đo là một nghiên cứu lớn.

Nó không lớn. Thuốc được cho sáu con chuột, không phải sáu trăm tế bào. Một con chuột được cho thuốc hay không; một tế bào bên trong một con chuột chẳng có tiếng nói nào. Một trăm tế bào của một con chuột được cho thuốc chung dòng máu của con chuột ấy, chung gen, tuổi, lồng và bàn tay đã cho liều. Chúng không phải một trăm lần thử riêng của thuốc. Chúng là một trăm lần nhìn vào một lần thử. Nghiên cứu có sáu lần thử độc lập của thuốc, ba mỗi bên, và giá trị p sắc kia đến từ việc đếm một trăm lần nhìn vào mỗi con chuột như thể chúng là một trăm con chuột.

Đây là câu hỏi của chương: khi bạn đếm mẫu của mình, thứ bạn đang đếm là cái gì? Thứ bạn cho một xử lí, và có thể tự nó biến thiên, là đơn vị của thí nghiệm. Ở đây nó là con chuột. Đếm chuột thì bạn có một nghiên cứu nhỏ và trung thực. Đếm tế bào thì bạn có một nghiên cứu lớn vốn chỉ là ảo ảnh, vì phần lớn kích cỡ của nó là cùng vài con vật nhìn đi nhìn lại. Lỗi đếm lần nhìn thay cho đơn vị thường gặp đến mức một khảo sát tìm thấy nó ở gần một nửa một mẫu các nghiên cứu đã công bố [@lazic2018]. Chương này cho bạn thấy cách nhận ra đơn vị, cách phân biệt một lần lặp thật với một lần nhìn lại, và cách đếm và phân tích để sự chắc chắn của bạn là thật.

## Mục tiêu

Sau chương này bạn có thể:

- gọi tên đơn vị thí nghiệm của một nghiên cứu, thứ được cho một xử lí mà có thể tự nó biến thiên, và phân biệt nó với thứ bạn đo;
- phân biệt một lần lặp sinh học, một đơn vị độc lập, với một lần lặp kĩ thuật, một lần nhìn lại một đơn vị;
- nói giả lặp là gì, và nhận ra nó trong một thiết kế đếm các lần nhìn lại như những đơn vị độc lập;
- giải thích vì sao đếm sai đơn vị làm co các thanh sai số và giá trị p mà không làm kết quả chắc hơn, dùng ý rằng các lần nhìn vào một đơn vị thì giống nhau;
- phân tích một nghiên cứu lồng nhau theo cách đúng, bằng cách làm một con số cho mỗi đơn vị trước rồi mới so sánh các đơn vị.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời chưa đến, hãy đọc lại chỗ được nêu tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:f4-04-ready
1. Điều gì làm một phép thử công bằng, trong một câu? (Chương 1.)
2. Một nhóm đối chứng là gì, và vì sao một thí nghiệm cần nó? (Chương 2.)
3. Bạn tung một đồng xu công bằng và nó ra mặt ngửa. Lần tung kế có biết lần trước đã làm gì không? Gọi hai phép đo là độc lập nghĩa là gì? (Toán phổ thông.)
4. Trung bình của năm con số là tổng của chúng chia cho năm. Nếu bạn đo một cây năm lần, trung bình của năm số đọc ấy nói cho bạn về cái gì, về một cây hay về cây nói chung? (Toán phổ thông.)
5. Một người nông dân cho một loại thức ăn mới cho bò ở một cánh đồng và thức ăn cũ cho bò ở một cánh đồng khác, rồi cân từng con bò. Người nông dân đã cho thức ăn cho cái gì, một cánh đồng hay một con bò? (Chương 1.)
:::

## Bản đồ của chương

Đường đi qua chương nằm trong @fig:f4-04-chapter-map. Hai điểm dừng đầu dựng ý về đơn vị và hai loại lần lặp. Điểm thứ ba gọi tên lỗi thường gặp, điểm thứ tư cho thấy vì sao nó đánh lừa bạn, và điểm cuối cho thấy cách chữa giản dị.

::: figure fig:f4-04-chapter-map {fig=f4-04-chapter-map width=0.9 alt="Một con đường với năm điểm dừng, từ trái sang phải, mỗi điểm có một con số và một biểu tượng nhỏ. Một, thứ nhận xử lí, một ống tiêm chĩa vào một con chuột đơn. Hai, hai loại lần lặp, một con chuột bên cạnh một chồng tế bào. Ba, lỗi thường gặp, một đám mây chấm bị gạch chéo. Bốn, vì sao nó đánh lừa bạn, một thanh sai số rộng co lại thành một thanh hẹp. Năm, làm cho đúng, ba chấm mỗi chấm thành một chấm. Hai điểm đầu dựng đơn vị và các loại lần lặp, điểm thứ ba gọi tên lỗi, điểm thứ tư cho thấy vì sao nó đánh lừa bạn, và điểm cuối cho thấy cách chữa."}
Năm điểm dừng, theo thứ tự bạn gặp chúng. Bạn tìm đơn vị ở @sec:what-gets-the-treatment, phân biệt hai loại lần lặp ở @sec:biological-and-technical, gặp lỗi thường gặp ở @sec:the-common-fault, thấy vì sao nó đánh lừa bạn ở @sec:why-it-fools-you, và học cách chữa ở @sec:doing-it-right.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ lại tờ giấy. Một phỏng đoán sai cũng có ích: bạn sẽ biết đúng lúc mình đổi ý.

1. Một nhóm thử một loại thuốc trên ba con chuột và đo một trăm tế bào từ mỗi con. Một nhóm thứ hai thử cùng loại thuốc trên ba trăm con chuột và đo một tế bào từ mỗi con. Cả hai đều báo cáo ba trăm phép đo tế bào mỗi bên. Nghiên cứu nào cho bạn thêm sự chắc chắn rằng thuốc có tác dụng, và vì sao?
2. Bạn tưới một cây cà chua bằng một loại thức ăn mới và đo chiều cao sáu quả của nó. Một người bạn nói bạn có sáu phép đo của thức ăn. Bạn có đồng ý không? Hãy viết có hoặc không, và nói sáu quả ấy thật ra là sáu của cái gì.

@sec:why-it-fools-you trả lời câu hỏi thứ nhất, và @sec:what-gets-the-treatment trả lời câu hỏi thứ hai.
