---
title: Lời giải
source: content/F4-experiments-and-statistics/12-counts/solutions.md
source_hash: a6a89efb
translator: agent:f4-ch12
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f4-12-ready
1. Ba đỏ cho mỗi trắng nghĩa là một trắng trong mỗi bốn hạt, nên xác suất trắng là một trong bốn, 0.25.
2. Ba tím cho mỗi trắng, trong 160, cho 120 tím và 40 trắng.
3. Một giá trị p là xác suất, nếu câu chuyện không hiệu ứng đúng, của một kết quả ít nhất xa không hiệu ứng bằng kết quả bạn thấy. Một giá trị p nhỏ nghĩa là ngẫu nhiên tự thân hiếm khi cho một khoảng chênh lớn thế này.
4. Một bảng 4 hàng và 3 cột có $4 \times 3 = 12$ ô.
5. 35 trong 50 là 35 chia 50, bằng 0.7, hay phân số 7 trong 10.
:::

## Tự kiểm tra

::: answer chk:f4-12-proportion
Tỉ lệ mẫu là $\hat{p} = 36 / 400 = 0.09$. Sai số chuẩn là $\sqrt{0.09 \times 0.91 / 400} = \sqrt{0.00020475} = 0.014$. Một khoảng 95 phần trăm thô là $0.09 \pm 2 \times 0.014$, từ khoảng 0.06 đến 0.12. Nên khoảng 6 đến 12 trong mỗi 100 con bọ mang dấu.
:::

::: answer chk:f4-12-goodness-of-fit
Các số đếm kì vọng là 40 và 40. Thống kê khi bình phương là $(46 - 40)^2 / 40 + (34 - 40)^2 / 40 = 36/40 + 36/40 = 0.9 + 0.9 = 1.8$. Với hai nhóm có một bậc tự do. Một khi bình phương 1.8 nằm dưới mốc 3.84, nên các số đếm khớp với chia một trên một và khoảng chênh là kiểu ngẫu nhiên tạo ra.
:::

::: answer chk:f4-12-expected
Tổng hàng cho đực là 60, tổng cột cho có cánh là 70, và tổng chung là 100. Số đếm kì vọng của đực có cánh theo không liên kết là $60 \times 70 / 100 = 42$. Nên nếu giới tính và dạng cánh không liên kết, bạn sẽ kì vọng 42 trong 60 con đực có cánh.
:::

::: answer chk:f4-12-table
Một bảng hai nhân hai có $(2 - 1) \times (2 - 1) = 1$ bậc tự do. Một khi bình phương 2.9 nằm dưới mốc 3.84, nên không có bằng chứng về một liên kết giữa hình lá và bệnh: một khoảng chênh nhỏ thế này là kiểu ngẫu nhiên tạo ra khi hai cái không liên kết.
:::

::: answer chk:f4-12-small
Số đếm kì vọng cho ô ở hàng 5 và cột 2 là $5 \times 2 / 20 = 0.5$. Cái đó thấp xa dưới 5, nên đường cong khi bình phương không đáng tin cho bảng này. Dùng kiểm định chính xác, cái đếm các xác suất trực tiếp và không cần số đếm lớn.
:::

::: answer chk:f4-12-recall
1. Một số đếm không có thang để lấy trung bình, nên không có trung bình hay độ lệch chuẩn của các giá trị; các cá thể rơi vào các nhóm, tóm tắt là một tỉ lệ, và độ tản của tỉ lệ đó đến từ tỉ lệ và cỡ mẫu dưới dạng một sai số chuẩn.
2. Thống kê khi bình phương là tổng, qua tất cả các nhóm, của khoảng chênh bình phương giữa số đếm quan sát và số đếm kì vọng, mỗi khoảng chênh chia cho số đếm kì vọng. Mỗi số hạng đo một nhóm nằm cách kì vọng của nó bao xa, chia tỉ lệ theo lượng đã kì vọng ở đó.
3. Nhân tổng hàng với tổng cột và chia cho tổng chung.
4. Một kiểm định mức độ phù hợp với bốn nhóm có $4 - 1 = 3$ bậc tự do. Một bảng ba nhân hai có $(3 - 1) \times (2 - 1) = 2$.
5. Nó nói hai cách phân nhóm liên kết, rằng chúng đi cùng nhau nhiều hơn điều ngẫu nhiên tự thân cho. Nó không nói cái này gây ra cái kia, cũng không nói hiệu ứng lớn thế nào.
6. Khi bất kì số đếm kì vọng nào rơi dưới 5, nên đường cong khi bình phương không còn khớp với các xác suất thật.
:::

## Bài tập

::: answer exr:f4-12-proportion-se
1. $\hat{p} = 90 / 250 = 0.36$. 2. $\mathrm{SE} = \sqrt{0.36 \times 0.64 / 250} = 0.030$. 3. Khoảng là $0.36 \pm 0.061$, từ khoảng 0.30 đến 0.42.
:::

::: solution exr:f4-12-proportion-se
Tỉ lệ mang dấu là $90 / 250 = 0.36$. Sai số chuẩn là $\sqrt{0.36 \times 0.64 / 250} = \sqrt{0.2304 / 250} = \sqrt{0.00092160} = 0.030$. Hai sai số chuẩn là $0.061$, nên một khoảng 95 phần trăm thô chạy từ $0.36 - 0.061 = 0.30$ đến $0.36 + 0.061 = 0.42$. Tỉ lệ thật của ruồi mang dấu có khả năng nằm giữa khoảng 30 và 42 trong mỗi 100.
:::

::: answer exr:f4-12-ratio-chi
1. $\chi^2 = 2.56$. 2. Một bậc tự do. 3. Dưới mốc 3.84, nên các số đếm khớp với quy tắc một trên một.
:::

::: solution exr:f4-12-ratio-chi
Các số đếm kì vọng là 50 cao và 50 thấp. Thống kê khi bình phương là $(58 - 50)^2 / 50 + (42 - 50)^2 / 50 = 64/50 + 64/50 = 1.28 + 1.28 = 2.56$. Hai nhóm cho một bậc tự do. Một khi bình phương 2.56 nằm dưới 3.84, nên xác suất của một khoảng chênh lớn thế này theo quy tắc một trên một là trên 0.05, và các số đếm khớp với quy tắc.
:::

::: answer exr:f4-12-read-table
1. Các tổng hàng là 100 và 100, các tổng cột là 140 nảy mầm và 60 không, và tổng chung là 200. 2. Hàng có xử lí nảy mầm ở $80 / 100 = 0.80$; hàng không xử lí ở $60 / 100 = 0.60$. 3. Hai tỉ lệ khác nhau, 0.80 so với 0.60, điều này gợi ý một liên kết, dù cần một kiểm định để cân.
:::

::: solution exr:f4-12-read-table
Cộng hàng có xử lí, $80 + 20 = 100$; hàng không xử lí, $60 + 40 = 100$. Xuống các cột, $80 + 60 = 140$ nảy mầm và $20 + 40 = 60$ không, và tổng chung là $100 + 100 = 200$. Tỉ lệ nảy mầm là $80 / 100 = 0.80$ trong hàng có xử lí và $60 / 100 = 0.60$ trong hàng không xử lí. Các tỉ lệ khác nhau 0.20, điều này gợi ý một liên kết giữa gieo và nảy mầm, nhưng một khác biệt cỡ đó có thể đến từ ngẫu nhiên, nên nó cần kiểm định khi bình phương trước khi bạn tin.
:::

::: answer exr:f4-12-expected-cell
1. $100 \times 140 / 200 = 70$. 2. $100 \times 60 / 200 = 30$. 3. $70 + 30 = 100$, tổng hàng có xử lí.
:::

::: solution exr:f4-12-expected-cell
Ô có xử lí và nảy mầm kì vọng $(\text{tổng hàng}) \times (\text{tổng cột}) / (\text{tổng chung}) = 100 \times 140 / 200 = 70$. Ô có xử lí và không nảy mầm kì vọng $100 \times 60 / 200 = 30$. Hai số đếm kì vọng cộng về $70 + 30 = 100$, tổng hàng có xử lí, điều chúng phải làm, vì các số đếm kì vọng giữ mọi lề.
:::

::: answer exr:f4-12-spot-small
1. Mỗi ô trong cột có tổng 3 kì vọng $10 \times 3 / 20 = 1.5$. 2. Không, kiểm định khi bình phương không an toàn. 3. Dùng kiểm định chính xác, vì một số đếm kì vọng dưới 5 làm đường cong khi bình phương cho một giá trị p sai.
:::

::: solution exr:f4-12-spot-small
Hai ô trong cột có tổng 3 mỗi ô kì vọng $10 \times 3 / 20 = 1.5$, thấp hẳn dưới giới hạn làm việc 5. Thống kê khi bình phương đọc giá trị p của nó từ một đường cong trơn chỉ khớp với các xác suất thật khi các số đếm lớn, nên với một số đếm kì vọng 1.5 đường cong sẽ đánh lạc hướng. Kiểm định chính xác thay vào liệt kê mọi bảng có các lề này, cho mỗi bảng xác suất của nó theo không liên kết, và cộng các xác suất của các bảng ít nhất xa không liên kết bằng bảng đã thấy, cái không cần số đếm lớn.
:::

::: answer exr:f4-12-dihybrid
1. $\chi^2 = 4/90 + 16/30 + 4/30 + 0 = 0.71$. 2. Ba bậc tự do. 3. 0.71 thấp xa dưới 7.81, nên các số đếm khớp với quy tắc chín trên ba trên ba trên một.
:::

::: solution exr:f4-12-dihybrid
Từng số hạng một so với kì vọng 90, 30, 30 và 10: $(88 - 90)^2 / 90 = 4/90 = 0.044$; $(34 - 30)^2 / 30 = 16/30 = 0.533$; $(28 - 30)^2 / 30 = 4/30 = 0.133$; $(10 - 10)^2 / 10 = 0$. Chúng cộng về $\chi^2 = 0.71$. Bốn nhóm cho $4 - 1 = 3$ bậc tự do. Mốc 0.05 cho ba bậc tự do là 7.81, và 0.71 nằm thấp xa dưới nó, nên xác suất của một khoảng chênh lớn thế này theo quy tắc là lớn và các số đếm khớp với chia chín trên ba trên ba trên một.
:::

::: answer exr:f4-12-drug-table
1. Các tổng hàng 100 và 100; các tổng cột 60 nhiễm và 140 sạch; tổng chung 200. 2. Mỗi số đếm kì vọng là 30, 70, 30, 70, và $\chi^2 = 9.52$. 3. 9.52 trên 3.84, nên vắc-xin liên kết với nhiễm; tỉ lệ nhiễm là 0.20 được tiêm so với 0.40 không tiêm.
:::

::: solution exr:f4-12-drug-table
Các tổng hàng là $20 + 80 = 100$ và $40 + 60 = 100$; các tổng cột là $20 + 40 = 60$ nhiễm và $80 + 60 = 140$ sạch; tổng chung là 200. Các số đếm kì vọng theo không liên kết là $100 \times 60 / 200 = 30$ nhiễm và $100 \times 140 / 200 = 70$ sạch trong mỗi hàng. Thống kê khi bình phương là $(20 - 30)^2 / 30 + (80 - 70)^2 / 70 + (40 - 30)^2 / 30 + (60 - 70)^2 / 70 = 3.33 + 1.43 + 3.33 + 1.43 = 9.52$. Với một bậc tự do cái đó cao hẳn trên 3.84, nên giá trị p dưới 0.05 và vắc-xin liên kết với nhiễm. Tỉ lệ nhiễm là $20 / 100 = 0.20$ trong nhánh được tiêm và $40 / 100 = 0.40$ trong nhánh không tiêm, nên báo cáo mức giảm một nửa đó bên cạnh kiểm định.
:::

::: answer exr:f4-12-sample-size
1. Khoảng 100 đơn vị. 2. Khoảng 400 đơn vị. 3. Giảm sai số chuẩn một nửa cần khoảng bốn lần cỡ mẫu, nên sai số chuẩn giảm theo căn bậc hai của cỡ mẫu.
:::

::: solution exr:f4-12-sample-size
Đặt $\sqrt{0.25 / n} = 0.05$. Bình phương cho $0.25 / n = 0.0025$, nên $n = 0.25 / 0.0025 = 100$. Cho một sai số chuẩn gần 0.025, bình phương cho $0.25 / n = 0.000625$, nên $n = 400$. Cắt sai số chuẩn một nửa, từ 0.05 xuống 0.025, cần bốn lần cỡ mẫu, đó là luật căn bậc hai bạn gặp cho sai số chuẩn của một trung bình: độ tản giảm theo căn bậc hai của $n$, nên mỗi lần giảm một nửa nữa tốn bốn lần số đơn vị.
:::

::: answer exr:f4-12-se-shape
1. $0.1 \times 0.9 = 0.09$; $0.3 \times 0.7 = 0.21$; $0.5 \times 0.5 = 0.25$. 2. Lớn nhất tại 0.5, nơi nhóm chia đều nhất, trường hợp khó đoán nhất. 3. Khi tỉ lệ gần 0 hoặc 1 tích giảm về không, nên sai số chuẩn cũng vậy, vì hầu như mọi đơn vị rơi cùng một hướng.
:::

::: solution exr:f4-12-se-shape
Tích $\hat{p}(1 - \hat{p})$ là $0.09$ tại $0.1$, $0.21$ tại $0.3$ và $0.25$ tại $0.5$. Tích của một số và phần bù của nó lớn nhất khi hai cái bằng nhau, tại một nửa, do tính đối xứng của hai nhóm. Một tỉ lệ gần một nửa nghĩa là nhóm chia đều nhất, nên một đơn vị đơn lẻ khó đoán trước nhất và số đếm biến thiên nhiều nhất. Khi tỉ lệ gần 0 hoặc 1 tích giảm về không, nên sai số chuẩn giảm về không, vì hầu như mọi đơn vị rơi vào cùng một nhóm và còn ít thứ để biến thiên.
:::

::: answer exr:f4-12-link-not-cause
1. Nó nói việc uống cà phê và bệnh đi cùng nhau nhiều hơn điều ngẫu nhiên tự thân cho, nên hai cái liên kết. 2. Nó không nói cà phê gây ra bệnh, cũng không nói mối ràng buộc mạnh thế nào; một yếu tố thứ ba đi cùng cà phê, như hút thuốc, có thể dẫn cả hai. 3. Một thử nghiệm đối chứng ngẫu nhiên, cái gán cà phê ngẫu nhiên, sẽ cần để kiểm định nguyên nhân.
:::

::: solution exr:f4-12-link-not-cause
Một thống kê khi bình phương xa vượt mốc 0.05 nói khoảng chênh giữa các số đếm quan sát và các số đếm kì vọng theo không liên kết lớn hơn điều ngẫu nhiên tự thân tạo ra, nên việc uống cà phê và bệnh liên kết về mặt thống kê. Nó dừng ở đó. Nó không nói cà phê gây ra bệnh, và nó không cho độ lớn nào cho mối ràng buộc tự thân. Liên kết có thể nảy sinh không nguyên nhân nào cả nếu một yếu tố thứ ba đi cùng cả hai, như hút thuốc phổ biến hơn trong người uống cà phê và tự nó làm bệnh tăng; đây là nhiễu. Để kiểm định nguyên nhân bạn cần phép thử công bằng của các chương trước, một thử nghiệm đối chứng ngẫu nhiên gán cà phê ngẫu nhiên sao cho không yếu tố thứ ba nào nghiêng một phía, rồi so các số đếm bệnh.
:::

::: answer exr:f4-12-germination-compare
1. Lô A: $\hat{p} = 0.90$, $\mathrm{SE} = 0.021$. Lô B: $\hat{p} = 0.80$, $\mathrm{SE} = 0.028$. 2. Lô A chạy từ khoảng 0.86 đến 0.94; lô B từ khoảng 0.74 đến 0.86. 3. Hai khoảng vừa suýt không chồng lên nhau, điều này gợi ý một khác biệt thật giữa các lô, dù biên mỏng.
:::

::: solution exr:f4-12-germination-compare
Lô A cho $\hat{p} = 180 / 200 = 0.90$, với $\mathrm{SE} = \sqrt{0.90 \times 0.10 / 200} = \sqrt{0.00045} = 0.021$. Lô B cho $\hat{p} = 160 / 200 = 0.80$, với $\mathrm{SE} = \sqrt{0.80 \times 0.20 / 200} = \sqrt{0.0008} = 0.028$. Hai sai số chuẩn mỗi phía đặt lô A từ $0.90 - 0.042 = 0.858$ đến $0.90 + 0.042 = 0.942$, và lô B từ $0.80 - 0.057 = 0.743$ đến $0.80 + 0.057 = 0.857$. Đầu dưới của lô A, 0.858, nằm nhỉnh trên đầu trên của lô B, 0.857, nên các khoảng vừa suýt không chồng lên nhau. Điều đó gợi ý hai lô có khác nhau về tỉ lệ nảy mầm, nhưng biên mỏng đến mức một kiểm định hình thức, như kiểm định khi bình phương của bảng hai nhân hai nảy mầm so với không, sẽ là bước tiếp trung thực.
:::

::: answer exr:f4-12-three-by-two
1. $(3 - 1) \times (2 - 1) = 2$ bậc tự do. 2. $120 \times 180 / 300 = 72$. 3. $120 \times 120 / 300 = 48$, và $72 + 48 = 120$, tổng hàng thứ nhất.
:::

::: solution exr:f4-12-three-by-two
Một bảng ba nhân hai có $(3 - 1) \times (2 - 1) = 2$ bậc tự do. Ô môi trường sống thứ nhất và sẫm kì vọng $(\text{tổng hàng}) \times (\text{tổng cột}) / (\text{tổng chung}) = 120 \times 180 / 300 = 72$. Ô môi trường sống thứ nhất và sáng kì vọng $120 \times 120 / 300 = 48$. Hai cái cộng về $72 + 48 = 120$, tổng hàng thứ nhất, điều chúng phải làm, vì các số đếm kì vọng giữ mọi lề nguyên.
:::

::: hint exr:f4-12-collect
Cho tỉ lệ kì vọng, dùng tỉ lệ mà ngẫu nhiên tự thân sẽ cho: một nửa cho một đồng xu tung, và cho chữ số đầu là tỉ lệ các số bắt đầu bằng mỗi chữ số trong phố của bạn. Nhân mỗi tỉ lệ kì vọng với cỡ mẫu của bạn để được các số đếm kì vọng, rồi đặt quan sát và kì vọng cạnh nhau và chạy $\chi^2 = \sum (O - E)^2 / E$. Bậc tự do là số nhóm trừ một.
:::

::: answer exr:f4-12-collect
Một bài viết tốt nêu tỉ lệ kì vọng cho mỗi nhóm và các số đếm nó dự đoán, ghi các số đếm quan sát, và tính thống kê khi bình phương từng số hạng một. Nó cho bậc tự do là số nhóm trừ một, so thống kê với mốc 0.05 đúng, và nói các số đếm có khớp không, với một câu dè chừng nếu bất kì số đếm kì vọng nào rơi dưới 5, nơi kiểm định chính xác cần dùng thay vào.
:::

::: hint exr:f4-12-critique
Đọc bảng và chú thích của nó để tìm hai cách phân nhóm và cỡ mẫu. Cộng các lề và tự tính vài số đếm kì vọng; nếu cái nào rơi dưới 5, kiểm định khi bình phương là công cụ sai. Để ý các tác giả biến một liên kết thành một nguyên nhân, và việc họ có cho các tỉ lệ để một người đọc phán được độ lớn không.
:::

::: answer exr:f4-12-critique
Một bài phê bình mạnh gọi tên hai cách phân nhóm bảng liên hợp và một liên kết sẽ nghĩa là gì, báo cáo cỡ mẫu và bất kì số đếm kì vọng nào, và nói kiểm định khi bình phương có an toàn hay một ô mỏng đòi kiểm định chính xác. Nó kiểm tra các tác giả có giữ liên kết tách khỏi một nguyên nhân không, và họ có báo cáo các tỉ lệ bên cạnh kiểm định để một người đọc thấy hiệu ứng lớn thế nào, không chỉ rằng nó vượt một ngưỡng.
:::

::: hint exr:f4-12-df-reason
Với cả hai tổng hàng và cả hai tổng cột cố định, viết một ô làm ẩn số và điền ba ô kia từ các lề bằng phép trừ. Đếm bạn tự do đặt bao nhiêu ô trước khi các lề ép phần còn lại.
:::

::: answer exr:f4-12-df-reason
Một khi cả hai tổng hàng và cả hai tổng cột cố định, chọn số đếm trong một ô ép ba ô kia: phần còn lại của hàng nó là tổng hàng trừ ô đó, phần còn lại của cột nó là tổng cột trừ ô đó, và ô thứ tư theo từ một trong hai lề còn lại. Nên bạn tự do chọn một số đếm, đó là tại sao một bảng hai nhân hai có một bậc tự do. Trong một bảng ba nhân hai cùng lập luận để bạn tự do chọn các số đếm trong hai ô, sau đó các lề ép bốn ô kia, nên nó có hai bậc tự do, khớp với $(3 - 1) \times (2 - 1) = 2$.
:::
