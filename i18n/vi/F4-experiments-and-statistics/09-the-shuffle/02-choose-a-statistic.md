---
title: Chọn một thống kê
source: content/F4-experiments-and-statistics/09-the-shuffle/02-choose-a-statistic.md
source_hash: ad4411b2
translator: agent:f4-ch09
reviewed_by: ""
---

Để so mọi lần chia nhãn, bạn cần một con số đại diện cho hai nhóm cách nhau xa tới đâu. Một lần chia cho bạn hai nhóm ba rễ; con số phải gói chúng lại thành một giá trị duy nhất, theo cùng một cách cho mọi lần chia, sao cho các lần chia có thể xếp hàng và đếm được. Một con số tính từ dữ liệu để đại diện cho một nét của nó là một thống kê kiểm định. Cả phép kiểm định xoay quanh con số bạn chọn, nên hãy chọn nó cho khớp với câu hỏi.

::: definition def:f4-09-test-statistic (Thống kê kiểm định)
Một thống kê kiểm định là một con số duy nhất tính từ dữ liệu để đại diện cho cái nét mà một phép kiểm định nói về. Với phép so hai nhóm, hiệu hai trung bình nhóm là một lựa chọn tự nhiên: nó ở trong đơn vị của phép đo, nó dương khi một nhóm dẫn trước và âm khi nhóm kia dẫn, và nó được tính theo cùng một cách cho dữ liệu thật và cho mọi lần xáo nhãn.
:::

Câu hỏi là liệu các rễ xử lí có dài hơn các rễ đối chứng hay không. Con số mộc mạc nhất cho điều đó là hiệu hai trung bình nhóm: trung bình xử lí trừ đi trung bình đối chứng. Nó ở trong đơn vị của phép đo, milimét ở đây, nên bạn có thể đọc nó như một chiều dài. Nó dương khi nhóm xử lí dẫn trước và âm khi nhóm đối chứng dẫn. Và nó là con số mà mắt vốn đã với tới khi nhìn @fig:f4-09-the-statistic, nơi hai trung bình nhóm nằm như hai mức và thống kê là khoảng cách giữa chúng.

::: figure fig:f4-09-the-statistic {fig=f4-09-the-statistic width=0.85 alt="Một ô của sáu chiều dài rễ trên một thang từ mười tới hai mươi tám milimét. Ba rễ đối chứng, 11, 14 và 17, là vòng tròn rỗng nằm thấp trên thang; ba rễ xử lí, 20, 23 và 26, là vòng tròn đặc nằm cao trên thang. Một đường ngang ngắn chạy qua nhóm đối chứng ở trung bình mười bốn của nó và một đường khác qua nhóm xử lí ở trung bình hai mươi ba của nó. Một ngoặc bên phải trải qua hai đường trung bình và mang nhãn hiệu hai trung bình, chín milimét. Thống kê là khoảng cách giữa hai mức."}
Thống kê kiểm định cho dữ liệu đã đo. Trung bình đối chứng nằm ở mười bốn milimét và trung bình xử lí ở hai mươi ba. Hiệu hai trung bình là khoảng cách giữa hai mức, chín milimét, và nhóm xử lí dẫn trước, nên thống kê là dương.
:::

Hãy tính nó cho dữ liệu bạn đã đo. Các rễ đối chứng là 11, 14 và 17 milimét, cộng lại thành 42, nên trung bình đối chứng là 14 milimét. Các rễ xử lí là 20, 23 và 26, cộng lại thành 69, nên trung bình xử lí là 23 milimét. Hiệu hai trung bình là 23 trừ đi 14, bằng 9 milimét. Con số duy nhất này, 9 milimét, là kết quả của thí nghiệm gói lại thành cái bạn muốn kiểm định. Hãy gọi nó là thống kê quan sát được, để tách nó khỏi các giá trị mà các lần xáo sẽ cho.

::: check chk:f4-09-compute-stat
Một khay thứ hai cho các rễ đối chứng 10, 12 và 14 milimét và các rễ xử lí 15, 18 và 21 milimét. Hãy tính hiệu hai trung bình nhóm, xử lí trừ đi đối chứng, và nói thống kê là dương hay âm.
:::

Hiệu hai trung bình không phải thống kê duy nhất bạn có thể chọn. Bạn có thể dùng hiệu hai trung vị, mà một giá trị xa không kéo nổi, hoặc bạn có thể chia hiệu hai trung bình cho một thước đo độ phân tán để được một con số không đơn vị, loại mà Chương 11 sẽ xây thành thống kê t. Phép thử hoán vị làm việc được với bất kì cái nào trong số đó, vì nó không bao giờ hỏi thống kê theo đường cong nào. Nó chỉ liệt kê thống kê trên các lần xáo và đếm. Sự tự do đó là một phần lí do khiến phép kiểm định này đáng học trước: bạn chọn con số khớp câu hỏi, và cỗ máy không bận tâm bạn chọn cái nào.

Một điểm cần lưu ý dọn đường cho mục tiếp theo. Thống kê quan sát được, 9 milimét, tự nó chẳng có nghĩa gì. Một khoảng cách 9 milimét có thể là rộng hay hẹp; bạn không thể biết cho tới khi bạn biết các khoảng cách mà lần chia tạo ra do ngẫu nhiên. Một người cao chỉ cao so với chiều cao của người khác, và một khoảng cách 9 milimét chỉ rộng so với khoảng cách của các lần chia khác. Vậy thống kê là một nửa công việc. Nửa kia là danh sách các giá trị nó nhận dưới mọi lần xáo nhãn, và danh sách đó là cái mà mục tiếp theo dựng.
