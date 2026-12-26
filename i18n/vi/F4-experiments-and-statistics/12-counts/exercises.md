---
title: Bài tập
source: content/F4-experiments-and-statistics/12-counts/exercises.md
source_hash: 2007ee3c
translator: agent:f4-ch12
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi bài, hãy hỏi: tôi đã quan sát gì, không hiệu ứng sẽ cho gì, và khoảng chênh so với ngẫu nhiên lớn thế nào?

::: exercise exr:f4-12-proportion-se {level=1 kind=computation}
Trong 250 con ruồi, 90 con mang một dấu cánh.

1. Tính tỉ lệ mẫu mang dấu.
2. Tính sai số chuẩn của nó.
3. Cho một khoảng 95 phần trăm thô, hai sai số chuẩn mỗi phía.
:::

::: exercise exr:f4-12-ratio-chi {level=1 kind=computation}
Một phép lai dự đoán một chia một trên một của cây cao và cây thấp. Trong 100 cây, 58 cây cao và 42 cây thấp, nên quy tắc dự đoán 50 và 50.

1. Tính thống kê khi bình phương.
2. Nói kiểm định có bao nhiêu bậc tự do.
3. Nói thống kê nằm trên hay dưới mốc 3.84, và điều đó nghĩa gì cho quy tắc một trên một.
:::

::: exercise exr:f4-12-read-table {level=1 kind=data}
Hạt được gieo có xử lí và không xử lí, và mỗi hạt hoặc nảy mầm hoặc không. Hàng có xử lí giữ 80 nảy mầm và 20 không; hàng không xử lí giữ 60 nảy mầm và 40 không.

1. Cho hai tổng hàng, hai tổng cột và tổng chung.
2. Cho tỉ lệ nảy mầm trong mỗi hàng.
3. Nói trong một câu hai tỉ lệ có gợi ý một liên kết không.
:::

::: exercise exr:f4-12-expected-cell {level=1 kind=computation}
Dùng bảng của @exr:f4-12-read-table, với các tổng hàng 100 và 100, các tổng cột 140 nảy mầm và 60 không, và một tổng chung 200.

1. Tính số đếm kì vọng trong ô có xử lí và nảy mầm nếu gieo và nảy mầm không liên kết.
2. Tính số đếm kì vọng cho ô có xử lí và không nảy mầm.
3. Kiểm tra hai số đếm kì vọng của bạn cộng về tổng hàng có xử lí.
:::

::: exercise exr:f4-12-spot-small {level=1 kind=context}
Một bảng hai nhân hai có các tổng hàng 10 và 10 và các tổng cột 17 và 3, với một tổng chung 20.

1. Tính số đếm kì vọng cho mỗi ô trong cột có tổng 3.
2. Nói kiểm định khi bình phương có an toàn ở đây không.
3. Gọi tên kiểm định để dùng thay vào, và nói tại sao.
:::

::: exercise exr:f4-12-dihybrid {level=2 kind=computation}
Một phép lai hai cặp tính trạng dự đoán một chia chín trên ba trên ba trên một qua bốn nhóm. Trong 160 cây quy tắc dự đoán 90, 30, 30 và 10, và các số đếm ra 88, 34, 28 và 10.

1. Tính thống kê khi bình phương, từng số hạng một.
2. Nói kiểm định có bao nhiêu bậc tự do.
3. Mốc 0.05 cho ba bậc tự do là 7.81. Nói các số đếm có khớp với quy tắc chín trên ba trên ba trên một không.
:::

::: exercise exr:f4-12-drug-table {level=2 kind=computation}
Một thử nghiệm vắc-xin cho bảng hai nhân hai này. Các con vật được tiêm: 20 nhiễm, 80 sạch. Các con vật không tiêm: 40 nhiễm, 60 sạch.

1. Tính các tổng hàng, các tổng cột và tổng chung.
2. Tính bốn số đếm kì vọng theo không liên kết, và thống kê khi bình phương.
3. Với một bậc tự do và mốc 3.84, nói vắc-xin có liên kết với nhiễm không, và cho tỉ lệ nhiễm trong mỗi nhánh.
:::

::: exercise exr:f4-12-sample-size {level=2 kind=estimation}
Một tỉ lệ gần một nửa, nên sai số chuẩn của nó khoảng $\sqrt{0.25 / n}$.

1. Ước lượng cỡ mẫu cần cho một sai số chuẩn gần 0.05.
2. Ước lượng cỡ mẫu cần cho một sai số chuẩn gần 0.025.
3. Nói hai đáp án cho thấy gì về việc sai số chuẩn giảm nhanh thế nào khi mẫu lớn lên.
:::

::: exercise exr:f4-12-se-shape {level=2 kind=derivation}
Tử số của sai số chuẩn của một tỉ lệ là $\hat{p}(1 - \hat{p})$.

1. Tính $\hat{p}(1 - \hat{p})$ tại $\hat{p} = 0.1$, tại $0.3$ và tại $0.5$.
2. Nói giá trị lớn nhất ở đâu, và lập luận từ hình dạng tại sao một tỉ lệ gần một nửa là bất định nhất.
3. Nói chuyện gì xảy ra với sai số chuẩn khi tỉ lệ gần 0 hoặc 1, và tại sao điều đó hợp với ý tưởng về một số đếm.
:::

::: exercise exr:f4-12-link-not-cause {level=2 kind=context}
Một khảo sát 1000 người thấy việc uống cà phê và một bệnh nào đó liên kết, với một thống kê khi bình phương xa vượt mốc 0.05.

1. Nói giá trị p nhỏ có cho bạn biết gì về cà phê và bệnh.
2. Nói nó không cho bạn biết gì, và gọi tên một lí do hai cái có thể liên kết mà không cái nào gây ra cái kia.
3. Nói loại nghiên cứu nào sẽ cần để kiểm định xem cà phê có gây ra bệnh không, dựa vào phép thử công bằng của các chương trước.
:::

::: exercise exr:f4-12-germination-compare {level=2 kind=data}
Hai lô hạt mỗi lô được thử với 200 hạt. Lô A cho 180 nảy mầm, lô B cho 160.

1. Tính tỉ lệ và sai số chuẩn cho mỗi lô.
2. Cho một khoảng thô hai sai số chuẩn mỗi phía cho mỗi lô.
3. Nói hai khoảng có chồng lên nhau không, và điều đó gợi ý gì về một khác biệt giữa các lô.
:::

::: exercise exr:f4-12-three-by-two {level=2 kind=computation}
Bọ cánh cứng từ ba môi trường sống mỗi con sẫm hoặc sáng. Các tổng hàng là 120, 100 và 80 con; các tổng cột là 180 sẫm và 120 sáng; tổng chung là 300.

1. Nói một bảng ba nhân hai có bao nhiêu bậc tự do.
2. Tính số đếm kì vọng trong ô môi trường sống thứ nhất và sẫm theo không liên kết.
3. Tính số đếm kì vọng cho ô môi trường sống thứ nhất và sáng, và kiểm tra hai cái cộng về tổng hàng thứ nhất.
:::

::: exercise exr:f4-12-collect {level=3 kind=data}
Thu một tập số đếm của riêng bạn: mặt tiếp đất của 60 đồng xu tung, tay thuận của 40 người, hoặc chữ số đầu của 50 số nhà trong một con phố.

1. Nêu tỉ lệ bạn sẽ kì vọng trong mỗi nhóm nếu không có gì đáng chú ý xảy ra, và các số đếm tỉ lệ đó dự đoán.
2. Ghi các số đếm quan sát của bạn và tính thống kê khi bình phương so với các số đếm kì vọng.
3. Cho bậc tự do, so thống kê với mốc 0.05 đúng, và viết hai hoặc ba câu về việc các số đếm của bạn có khớp với tỉ lệ kì vọng không.
:::

::: exercise exr:f4-12-critique {level=3 kind=context}
Tìm một bài báo, một tin tức hoặc một sách giáo khoa báo cáo một kiểm định khi bình phương hoặc một bảng liên hợp.

1. Nói bảng liên hợp hai cách phân nhóm nào, và một liên kết giữa chúng sẽ nghĩa là gì.
2. Báo cáo cỡ mẫu và, nếu có, các số đếm kì vọng, và nói kiểm định khi bình phương có an toàn hay cần kiểm định chính xác.
3. Nói các tác giả có giữ liên kết tách khỏi một nguyên nhân không, và họ có cho các tỉ lệ bên cạnh kiểm định để một người đọc có thể phán độ lớn hiệu ứng không.
:::

::: exercise exr:f4-12-df-reason {level=3 kind=derivation}
Một bảng hai nhân hai có bốn lề cố định: cả hai tổng hàng và cả hai tổng cột.

1. Chỉ ra một khi bạn chọn số đếm trong một ô, ba ô kia bị các lề ép.
2. Dùng điều đó để nói tại sao bảng có một bậc tự do.
3. Mở rộng lập luận cho một bảng với ba hàng và hai cột, và nói bạn tự do chọn bao nhiêu số đếm ở đó.
:::
