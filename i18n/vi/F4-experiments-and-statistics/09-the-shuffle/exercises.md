---
title: Bài tập
source: content/F4-experiments-and-statistics/09-the-shuffle/exercises.md
source_hash: e543a379
translator: agent:f4-ch09
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi bài, hãy hỏi: phân bố không trông ra sao, kết quả thật cực đoan tới đâu so với nó, và bạn đang đếm những lần chia nào?

::: exercise exr:f4-09-difference {level=1 kind=data}
Một khay cho các rễ đối chứng 8, 10 và 12 milimét và các rễ xử lí 14, 16 và 18 milimét.

1. Tính trung bình đối chứng và trung bình xử lí.
2. Cho hiệu hai trung bình nhóm, xử lí trừ đi đối chứng.
3. Nói theo đơn vị hiệu đó đại diện cho cái gì.
:::

::: exercise exr:f4-09-count-deals {level=1 kind=data}
Bạn chia một tập đơn vị gộp thành một nhóm xử lí và một nhóm đối chứng cùng cỡ.

1. Sáu đơn vị, ba xử lí và ba đối chứng: các nhãn có thể rơi theo bao nhiêu cách?
2. Tám đơn vị, bốn xử lí và bốn đối chứng: bao nhiêu cách?
3. Trong một câu, nói số đếm đang tăng có nghĩa gì với việc liệt kê mọi lần chia bằng tay.
:::

::: exercise exr:f4-09-what-is-free {level=1 kind=context}
Dưới lời khẳng định rằng xử lí chẳng làm gì, với mỗi thứ sau hãy nói một lần xáo nhãn có thể đổi nó hay nó giữ cố định, và cho một lí do.

1. Danh sách các giá trị đã đo, xét như một tập gộp.
2. Đơn vị nào mang thẻ xử lí.
3. Hiệu hai trung bình nhóm.
:::

::: exercise exr:f4-09-read-tail {level=1 kind=computation}
Một phép thử hoán vị trên hai mươi lần chia cho bảng đếm hiệu hai trung bình này: một lần chia tại trừ 6, hai tại trừ 4, ba tại trừ 2, ba tại 0, ba tại cộng 2, hai tại cộng 4, một tại cộng 6, và phần còn lại trải ra như một hình soi gương. Kết quả thật là cộng 6 milimét.

1. Đếm các lần chia cho cộng 6 trở lên, và cho giá trị p một phía.
2. Đếm các lần chia cho 6 trở lên theo hướng nào cũng được, và cho giá trị p hai phía.
:::

::: exercise exr:f4-09-small-null {level=2 kind=data}
Một nghiên cứu nhỏ có bốn chiều dài rễ: 4, 6, 8 và 14 milimét. Hai cái được gán xử lí và hai đối chứng, và cặp xử lí bạn đã đo là 8 và 14.

1. Có sáu cách chọn cặp xử lí. Hãy liệt kê chúng và tính hiệu hai trung bình, xử lí trừ đi đối chứng, cho mỗi cách.
2. Viết phân bố không của hiệu như một bảng đếm.
3. Kết quả thật là cặp xử lí 8 và 14. Cho giá trị p một phía và hai phía.
:::

::: exercise exr:f4-09-one-two-sided {level=2 kind=context}
Với mỗi nghiên cứu, hãy nói một phép đếm một phía hay hai phía khớp câu hỏi, và vì sao.

1. Một thuốc mới nhằm hạ huyết áp; bạn kiểm định liệu nó có hạ huyết áp không.
2. Một gene bị xóa và bạn kiểm định liệu nó có đổi số lông cứng, lên hay xuống.
3. Một phân bón được bán như chất kích thích tăng trưởng; một người trồng kiểm định liệu nó có làm rễ dài hơn.
:::

::: exercise exr:f4-09-shuffles-precision {level=2 kind=computation}
Một phép thử hoán vị trên một mẫu lớn được chạy với các lần xáo ngẫu nhiên. Với mười nghìn lần xáo, ước lượng của giá trị p rung khoảng hai trong một nghìn từ lần chạy này sang lần chạy khác.

1. Bạn muốn cắt cái rung xuống khoảng hai trong mười nghìn. Áng chừng bạn nên rút bao nhiêu lần xáo, và vì sao?
2. Giải thích vì sao một mẫu đủ nhỏ để liệt kê mọi lần chia cho một giá trị p không rung chút nào.
:::

::: exercise exr:f4-09-why-floor {level=2 kind=context}
Chương cho thấy ba rễ chọi ba rễ không thể cho một giá trị p một phía dưới một trong hai mươi, bằng 0.05.

1. Có bao nhiêu lần chia cho hai đơn vị chọi hai đơn vị, và giá trị p một phía nhỏ nhất mà lần chia đó có thể cho là gì?
2. Có bao nhiêu lần chia cho bốn đơn vị chọi bốn đơn vị, và giá trị p một phía nhỏ nhất là gì?
3. Nói trong một câu điều này cho bạn biết gì về bằng chứng mà một thí nghiệm nhỏ có thể mang.
:::

::: exercise exr:f4-09-full-by-hand {level=3 kind=data}
Một nghiên cứu sáu cây con cho các chiều dài rễ 5, 8, 11, 14, 17 và 20 milimét. Nhóm xử lí bạn đã đo là 11, 17 và 20, và nhóm đối chứng là 5, 8 và 14.

1. Tính hiệu hai trung bình quan sát được, xử lí trừ đi đối chứng.
2. Liệt kê hai mươi lần chia và tính hiệu hai trung bình cho mỗi cái, rồi viết phân bố không như một bảng đếm và vẽ nó như một biểu đồ cột.
3. Đánh dấu kết quả quan sát được trên biểu đồ cột và cho giá trị p một phía và hai phía.
4. Viết hai hay ba câu về điều kết quả nói về xử lí, và liệu mẫu có đủ lớn để mang một lời khẳng định chắc chắn.
:::

::: exercise exr:f4-09-your-own {level=3 kind=context}
Hãy lấy một phép so hai nhóm nhỏ của chính bạn: thời gian cho một giọt nước chảy xuống một tấm kính sạch so với một tấm kính bôi mỡ, tầm với của tay trái so với tay phải qua mười lần thử, hay bất kì cặp nhóm nhỏ nào bạn có thể đo.

1. Nêu câu hỏi và nói một phép đếm một phía hay hai phía khớp nó, trước khi bạn thu dữ liệu.
2. Đo hai nhóm, tính hiệu hai trung bình, và dựng phân bố không bằng cách xáo các nhãn, liệt kê mọi lần chia nếu các nhóm đủ nhỏ.
3. Cho giá trị p và viết một đoạn ngắn trung thực về điều nó cho và không cho bạn khẳng định, nêu tên cỡ của mẫu.
:::
