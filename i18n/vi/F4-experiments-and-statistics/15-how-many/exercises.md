---
title: Bài tập
source: content/F4-experiments-and-statistics/15-how-many/exercises.md
source_hash: 6c35fd59
translator: agent:f4-ch15
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi bài, hãy hỏi: tôi được cho những cái nào trong bốn đại lượng, tôi đang giải ra cái nào, và cỡ hiệu ứng nào đang được nói tới?

::: exercise exr:f4-15-power-to-beta {level=1 kind=computation}
Lực của một phép thử là cơ hội bắt được một hiệu ứng thật, và $\beta$ là cơ hội bỏ sót nó.

1. Một nghiên cứu có lực 0,80 đối với hiệu ứng mục tiêu của nó. $\beta$ là bao nhiêu?
2. Một nghiên cứu có lực 0,50. $\beta$ là bao nhiêu, và điều đó nói gì về cơ hội bỏ sót của nó?
3. Một nghiên cứu có $\beta = 0.35$. Lực của nó là bao nhiêu?
:::

::: exercise exr:f4-15-standardise {level=1 kind=computation}
Cỡ hiệu ứng là khác biệt giữa các trung bình chia cho độ lệch chuẩn.

1. Một khác biệt \qty{6}{g} so với một độ lệch chuẩn \qty{12}{g}. Cho cỡ hiệu ứng.
2. Một khác biệt \qty{3}{mm} so với một độ lệch chuẩn \qty{2}{mm}. Cho cỡ hiệu ứng.
3. Trong hai hiệu ứng, cái nào khó phát hiện hơn, và vì sao?
:::

::: exercise exr:f4-15-rule-of-16 {level=1 kind=computation}
Với một so sánh hai nhóm ở mức năm trên một trăm với một lực mục tiêu 0,80, số trong mỗi nhóm là chừng $n = 16 / \delta^2$.

1. Tính $n$ cho một cỡ hiệu ứng 0,8.
2. Tính $n$ cho một cỡ hiệu ứng 0,4.
3. Tính $n$ cho một cỡ hiệu ứng 0,2.
:::

::: exercise exr:f4-15-why-standardise {level=1 kind=context}
Một đồng nghiệp nói rằng một cách xử lí dịch một trung bình đi 5 đơn vị luôn dễ phát hiện hơn một cách xử lí dịch nó đi 2 đơn vị, trong các nghiên cứu cùng cỡ.

1. Nói vì sao điều này không phải lúc nào cũng đúng.
2. Nói bạn còn cần biết gì nữa về mỗi nghiên cứu trước khi có thể nói hiệu ứng nào dễ phát hiện hơn.
3. Gọi tên đại lượng phân định câu hỏi này.
:::

::: exercise exr:f4-15-direction {level=1 kind=context}
Lực của một phép thử dịch theo cỡ hiệu ứng, cỡ mẫu và mức ý nghĩa.

1. Cỡ mẫu được nhân đôi, những cái còn lại giữ yên. Lực lên hay xuống?
2. Mức ý nghĩa được làm chặt hơn, từ năm trên một trăm thành một trên một trăm, những cái còn lại giữ yên. Lực lên hay xuống?
3. Hiệu ứng thật hóa ra lớn hơn dự định. Lực lên hay xuống?
:::

::: exercise exr:f4-15-read-curve {level=1 kind=data}
Dùng đường cong lực của @fig:f4-15-power-curve, vẽ cho một cỡ hiệu ứng 0,5 ở mức năm trên một trăm.

1. Đọc đại khái lực ở một nhóm 10.
2. Đọc đại khái cỡ nhóm cần cho một lực 0,80.
3. Nói vì sao đường cong phẳng dần khi nhóm lớn lên.
:::

::: exercise exr:f4-15-plan-two-group {level=2 kind=computation}
Bạn lên kế hoạch một thử nghiệm hai nhóm ở mức năm trên một trăm với một lực mục tiêu 0,80. Khác biệt đáng giá nhỏ nhất là \qty{3}{g} và độ trải là một độ lệch chuẩn \qty{6}{g}.

1. Tính cỡ hiệu ứng.
2. Dùng quy tắc mười sáu để tìm số cần trong mỗi nhóm.
3. Cho tổng số đơn vị. Rồi giả sử một trên mười đơn vị sẽ bị mất trước lúc kết thúc: tính phải bắt đầu với bao nhiêu trong mỗi nhóm, và cho tổng mới.
:::

::: exercise exr:f4-15-square-law {level=2 kind=computation}
Cỡ mẫu cho một so sánh hai nhóm lớn lên theo bình phương của một trên cỡ hiệu ứng.

1. Một cỡ hiệu ứng 0,5 cần 64 trong mỗi nhóm. Một cỡ hiệu ứng 0,25 cần bao nhiêu?
2. Một cỡ hiệu ứng 1,0 cần bao nhiêu?
3. Nêu trong một câu quy tắc buộc cỡ mẫu với cỡ hiệu ứng.
:::

::: exercise exr:f4-15-solve-for-delta {level=2 kind=computation}
Một phòng thí nghiệm chỉ kham nổi 25 đơn vị trong mỗi nhóm và sẽ chạy ở mức năm trên một trăm với một lực mục tiêu 0,80. Chuyển vế quy tắc mười sáu, cỡ hiệu ứng nhỏ nhất nó có thể phát hiện là $\delta = \sqrt{16 / n}$.

1. Tính cỡ hiệu ứng nhỏ nhất mà phòng thí nghiệm có thể phát hiện với 25 trong mỗi nhóm.
2. Tính cỡ hiệu ứng nhỏ nhất với 100 trong mỗi nhóm.
3. Nói phòng thí nghiệm nên làm gì nếu hiệu ứng nó quan tâm nhỏ hơn giá trị ở phần 1.
:::

::: exercise exr:f4-15-interpret-null {level=2 kind=context}
Một bài báo tường thuật một thử nghiệm của một loại thuốc trên 6 bệnh nhân trong mỗi nhóm, không tìm thấy khác biệt có ý nghĩa, và kết luận rằng thuốc không có tác dụng.

1. Gọi tên sai lầm trong kết luận.
2. Giải thích vì sao một kết quả không có ý nghĩa từ một thử nghiệm nhỏ như thế là bằng chứng yếu cho việc không có hiệu ứng.
3. Nói các tác giả nên đã báo cáo gì bên cạnh giá trị p để người đọc phán xét kết quả.
:::

::: exercise exr:f4-15-target-power {level=2 kind=context}
Một lực mục tiêu thường gặp là 0,80, nhưng một số nghiên cứu nhắm 0,90 hoặc cao hơn.

1. Nói việc nâng lực mục tiêu từ 0,80 lên 0,90 làm gì với số đơn vị cần, theo chiều nào.
2. Cho một loại nghiên cứu mà một lần bỏ sót đủ tốn kém để đáng với mục tiêu cao hơn và số đơn vị thêm.
3. Nói vì sao không nghiên cứu nào nhắm một lực bằng 1.
:::

::: exercise exr:f4-15-pilot {level=2 kind=context}
Quy tắc mười sáu cần độ trải của các phép đo, cái bạn chưa biết trước nghiên cứu.

1. Gọi tên hai nguồn bạn có thể dùng để đặt một con số cho độ trải trước nghiên cứu.
2. Nói điều gì xảy ra với lực thật nếu độ trải thật hóa ra lớn hơn giá trị bạn đã dùng để lên kế hoạch.
3. Nói vì sao một nghiên cứu thí điểm nhỏ là một bước đầu hợp lí trước một thử nghiệm lớn.
:::

::: exercise exr:f4-15-derive-square {level=3 kind=derivation}
Hãy chỉ ra vì sao cỡ mẫu cho một so sánh hai nhóm lớn lên theo bình phương của một trên cỡ hiệu ứng.

1. Bắt đầu từ $n = 16 / \delta^2$, viết $n$ đổi thế nào khi $\delta$ được nhân với một thừa số $c$.
2. Chỉ ra rằng giảm một nửa cỡ hiệu ứng nhân mẫu cần lên bốn lần.
3. Giải thích bằng lời, dùng sai số chuẩn giảm theo căn của mẫu, vì sao phát hiện một hiệu ứng nhỏ hơn cần một trung bình sắc hơn và vậy cần nhiều đơn vị hơn.
:::

::: exercise exr:f4-15-design-trial {level=3 kind=context}
Bạn phải thiết kế một thử nghiệm của một thức ăn mới so với một đối chứng trên sự tăng trưởng của gà, với mục tiêu phát hiện cái nâng khối lượng trung bình nhỏ nhất đáng với giá thức ăn.

1. Liệt kê bốn đại lượng bạn phải định trước thử nghiệm, và nói bạn cố định mỗi cái thế nào.
2. Tính cỡ mẫu cho một khác biệt đáng giá \qty{40}{g} so với một độ lệch chuẩn \qty{80}{g}.
3. Nói bạn sẽ báo cáo phép tính lực trong kế hoạch thế nào, và vì sao báo cáo nó trước thử nghiệm lại quan trọng.
:::

::: exercise exr:f4-15-critique {level=3 kind=context}
Hãy tìm một báo cáo, một đoạn sách giáo khoa hay một bài báo kết luận không có hiệu ứng từ một nghiên cứu nhỏ mà không nhắc gì tới lực.

1. Tính, hoặc ước lượng từ các con số được cho, cỡ hiệu ứng mà nghiên cứu có thể đã phát hiện ở một lực 0,80.
2. Nói nghiên cứu có một cơ hội công bằng để tìm ra hiệu ứng nó tìm hay không.
3. Mô tả cách bạn sẽ viết lại kết luận cho trung thực về điều nghiên cứu có thể và không thể cho thấy.
:::

::: exercise exr:f4-15-own-estimate {level=3 kind=estimation}
Hãy chọn một so sánh hai nhóm bạn có thể tự chạy: thời gian nước chảy khỏi hai kiểu phễu, chiều cao của cây dưới hai mức sáng, hay khối lượng hạt từ hai ô đất.

1. Gọi tên khác biệt nhỏ nhất giữa các nhóm có ý nghĩa với bạn, và ước lượng độ trải trong một nhóm từ vài phép đo thử.
2. Tính cỡ hiệu ứng và dùng quy tắc mười sáu để tìm số cần trong mỗi nhóm.
3. Nói con số đó có phải là số bạn có thể thu được hay không, và nếu không, hiệu ứng nhỏ nhất bạn có thể phát hiện với số đơn vị thu được là bao nhiêu.
:::
