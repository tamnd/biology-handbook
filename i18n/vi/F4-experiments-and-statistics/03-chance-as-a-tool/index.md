---
title: Ngẫu nhiên như một công cụ
source: content/F4-experiments-and-statistics/03-chance-as-a-tool/index.md
source_hash: 543c43e7
translator: agent:f4-ch03
reviewed_by: ""
---

::: figure fig:f4-03-opening-plate {fig=f4-03-opening-plate width=1 alt="Một khay mười hai chậu cây con, tất cả giống nhau, đặt trên một bàn. Một bàn tay cầm một đồng xu phía trên khay. Phía trên bàn tay một ghi chú ghi ngửa, chậu được cho ăn, sấp, chậu không được cho ăn. Sáu chậu đã mang một cái thìa nhỏ để đánh dấu rằng chúng được cho ăn, và sáu chậu mang một cái thìa gạch chéo để đánh dấu rằng chúng không được, và các chậu được ăn và không được ăn nằm theo không trật tự nào khắp khay. Một chú thích bên lề ghi ngẫu nhiên quyết định mỗi chậu, nên không trật tự nào trong khay trùng với thức ăn. Ý của bức tranh là người làm vườn không chọn chậu nào được cho ăn, đồng xu chọn, và điều đó giữ cho bất kì khác biệt không thấy nào khắp khay khỏi đi cùng với phép xử lí."}
Ngẫu nhiên quyết định chậu nào được cho ăn. Người làm vườn tung một đồng xu cho mỗi chậu, nên các chậu được ăn và không được ăn rơi theo không trật tự nào khắp khay. Không trật tự nào mà người làm vườn không thấy được, sự ấm gần cửa sổ, một luồng gió lùa ở một đầu, có thể trùng với thức ăn, vì không có gì người làm vườn chọn đã quyết định sự chia tách.
:::

Trong hai chương trước bạn giữ mọi thứ như nhau trừ đúng một thứ đang hỏi, và bạn dựng một nhóm đối chứng để cho thấy điều gì xảy ra khi không có phép xử lí. Điều đó có tác dụng với các khác biệt bạn gọi tên được. Bạn có thể đặt cả hai khay trong cùng ánh sáng, cho chúng cùng lượng nước, và chọn cây con cùng tuổi. Nhưng những sinh vật sống trong hai nhóm của bạn khác nhau theo những cách bạn không thể gọi tên hay thậm chí không thấy. Một hạt mang nhiều thức ăn dự trữ hơn một chút. Một con nòng nọc khoẻ hơn đồng loại một chút. Bạn không thể liệt kê các khác biệt này, nên bạn không thể giữ chúng như nhau bằng tay.

Chương này nói về công cụ đối phó với các khác biệt bạn không thấy được. Công cụ đó là ngẫu nhiên. Nếu bạn để một đồng xu, chứ không phải bàn tay bạn, quyết định cây con nào vào nhóm xử lí và cây nào vào nhóm đối chứng, thì các khác biệt không thấy rải đều khắp hai nhóm, trên trung bình, và không trật tự ẩn nào có thể trùng với phép xử lí. Ngẫu nhiên ở đây không phải là biện pháp cuối cùng. Nó là phương pháp duy nhất phòng được các nguyên nhân bạn không nghĩ tới, mà đó lại là những nguyên nhân dễ đánh lừa bạn nhất.

Chương thêm hai công cụ nữa làm việc cùng ngẫu nhiên. Chia khối gom các đơn vị giống nhau, cùng một kệ, cùng một ngày, cùng một lứa, và để ngẫu nhiên chia mỗi nhóm riêng, nên một nhiễu đã biết được giữ như nhau mà ngẫu nhiên vẫn phòng phần còn lại. Đo mù giữ cho người đọc kết quả khỏi biết mỗi đơn vị thuộc nhóm nào, nên một hi vọng vào phép xử lí không len vào phép đọc. Ronald Fisher đặt ngẫu nhiên làm trái tim của phép thử công bằng, và nghề đã xây trên đó từ đấy [@fisher1935].

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao bạn để ngẫu nhiên, chứ không phải lựa chọn của bạn, quyết định đơn vị nào nhận phép xử lí, và điều đó phòng những khác biệt không thấy nào;
- phân ngẫu nhiên một phép phân bổ trong thực hành, với số ngẫu nhiên hay rút thăm, và kiểm rằng kết quả không mang trật tự nào;
- gom các đơn vị giống nhau thành khối và phân ngẫu nhiên trong mỗi khối, để giữ một nhiễu đã biết như nhau trong khi ngẫu nhiên phòng phần còn lại;
- nói đo mù là gì, và phân biệt mù đơn với mù đôi;
- nêu điều phân bổ ngẫu nhiên hứa và không hứa cho bất kì một thí nghiệm nào.

## Bạn đã sẵn sàng chưa?

Trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, đọc lại chỗ nêu sau câu hỏi. Các đáp án ở đầu phần lời giải.

::: check chk:f4-03-ready
1. Một phép thử công bằng là gì, và một thứ nào khác nhau giữa các nhóm của nó? (Chương 1.)
2. Một nhóm đối chứng là gì, và nó cho thấy điều gì? (Chương 2.)
3. Một người làm vườn đặt sáu cây con đầu tiên vớ được vào nhóm cho ăn và phần còn lại vào nhóm đối chứng. Hãy nêu một cách sáu cây đầu có thể khác với phần còn lại. (Chương 1.)
4. Nói một kết quả có thể đến từ riêng ngẫu nhiên nghĩa là gì? (Khoa học phổ thông.)
5. Bạn tung một đồng xu công bằng. Cơ hội của một mặt ngửa là bao nhiêu, và đồng xu có nhớ lần tung trước không? (Toán phổ thông.)
:::

## Bản đồ của chương

Đường qua chương ở @fig:f4-03-chapter-map. Chặng đầu cho thấy các khác biệt bạn không thể giữ như nhau bằng tay. Hai chặng sau đưa ngẫu nhiên vào và cho thấy cách dùng nó. Hai chặng cuối thêm chia khối và đo mù, hai công cụ làm việc bên cạnh ngẫu nhiên.

::: figure fig:f4-03-chapter-map {fig=f4-03-chapter-map width=0.9 alt="Một đường có năm chặng, từ trái sang phải, mỗi chặng có một số và một biểu tượng nhỏ. Một, khác biệt không thấy, hai cây con cao thấp hơi khác nhau với một dấu hỏi. Hai, để ngẫu nhiên quyết định, một đồng xu. Ba, cách phân ngẫu nhiên, một danh sách ngắn các số. Bốn, gom thành khối, một lưới bốn ô nhỏ. Năm, đo mù, một con mắt có một thanh ngang qua. Chặng đầu cho thấy các khác biệt bạn không gọi tên được, hai chặng sau đưa ngẫu nhiên vào, và hai chặng cuối thêm các công cụ làm việc với ngẫu nhiên."}
Năm chặng, theo thứ tự bạn gặp chúng. Bạn gặp các khác biệt bạn không gọi tên được ở @sec:the-unseen-difference, để ngẫu nhiên quyết định sự chia tách ở @sec:let-chance-decide, học phân ngẫu nhiên trong thực hành ở @sec:how-to-randomise, gom các đơn vị giống nhau thành khối ở @sec:grouping-into-blocks, và giữ phép đọc trung thực bằng đo mù ở @sec:blind-measurement.
:::

## Dự đoán

Viết đáp án của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai thì có ích: bạn sẽ biết đúng lúc bạn đổi ý.

1. Bạn có mười hai cây con và muốn sáu cây ở nhóm cho ăn và sáu cây ở nhóm đối chứng. Bạn quyết định đặt sáu cây cao nhất vào nhóm đối chứng, để nhóm cho ăn phải đuổi theo. Đây có phải một cách chia công bằng không? Viết có hay không, và một lí do.
2. Một y tá đo huyết áp của bệnh nhân, và biết bệnh nhân nào được thuốc mới và bệnh nhân nào được viên giả. Sự biết đó có thể đổi các con số cô viết xuống không, kể cả khi cô định làm công bằng? Viết có hay không, và nói bằng cách nào.

@sec:let-chance-decide trả lời câu hỏi đầu, và @sec:blind-measurement trả lời câu hỏi thứ hai.
