---
title: Lời giải
source: content/F4-experiments-and-statistics/13-many-groups/solutions.md
source_hash: f6cfa7ba
translator: agent:f4-ch13
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f4-13-ready
1. Phương sai đo các giá trị tản quanh trung bình của chúng xa đến đâu. Bạn lấy độ lệch của mỗi giá trị so với trung bình, bình phương lên, cộng các bình phương, và chia cho một ít hơn số đếm.
2. Một giá trị p nhỏ nói kết quả sẽ hiếm nếu các nhóm thật ra giống nhau, nên nó là bằng chứng rằng chúng không phải vậy.
3. Phép thử t cân khác biệt giữa hai trung bình nhóm với độ trải trong các nhóm.
4. Cơ hội không có mặt sấp trong hai lần gieo là $0.95 \times 0.95 = 0.9025$, khoảng 0.90.
5. $0.95 \times 0.95 = 0.9025$.
:::

## Tự kiểm

::: answer chk:f4-13-count-pairs
Năm nhóm làm thành $5 \times 4 / 2 = 10$ cặp, nên có mười phép thử để chạy nếu bạn thử mọi cặp.
:::

::: answer chk:f4-13-which-spread
Độ trải giữa nhóm là độ tản của bốn trung bình nhóm, chạy từ 13 đến 21. Độ trải trong nhóm là độ tản của các cây bên trong một nhóm, khoảng 4 xentimét. Độ trải giữa nhóm lớn hơn ở đây.
:::

::: answer chk:f4-13-read-f
Một F bằng 1.1 là gần một, nên các nhóm trông không tản hơn mức biến thiên trong nhóm do tình cờ sẽ làm, và có ít dấu hiệu của một khác biệt thật. Một F bằng 9.0 là trên hẳn một, nên các nhóm cách xa nhau hơn biến thiên trong nhóm giải thích nổi, một dấu hiệu mạnh rằng chúng khác nhau.
:::

::: answer chk:f4-13-count-df
Với $k = 6$ và $n = 48$, số đếm giữa nhóm là $k - 1 = 5$ và số đếm trong nhóm là $n - k = 42$. Chúng cộng thành $47$, chính là $n - 1$, đúng như phải vậy.
:::

::: answer chk:f4-13-planned
Mục tiêu đòi ba so sánh, mỗi loại phân chọi đối chứng. Đó ít hơn sáu cặp của bốn nhóm, vì các so sánh giữa ba loại phân không phải cái nghiên cứu đặt ra để hỏi.
:::

## Nhớ lại

::: answer chk:f4-13-recall
1. Mỗi phép thử mang cơ hội báo động giả riêng, nên qua nhiều phép thử cơ hội ít nhất một cái kêu khác biệt tăng theo số phép thử.
2. Nó tách độ trải thành một phần giữa nhóm, độ tản của các trung bình nhóm quanh trung bình chung, và một phần trong nhóm, độ tản của các số đo quanh trung bình nhóm của chính chúng.
3. Thống kê F là tỉ số của trung bình bình phương giữa nhóm trên trung bình bình phương trong nhóm. Một giá trị gần một nghĩa là các nhóm trông không tản hơn mức biến thiên trong nhóm sẽ làm; một giá trị trên hẳn một nghĩa là chúng cách xa nhau hơn biến thiên trong nhóm giải thích nổi.
4. Số đếm giữa nhóm là một ít hơn số nhóm, $k - 1$, và số đếm trong nhóm là tổng số số đo trừ số nhóm, $n - k$.
5. Một F có ý nghĩa nói các nhóm không đều giống nhau. Nó không nói nhóm nào khác nhóm nào.
6. Một so sánh định trước là một khác biệt giữa các nhóm được đặt tên trước khi bạn thấy dữ liệu; vài so sánh định trước giữ đống cơ hội báo động giả nhỏ và để lại nhiều lực hơn để thấy một tác động thật so với thử mọi cặp.
:::

## Bài tập

::: answer exr:f4-13-count-pairs
1. $3 \times 2 / 2 = 3$. 2. $5 \times 4 / 2 = 10$. 3. $8 \times 7 / 2 = 28$.
:::

::: solution exr:f4-13-count-pairs
Mỗi cặp được đếm một lần bởi quy tắc $k(k-1)/2$. Ba nhóm cho $3 \times 2 / 2 = 3$ cặp, năm nhóm cho $5 \times 4 / 2 = 10$, và tám nhóm cho $8 \times 7 / 2 = 28$. Số đếm leo nhanh hơn số nhóm, vì mỗi nhóm mới ghép cặp với mọi nhóm đã có.
:::

::: answer exr:f4-13-count-df
1. $3$, $16$, tổng $19$. 2. $2$, $27$, tổng $29$. 3. $5$, $18$, tổng $23$.
:::

::: solution exr:f4-13-count-df
Số đếm giữa nhóm là $k - 1$ và số đếm trong nhóm là $n - k$. Với bốn nhóm năm cái, $n = 20$, nên các số đếm là $4 - 1 = 3$ và $20 - 4 = 16$, cộng thành $19 = n - 1$. Với ba nhóm mười cái, $n = 30$, các số đếm là $2$ và $27$, cộng thành $29$. Với sáu nhóm bốn cái, $n = 24$, các số đếm là $5$ và $18$, cộng thành $23$.
:::

::: answer exr:f4-13-mean-square
Trung bình bình phương giữa nhóm là $120 / 3 = 40$, trung bình bình phương trong nhóm là $80 / 16 = 5$, và thống kê F là $40 / 5 = 8$.
:::

::: solution exr:f4-13-mean-square
Một trung bình bình phương là một tổng bình phương trên bậc tự do của nó. Trung bình bình phương giữa nhóm là $120 / 3 = 40$ và trung bình bình phương trong nhóm là $80 / 16 = 5$. Thống kê F là tỉ số của chúng, $40 / 5 = 8$, trên hẳn một, nên các nhóm trông cách xa nhau hơn biến thiên trong nhóm giải thích.
:::

::: answer exr:f4-13-read-f-values
1. Giá trị 0.9 gần một nhất, cái bạn mong đợi khi không có khác biệt thật. 2. Giá trị 30.0 cho dấu hiệu mạnh nhất của một khác biệt. 3. Một F dưới một nghĩa là độ trải giữa nhóm nhỏ hơn độ trải trong nhóm, cái không là bằng chứng gì của một khác biệt.
:::

::: solution exr:f4-13-read-f-values
1. Không có tác động của phân hai độ trải cỡ bằng nhau, nên F cỡ một; 0.9 là giá trị gần cái đó nhất. 2. F lớn hơn ngồi xa hơn ngoài đuôi phải, nên 30.0 là dấu hiệu mạnh nhất rằng các nhóm khác nhau. 3. Một F dưới một nói các trung bình nhóm còn gần nhau hơn mức biến thiên trong nhóm tự nó sẽ tản chúng, nên không có gì ở đó để gọi là một khác biệt.
:::

::: answer exr:f4-13-which-is-bigger
1. Độ trải giữa nhóm là độ tản của ba trung bình, 10, 11 và 10.5; độ trải trong nhóm là độ tản bên trong một nhóm, khoảng 6 xentimét. 2. Độ trải trong nhóm lớn hơn. 3. Thống kê F sẽ gần một, vì các trung bình ngồi trong bề rộng của độ tản trong nhóm.
:::

::: solution exr:f4-13-which-is-bigger
Ba trung bình chạy qua chỉ 1 xentimét, từ 10 đến 11, trong khi các cây bên trong mỗi nhóm chạy qua khoảng 6 xentimét. Nên độ trải trong nhóm lớn hơn nhiều. Thống kê F cân độ trải giữa nhóm với độ trải trong nhóm, và ở đây cái thứ nhất nhỏ bên cạnh cái thứ hai, nên F gần một và các nhóm không cho dấu hiệu khác nhau.
:::

::: answer exr:f4-13-false-alarm-four
1. $0.95^6 = 0.74$. 2. $1 - 0.74 = 0.26$, khoảng một phần tư. 3. Với ba phép thử, $0.95^3 = 0.86$, nên rủi ro ít nhất một báo động giả là $1 - 0.86 = 0.14$, thấp hơn với sáu phép thử.
:::

::: solution exr:f4-13-false-alarm-four
Mỗi phép thử lặng với cơ hội 0.95 và các phép thử tách rời nhau, nên cả sáu lặng với cơ hội $0.95^6 = 0.74$, và ít nhất một kêu khác biệt với cơ hội $1 - 0.74 = 0.26$. Giữa ba nhóm chỉ có ba cặp, nên cả ba lặng với cơ hội $0.95^3 = 0.86$ và rủi ro một báo động giả là $1 - 0.86 = 0.14$. Ít nhóm hơn nghĩa là ít cặp hơn và một đống cơ hội nhỏ hơn, nên rủi ro giảm.
:::

::: answer exr:f4-13-bonferroni-level
1. $0.05 / 5 = 0.01$. 2. $0.05 / 10 = 0.005$. 3. Mức càng thấp, một khác biệt thật càng phải gắng sức hơn để được gọi, nên cơ hội bỏ lỡ một cái tăng.
:::

::: solution exr:f4-13-bonferroni-level
Hiệu chỉnh Bonferroni thử mỗi so sánh ở cả mức chia cho số so sánh. Với năm so sánh đó là $0.05 / 5 = 0.01$, và với mười là $0.05 / 10 = 0.005$. Mỗi phép thử giờ khắt khe hơn, nên bộ giữ rủi ro năm phần trăm của nó, nhưng một khoảng cách thật phải vượt một thanh cao hơn, cái nâng cơ hội một khác biệt thật không được gọi.
:::

::: answer exr:f4-13-full-anova
Các trung bình là 5, 8 và 11, và trung bình chung là 8. Tổng bình phương trong nhóm là 6 và tổng bình phương giữa nhóm là 72. Chia cho bậc tự do cho ra một trung bình bình phương trong nhóm $6 / 9 = 0.67$ và một trung bình bình phương giữa nhóm $72 / 2 = 36$, nên thống kê F là khoảng $36 / 0.67 = 54$.
:::

::: solution exr:f4-13-full-anova
Nhóm 1 có trung bình 5, nhóm 2 trung bình 8, nhóm 3 trung bình 11, và trung bình chung của cả mười hai là 8. Trong mỗi nhóm bốn độ lệch là $-1, 0, 1, 0$, bình phương và cộng thành 2 mỗi nhóm, nên tổng bình phương trong nhóm là $3 \times 2 = 6$ trên $12 - 3 = 9$ bậc tự do, một trung bình bình phương khoảng 0.67. Các trung bình nhóm lệch khỏi trung bình chung các lượng $-3, 0$ và $3$, nên tổng bình phương giữa nhóm là $4 \times (9 + 0 + 9) = 72$ trên $3 - 1 = 2$ bậc tự do, một trung bình bình phương 36. Thống kê F là $36 / 0.67 = 54$, xa trên một, nên ba nhóm khác nhau nhiều hơn biến thiên trong nhóm giải thích nổi.
:::

::: answer exr:f4-13-interpret-report
1. Số đếm giữa nhóm bằng 3 nghĩa là bốn nhóm, và số đếm trong nhóm bằng 36 nghĩa là $36 + 4 = 40$ con vật, mười mỗi nhóm. 2. Bốn chế độ ăn không đều giống nhau về khối lượng tăng trung bình. 3. Nó không nói chế độ ăn nào khác nhau; các tác giả nên chạy các so sánh họ đã định, với một hiệu chỉnh theo số của chúng.
:::

::: solution exr:f4-13-interpret-report
Bậc tự do thứ nhất là $k - 1 = 3$, nên có bốn chế độ ăn, và cái thứ hai là $n - k = 36$, nên $n = 40$ con vật, mười mỗi chế độ ăn. Giá trị p nhỏ nói bốn chế độ ăn không đều giống nhau về khối lượng tăng trung bình. Nó dừng ở đó: nó không nói liệu mỗi chế độ ăn có khác mọi chế độ khác, hay cái nào tăng nhiều nhất. Để tìm cái đó, các tác giả đi tiếp tới các so sánh nghiên cứu được lập để làm, mỗi cái thử ở một mức đã hiệu chỉnh sao cho bộ giữ rủi ro toàn cục của nó.
:::

::: answer exr:f4-13-why-within-yardstick
1. Độ trải trong nhóm là biến thiên giữa các đơn vị được cùng một cách xử lí, cái còn lại khi không có tác động của phân. 2. Một loại phân dịch chuyển cả nhóm lên hay xuống mà không thay đổi cách các đơn vị của một nhóm khác nhau giữa chúng. 3. Nếu độ trải trong nhóm lớn bên cạnh các khoảng cách giữa các trung bình, thống kê F sẽ gần một, nên các nhóm sẽ không cho dấu hiệu khác nhau.
:::

::: solution exr:f4-13-why-within-yardstick
1. Các đơn vị trong một nhóm đều nhận cùng một cách xử lí, nên độ tản của chúng là biến thiên sinh học thô vốn có mặt dù cách xử lí làm gì, cái làm nó thành thước đo đúng cho biến thiên thường. 2. Một loại phân có tác dụng nâng hay hạ cả một nhóm, cái dịch trung bình nhóm và vậy độ trải giữa nhóm, nhưng nó không thay đổi cách các đơn vị trong nhóm đó tản quanh trung bình của chính chúng. 3. Thống kê F là độ trải giữa nhóm trên độ trải trong nhóm, nên một độ trải trong nhóm lớn ở mẫu của tỉ số đẩy F về một, và phép thử không tìm ra khác biệt ngay cả khi các trung bình hơi cách nhau.
:::

::: answer exr:f4-13-estimate-year
1. $0.95^{14} = 0.49$, một chút dưới một nửa, nên khoảng 14 phép thử. 2. $1 - 0.95^{40} = 0.87$, khoảng chín phần mười. 3. Một phòng thí nghiệm chạy nhiều phép thử và chỉ báo những cái có ý nghĩa sẽ chất đầy báo cáo của nó bằng báo động giả.
:::

::: solution exr:f4-13-estimate-year
1. Mọi phép thử lặng với cơ hội $0.95$ nâng lên số phép thử, và một báo động giả dễ xảy ra hơn là không một khi cái đó rơi xuống dưới một nửa. Vì $0.95^{13} = 0.51$ và $0.95^{14} = 0.49$, cần khoảng 14 phép thử. 2. Với 40 phép thử, tất cả lặng có cơ hội $0.95^{40} = 0.13$, nên ít nhất một báo động giả có cơ hội $1 - 0.13 = 0.87$, khoảng chín phần mười. 3. Qua một năm nhiều phép thử một báo động giả gần như chắc chắn, nên một phòng thí nghiệm chỉ giữ các kết quả có ý nghĩa báo phần nhiều là nhiễu trừ khi nó hiệu chỉnh theo số phép thử nó chạy.
:::

::: hint exr:f4-13-plan-comparisons
Liệt kê chỉ các so sánh mục tiêu của bạn đặt tên: mỗi loại phân chọi đối chứng. Đếm chúng, rồi hỏi vì sao một phân tích phương sai toàn cục đến trước, và chia mức cho số so sánh định trước giữ bộ thành thật mà không có cái mất lực nặng mà thử mọi cặp sẽ mang tới thế nào.
:::

::: answer exr:f4-13-plan-comparisons
Một kế hoạch tốt đặt tên ba so sánh của mỗi loại phân chọi đối chứng, chạy một phân tích phương sai trước để hỏi liệu bốn nhóm có khác nhau chút nào, và chỉ trên một kết quả có ý nghĩa mới thử ba so sánh định trước, mỗi cái ở một mức chia cho ba. Nó giải thích rằng ba so sánh định trước mất ít lực hơn nhiều so với cả sáu cặp, vì một hiệu chỉnh nhẹ hơn để lại một thanh thấp hơn cho một tác động thật vượt qua.
:::

::: hint exr:f4-13-critique
Đếm các nhóm và các cặp được thử, và tính $1 - 0.95$ nâng lên số cặp để được cơ hội ít nhất một báo động giả. Rồi đặt chọi với cái đó phép thử toàn cục duy nhất các tác giả bỏ qua, và các so sánh định trước với một hiệu chỉnh đáng lẽ theo sau nó.
:::

::: answer exr:f4-13-critique
Một phê bình mạnh đếm các cặp, cho cơ hội báo động giả đã leo cho ngần ấy phép thử, gọi tên phân tích phương sai là phép thử toàn cục duy nhất đáng lẽ đến trước, và trình bày bản viết lại: một phân tích phương sai để hỏi liệu các nhóm có khác nhau chút nào, rồi chỉ các so sánh định trước, mỗi cái ở một mức đã hiệu chỉnh, thay cho cả mạng phép thử t.
:::

::: hint exr:f4-13-df-add-up
Viết số đếm giữa nhóm là $k - 1$ và số đếm trong nhóm là $n - k$, cộng chúng, và nhìn các số hạng $k$ triệt tiêu. Rồi nhớ lại rằng một mẫu gộp $n$ số đo mất một bậc tự do cho trung bình chung của chính nó.
:::

::: answer exr:f4-13-df-add-up
Số đếm giữa nhóm là $k - 1$ và số đếm trong nhóm là $n - k$. Tổng của chúng là $(k - 1) + (n - k) = n - 1$, với các số hạng $k$ triệt tiêu. Một mẫu gộp $n$ số đo có $n - 1$ bậc tự do, vì cố định một trung bình chung dùng hết một trong $n$, nên hai phần của phân tích tính hết cả.
:::

::: hint exr:f4-13-own-data
Chọn một thang chạy hơi dưới giá trị nhỏ nhất của bạn và hơi trên giá trị lớn nhất, và vẽ mọi điểm. Tính mỗi trung bình nhóm, rồi trung bình chung, rồi các tổng bình phương trong nhóm và giữa nhóm, chia mỗi cái cho bậc tự do của nó, và lấy tỉ số. So sánh F bạn được với một.
:::

::: answer exr:f4-13-own-data
Một bản viết tốt cho thấy một đồ thị dải của tất cả các nhóm trên một thang, các trung bình nhóm và trung bình chung, hai tổng bình phương, hai trung bình bình phương và thống kê F, với bậc tự do giữa nhóm và trong nhóm. Nó kết bằng một câu về việc F gần một, trường hợp đó các nhóm không cho dấu hiệu khác nhau, hay trên hẳn một, trường hợp đó chúng khác nhau nhiều hơn biến thiên trong nhóm giải thích nổi.
:::
