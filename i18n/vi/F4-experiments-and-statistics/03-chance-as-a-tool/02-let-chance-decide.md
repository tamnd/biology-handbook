---
title: Để ngẫu nhiên quyết định
source: content/F4-experiments-and-statistics/03-chance-as-a-tool/02-let-chance-decide.md
source_hash: 1a8d8f9e
translator: agent:f4-ch03
reviewed_by: ""
---

Lời đáp cho khác biệt không thấy là để ngẫu nhiên, chứ không phải bàn tay bạn, quyết định đơn vị nào nhận phép xử lí. Tung một đồng xu cho mỗi cây con: ngửa, nó vào nhóm cho ăn; sấp, nó vào nhóm đối chứng. Làm thế cho cả mười hai cây và bạn đã chia chúng mà không chọn. Đây là phân bổ ngẫu nhiên, và nó là trái tim của phép thử công bằng.

::: definition def:f4-03-random-assignment (Phân bổ ngẫu nhiên)
**Phân bổ ngẫu nhiên** dùng ngẫu nhiên, không phải lựa chọn, để quyết định đơn vị nào vào nhóm nào. Mỗi đơn vị có cơ hội như nhau rơi vào nhóm xử lí như vào nhóm đối chứng, và không đặc điểm nào của đơn vị, thấy hay không thấy, lung lay nơi nó rơi vào.
:::

Vì sao trao sự lựa chọn cho một đồng xu lại giúp được? Vì ngẫu nhiên không có con mắt cho các khác biệt không thấy. Đồng xu không biết hạt nào nặng hơn hay nòng nọc nào nở trước, nên một hạt nặng có cơ hội rơi vào nhóm đối chứng như vào nhóm cho ăn. Trên cả lứa, các hạt nặng rải khắp cả hai nhóm, các nòng nọc nở sớm rải khắp cả hai nhóm, và mọi khác biệt khác bạn không thấy cũng vậy. Hai nhóm khởi đầu giống nhau, trên trung bình, ở mọi đặc điểm cùng lúc, có tên hay không. Đó là lời hứa mà không mức giữ như nhau cẩn thận nào có thể đưa ra, vì giữ như nhau chỉ với tới các nguyên nhân bạn gọi tên được.

Hãy để ý ngẫu nhiên làm gì với sự dẫn trước ở mục trước. Nếu người làm vườn đã tung một đồng xu cho mỗi hạt thay vì xúc một nắm, thì các hạt nặng hơn đã rơi về cả hai phía. Nhóm cho ăn sẽ không khởi đầu dẫn trước. Một khác biệt đi vào sẽ lại là thức ăn, và khác biệt đi ra sẽ lại thuộc về thức ăn. Ngẫu nhiên đã biến một sự chia tách rối thành một sự chia tách công bằng.

::: check chk:f4-03-coin-split
Bạn có mười con ốc sên và muốn năm con mỗi nhóm. Bạn tung một đồng xu cho mỗi con ốc, ngửa vào nhóm xử lí. Vì sao việc này phòng được một khác biệt bạn không nghĩ tới việc đo, chẳng hạn độ dày của mỗi vỏ?
:::

Hãy quay lại dự đoán ở đầu chương. Đặt sáu cây con cao nhất vào nhóm đối chứng, để nhóm cho ăn phải đuổi theo, nghe có vẻ công bằng, nhưng không. Bạn đã chia các cây con theo một đặc điểm, chiều cao của chúng, gắn với việc chúng lớn tốt ra sao. Nhóm cho ăn giờ giữ sáu cây thấp nhất, có thể là sáu cây yếu nhất, nên thức ăn phải chống lại một sự dẫn trước theo chiều sai. Bất kì sự chia nào bạn làm bằng lựa chọn, kể cả một sự chia tử tế, cũng có thể làm một đặc điểm trùng với phép xử lí. Chỉ ngẫu nhiên mới chia chúng theo không gì cả.

::: example ex:f4-03-fisher-fields (Fisher và đất đổi thay)
Ronald Fisher gặp đúng rắc rối đó trên các cánh đồng của một trạm nông nghiệp. Đất đổi từ góc này sang góc kia của một thửa, ở độ thoát nước và độ màu mỡ, theo những cách không ai lập bản đồ đầy đủ được. Nếu ông đã đặt phân bón mới lên các ô gần và phân cũ lên các ô xa, thì thế đất sẽ đi cùng phân bón. Lời đáp của ông là để ngẫu nhiên đặt mỗi phép xử lí lên mỗi ô. Khi đó các mảnh đất màu mỡ và nghèo nằm dưới cả hai phép xử lí, trên trung bình, và khác biệt về sản lượng có thể quy cho phân bón, không phải cho đất [@fisher1935].
:::

Phân bổ ngẫu nhiên không giống với lựa chọn tuỳ tiện. Nếu bạn để người làm vườn thả hạt vào các khay mà không nghĩ, đó là tuỳ tiện, và bàn tay người làm vườn vẫn có thể thiên về một khay theo cách không ai để ý, như nắm hạt nặng kia đã làm. Phân bổ ngẫu nhiên nghĩa là một thiết bị ngẫu nhiên thật, một đồng xu, một con xúc xắc, hay một danh sách số ngẫu nhiên, quyết định mỗi đơn vị, và người làm vườn chỉ theo điều nó nói. Mục sau cho thấy cách làm điều này trong thực hành.

::: check chk:f4-03-haphazard
Một kĩ thuật viên nói anh đã chia các đĩa công bằng vì anh không nghĩ về nó, anh chỉ đặt chúng thành hai nhóm khi anh nhặt chúng lên. Vì sao đây không phải phân bổ ngẫu nhiên, và điều gì có thể hỏng?
:::
