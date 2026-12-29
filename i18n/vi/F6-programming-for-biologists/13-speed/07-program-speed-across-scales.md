---
title: Tốc độ, qua các thang kích thước
source: content/F6-programming-for-biologists/13-speed/07-program-speed-across-scales.md
source_hash: "8bba8c33"
translator: agent:f6-ch13
reviewed_by: ""
---

Hãy lấy một từ 25 chữ cái không có trong hệ gene, và tìm nó trên một mạch. Trong một hệ gene có các chữ cái ngẫu nhiên, cách đi dọc làm khoảng bốn phép so cho mỗi ba vị trí. Bảng này cho thấy điều đó nghĩa là gì với những kích thước có thật.

| Hệ gene | Số chữ cái | Đi dọc: số phép so | Danh sách đã xếp: số lần nhìn | Map: số câu hỏi |
| --- | --- | --- | --- | --- |
| phage lambda | 48 502 | 65 000 | 16 | 1 |
| *Escherichia coli* | 4,6 triệu | 6,2 triệu | 23 | 1 |
| nấm men bánh mì, *Saccharomyces cerevisiae* | 12 triệu | 16 triệu | 24 | 1 |
| lúa, *Oryza sativa* | 389 triệu | 520 triệu | 29 | 1 |
| người | 3,1 tỉ | 4,1 tỉ | 32 | 1 |
| dương xỉ *Tmesipteris oblanceolata* | 160 tỉ | 214 tỉ | 38 | 1 |

Các kích thước lấy từ [@blattner1997; @goffeau1996; @irgsp2005; @nurk2022; @fernandez2024], và hệ gene cuối là hệ gene lớn nhất được biết cho tới nay. Số bước là do tính ra. Hệ gene thật có nhiều đoạn lặp lại, nên đi dọc thật cần nhiều bước hơn một chút.

Hãy đọc các hàng từ trên xuống. Hệ gene lớn lên hơn ba triệu lần. Cách đi dọc tăng theo nó. Danh sách đã xếp đi từ 16 lần nhìn lên 38. Đó là lí do một phép tìm qua mọi trình tự đã biết có thể trả lời trong khi bạn ngồi chờ. BLAST, một chương trình mà các nhà sinh học dùng hằng ngày, bắt đầu từ những từ ngắn khớp nhau rồi chỉ tìm tiếp quanh chúng [@altschul1990; @altschul1997].

**Tế bào cũng gặp bài toán ấy.** Trước khi phân chia, một tế bào phải sao chép toàn bộ hệ gene của nó. Phần lớn vi khuẩn bắt đầu ở một chỗ trên vòng DNA của mình [@goodall2023]. Một tế bào người có khoảng 6 tỉ chữ cái phải chép, và nó bắt đầu ở 30 000 đến 50 000 chỗ trong mỗi lần phân chia [@mechali2010]. Vậy trung bình mỗi điểm khởi đầu lo cho 120 000 đến 200 000 chữ cái, một phần nhỏ của độ dài mà *E. coli* chép từ điểm khởi đầu duy nhất của nó. Nhiều bàn tay cùng lúc là chuyện có trước mọi máy tính. Tế bào chia việc được tốt, vì một quãng DNA có thể được chép mà không phải chờ những quãng khác.

Điều không đổi qua các thang kích thước là câu hỏi. Khi một thứ lớn lên, công việc tăng ra sao? Các nhà sinh học đã hỏi câu này về xương, về tim và về rừng. Giờ bạn có thể hỏi nó về một chương trình.
