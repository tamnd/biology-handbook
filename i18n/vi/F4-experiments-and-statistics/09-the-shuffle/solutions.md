---
title: Lời giải
source: content/F4-experiments-and-statistics/09-the-shuffle/solutions.md
source_hash: 59958706
translator: agent:f4-ch09
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f4-09-ready
1. Ba số cộng lại thành 69, nên trung bình là 69 chia cho 3, bằng 23.
2. Có hai mươi vé và một vé đỏ, nên khả năng là 1 trong 20, phân số một phần hai mươi.
3. Có hai mươi cách chọn ba cây con trong sáu.
4. Bạn giao việc chia cho một cỗ máy ngẫu nhiên để không nét nào của một đơn vị, biết hay chưa biết, tác động tới việc nó rơi vào nhóm nào. Ngẫu nhiên cắt đứt mọi liên hệ giữa một đơn vị và nhóm của nó, nên hai nhóm giống nhau về trung bình trước khi xử lí.
5. Nhóm đối chứng cho thấy điều gì sẽ xảy ra nếu không có xử lí, nên khác biệt giữa nhóm xử lí và nhóm đối chứng là tác dụng của xử lí chứ không phải của thời gian, nơi chốn hay cách thao tác.
:::

## Tự kiểm tra

::: answer chk:f4-09-what-is-fixed
Sáu chiều dài rễ giữ cố định, vì dưới lời khẳng định xử lí không tạo ra cái nào. Cái thẻ trên mỗi cây con có thể đổi, vì lần chia nhãn là tự do. Khoảng cách giữa hai trung bình nhóm có thể đổi, vì nó tùy vào rễ nào mang thẻ nào.
:::

::: answer chk:f4-09-compute-stat
Các rễ đối chứng 10, 12 và 14 có trung bình 12. Các rễ xử lí 15, 18 và 21 có trung bình 18. Hiệu hai trung bình, xử lí trừ đi đối chứng, là 18 trừ 12, bằng 6 milimét. Thống kê là dương, nên nhóm xử lí dẫn trước.
:::

::: answer chk:f4-09-mirror
Lần chia cho cộng 9 là lần có 20, 23 và 26 xử lí; lần chia cho trừ 9 là lần có 11, 14 và 17 xử lí, tức là 20, 23 và 26 gán đối chứng. Mỗi lần chia ghép với lần chia tráo đổi hai thẻ, và tráo các thẻ biến hiệu hai trung bình thành số đối của nó, nên hai nửa của danh sách soi gương nhau quanh không.
:::

::: answer chk:f4-09-count-tail
Với kết quả thật tại cộng 7, các lần chia cho cộng 7 trở lên là lần tại cộng 7 và lần tại cộng 9, nên hai lần chia trong hai mươi, một giá trị p một phía 0.10. Các lần chia cho 7 trở lên theo hướng nào cũng được là hai cái đó cùng các lần soi gương của chúng tại trừ 7 và trừ 9, nên bốn lần chia trong hai mươi, một giá trị p hai phía 0.20.
:::

::: answer chk:f4-09-how-many
Rút khoảng một trăm nghìn lần xáo. Cái rung co lại theo căn bậc hai của số lần xáo, nên để làm nó nhỏ đi mười lần bạn cần gấp một trăm lần số lần xáo, và một trăm lần một nghìn là một trăm nghìn.
:::

::: answer chk:f4-09-recall
1. Dưới lời khẳng định, xử lí không tạo ra phép đo nào, nên các nhãn không đổi rễ nào; chúng là tùy ý, điều đó cho bạn chia chúng ra lần nữa trên dữ liệu cố định và xem lần chia cho gì do ngẫu nhiên.
2. Một thống kê kiểm định là một con số duy nhất tính từ dữ liệu để đại diện cho nét bạn kiểm định. Hiệu hai trung bình nhóm là công bằng cho hai nhóm vì nó ở trong đơn vị của phép đo và được tính theo cùng cách cho dữ liệu thật và mọi lần xáo.
3. Bạn xáo các nhãn trên các phép đo cố định và tính thống kê cho mỗi lần xáo; các giá trị gom lại, cùng tần suất mỗi cái xuất hiện, là phân bố không, bức tranh của điều riêng ngẫu nhiên tạo ra.
4. Giá trị p là phần của các lần xáo cực đoan ít nhất bằng kết quả thật. Một phép đếm một phía lấy các lần chia vươn xa bằng theo một hướng; một phép đếm hai phía lấy các lần chia vươn xa bằng theo hướng nào cũng được.
5. Bạn rút một mẫu ngẫu nhiên lớn các lần xáo thay vì liệt kê hết, và phần cực đoan bằng kết quả ước lượng giá trị p. Số lần xáo đặt độ sắc của ước lượng.
6. Giá trị p nhỏ nhất là 1 trong 20, bằng 0.05, vì khoảng cách rộng nhất mà ba chọi ba có thể cho được đạt bởi đúng một lần chia trong hai mươi, nên không lần chia nào có thể đẩy cái đuôi một phía xuống dưới mức đó.
:::

## Bài tập

::: answer exr:f4-09-difference
1. Trung bình đối chứng là 10 và trung bình xử lí là 16. 2. Hiệu là 16 trừ 10, bằng 6 milimét. 3. Nó là một chiều dài, lượng mà trung bình xử lí dẫn trước trung bình đối chứng.
:::

::: solution exr:f4-09-difference
Các rễ đối chứng 8, 10 và 12 cộng lại thành 30, nên trung bình đối chứng là 10 milimét. Các rễ xử lí 14, 16 và 18 cộng lại thành 48, nên trung bình xử lí là 16 milimét. Hiệu hai trung bình, xử lí trừ đi đối chứng, là 16 trừ 10, bằng 6 milimét, một chiều dài cho bạn biết trung bình xử lí nằm trên trung bình đối chứng bao xa.
:::

::: answer exr:f4-09-count-deals
1. 20. 2. 70. 3. Số đếm tăng nhanh, nên quá một mẫu nhỏ bạn không thể liệt kê mọi lần chia bằng tay.
:::

::: solution exr:f4-09-count-deals
Chọn ba trong sáu để xử lí cho hai mươi lần chia; chọn bốn trong tám cho bảy mươi. Số đếm là số cách chọn nhóm xử lí từ các đơn vị gộp, và nó leo dốc đứng theo mẫu, nên liệt kê mọi lần chia là một việc tay chỉ dành cho các nghiên cứu nhỏ nhất. Với bất cứ cái gì lớn hơn bạn lấy mẫu các lần chia ngẫu nhiên thay vào đó.
:::

::: answer exr:f4-09-what-is-free
1. Cố định: các giá trị gộp là các phép đo, mà các nhãn không chạm tới. 2. Tự do: đơn vị nào mang thẻ xử lí là cái mà lần xáo đổi. 3. Tự do: khoảng cách giữa các trung bình nhóm tùy vào lần chia, nên nó đổi từ lần xáo này sang lần xáo khác.
:::

::: solution exr:f4-09-what-is-free
Dưới lời khẳng định rằng xử lí chẳng làm gì, mỗi phép đo thuộc về đơn vị của nó dù mang thẻ gì, nên danh sách gộp các giá trị là cố định. Lần chia nhãn là cái mà phép kiểm định thay đổi, nên đơn vị nào được xử lí là tự do. Hiệu hai trung bình nhóm được tính từ giá trị nào mang thẻ nào, nên nó đổi theo lần chia; dựng phân bố không chỉ là xem khoảng cách đó đổi qua các lần chia.
:::

::: answer exr:f4-09-read-tail
1. Một lần chia cho cộng 6, nên giá trị p một phía là 1 trong 20, bằng 0.05. 2. Một lần chia tại cộng 6 và một tại trừ 6, nên giá trị p hai phía là 2 trong 20, bằng 0.10.
:::

::: solution exr:f4-09-read-tail
Kết quả thật, cộng 6, là khoảng cách rộng nhất trong bảng đếm, đạt bởi một lần chia, nên phần một phía là một trong hai mươi, 0.05. Với phép đếm hai phía thêm lần chia soi gương tại trừ 6, cách không xa bằng theo hướng kia, cho hai lần chia trong hai mươi, 0.10. Giá trị hai phía gấp đôi giá trị một phía ở đây vì phân bố không cân quanh không.
:::

::: answer exr:f4-09-small-null
1. Sáu cặp xử lí cho các hiệu trừ 6, trừ 4, cộng 2, trừ 2, cộng 4 và cộng 6. 2. Bảng đếm là một lần chia mỗi cái tại trừ 6, trừ 4, trừ 2, cộng 2, cộng 4 và cộng 6. 3. Giá trị p một phía là 1 trong 6, khoảng 0.17; giá trị p hai phía là 2 trong 6, khoảng 0.33.
:::

::: solution exr:f4-09-small-null
Hiệu hai trung bình cho một cặp xử lí là tổng của nó trừ đi mười sáu, vì bốn giá trị tổng lại là ba mươi hai. Các cặp và hiệu là: 4 và 6 cho trừ 6; 4 và 8 cho trừ 4; 6 và 8 cho trừ 2; 4 và 14 cho cộng 2; 6 và 14 cho cộng 4; 8 và 14 cho cộng 6. Vậy phân bố không có một lần chia tại mỗi giá trị trừ 6, trừ 4, trừ 2, cộng 2, cộng 4 và cộng 6. Cặp thật, 8 và 14, cho cộng 6, khoảng cách rộng nhất, đạt bởi một trong sáu lần chia, nên giá trị p một phía là một trong sáu, khoảng 0.17, và giá trị p hai phía thêm cái soi gương tại trừ 6 cho hai trong sáu, khoảng 0.33. Hai chọi hai không thể cho một giá trị p một phía dưới một trong sáu.
:::

::: answer exr:f4-09-one-two-sided
1. Một phía: bạn chỉ kiểm định liệu nó có hạ huyết áp. 2. Hai phía: một thay đổi lên hay xuống đều đáng quan tâm. 3. Một phía: lời khẳng định là phân bón làm rễ dài hơn.
:::

::: solution exr:f4-09-one-two-sided
Phía theo sau câu hỏi, cố định trước khi có dữ liệu. Thuốc được kiểm định về việc hạ huyết áp, nên chỉ cái đuôi hạ xuống được đếm: một phía. Việc xóa gene có thể đẩy số lông cứng lên hay xuống và cái nào cũng đáng kể, nên cả hai đuôi được đếm: hai phía. Phân bón được bán để làm rễ dài hơn, nên lời khẳng định là một hướng và chỉ cái đuôi dài ra được đếm: một phía. Trong mỗi trường hợp bạn viết phía xuống trước khi kiểm định để người đọc có thể tin con số.
:::

::: answer exr:f4-09-shuffles-precision
1. Khoảng một triệu lần xáo: cắt cái rung mười lần cần gấp một trăm lần số lần xáo. 2. Liệt kê mọi lần chia đếm trọn phân bố không một cách chính xác, nên không còn gì phó cho ngẫu nhiên và không có cái rung.
:::

::: solution exr:f4-09-shuffles-precision
Cái rung của ước lượng co lại theo căn bậc hai của số lần xáo, nên để làm nó nhỏ đi mười lần, từ hai trong một nghìn xuống hai trong mười nghìn, bạn rút gấp một trăm lần số lần xáo, khoảng một triệu. Khi mẫu đủ nhỏ để liệt kê mọi lần chia, phép kiểm định đếm trọn phân bố không không lấy mẫu chút nào, nên giá trị p là chính xác và như nhau mỗi lần; cái rung là cái giá của việc lấy mẫu các lần chia, và nó biến mất một khi bạn lấy hết chúng.
:::

::: answer exr:f4-09-why-floor
1. Sáu lần chia, giá trị p một phía nhỏ nhất 1 trong 6, khoảng 0.17. 2. Bảy mươi lần chia, giá trị p một phía nhỏ nhất 1 trong 70, khoảng 0.014. 3. Giá trị p nhỏ nhất mà một nghiên cứu có thể cho được đặt bởi số lần chia của nó, nên một thí nghiệm nhỏ không thể mang bằng chứng mạnh dù kết quả rơi thế nào.
:::

::: solution exr:f4-09-why-floor
Hai chọi hai có sáu lần chia, nên khoảng cách rộng nhất đạt bởi một trong số đó và giá trị p một phía nhỏ nhất là một trong sáu, khoảng 0.17. Bốn chọi bốn có bảy mươi lần chia, nên giá trị p một phía nhỏ nhất là một trong bảy mươi, khoảng 0.014, dưới mức 0.05. Cái sàn của giá trị p là một chia cho số lần chia, mà được đặt bởi cỡ mẫu, nên một nghiên cứu rất nhỏ không thể tạo một giá trị p nhỏ dù các nhóm tách ra gọn tới đâu; bạn cần nhiều đơn vị hơn để giành một cái đuôi mịn hơn.
:::

::: hint exr:f4-09-full-by-hand
Sáu giá trị tăng theo bước ba, nên mỗi lần chia cho một hiệu nguyên và phân bố không cân quanh không. Hãy tính tổng xử lí cho mỗi trong hai mươi lần chia, trừ đi tổng đối chứng, và chia cho ba. Nhóm xử lí quan sát được, 11, 17 và 20, không phải ba rễ dài nhất, nên kết quả thật sẽ không phải khoảng cách rộng nhất.
:::

::: answer exr:f4-09-full-by-hand
Trung bình xử lí quan sát được là 16 và trung bình đối chứng là 9, một hiệu 7 milimét. Phân bố không chạy từ trừ 9 tới cộng 9 theo bước hai, với số lần chia 1, 1, 2, 3, 3, 3, 3, 2, 1, 1 từ trừ 9 lên tới cộng 9. Kết quả thật cộng 7 đạt bởi các lần chia tại cộng 7 và cộng 9, hai trong hai mươi, nên giá trị p một phía là 0.10; phép đếm hai phía thêm các lần soi gương tại trừ 7 và trừ 9 cho bốn trong hai mươi, 0.20. Nhóm xử lí dẫn trước, nhưng một giá trị p một phía 0.10 là yếu, và sáu cây con không thể mang một lời khẳng định chắc chắn; kết quả chỉ về hướng đó và đòi một thử nghiệm lớn hơn.
:::

::: hint exr:f4-09-your-own
Hãy chọn một phép so bạn có thể đo vài lần ở mỗi nhóm, và viết phía xuống trước khi bắt đầu. Gộp mọi phép đo, rồi chia hai nhãn trên chúng; nếu mỗi nhóm có ba hay bốn thành viên bạn có thể liệt kê mọi lần chia, nếu không hãy rút nhiều lần chia ngẫu nhiên. Cho điểm hiệu hai trung bình cho mỗi lần chia, đếm bao nhiêu lần vươn tới kết quả thật của bạn, và giữ cỡ mẫu trong tầm mắt khi bạn đọc giá trị p.
:::

::: answer exr:f4-09-your-own
Một bài viết tốt nêu câu hỏi và phía trước mọi dữ liệu, cho thấy hai nhóm nhỏ và hiệu hai trung bình của chúng, và dựng phân bố không bằng cách xáo các nhãn, liệt kê mọi lần chia cho một nghiên cứu nhỏ. Nó cho giá trị p như phần của các lần chia cực đoan bằng kết quả, nêu tên cỡ mẫu, và nói rõ con số chống đỡ và không chống đỡ cho điều gì, với cái sàn đặt bởi số lần chia được giữ trong đầu.
:::
