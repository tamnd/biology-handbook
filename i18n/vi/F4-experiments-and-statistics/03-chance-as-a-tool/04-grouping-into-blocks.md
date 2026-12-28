---
title: Gom thành khối
source: content/F4-experiments-and-statistics/03-chance-as-a-tool/04-grouping-into-blocks.md
source_hash: 5bff7d17
translator: agent:f4-ch03
reviewed_by: ""
---

Ngẫu nhiên rải các khác biệt không thấy đều trên trung bình, nhưng trong bất kì một lần chạy nào nó vẫn có thể chia cho bạn một thế cờ lệch. Với mười hai cây con, một đồng xu có thể đặt phần lớn các cây con từ đầu ấm của bàn vào nhóm cho ăn do xui. Lứa càng lớn, rủi ro này càng nhỏ, thế nhưng khi một nhiễu vừa lớn vừa đã biết, bạn có thể làm tốt hơn là phó cho ngẫu nhiên lo nó. Bạn có thể chia khối.

Một nhiễu bạn gọi tên được là một nguyên nhân bạn biết sẽ lung lay kết quả nhưng không phải phép xử lí: kệ một chậu đứng trên, ngày một lứa chạy, lứa một con chuột ra đời. Chia khối gom các đơn vị cùng chung nhiễu thành các khối, và phân ngẫu nhiên phép xử lí trong mỗi khối riêng. Mỗi kệ, chẳng hạn, giữ một phần bằng nhau các chậu cho ăn và đối chứng, chọn bằng ngẫu nhiên trong kệ đó. Nhiễu giờ được giữ như nhau khắp hai nhóm, vì mỗi khối cho cả hai nhóm cùng một lát của nó, và ngẫu nhiên vẫn phòng phần còn lại. @fig:f4-03-blocks cho thấy bản kế hoạch cho ba cái kệ.

::: definition def:f4-03-blocking (Chia khối)
**Chia khối** gom các đơn vị cùng chung một nhiễu đã biết thành các khối, và phân bổ các phép xử lí ngẫu nhiên trong mỗi khối. Mỗi khối giữ phép xử lí và nhóm đối chứng theo phần bằng nhau, nên nhiễu được giữ như nhau giữa các nhóm, trong khi ngẫu nhiên phòng các khác biệt bạn không gọi tên được.
:::

::: figure fig:f4-03-blocks {fig=f4-03-blocks width=0.85 alt="Một cái bàn với ba kệ, vẽ thành ba hàng xếp chồng. Kệ trên cùng ghi ấm, kệ giữa ghi vừa, và kệ dưới cùng ghi mát, để cho thấy các kệ khác nhau ở một nhiễu đã biết, sự ấm. Mỗi kệ giữ bốn chậu. Trong mỗi kệ, hai chậu mang một cái thìa để đánh dấu phép xử lí cho ăn và hai chậu mang một cái thìa gạch chéo để đánh dấu nhóm đối chứng, và chậu nào trong hai chậu được cho ăn là do ngẫu nhiên quyết định trong kệ đó. Một ghi chú ghi mỗi kệ cho cả hai nhóm phần bằng nhau, nên sự ấm được giữ như nhau, và ngẫu nhiên chia trong mỗi kệ. Bức tranh cho thấy chia khối cân một nhiễu đã biết khắp các nhóm trong khi phân ngẫu nhiên vẫn phòng các khác biệt không thấy."}
Chia khối theo kệ. Ba kệ khác nhau ở sự ấm, một nhiễu bạn gọi tên được. Trong mỗi kệ, ngẫu nhiên gửi nửa số chậu vào nhóm cho ăn và nửa vào nhóm đối chứng, nên mỗi nhóm được cùng một phần các kệ ấm, vừa và mát. Sự ấm được cân giữa các nhóm bởi các khối, và ngẫu nhiên phòng phần còn lại trong mỗi kệ.
:::

Chia khối làm hai điều tốt cùng lúc. Nó đưa nhiễu đã biết ra khỏi phép so sánh, như cách giữ như nhau làm, vì cả hai nhóm giờ mang cùng một hỗn hợp các kệ. Và nó để ngẫu nhiên phòng các khác biệt không thấy trong mỗi khối, nên bạn giữ được lời hứa của phân bổ ngẫu nhiên. Bạn có thể nghĩ chia khối là giữ như nhau và phân ngẫu nhiên làm việc cùng nhau: giữ nhiễu lớn như nhau bằng các khối, và để ngẫu nhiên lo phần còn lại.

Dạng chia khối cổ nhất là cặp. Nếu bạn có hai lá trên cùng một cây, hai bàn chân trên cùng một người, hay hai nửa của cùng một đĩa, thì hai thành viên của cặp giống nhau hơn bất kì hai đơn vị nào chọn bừa. Đặt một thành viên của mỗi cặp vào nhóm xử lí và thành viên kia vào nhóm đối chứng, chọn cái nào bằng ngẫu nhiên, và chính cặp đó là khối. Một thiết kế theo cặp kiểu này giữ rất nhiều thứ như nhau, vì hai thành viên chung một lịch sử, và bạn sẽ gặp lại nó khi bạn so sánh hai nhóm ở Chương 11.

::: check chk:f4-03-why-block
Bạn chạy một thí nghiệm cây trong ba tuần, mỗi tuần một phần ba số chậu, và bạn biết thời tiết đổi từ tuần sang tuần. Bạn sẽ chia khối thí nghiệm này ra sao, và chia khối giữ điều gì như nhau?
:::

Chia khối không thay thế phân ngẫu nhiên; nó làm việc cùng với nó. Bạn vẫn tung đồng xu, nhưng bạn tung nó trong mỗi khối chứ không phải trên cả lứa. Một lỗi thường gặp là chia khối rồi quên ngẫu nhiên, đặt các chậu cho ăn lên kệ ấm và các chậu đối chứng lên kệ mát. Điều đó đưa nhiễu quay thẳng lại, buộc vào phép xử lí, đó chính là sự rối mà chia khối đã định cắt. Chia khối để giữ nhiễu đã biết như nhau, và phân ngẫu nhiên trong khối để phòng phần còn lại.

::: check chk:f4-03-pair-block
Vì sao hai lá trên cùng một cây là một cặp tốt hơn cho một khối so với hai lá hái từ hai cây khác nhau?
:::
