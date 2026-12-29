---
title: Bài tập
source: content/B1-microbiology/15-antibiotics-and-vaccines/exercises.md
source_hash: "75f6ad3b"
translator: agent:b1-ch15
reviewed_by: ""
---

Một sao là một bài ngắn, và ba sao là một dự án nhỏ. Bài nào cho số bịa ra thì bài ấy nói rõ.

::: exercise exr:b1-15-which-target {level=1 kind=context}
Với mỗi điều quan sát được, hãy nêu đích có khả năng nhất của kháng sinh.

1. Trong nước đường, vi khuẩn thành quả cầu và sống. Trong nước thường, chúng vỡ.
2. Tế bào không tạo protein mới, nhưng vẫn chép DNA sang RNA.
3. Tế bào rò rỉ ngay, cả khi chúng không lớn.
4. Tế bào lớn trở lại khi trong nước thịt có thêm folate mà chúng hấp thụ được.
:::

::: exercise exr:b1-15-read-the-mice {level=1 kind=data}
Hãy dùng @fig:b1-15-mice.

1. Trong 50 con chuột được điều trị ở ô (a), bao nhiêu con còn sống sau 10 ngày?
2. Người chỉ nhìn những con chuột được điều trị sẽ gọi phép thử thứ nhất là thành công trọn vẹn vào ngày nào?
3. Ô (a) nói lên điều gì mà ô (b) không nói?
:::

::: exercise exr:b1-15-rings {level=1 kind=computation}
Hãy dùng đường cong bịa ra của @ex:b1-15-halving: một đĩa giấy \qty{6}{mm}, 64 đơn vị ở mép, và cứ mỗi \qty{3}{mm} thì còn một nửa.

1. Vòng rộng bao nhiêu với những vi khuẩn mà 4 đơn vị chặn được?
2. Một vòng rộng \qty{12}{mm}. Nồng độ nào chặn được những vi khuẩn này?
3. Một chủng thay đổi khiến vòng của nó hẹp từ 24 xuống \qty{12}{mm}. Nồng độ chặn đã tăng bao nhiêu lần?
:::

::: exercise exr:b1-15-four-flasks {level=1 kind=context}
Bốn bình chứa *E. coli* K-12 đang lớn: (a) nước thịt thường, (b) nước thịt thường có penicillin, (c) nước đường, (d) nước đường có penicillin. Hãy tiên đoán kính hiển vi cho thấy gì ở mỗi bình. Bình nào cho thấy chỉ riêng nước đường không biến que thành quả cầu?
:::

::: exercise exr:b1-15-bad-day {level=1 kind=data}
Chủng đối chứng của một phòng xét nghiệm phải có vòng từ 19 đến \qty{23}{mm} (số bịa ra). Hôm nay nó có \qty{15}{mm}. Chủng của một bệnh nhân có \qty{13}{mm}, và nó được tính là nhạy từ \qty{14}{mm}.

1. Phòng xét nghiệm có được gọi chủng của bệnh nhân là "không nhạy" không?
2. Hãy nêu hai điều có thể đã làm mọi vòng nhỏ đi.
:::

::: exercise exr:b1-15-each-day {level=1 kind=estimation}
1. Năm 2021 có khoảng 1,14 triệu ca tử vong do kháng thuốc. Mỗi ngày là bao nhiêu?
2. Hãy cho số nhỏ nhất và số lớn nhất mỗi ngày mà khoảng ấy cho phép.
3. Viết "3 123 người mỗi ngày" có trung thực không?
:::

::: exercise exr:b1-15-two-tests {level=2 kind=computation}
Một căn bệnh bịa ra có ở 5 trong mỗi 100 người của một thị trấn. Một xét nghiệm có độ nhạy 0,80 và độ đặc hiệu 0,98.

1. Hãy lập bảng cho 1 000 người và tìm tỉ lệ kết quả dương tính đúng.
2. Trong phòng chờ của một bác sĩ, 40 trong 100 người có bệnh. Hãy làm như trên.
3. Bạn được nâng một con số lên 0,99, độ nhạy hoặc độ đặc hiệu. Bạn chọn số nào cho thị trấn?
:::

::: exercise exr:b1-15-when-equal {level=2 kind=derivation}
Trong cuộc đua của @cmp:b1-15-race, sau $t$ giờ có $S = 10^9 \times 10^{-t}$ tế bào nhạy và $R = 10 \times 2^t$ tế bào kháng.

1. Hãy chứng tỏ rằng hai số bằng nhau khi $20^t = 10^8$, và tìm $t$.
2. Bao nhiêu giờ trôi qua cho đến khi có 1 000 triệu tế bào kháng?
3. Giả sử lúc đầu có 1 000 tế bào kháng thay vì 10. Câu trả lời của phần 2 thay đổi bao nhiêu giờ? Điều này nói gì về số vi khuẩn lúc bắt đầu điều trị?
:::

::: exercise exr:b1-15-courses-saved {level=2 kind=computation}
Hãy lấy 1 000 trẻ bị đau họng và các con số của @ex:b1-15-throat. Giả sử, như một mô hình, mỗi trẻ có kết quả dương tính nhận một kháng sinh và không trẻ nào khác nhận.

1. Có bao nhiêu đợt kháng sinh? Ít hơn bao nhiêu so với khi cả 1 000 trẻ đều nhận?
2. Cái giá của quy tắc này là bao nhiêu trẻ bị bỏ sót?
:::

::: exercise exr:b1-15-half-lives {level=2 kind=estimation}
Một người có lượng kháng thể chống uốn ván gấp 16 lần mức cần để được bảo vệ, tính bằng đơn vị bịa ra. Kháng thể giảm còn một nửa trong 11 năm.

1. Sau bao nhiêu năm thì chỉ còn đúng mức cần thiết?
2. Một người khác bắt đầu với gấp 4 lần. Sau bao nhiêu năm?
3. Kháng thể chống sởi giảm còn một nửa trong khoảng 200 năm. Cũng phép tính ấy cho kết quả gì, và câu trả lời nói với bạn điều gì?
:::

::: exercise exr:b1-15-seven-of-eleven {level=2 kind=data}
Trong nghiên cứu của Levy, 7 trong 11 người ở trang trại có ít nhất hai mẫu với phần lớn vi khuẩn kháng thuốc, so với 3 trong 24 người hàng xóm.

1. Hãy viết cả hai thành tỉ lệ.
2. Một người phản biện nói rằng các gia đình ở trang trại vốn đã gần vật nuôi, và thức ăn không liên quan gì. Thêm so sánh nào ở trang trại sẽ trả lời người ấy?
3. Nghiên cứu còn bỏ ngỏ điều gì, vì chỉ có một trang trại?
:::

::: exercise exr:b1-15-design-a-trial {level=2 kind=context}
Trong một làng, một nửa số người tự nguyện tiêm một vaccine. Một năm sau, bệnh được thấy ở 2 trong 100 người có vaccine và ở 6 trong 100 người không có.

1. Hãy nêu một lí do khác, ngoài vaccine, có thể gây ra khác biệt như vậy.
2. Bạn sẽ thiết kế nghiên cứu thế nào để lí do ấy không còn? Hãy nói ai nhận gì, và ai biết điều đó.
3. Vì sao không phải lúc nào cũng được dùng giả dược khi đã có một vaccine tốt?
:::

::: exercise exr:b1-15-best-group {level=3 kind=derivation}
Cho $s$ và $c$ cố định với $s > 1 - c$ và $c < 1$. Gọi $f(p)$ là tỉ lệ kết quả dương tính đúng.

1. Hãy chứng tỏ rằng $f(p) > p$ với mọi $p$ giữa 0 và 1. Nói bằng lời: một kết quả dương tính luôn làm cho khả năng có bệnh cao hơn trước.
2. Điều gì xảy ra khi $s = 1 - c$? Đó là loại xét nghiệm gì?
3. Hãy tìm $p$ mà tại đó một nửa số kết quả dương tính là đúng, và tính nó với $s = 0.90$ và $c = 0.95$.
:::

::: exercise exr:b1-15-next-vanished {level=3 kind=context}
Hãy chọn một trong các bệnh: sởi, bại liệt, dại, uốn ván, cúm. Hãy lập một bảng với các câu hỏi của @sec:what-a-vaccine-teaches: nó có chỉ sống ở người không, có thấy được từng ca bệnh không, vaccine có bền không, có cách nào cắt đứt chuỗi lây không? Hãy cho một nguồn với mỗi câu trả lời. Nó có thể biến mất không, và điều gì cản đường?
:::

::: exercise exr:b1-15-headline {level=3 kind=data}
Hãy tìm một bài báo về kháng kháng sinh có một con số, và tìm nghiên cứu đứng sau nó. Con số ấy là "do kháng thuốc" hay "có liên quan"? Khoảng của nó là gì? Năm nào và những nước nào? Hãy viết một tiêu đề vừa đúng vừa ngắn.
:::
