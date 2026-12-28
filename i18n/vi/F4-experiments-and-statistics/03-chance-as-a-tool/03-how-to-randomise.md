---
title: Cách phân ngẫu nhiên
source: content/F4-experiments-and-statistics/03-chance-as-a-tool/03-how-to-randomise.md
source_hash: a596d68f
translator: agent:f4-ch03
reviewed_by: ""
---

Phân bổ ngẫu nhiên dễ mô tả và dễ làm hơi sai, nên đây là cách làm nó trong thực hành. Mục đích luôn như nhau: một thiết bị ngẫu nhiên, không phải bàn tay bạn, quyết định mỗi đơn vị đi đâu, và bạn chỉ thi hành điều nó nói.

Thiết bị đơn giản nhất là một đồng xu, khi bạn muốn hai nhóm có cỡ kì vọng như nhau. Tung nó một lần cho mỗi đơn vị: ngửa vào nhóm xử lí, sấp vào nhóm đối chứng. Việc này có tác dụng, nhưng có một cái bẫy. Mười hai lần tung hiếm khi cho bạn sáu ngửa và sáu sấp; bạn có thể được bảy và năm, hay tám và bốn. Nếu bạn cần các nhóm bằng nhau đúng đắn, riêng đồng xu sẽ không hứa được.

Để có các nhóm bằng nhau, dùng một danh sách số ngẫu nhiên. Đánh số các đơn vị của bạn từ 1 đến 12. Rồi lấy một chuỗi chữ số ngẫu nhiên, từ một điện thoại, một bảng tính, hay một bảng in, và đọc chúng như một thứ tự để chia các đơn vị ra. Một cách gọn là cho mỗi đơn vị một số ngẫu nhiên, sắp các đơn vị theo số đó, và gửi nửa đầu vào nhóm xử lí và nửa sau vào nhóm đối chứng. Phép sắp trộn các đơn vị mà không đoái đến đặc điểm nào của chúng, và các nửa ra bằng nhau đúng đắn. @fig:f4-03-randomise cho thấy ba bước đó trên mười hai cây con.

::: figure fig:f4-03-randomise {fig=f4-03-randomise width=0.85 alt="Ba cột cho thấy một danh sách số ngẫu nhiên biến một hàng đơn vị có thứ tự thành một bản kế hoạch được xáo trộn ra sao. Cột trái liệt kê mười hai cây con theo thứ tự, đánh nhãn một đến mười hai, mỗi cây cặp với một số ngẫu nhiên viết bên cạnh. Cột giữa cho thấy cùng mười hai cây con sắp theo số ngẫu nhiên của chúng, nên thứ tự của chúng giờ bị trộn. Cột phải cho thấy danh sách đã sắp bị cắt làm đôi, với sáu cây trên cùng gửi vào nhóm cho ăn và sáu cây dưới cùng gửi vào nhóm đối chứng, và các đơn vị được ăn và không được ăn giờ nằm theo không trật tự nào. Một mũi tên chạy từ trái sang phải qua ba cột, đánh nhãn cho mỗi đơn vị một số ngẫu nhiên, sắp theo nó, rồi cắt làm đôi."}
Một cách gọn để làm hai nhóm bằng nhau bằng ngẫu nhiên. Cho mỗi đơn vị một số ngẫu nhiên, sắp các đơn vị theo số đó, rồi cắt danh sách đã sắp làm đôi. Phép sắp không để ý đến đặc điểm nào của các đơn vị, nên hai nửa khởi đầu giống nhau trên trung bình, và chúng ra bằng nhau đúng đắn về cỡ.
:::

Dù bạn dùng thiết bị nào, viết bản kế hoạch xuống trước khi bắt đầu, rồi theo nó. Nếu bạn tung đồng xu khi đang làm và cho phép mình tung lại khi không ưng kết quả, bạn đã đưa lựa chọn của mình vào lại, và sự chia tách không còn ngẫu nhiên. Quy tắc là cố định thiết bị ngẫu nhiên, đọc ra bản kế hoạch, và xử lí các đơn vị theo thứ tự bản kế hoạch cho, không nghĩ lại.

::: check chk:f4-03-equal-groups
Bạn cần hai nhóm đúng tám cây. Vì sao tung một đồng xu cho mỗi cây không hứa được tám cây mỗi nhóm, và phương pháp sắp theo số ngẫu nhiên chữa điều này ra sao?
:::

Phân ngẫu nhiên cả thứ tự công việc nữa, nơi bạn có thể. Nếu bạn tưới tất cả các chậu cho ăn trước rồi tất cả các chậu đối chứng sau, thì các chậu cho ăn được tưới nước tươi hơn hay sớm hơn một chút, và thời điểm tưới đi cùng phép xử lí. Nếu bạn đo tất cả các cây cho ăn vào buổi sáng và các cây đối chứng vào buổi chiều, thời điểm trong ngày đi cùng phép xử lí. Dùng bản kế hoạch ngẫu nhiên để đặt thứ tự bạn xử lí, tưới và đo các đơn vị, để không bước nào của công việc trùng với các nhóm.

::: example ex:f4-03-spreadsheet (Hai mươi đĩa và một bảng tính)
Một học sinh có hai mươi đĩa tế bào và muốn mười đĩa mỗi nhóm. Cô gõ các số 1 đến 20 xuống một cột của bảng tính, và ở cột kế đặt một số ngẫu nhiên cho mỗi đĩa bằng hàm ngẫu nhiên của bảng. Cô sắp cả hai cột cùng nhau theo số ngẫu nhiên. Mười đĩa đầu trong danh sách đã sắp thành nhóm xử lí và mười đĩa cuối thành nhóm đối chứng. Cô in bản kế hoạch và dán nó lên bàn làm việc, rồi xử lí các đĩa theo thứ tự đã in. Thiết bị ngẫu nhiên chọn sự chia tách và thứ tự, và cô chỉ theo bảng tính.
:::

Với sự chia tách làm bằng ngẫu nhiên và viết xuống, bạn đã đưa các khác biệt không thấy ra khỏi đường, trên trung bình. Hai mục sau thêm hai công cụ ngồi trên phân bổ ngẫu nhiên: chia khối, xử lí một nhiễu bạn gọi tên được, và đo mù, phòng phép đọc ở cuối.

::: check chk:f4-03-order-too
Hãy nêu một lí do để phân ngẫu nhiên thứ tự bạn đo các đơn vị, không chỉ sự chia tách thành các nhóm.
:::
