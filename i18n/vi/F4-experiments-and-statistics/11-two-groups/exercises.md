---
title: Bài tập
source: content/F4-experiments-and-statistics/11-two-groups/exercises.md
source_hash: 9d97c039
translator: agent:f4-ch11
reviewed_by: ""
---

Một sao là một bài ngắn, và ba sao là một dự án nhỏ. Với mỗi bài, hãy hỏi: tín hiệu là gì, nhiễu là gì, và bao nhiêu dữ liệu đứng sau nhiễu?

::: exercise exr:f4-11-read-two-columns {level=1 kind=context}
Hai nghiên cứu mỗi cái vẽ nhóm điều trị và nhóm đối chứng của mình thành các cột điểm. Trong nghiên cứu thứ nhất hai cột chặt và cột điều trị nằm hẳn trên cột đối chứng, với một khoảng cách rộng khoảng ba lần độ tản mát. Trong nghiên cứu thứ hai khoảng cách giữa các trung bình là như nhau, nhưng mỗi cột trải rộng đến mức hai cột chồng lên nhau suốt phần lớn chiều dài.

1. Nghiên cứu nào có thống kê t lớn hơn, và vì sao?
2. Nói cái gì đã đổi giữa hai nghiên cứu, tín hiệu hay nhiễu.
3. Nói nghiên cứu nào cho bằng chứng mạnh hơn về một hiệu ứng thật.
:::

::: exercise exr:f4-11-compute-t {level=1 kind=data}
Một nhóm điều trị gồm 12 cây có chiều cao trung bình 48 xentimét với độ lệch chuẩn 6 xentimét. Một nhóm đối chứng gồm 12 cây có trung bình 42 xentimét với độ lệch chuẩn 5 xentimét.

1. Tính khoảng cách giữa các trung bình.
2. Tính sai số chuẩn của khoảng cách, cộng phương sai của mỗi trung bình rồi lấy căn.
3. Tính thống kê t, và nói bằng lời liệu một giá trị cỡ ấy là bằng chứng mạnh hay yếu.
:::

::: exercise exr:f4-11-which-form {level=1 kind=context}
Một đồng nghiệp luôn gộp hai độ trải thành một trước khi tính thống kê t.

1. Nói dạng gộp giả định gì về hai nhóm.
2. Đưa một lý do sinh học khiến giả định đó thường hỏng.
3. Nói dạng nào bạn sẽ dùng làm quy tắc, và vì sao.
:::

::: exercise exr:f4-11-df-and-tails {level=1 kind=context}
Hai phép kiểm định t cho cùng một thống kê t bằng 2,5. Cái thứ nhất tựa trên 4 bậc tự do, cái thứ hai trên 40.

1. Phép kiểm định nào cho giá trị p nhỏ hơn, và vì sao?
2. Nói bậc tự do đo gì về dữ liệu đứng sau phép kiểm định.
3. Nói đường cong t cho 40 bậc tự do gần như là cái gì.
:::

::: exercise exr:f4-11-paired-or-not {level=2 kind=context}
Với mỗi nghiên cứu, nói một phép kiểm định t ghép cặp hay một phép kiểm định t hai nhóm hợp hơn, và vì sao.

1. Hai mươi con chuột được chia ngẫu nhiên, mười con cho thức ăn mới và mười con cho thức ăn cũ.
2. Mười chiếc lá được đo độ xanh trước khi phun và lại trên chính mười chiếc lá ấy sau khi phun.
3. Mười lăm cặp lợn cùng lứa được lập, và trong mỗi cặp một con được cho một chất bổ sung một cách ngẫu nhiên.
:::

::: exercise exr:f4-11-compute-paired {level=2 kind=data}
Một loại thuốc được thử trên sáu bệnh nhân, mỗi người được đo trước và sau, và các thay đổi trong người ở một dấu ấn máu là 0,4, 0,6, 0,5, 0,3, 0,7 và 0,5 đơn vị.

1. Tính trung bình của các hiệu và độ lệch chuẩn của chúng.
2. Tính sai số chuẩn của hiệu trung bình và thống kê t ghép cặp.
3. Cho bậc tự do, và nói liệu thay đổi trông có thật không.
:::

::: exercise exr:f4-11-interval {level=2 kind=data}
Một phép so sánh hai nhóm cho một khoảng cách 6 xentimét với một sai số chuẩn của khoảng cách là 2,25 xentimét, trên 22 bậc tự do, mà hệ số nhân cho một khoảng 95 phần trăm là khoảng 2,07.

1. Tính khoảng tin cậy 95 phần trăm của khoảng cách.
2. Nói khoảng có chứa không hay không, và điều đó có nghĩa gì cho phép kiểm định.
3. Nói khoảng cho người đọc biết gì mà một giá trị p trơ trụi không cho.
:::

::: exercise exr:f4-11-pairing-gain {level=2 kind=data}
Năm người được đo nhịp tim lúc nghỉ trước và sau một tháng tập luyện. Trước: 140, 162, 151, 138, 155. Sau: 146, 170, 158, 142, 161 nhịp một phút.

1. Tính năm thay đổi trong người và trung bình của chúng.
2. Tính thống kê t ghép cặp, và ghi nhận các thay đổi chặt đến đâu.
3. Người ta khác nhau nhiều, từ 138 đến 162 trước. Giải thích bằng lời vì sao phép kiểm định ghép cặp thấy thay đổi còn một phép kiểm định hai nhóm trên các cột trước và sau thì không.
:::

::: exercise exr:f4-11-design {level=3 kind=context}
Bạn muốn kiểm tra liệu một loại phân bón có nâng năng suất của một giống cà chua không. Bạn có hai mươi thửa đất, và các thửa gần nhà kính ấm hơn các thửa gần hàng rào.

1. Mô tả một thiết kế hai nhóm và nói độ ấm của các thửa làm gì với nhiễu của nó.
2. Mô tả một thiết kế ghép cặp dùng độ ấm làm thứ để khớp, và nói bạn lập và chia các cặp thế nào.
3. Nói thiết kế nào bạn mong bắt được một hiệu ứng nhỏ chắc chắn hơn, và nối câu trả lời với việc chia khối của Chương 3.
:::

::: exercise exr:f4-11-permutation-link {level=3 kind=context}
Một nghiên cứu hai nhóm có bảy đơn vị trong mỗi nhóm, và một nhóm giữ một giá trị xa lẻ đơn độc kéo trung bình của nó và làm phình độ trải của nó.

1. Nói vì sao phép kiểm định t có thể đánh lừa ở đây, gọi tên phần của thống kê t mà giá trị xa lẻ làm hại.
2. Mô tả cách phép kiểm định hoán vị của Chương 9 sẽ trả lời cùng câu hỏi mà không cần đường cong t.
3. Nói phép kiểm định nào bạn sẽ tin hơn cho dữ liệu này, và vì sao.
:::
