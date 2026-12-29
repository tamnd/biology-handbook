---
title: Bài tập
source: content/F5-mathematical-models-in-biology/10-epidemics/exercises.md
source_hash: "663a95aa"
translator: agent:f5-ch10
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Một chiếc máy tính bỏ túi có $e^x$ và $\ln$ là đủ. Mọi thị trấn, trường học và căn bệnh không kèm nguồn đều là bịa ra.

::: exercise exr:f5-10-read-boxes {level=1 kind=context}
Có người vẽ bốn ô thành một hàng: $S$, $E$, $I$, $R$, với một mũi tên liền từ mỗi ô sang ô kế tiếp. Một mũi tên đứt nét có dấu cộng chạy từ $I$ tới mũi tên liền thứ nhất.

1. Ô $E$ có thể là gì?
2. Trong hình vẽ này, một người ở trong $E$ có lây cho người khác được không? Bạn nhìn vào đâu mà biết?
3. Hãy viết bằng lời ô $I$ được gì và mất gì.
:::

::: exercise exr:f5-10-first-numbers {level=1 kind=computation}
Ở một thị trấn 1 200 người, một căn bệnh có $\beta = \qty{0.6}{d^{-1}}$ và $\gamma = \qty{0.2}{d^{-1}}$. Hãy tính thời gian bệnh trung bình của một người, $R_0$, ngưỡng, và thời gian nhân đôi lúc đầu.
:::

::: exercise exr:f5-10-one-step {level=1 kind=computation}
Trong ngôi trường 1 000 người với $\beta = \qty{0.5}{d^{-1}}$ và $\gamma = \qty{0.25}{d^{-1}}$, có 800 người cảm nhiễm, 120 người bệnh và 80 người đã khỏi. Hãy đi một bước một ngày. Rồi thử hàng của bạn bằng cách lấy tổng.
:::

::: exercise exr:f5-10-true-false {level=1 kind=context}
Trong mô hình SIR, câu nào đúng, câu nào sai? Hãy nêu lí do trong một câu.

1. Ở đỉnh dịch không còn ai cảm nhiễm.
2. Ở đỉnh dịch, số người khỏi bằng số người mắc.
3. Khi đợt dịch đã qua, một người bệnh mới có thể khởi động lại nó ngay.
4. Nếu $R_0 = 0.9$ thì không một ai mắc bệnh.
:::

::: exercise exr:f5-10-units-limit {level=2 kind=derivation}
1. Hãy dùng đơn vị để chỉ ra rằng $\beta/\gamma$ là một số thuần tuý và $1/\gamma$ là một khoảng thời gian.
2. Đặt $S = N$ vào phương trình cho $\mathrm{d}I/\mathrm{d}t$. Giải phương trình bạn nhận được. Với $\gamma$ nào thì nó chỉ là phân rã?
:::

::: exercise exr:f5-10-iterate {level=2 kind=computation}
Hãy tìm quy mô cuối cùng với $R_0 = 1.5$ tới hai chữ số thập phân. Bắt đầu từ số đoán 0,6 và làm ít nhất bốn bước. Trong một thị trấn 20 000 người thì còn lại bao nhiêu người?
:::

::: exercise exr:f5-10-r-from-size {level=2 kind=estimation}
Sau một đợt bùng phát của một bệnh mới ở một khu trại 500 người, 200 người đã mắc bệnh. Trước đó không ai có miễn dịch.

1. Hãy tính $R_0$ từ tỉ lệ ấy.
2. Bác sĩ của trại nói: "Vậy trung bình một người bệnh đã lây cho 1,28 người khác." Điều đó có đúng cho cả đợt dịch không?
:::

::: exercise exr:f5-10-school-start {level=2 kind=data}
Ở ngôi trường năm 1978 có 3 em nằm giường vào ngày 0 và 225 em vào ngày 4.

1. Hãy tính tốc độ tăng trưởng mỗi ngày và thời gian nhân đôi.
2. Trong phép khớp ở @sec:a-good-fit-and-a-wrong-forecast, $\beta - \gamma$ là \qty{1.33}{d^{-1}}. Hãy so sánh. Nêu một lí do cho khoảng chênh.
:::

::: exercise exr:f5-10-measles-years {level=2 kind=data}
Số ca sởi được báo cáo ở Anh và xứ Wales, tính bằng nghìn [@ukhsameasles]:

| 1950 | 1951 | 1952 | 1953 | 1954 | 1955 | 1956 | 1957 | 1958 | 1959 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 368 | 616 | 390 | 545 | 147 | 694 | 161 | 634 | 259 | 540 |

1. Hãy tính trung bình của các năm lẻ và của các năm chẵn.
2. Trung bình nào nói được nhiều hơn về số trẻ sinh ra mỗi năm: một trong hai số ấy, hay trung bình của cả mười năm?
3. Giả sử gần như đứa trẻ nào cũng mắc sởi một lần, và mỗi năm có 700 000 trẻ ra đời. Khoảng bao nhiêu phần số ca đã được báo cáo?
:::

::: exercise exr:f5-10-half-speed {level=2 kind=computation}
Trong ngôi trường 1 000 người với mười người bệnh lúc đầu, hãy giảm cả hai tốc độ đi một nửa: $\beta = \qty{0.25}{d^{-1}}$ và $\gamma = \qty{0.125}{d^{-1}}$. Không chạy lại, hãy dự đoán: ngày của đỉnh dịch, độ cao của đỉnh, và số người không bao giờ nhiễm. Các giá trị cũ là ngày 17,5, 158 và 200.
:::

::: exercise exr:f5-10-design-blood {level=2 kind=context}
Một phần ba số học sinh của một ngôi trường không mắc bệnh trong một đợt dịch. Có hai cách giải thích: (A) phần ba này đã có miễn dịch từ trước, (B) không ai có miễn dịch, và bệnh lây yếu. Một xét nghiệm máu có thể cho biết một người đã từng gặp mầm bệnh này hay chưa. Hãy lập kế hoạch một nghiên cứu phân biệt A với B: bạn xét nghiệm ai, khi nào, và mỗi cách giải thích dự đoán điều gì? Nêu một kết quả chống lại cả hai.
:::

::: exercise exr:f5-10-judge-news {level=2 kind=context}
Một tờ báo viết về một thị trấn bịa ra: "Các nhà toán học dự báo 80 phần trăm dân số sẽ mắc bệnh. Rốt cuộc chỉ có 45 phần trăm. Mô hình là vô dụng." Dự báo ấy lấy $R_0 = 2$ từ tuần đầu. Sang tuần thứ hai, thị trấn đóng cửa trường học và huỷ hội chợ. Hãy đánh giá lời khẳng định trong bốn hoặc năm câu. Điều gì *mới* cho thấy mô hình là tồi?
:::

::: exercise exr:f5-10-luck {level=3 kind=derivation}
Một người bệnh tới một nơi mà ai cũng cảm nhiễm. Trong một khoảng thời gian ngắn, một trong hai việc xảy ra trước: người ấy lây cho một người khác, với xác suất $\beta/(\beta + \gamma)$, hoặc khỏi bệnh. Gọi $q$ là xác suất để đợt dịch bắt đầu từ một người tình cờ tắt đi.

1. Hãy giải thích phương trình
$$ q = \frac{\gamma}{\beta + \gamma} + \frac{\beta}{\beta + \gamma} q^2. $$
2. Giải nó với $R_0$ lớn hơn 1. Với $R_0 = 2$ thì $q$ bằng bao nhiêu?
3. Hãy chơi bằng một con xúc xắc hoặc đồng xu với $R_0 = 2$: 30 đợt dịch, và dừng mỗi đợt khi có 0 hoặc 20 người bệnh. So sánh.
:::

::: exercise exr:f5-10-small-outbreaks {level=3 kind=derivation}
Với $x$ nhỏ, hàm mũ gần bằng một tổng ngắn: $e^{-x} \approx 1 - x + x^2/2$. Hãy dùng nó trong phương trình của quy mô cuối cùng để tìm một công thức cho $z$ khi $R_0$ lớn hơn 1 một chút. Thử công thức ở $R_0 = 1.1$, nơi giá trị chính xác là 0,176, và ở $R_0 = 2$. Từ đâu nó thôi có ích, và vì sao?
:::

::: exercise exr:f5-10-births {level=3 kind=derivation}
Hãy cho mô hình có trẻ sinh ra: mỗi ngày có $b$ đứa trẻ đi vào $S$, và cũng bấy nhiêu người ở mọi lứa tuổi rời cả ba ô, theo tỉ lệ với độ lớn của mỗi ô. Hãy tìm mức mà ở đó $I$ lớn hơn 0 và không còn gì thay đổi. Chỉ ra rằng $S$ ở mức ấy nằm gần ngưỡng cũ khi một đời người dài hơn nhiều so với thời gian bệnh. Điều này nói gì về bệnh sởi ở một đất nước lớn trước khi có vaccine?
:::
