---
title: Các nhãn là tùy ý
source: content/F4-experiments-and-statistics/09-the-shuffle/01-the-labels-are-arbitrary.md
source_hash: e8550d8d
translator: agent:f4-ch09
reviewed_by: ""
---

Hãy bắt đầu từ lời khẳng định bạn muốn loại trừ, không phải lời bạn mong. Lời cần loại trừ là phân bón chẳng làm gì: rằng mỗi cây con lẽ ra đã mọc đúng cái rễ ấy dù bạn gọi nó là xử lí hay đối chứng. Đây là lời khẳng định tẻ nhạt, cái lời bảo rằng kết quả của bạn là cái may của lần chia. Một phép kiểm định làm việc bằng cách đưa lời này ra đối chiếu với dữ liệu và hỏi liệu dữ liệu có khiến nó khó tin hay không. Vậy nước đi đầu tiên là coi lời khẳng định đó một cách nghiêm túc và theo xem nó có nghĩa gì.

Nếu phân bón chẳng làm gì, thì sáu chiều dài rễ bạn đã đo, 11, 14, 17, 20, 23 và 26 milimét, là sáu con số mà mỗi cây con mang theo. Xử lí không tạo ra con số nào trong đó cả. Nhãn xử lí hay đối chứng là một thẻ bạn đặt lên trên, và dưới lời khẳng định này cái thẻ không đổi rễ nào. Vậy cái thẻ lẽ ra có thể ngả về bên kia mà không đổi một phép đo nào. Giả như cỗ máy ngẫu nhiên chia các cây con đã rơi khác đi ở Chương 3, thì cùng sáu con số sẽ mang nhãn khác, và bạn sẽ đo được cùng sáu cái rễ.

Đó là điều mà câu nói các nhãn là tùy ý dưới lời khẳng định tẻ nhạt muốn nói. Sáu con số là cố định; cách hai thẻ rơi trên chúng là tự do. Một bộ nhãn có thể được chia ra theo bất kì thứ tự nào mà không đổi dữ liệu thì được gọi là khả hoán. Nhãn khả hoán là cái duy nhất mà cả phép kiểm định dựa vào, và chúng không phải là một giả định bạn gắn vào cho oai. Chúng chính là điều mà lời khẳng định rằng xử lí chẳng làm gì nói, diễn ra lời lẽ mộc mạc.

::: check chk:f4-09-what-is-fixed
Dưới lời khẳng định rằng phân bón chẳng làm gì, trong ba thứ này cái nào lần chia nhãn có thể đổi, và cái nào giữ cố định: sáu chiều dài rễ, cái thẻ trên mỗi cây con, khoảng cách giữa hai trung bình nhóm? Hãy nói một câu cho mỗi thứ.
:::

Đây là bước ngoặt biến chuyện này thành một phép kiểm định. Nếu các nhãn tự do rơi theo bất kì thứ tự nào, thì lần chia bạn thực sự có được, ba rễ thấp gán đối chứng và ba rễ cao gán xử lí, là một lần chia trong nhiều lần. Bạn có thể viết ra mọi lần chia khác mà cỗ máy ngẫu nhiên có thể cho, vì chúng không nhiều, và cho mỗi lần chia bạn có thể tính khoảng cách giữa các trung bình nhóm. Lần chia bạn đã thấy cho một khoảng cách chín milimét. Phần lớn lần chia khác sẽ cho một khoảng cách nhỏ hơn, vì phần lớn lần chia trộn rễ cao và thấp vào cả hai nhóm. Vài lần chia, những lần tình cờ sắp các rễ gọn gàng, sẽ cho một khoảng cách rộng bằng của bạn.

::: example ex:f4-09-same-numbers-other-tags (Cùng sáu rễ dưới một lần chia khác)
Giữ sáu chiều dài rễ 11, 14, 17, 20, 23 và 26, và giả sử cỗ máy ngẫu nhiên đã gán 11, 20 và 26 là đối chứng và 14, 17 và 23 là xử lí. Trung bình đối chứng giờ là trung bình của 11, 20 và 26, bằng 19. Trung bình xử lí là trung bình của 14, 17 và 23, bằng 18. Khoảng cách giữa các trung bình nhóm là 19 trừ 18, một nhóm đối chứng dẫn trước một milimét. Cùng sáu rễ, một lần chia thẻ khác, và phân bón giờ trông còn tệ hơn nước lã. Dưới lời khẳng định tẻ nhạt, lần chia này mở ra với bạn y như lần bạn đã thấy. Phép kiểm định là việc hỏi lần chia của bạn đứng ra sao so với mọi lần chia như vậy.
:::

Vậy kế hoạch đã định. Bạn sẽ liệt kê mọi cách hai thẻ có thể rơi trên sáu con số cố định, tính khoảng cách cho mỗi cách, và xem khoảng cách chín milimét của bạn nằm ở đâu trong danh sách đó. Mục tiếp theo chọn con số để đo khoảng cách, sao cho mỗi lần chia cho một giá trị sạch sẽ để so.
