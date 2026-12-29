---
title: Bài tập
source: content/F7-laboratory-methods/12-interfering/exercises.md
source_hash: "348cf322"
translator: agent:f7-ch12
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:f7-12-needed-or-enough {level=1 kind=context}
Với mỗi câu, hãy nói nó nói về *cần*, về *đủ*, hay không về điều nào.

1. Không có gene R thì không mọc lông hút.
2. Một tế bào lá được thêm gene R thì mọc lông hút.
3. Gene R được chép ở rễ nhiều gấp mười lần ở lá.
4. Cây không có gene R có lông hút trong đất ướt và không có trong đất khô.
:::

::: exercise exr:f7-12-wrong-letters {level=1 kind=computation}
Hãy lấy những từ 20 chữ cái gồm A, C, G và T.

1. Bao nhiêu từ khác một từ cho trước ở đúng một chữ cái?
2. Bao nhiêu từ khác ở đúng hai chữ cái?
3. Một RNA nhỏ chỉ cần 12 chữ cái khớp. Có bao nhiêu từ 12 chữ cái?
:::

::: exercise exr:f7-12-corrected-rest {level=1 kind=computation}
Các con số là tự đặt. Đây là vạch của protein Y và của đối chứng nạp mẫu:

| Làn | Y | Đối chứng nạp mẫu |
| --- | --- | --- |
| RNA không khớp gì | 200 | 100 |
| RNA 1 chống Y | 40 | 80 |
| RNA 2 chống Y | 36 | 120 |

Với mỗi RNA, hãy tính xem còn lại bao nhiêu phần trăm Y. Bạn sẽ dùng cái nào, và bạn còn muốn biết gì về nó?
:::

::: exercise exr:f7-12-in-step {level=1 kind=computation}
Sau một nhát cắt, người ta đọc một bộ 12 chủng tự đặt. Chúng đã mất 1, 1, 2, 3, 3, 4, 6, 7, 8, 9, 10 và 12 chữ cái.

1. Ở bao nhiêu chủng, việc đọc gene bị lệch nhịp?
2. Những chủng nào bạn sẽ không gọi là chủng mất gene khi chưa thử thêm?
:::

::: exercise exr:f7-12-waiting-time {level=2 kind=computation}
Một protein bền chỉ ít đi do tế bào lớn lên, và mỗi lần phân chia làm nó còn một nửa. Không có protein mới nào được làm ra. Cứ 20 giờ tế bào phân chia một lần.

1. Cần bao nhiêu lần phân chia để còn lại chưa đến 10 phần trăm?
2. Đó là bao nhiêu giờ?
3. Một protein thứ hai còn bị phân huỷ, sao cho cứ 5 giờ thì mất một nửa ngay cả khi tế bào không lớn. Nếu tính cả hai cách mất, sau 20 giờ còn lại bao nhiêu?
:::

::: exercise exr:f7-12-another-rescue {level=2 kind=data}
Số khuẩn lạc từ 100 tế bào sau một lần làm ấm nhẹ rồi nóng gắt, với số liệu tự đặt cho một gene P.

| Chủng | Mẻ 1 | Mẻ 2 | Mẻ 3 |
| --- | --- | --- | --- |
| có P | 62 | 58 | 60 |
| mất P | 10 | 14 | 12 |
| trả lại P | 40 | 44 | 36 |
| vật mang rỗng | 24 | 20 | 22 |

1. Hãy tính bốn trung bình.
2. Phần nào của sự mất mát trở lại nhờ gene?
3. Có người so "trả lại P" với "mất P". Họ tìm ra phần nào, và điều đó sai ở đâu?
:::

::: exercise exr:f7-12-three-guides {level=2 kind=computation}
Ở một phòng thí nghiệm tự đặt, cứ bốn RNA dẫn đường thì có một cái làm tế bào chậm lại vì một lí do không liên quan gì đến đích.

1. Xác suất để hai RNA dẫn đường độc lập cùng như thế là bao nhiêu?
2. Cần bao nhiêu RNA dẫn đường độc lập để xác suất ấy xuống dưới 1 phần 100?
3. Với 1 000 gene mà mất đi thì vô hại, người ta thử mỗi gene hai RNA dẫn đường. Bao nhiêu gene trông có hại khi mất dù không phải thế?
:::

::: exercise exr:f7-12-how-long-a-word {level=3 kind=derivation}
Một hệ gene có $N$ vị trí mà một từ có thể bắt đầu, tính cả hai mạch. Các chữ cái của nó thường gặp như nhau và được rút thăm.

1. Hãy chỉ ra rằng một từ $L$ chữ cái được chờ đợi $N/4^L$ lần.
2. Với nấm men, lấy $N = 24300000$. Từ ngắn nhất được chờ đợi ít hơn một lần dài bao nhiêu?
3. Làm như vậy với $N = 6000000000$.
4. RNA dẫn đường có 20 chữ cái. Theo thước đo này nó có đủ dài không? Thước đo này bỏ sót điều gì?
:::

::: exercise exr:f7-12-rise-and-need {level=2 kind=data}
Một bộ sưu tập tự đặt có 5 000 chủng nấm men, mỗi chủng thiếu một gene. Trong nước muối, 400 gene làm ra nhiều RNA thông tin hơn. Trong nước muối, 250 chủng mọc kém, và 24 chủng trong đó thiếu một trong 400 gene ấy.

1. Phần nào của các gene tăng lên là cần trong nước muối?
2. Phần nào của mọi gene là cần trong nước muối?
3. Ở đây, việc tăng lên có cho bạn biết gì về việc cần không? Hãy so hai phần ấy.
:::

::: exercise exr:f7-12-our-word {level=2 kind=data}
Với từ của @lab:f7-12-near-matches, chúng tôi tìm được số vị trí như sau.

| Chữ cái sai | Nhiễm sắc thể | Xáo trộn | Chờ đợi khi rút thăm |
| --- | --- | --- | --- |
| 5 | 3 | 2 | 1,6 |
| 6 | 23 | 17 | 11,8 |
| 7 | 148 | 119 | 71,0 |
| 8 | 632 | 552 | 346,1 |

1. Hãy chia cột "xáo trộn" cho cột "chờ đợi khi rút thăm" với 7 và với 8 chữ cái sai.
2. Từ ấy có 13 chữ A hoặc T, và trên nhiễm sắc thể, 61 trên 100 chữ là A hoặc T. Hãy giải thích kết quả của câu 1.
3. Sự khác nhau giữa "nhiễm sắc thể" và "xáo trộn" nói gì với bạn, và chỉ với một từ thì bạn chắc đến đâu?
:::

::: exercise exr:f7-12-mixed-dish {level=2 kind=computation}
Những tế bào có dấu màu xanh lục đã mất gene Q, còn tế bào không có dấu thì chưa. Chúng bắt đầu trong cùng một đĩa, mỗi loại một nửa. Tế bào bình thường phân chia mỗi ngày một lần. Các con số là tự đặt.

1. Tế bào xanh lục cần 1,25 ngày cho một lần phân chia. Sau 10 ngày, mỗi loại đã qua bao nhiêu lần phân chia?
2. Khi ấy phần nào của đĩa là màu xanh lục?
3. Vì sao phép thử này sắc nét hơn việc đếm hai đĩa riêng?
:::

::: exercise exr:f7-12-read-a-claim {level=2 kind=context}
Một bản tóm tắt tự đặt viết: "Chúng tôi vặn nhỏ gene D trong tế bào giun nuôi cấy bằng một RNA nhỏ. RNA thông tin của D giảm còn 30 phần trăm so với tế bào không xử lí. Tế bào chuyển động chậm hơn. Chúng tôi kết luận rằng D là động cơ của tế bào."

Hãy nêu bốn nghi ngờ, và với mỗi nghi ngờ, nêu thí nghiệm gỡ được nó.
:::

::: exercise exr:f7-12-mothers-supply {level=2 kind=estimation}
Trứng của một con cá giữ RNA thông tin do cá mẹ làm ra. Giả sử cứ 4 giờ thì một nửa số ấy mất đi.

1. Hãy ước lượng sau một ngày còn lại bao nhiêu.
2. Protein làm từ RNA ấy thì bền. Đến khi nào bạn mới bắt đầu tin rằng một con cá đột biến không có protein này?
3. Làm sao bạn bỏ được phần dự trữ của cá mẹ?
:::

::: exercise exr:f7-12-relatives {level=3 kind=data}
Hãy dùng `count.py` và bộ dữ liệu `yeast-chromosome-one`.

1. Chạy chương trình với `--own` và kiểm tra lại con số 348 trên 2 000.
2. Sửa nó để nó in ra vị trí trên nhiễm sắc thể của những từ có một chỗ gần khớp. Hãy vẽ một bản đồ thô: bao nhiêu từ nằm ở một phần mười đầu, ở giữa và ở một phần mười cuối?
3. Làm như vậy với nhiễm sắc thể xáo trộn. Bạn chờ đợi gì, và bạn tìm thấy gì?
4. Hãy viết ba câu: bản đồ của bạn nói gì về việc chọn một RNA dẫn đường, và một nhiễm sắc thể không thể cho bạn biết điều gì?
:::

::: exercise exr:f7-12-a-pair-of-papers {level=3 kind=context}
Hãy tìm hai báo cáo đã công bố về cùng một gene của nấm men, giun tròn hay cá ngựa vằn, dùng hai phương pháp và được hai câu trả lời. Các bài tổng quan về morpholino và về can thiệp RNA là chỗ bắt đầu tốt.

1. Hãy điền bảng sáu lí do ở @sec:why-two-methods-disagree cho cặp của bạn. Các tác giả đã thử những hàng nào?
2. Bạn sẽ thêm một thí nghiệm nào?
3. Hãy viết kết quả của mỗi bên trong hai câu, sao cho cả hai nhóm đều đồng ý với lời của bạn.
:::
