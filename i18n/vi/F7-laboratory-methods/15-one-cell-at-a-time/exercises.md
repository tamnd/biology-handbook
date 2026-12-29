---
title: Bài tập
source: content/F7-laboratory-methods/15-one-cell-at-a-time/exercises.md
source_hash: "a5c561ae"
translator: agent:f7-ch15
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:f7-15-mean-of-a-mixture {level=1 kind=computation}
Các tế bào tối của một mẻ cấy có 20 đơn vị ánh sáng, các tế bào sáng có 820.

1. Trung bình là bao nhiêu khi một phần tư số tế bào là tế bào sáng?
2. Trung bình là 620. Tỉ lệ tế bào sáng là bao nhiêu?
3. Ở mẻ nào trong hai mẻ trên thì trung vị gần bằng 20?
:::

::: exercise exr:f7-15-dip-in-the-current {level=1 kind=estimation}
Các tế bào đi qua một cái lỗ kiểu Coulter, và dòng điện sụt 2 đơn vị với một tế bào nấm men rộng \qty{5}{\micro m}.

1. Dòng điện sụt bao nhiêu với một tế bào rộng \qty{10}{\micro m}?
2. Hai tế bào \qty{5}{\micro m} đi qua cùng lúc. Dòng điện sụt bao nhiêu?
3. Nếu tưởng cặp này là một tế bào tròn, bạn sẽ tính ra chiều rộng bao nhiêu?
:::

::: exercise exr:f7-15-shares-of-a-file {level=1 kind=data}
Đây là số đếm của một tệp đo nấm men. Các con số là tự đặt.

| Cổng | Số sự kiện còn lại |
| --- | --- |
| tất cả | 20 000 |
| tế bào nguyên | 16 000 |
| tế bào đơn | 14 000 |
| tế bào sống | 12 600 |
| tế bào xanh | 3 150 |

1. Bao nhiêu phần trăm số tế bào đơn còn sống có màu xanh?
2. Bao nhiêu phần trăm của tất cả các sự kiện có màu xanh?
3. Một bản tóm tắt ghi "25 phần trăm số tế bào" và một bản khác ghi "16 phần trăm". Cả hai có đúng không?
:::

::: exercise exr:f7-15-two-windows {level=1 kind=computation}
Hãy dùng bảng tỉ lệ của @sec:colours-that-spill-over.

1. Một tế bào có 500 đơn vị từ thuốc lục và 1 000 từ thuốc vàng. Hai cửa sổ đọc được bao nhiêu?
2. Một tế bào cho số đọc 100 và 900. Nó mang gì?
3. Một tế bào cho số đọc 80 và 20. Nó mang gì?
:::

::: exercise exr:f7-15-other-shares {level=2 kind=derivation}
Một cặp thuốc nhuộm khác có các tỉ lệ khác. Của thuốc lục, 90 trong 100 đơn vị rơi vào cửa sổ lục và 10 vào cửa sổ vàng. Của thuốc vàng, 20 rơi vào cửa sổ lục và 80 vào cửa sổ vàng.

1. Viết hai phương trình.
2. Giải chúng để tìm ánh sáng của hai thuốc.
3. Một tế bào cho số đọc 650 ở cửa sổ lục và 850 ở cửa sổ vàng. Hãy sửa nó, và thử lại câu trả lời của bạn.
4. Lời giải của bạn ra sao khi cả hai thuốc có tỉ lệ như nhau, nửa này nửa kia? Hãy nói bằng lời.
:::

::: exercise exr:f7-15-tight-gate {level=2 kind=data}
Hãy dùng các số đếm của @fig:f7-15-three-gates.

1. Cổng A giữ bao nhiêu tế bào đơn còn sống mà cổng B bỏ ra? Bao nhiêu trong số đó có màu xanh?
2. Tỉ lệ tế bào xanh trong những tế bào lớn hơn này là bao nhiêu?
3. Nói trong một câu hình này cho biết gì về kích thước và ánh sáng xanh trong mẻ cấy.
4. Một người thứ ba chỉ giữ nửa lớn hơn. Người ấy sẽ báo cáo gì?
:::

::: exercise exr:f7-15-line-that-moves {level=2 kind=data}
Bảng này có số đếm tự đặt của một đối chứng và một mẫu, mỗi bên 5 000 tế bào, với ba chỗ đặt vạch.

| Vạch ở | Đối chứng, quá vạch | Mẫu, quá vạch |
| --- | --- | --- |
| 20 | 500 | 1 900 |
| 30 | 50 | 1 450 |
| 50 | 5 | 1 000 |

1. Tính các tỉ lệ ra phần trăm cho mỗi vạch.
2. Với mỗi vạch, hãy ước lượng tỉ lệ tế bào dương tính thật nằm quá vạch. Giả định rằng các tế bào tối của mẫu cư xử như đối chứng.
3. Vì sao ba câu trả lời vẫn khác nhau?
4. Bạn sẽ chọn vạch nào, và phải chọn nó khi nào?
:::

::: exercise exr:f7-15-five-readers-count {level=2 kind=data}
Năm người đọc đã làm bài thực hành của @sec:a-gate-is-a-decision. Các câu trả lời này là tự đặt. Bằng mắt họ thấy 34, 41, 58, 47 và 39 phần trăm. Với đối chứng họ thấy 41, 43, 39, 41 và 42 phần trăm.

1. Tính trung bình và khoảng của cả hai cách.
2. Khoảng nhỏ hơn có cho thấy cách thứ hai là đúng không?
3. Một người đọc thứ sáu dùng sai quy tắc cho đối chứng sẽ cho bạn biết điều gì?
4. Nhóm tiếp theo làm với một biểu đồ khác, trong đó hai đám mây cách xa nhau. Bạn chờ đợi gì ở hai khoảng?
:::

::: exercise exr:f7-15-running-case {level=2 kind=computation}
Câu chuyện xuyên suốt có các trung vị 210, 190 và 230 ở 25 °C, và 610, 680 và 630 ở 37 °C, tất cả là tự đặt.

1. Tính trung bình và độ lệch chuẩn của mỗi nhóm ba số.
2. Tính sai số chuẩn của hiệu hai trung bình.
3. Chủng không có đuôi lục cho 30 đơn vị ở 25 °C và 60 ở 37 °C. Hãy sửa hai trung bình rồi tính lại thương.
4. Vì sao đo chủng này ở một nhiệt độ là chưa đủ?
:::

::: exercise exr:f7-15-design-a-switch {level=2 kind=context}
Bạn muốn biết khi được ngâm nước ấm thì một gene của nấm men bật lên như công tắc hay như núm xoay. Bạn có sẵn một chủng mang gene chỉ thị phát sáng lục cho gene ấy.

1. Bạn đo cái gì, vào bao nhiêu thời điểm, và trong bao nhiêu mẻ cấy? Hãy nói bằng lời, không cần lượng.
2. Kết quả nào ủng hộ công tắc, và kết quả nào ủng hộ núm xoay?
3. Nêu một đối chứng cho ánh sáng riêng của tế bào, và một đối chứng cho thấy phương pháp nhìn được hai đỉnh.
4. Kết quả nào sẽ để câu hỏi lại bỏ ngỏ?
:::

::: exercise exr:f7-15-judge-a-passage {level=2 kind=context}
Đoạn văn này là tự đặt. "Tế bào nấm men được phân tích bằng phép đo tế bào theo dòng chảy (n = 10 000). Tế bào được đặt cổng trên FSC để chọn các tế bào có kích thước bình thường. Sau xử lí, 62 % số tế bào dương tính với GFP so với 48 % trước đó (P < 0,001), điều này cho thấy xử lí làm tăng gấp đôi sự biểu hiện của gene ở gần như mọi tế bào."

1. Cái gì đã được đo?
2. Cổng trên ánh sáng trước có thể đã gây ra điều gì?
3. $n$ là gì?
4. Nêu hai lỗi trong phần cuối của câu.
5. Viết lại câu ấy sao cho nó không nói nhiều hơn dữ liệu.
:::

::: exercise exr:f7-15-pairs-in-the-beam {level=2 kind=estimation}
Một tế bào cần 4 phần triệu giây để băng qua tia sáng.

1. Tia sáng bận bao nhiêu phần thời gian khi có 5 000 tế bào trong một giây, và khi có 25 000?
2. Lấy 100 tế bào, 40 xanh và 60 tối. Mười trong số tế bào xanh băng qua tia sáng cùng với một tế bào tối. Có bao nhiêu sự kiện, và bao nhiêu trong số đó có màu xanh?
3. So sánh tỉ lệ sự kiện xanh với tỉ lệ tế bào xanh.
4. Một máy tách tế bào đưa mọi sự kiện xanh vào một ống. Tỉ lệ tế bào tối trong ống này là bao nhiêu?
:::

::: exercise exr:f7-15-count-or-look {level=2 kind=context}
Với mỗi câu hỏi, hãy chọn giữa đếm trong dòng chảy và nhìn ảnh, và nêu một lí do.

1. Có phải mọi tế bào của một mẻ cấy đều mang gene chỉ thị, hay một số đã mất nó?
2. Tế bào con của nấm men có nhận nhiều đốm bằng tế bào mẹ không?
3. Một chiếc lá có những nhân mang hai, bốn và tám bộ nhiễm sắc thể không?
4. Sau khi ngâm nước ấm bao lâu thì cùng một tế bào bắt đầu sáng?
:::

::: exercise exr:f7-15-width-after-correction {level=3 kind=derivation}
Một tế bào có ánh sáng lục $g$ và không có ánh sáng vàng. Đơn vị là số phần ánh sáng đếm được, nên một số đếm $K$ dao động khoảng $\sqrt{K}$.

1. Dùng @eq:f7-15-windows và @eq:f7-15-unmix để tìm dao động của $y$ đã sửa dưới dạng một công thức theo $g$.
2. Tính nó cho $g = 100$, $1000$ và $10000$.
3. Mỗi lần hãy so nó với $g$. Một tế bào lục rực sáng có gây khó khăn cho việc tìm một tế bào vàng yếu không?
4. Bạn sẽ đặt vạch cho màu vàng ở đâu, và tìm vạch ấy bằng đối chứng nào?
:::

::: exercise exr:f7-15-read-real-gates {level=3 kind=context}
Hãy tìm một bài báo mở về nấm men, về thực vật hay về tế bào chuột nhắt có một biểu đồ của phép đo tế bào theo dòng chảy. Ghi lại các cổng theo thứ tự, số đếm hay tỉ lệ sau mỗi cổng, đối chứng của mỗi vạch, và số mẻ cấy hay số con vật. Rồi nêu cái cổng có thể làm câu trả lời đổi nhiều nhất, và nói bạn sẽ đề nghị các tác giả cho xem gì. Kết thúc bằng một câu về điều mà hình ấy cho thấy trong mọi trường hợp.
:::
