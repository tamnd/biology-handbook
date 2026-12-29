---
title: Bài tập
source: content/F5-mathematical-models-in-biology/12-small-numbers/exercises.md
source_hash: "e3cd72eb"
translator: agent:f5-ch12
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Trước hết hãy nói cái gì được đếm, và điều gì làm nó tăng hay giảm một đơn vị. Máy tính bỏ túi là đủ cho mọi bài, trừ bài cuối.

::: exercise exr:f5-12-one-row {level=1 kind=computation}
Một gene tạo ra 0,6 RNA thông tin trong một phút, và mỗi RNA thông tin có xác suất 0,2 bị phá huỷ trong một phút. Lúc này một tế bào chứa 5 RNA thông tin.

1. Số trung bình khi ổn định là bao nhiêu?
2. Tổng tốc độ của các bước lúc này là bao nhiêu?
3. Xác suất để bước tiếp theo là bước lên là bao nhiêu?
4. Trung bình phải chờ bao lâu đến bước tiếp theo?
:::

::: exercise exr:f5-12-empty-cells {level=1 kind=computation}
Một protein ức chế có trung bình 3 bản sao trong một tế bào, và số đếm của nó tuân theo phân phối Poisson.

1. Tỉ lệ tế bào không chứa bản sao nào là bao nhiêu?
2. Tỉ lệ tế bào chứa đúng 3 bản sao là bao nhiêu?
3. Bạn chờ đợi bao nhiêu tế bào không có bản sao nào trong một khuẩn lạc 1 000 000 tế bào?
4. Điều này nói gì về câu "gene này tắt ở chủng này"?
:::

::: exercise exr:f5-12-read-the-dots {level=1 kind=data}
Hãy nhìn @fig:f5-12-yeast-messages.

1. Nhóm gene nào phù hợp với đường đứt đoạn?
2. Với *GAL7*, trung bình là 10,6 và độ lệch chuẩn là 9,9 [@gandhi2011]. Hãy tính phương sai và tỉ số.
3. Bạn chờ đợi độ lệch chuẩn bao nhiêu cho trung bình 10,6, nếu RNA thông tin đến từng cái một?
:::

::: exercise exr:f5-12-which-model {level=1 kind=context}
Với mỗi trường hợp, hãy nói bạn sẽ dùng phương trình trơn hay các bước ngẫu nhiên, và nêu một lí do.

1. Đường tan trong một tách trà.
2. Bảy con vật cuối cùng của một loài hiếm.
3. Một virus trong tuần đầu sau khi một khách đi đường đã nhiễm đến một thị trấn.
4. Cũng virus ấy khi 20 000 người đã nhiễm.
:::

::: exercise exr:f5-12-same-steps {level=1 kind=context}
Một người chạy phương pháp của Gillespie hai lần với cùng các tốc độ và được hai lịch sử khác nhau. Người ấy nói: "Chương trình bị hỏng rồi." Bạn trả lời thế nào? Người ấy có thể thử chương trình bằng cách nào?
:::

::: exercise exr:f5-12-play-three-rounds {level=2 kind=computation}
Một đàn có 2 con cái, với tốc độ sinh $b = 0.3$ và tốc độ chết $d = 0.2$ trong một năm cho mỗi con. Hãy chơi ba vòng theo phương pháp của Gillespie. Các số ngẫu nhiên cho thời gian chờ là 0,50, 0,20 và 0,80. Các số cho bước là 0,90, 0,10 và 0,70, và một số nhỏ hơn phần của sinh cho một lần sinh.

1. Lập bảng với tổng tốc độ, thời gian chờ, thời gian và bước.
2. Phần của sinh là bao nhiêu, và vì sao nó như nhau ở mọi hàng?
3. Với số đếm nào thì tổng tốc độ bằng không, và khi đó phương pháp làm gì?
:::

::: exercise exr:f5-12-founders-needed {level=2 kind=computation}
Một dự án sẽ đưa các con cái của một loài chim hiếm đến một hòn đảo. Các tốc độ dự kiến là $b = 0.30$ và $d = 0.20$ trong một năm cho mỗi con cái.

1. Xác suất để dòng dõi của một con cái tuyệt chủng là bao nhiêu?
2. Cần bao nhiêu con cái để xác suất mất cả đàn xuống dưới 1 phần 100?
3. Cần bao nhiêu con nếu $d$ là 0,28?
4. Mối nguy nào còn thiếu trong các đáp án của bạn?
:::

::: exercise exr:f5-12-balance-of-noise {level=2 kind=data}
Ở chủng RP22 của @sec:two-colours-in-one-cell, phần riêng của độ nhiễu là 0,25 và phần chung là 0,33 khi protein ức chế hoạt động. Khi protein ức chế đã được gỡ ra, chúng là 0,063 và 0,098 [@elowitz2002].

1. Tính tổng độ nhiễu ở cả hai trạng thái.
2. Phần riêng chiếm tỉ lệ bao nhiêu trong bình phương của tổng, ở cả hai trạng thái?
3. Lượng protein tăng khoảng 33 lần. Nếu phần riêng giảm theo một chia cho căn bậc hai của số đếm, bạn chờ đợi giá trị nào khi đi từ 0,25? Hãy nêu một lí do cho khoảng cách so với 0,063.
:::

::: exercise exr:f5-12-wait-and-see {level=2 kind=derivation}
Trong một quần thể, sinh và chết có cùng tốc độ $b$ cho mỗi cá thể. Gọi $q(t)$ là xác suất để dòng dõi của một cá thể đã mất trước thời điểm $t$.

1. Chứng tỏ rằng $dq/dt = b\,(1 - q)^2$.
2. Kiểm tra rằng $q = b t/(1 + b t)$ là nghiệm của phương trình này và bắt đầu từ 0.
3. Với $b = 0.25$ trong một năm, xác suất ấy là bao nhiêu sau 4, sau 20 và sau 100 năm?
4. Điều gì xảy ra sau một thời gian dài, và trong lúc đó trung bình ra sao?
:::

::: exercise exr:f5-12-judge-the-headline {level=2 kind=context}
Một tờ báo tưởng tượng viết: "Trường nhỏ là tốt nhất." Chín trong mười trường có điểm cao nhất là trường nhỏ. Một độc giả nhận thấy tám trong mười trường có điểm *thấp nhất* cũng là trường nhỏ.

1. Giải thích cả hai danh sách bằng quy tắc về độ tản tương đối.
2. Bạn sẽ kiểm tra thế nào xem trường nhỏ có lợi thế thật hay không?
3. Ở chỗ nào trong chương này người ta cũng dễ mắc lỗi ấy?
:::

::: exercise exr:f5-12-design-two-colours {level=2 kind=context}
Bạn nghĩ rằng các tế bào của một lá cà chua khác nhau ở mức độ đọc một gene. Bạn có thể đưa gene của hai màu vào cây cà chua.

1. Hãy thiết kế thí nghiệm. Bạn đặt gì sau promoter nào, và bạn đo gì trong mỗi tế bào?
2. Các chấm sẽ trông thế nào nếu các tế bào lá chỉ khác nhau về kích thước?
3. Làm sao bạn biết bao nhiêu phần của bề ngang đám mây là do máy ảnh?
:::

::: exercise exr:f5-12-samples-and-cultures {level=2 kind=data}
Một lớp học đếm cây mầm màu nhạt. Bảng A có số đếm từ tám nắm hạt lấy trong cùng một túi hạt đã trộn: 4, 2, 5, 3, 6, 3, 5 và 4. Bảng B có số đếm từ tám cây, mỗi cây có quả riêng: 0, 0, 12, 0, 1, 0, 19 và 0. Các con số này được đặt ra.

1. Tính trung bình, phương sai và tỉ số cho mỗi bảng. Khi tính phương sai, hãy chia cho 7.
2. Bảng nào trông như các sự kiện đến từng cái một?
3. Hãy giải thích bảng còn lại bằng một điều liên quan đến cây mẹ và cây con.
:::

::: exercise exr:f5-12-bursts {level=3 kind=derivation}
Một gene tạo RNA thông tin theo từng đợt. Trong một khoảng ngắn $dt$, một đợt đến với xác suất $k\,dt$, và mỗi đợt tạo ra $B$ RNA thông tin cùng lúc. Mỗi RNA thông tin bị phá huỷ riêng với tốc độ $g$.

1. Tìm trung bình khi ổn định từ một phương trình cho trung bình.
2. Tìm một phương trình cho trung bình của $n^2$. Khi $n$ thành $n + B$, bình phương tăng thêm $2nB + B^2$. Khi $n$ thành $n - 1$, nó thay đổi một lượng $-2n + 1$.
3. Chứng tỏ rằng khi ổn định, phương sai chia cho trung bình là $(B + 1)/2$. Thử lại với $B = 1$.
4. Giá trị $B$ nào ứng với trung bình 40 và phương sai 1 600 [@raj2006]? Vì sao đây chỉ là một chỉ dẫn thô?
:::

::: exercise exr:f5-12-upper-limit {level=3 kind=derivation}
Một đàn con cái sống trên một hòn đảo chỉ đủ chỗ cho 2 con. Khi có 1 con cái, một lần sinh có tốc độ $b$ và một lần chết có tốc độ $d$. Khi có 2 con cái thì không có lần sinh nào, và một lần chết đến với tốc độ $2d$. Gọi $T_1$ và $T_2$ là thời gian trung bình cho đến khi cả đàn mất, tính từ 1 và từ 2 con cái.

1. Giải thích vì sao $T_2 = 1/(2d) + T_1$.
2. Viết một phương trình cùng loại cho $T_1$ và giải cả hai.
3. Với $b = 0.2845$ và $d = 0.2350$ trong một năm, một đàn 1 con tồn tại trung bình bao lâu?
4. Giới hạn đã thay đổi điều gì? Bạn chờ đợi điều gì khi có chỗ cho 100 con?
:::

::: exercise exr:f5-12-project-program {level=3 kind=data}
Hãy viết một chương trình cho phương pháp của Gillespie, bằng ngôn ngữ lập trình nào bạn biết. Dùng gene có $k = 0.4$ và $g = 0.1$ trong một phút.

1. Cho 1 000 tế bào bắt đầu không có RNA thông tin nào và theo dõi mỗi tế bào trong 60 phút. Vẽ biểu đồ cột của các số đếm lúc kết thúc.
2. So sánh nó với phân phối Poisson có trung bình 4. Tính trung bình, phương sai và tỉ lệ tế bào trống.
3. Bây giờ hãy cho RNA thông tin mất nhanh hơn khi có nhiều: dùng tốc độ $g\,n/4$ cho mỗi RNA thông tin thay cho $g$. Phương sai có còn bằng trung bình không?
4. Viết ba câu mà một người khác cần để lặp lại lần chạy của bạn.
:::
