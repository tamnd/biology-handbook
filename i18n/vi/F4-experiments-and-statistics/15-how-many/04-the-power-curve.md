---
title: Đường cong lực
source: content/F4-experiments-and-statistics/15-how-many/04-the-power-curve.md
source_hash: 7b48666d
translator: agent:f4-ch15
reviewed_by: ""
---

Giữ cỡ hiệu ứng và mức ý nghĩa yên, thì một quan hệ của mục trước thành một đường cong giản dị: lực theo cỡ mẫu. Đó là bức tranh đơn lẻ hữu ích nhất trong việc lập kế hoạch một nghiên cứu, vì nó cho thấy cơ hội thành công trèo lên thế nào khi bạn thêm đơn vị, và chỗ nào thêm nữa thôi không còn đáng với cái giá.

@fig:f4-15-power-curve vẽ đường cong cho thức ăn cá, nơi cỡ hiệu ứng là cái $\delta$ bằng 0,5 bạn đã tính và mức là năm trên một trăm thường lệ. Đọc nó từ bên trái. Với chỉ vài con cá trong mỗi nhóm thì lực ngồi thấp, không cao hơn tỉ lệ báo động giả bao nhiêu, nên nghiên cứu sẽ bỏ sót hiệu ứng thật hầu hết thời gian. Khi nhóm lớn lên thì lực trèo lên dốc đứng, vì mỗi đơn vị thêm làm hẹp hai đường cong và kéo nhiều phần của đường cong hiệu ứng qua vạch. Rồi cái trèo chùng lại: quá một điểm thì đường cong phẳng dần về một, nên những đơn vị cuối thêm vào chẳng đóng góp mấy. Đường cong cắt qua mục tiêu thường gặp 0,80 ở một nhóm chừng sáu mươi tư con cá, cái mà mục kế tiếp tính ra từ các con số.

::: figure fig:f4-15-power-curve {fig=f4-15-power-curve width=0.9 alt="Một đường cong trên các trục. Trục ngang là số đơn vị trong mỗi nhóm, từ không đến một trăm ba mươi. Trục dọc là lực, từ không đến một. Đường cong bắt đầu thấp ở các nhóm nhỏ, trèo dốc ngay từ đầu, rồi cong lại và phẳng dần khi tới gần một ở bên phải. Một đường ngang đứt nét đánh dấu lực 0,80, và một đường dọc đứt nét rơi từ chỗ đường cong gặp nó xuống một nhóm 64, với một chấm ở chỗ cắt. Một ghi chú viết cỡ hiệu ứng 0,5."}
Lực của một phép thử hai nhóm theo số trong mỗi nhóm, cho một cỡ hiệu ứng 0,5 ở mức năm trên một trăm. Đường cong trèo nhanh lúc đầu, rồi phẳng dần. Nó đạt lực mục tiêu 0,80 ở một nhóm chừng 64. Dưới đó nghiên cứu không đạt mục tiêu của nó, và dưới một nhóm chừng 30 nó dễ bỏ sót hiệu ứng hơn là bắt được, dù hiệu ứng là thật.
:::

Hình dạng của đường cong mang lời cảnh báo của chương. Một nghiên cứu với quá ít đơn vị ngồi ở phần thấp bên trái, nơi lực nhỏ. Một nghiên cứu như thế thiếu lực, nghĩa là nó có cơ hội nghèo nàn để tìm ra hiệu ứng ngay cả khi hiệu ứng thật sự có ở đó. Công sức đổ vào một nghiên cứu thiếu lực phần lớn bị phí phạm: con vật, nhiều tuần và tiền bạc đi vào, và nghiên cứu đi ra mà không thể trả lời chính câu hỏi của nó. Một kết quả không có ý nghĩa từ một nghiên cứu thiếu lực cho bạn biết gần như không gì, vì nghiên cứu hẳn đã giữ im dù hiệu ứng có thật hay không.

::: example ex:f4-15-underpowered (Một nghiên cứu quá nhỏ để quyết)
Giả sử nghiên cứu cá chạy với năm con cá trong mỗi nhóm đối với cái $\delta$ bằng 0,5. Đọc đường cong ở một nhóm năm, lực chỉ chừng 0,1, nên dù thức ăn thật sự có tác dụng, nghiên cứu tìm ra hiệu ứng chừng một lần trên mười. Chín lần trên mười nó báo cáo không có khác biệt có ý nghĩa. Kết quả không có ý nghĩa đó không phải bằng chứng rằng thức ăn thất bại; nó là kết cục được chờ đợi của một nghiên cứu chưa bao giờ có lực để tìm ra hiệu ứng. Nước đi đúng là tính cỡ mẫu trước khi chạy nghiên cứu, không phải chạy một nghiên cứu nhỏ rồi vò đầu về sự im lặng của nó.
:::

Có một cái giá thứ hai, lặng lẽ hơn. Trong số ít nghiên cứu thiếu lực mà quả thật đạt ý nghĩa, hiệu ứng chúng báo cáo thường lớn hơn sự thật, vì chỉ một khoảng cách rộng bất thường mới có thể vượt rào trong một nghiên cứu nhỏ và nhiều nhiễu. Nên một kho tài liệu dựng từ các nghiên cứu thiếu lực chứa cả quá nhiều lần bỏ sót và, trong số các lần trúng của nó, các hiệu ứng quá to. Lập kế hoạch cho đủ lực đề phòng cả hai.

::: check chk:f4-15-read-curve
Dùng @fig:f4-15-power-curve, đọc đại khái lực ở một nhóm 20 và ở một nhóm 100. Nói trong một câu vì sao bước nhảy lực từ 20 lên 40 lớn hơn bước nhảy từ 100 lên 120.
:::

Đường cong lực cho thấy câu trả lời mà không cho con số. Để có con số, cái nhóm chừng sáu mươi tư, bạn giải một quan hệ ra cỡ mẫu, và đó là bước cuối của chương.
