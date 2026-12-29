---
title: Một thế giới nhỏ qua các thang bậc
source: content/F6-programming-for-biologists/12-a-small-world/07-small-world-across-scales.md
source_hash: "be7d0302"
translator: agent:f6-ch12
reviewed_by: ""
---

Quy tắc cho một ô chỉ dài một hai dòng. Điều thay đổi từ thế giới này sang thế giới khác là số lần nó được thực hiện.

| Thế giới | Chỗ hoặc tác tử | Số bước | Quy tắc được thực hiện |
| --- | --- | --- | --- |
| một tàu lượn trên 6 nhân 6 ô | 36 | 4 | 144 lần |
| 12 bản sao của một gene, số mầm 1 | 12 | 16 | 192 lần |
| 20 con ốc trên tấm kính của chúng | 20 | 10 000 giờ | 200 000 lần |
| tấm kính dưới những con ốc ấy | 400 | 10 000 giờ | 4 triệu lần |
| 1 000 bộ, mỗi bộ 107 chai | 3 424 000 bản sao | 19 | 65 triệu lần |

Một người làm mỗi giây một ô, không ngủ, sẽ cần 46 ngày cho tấm kính. Máy khiến việc chọn một thế giới lớn hơn trở nên dễ dàng. Trước khi chọn, hãy hỏi kích thước ấy để làm gì. Tàu lượn cần 36 ô, và nhiều ô hơn không cho thấy gì mới. Số hòn đảo phải lớn vì ta hỏi về một trung bình và một xác suất.

Sinh vật thực hiện các quy tắc ở mọi thang bậc, và tất cả cùng một lúc. Trên da một con thằn lằn, hàng nghìn vảy thay đổi mà không chờ nhau. Máy làm hết cái này đến cái khác và phải giả vờ rằng mọi thứ xảy ra cùng lúc. Lưới mới trong `next` chính là sự giả vờ ấy.

Thời gian cũng có thang bậc. Một bước trong Trò chơi sự sống không có độ dài. Một giờ của đàn ốc thì có, và chính ta đã chọn nó. Khi đọc một mô hình, hãy tìm độ dài một bước của nó trước khi nhìn các hình ảnh. Bản thân cái máy cần bao lâu là câu hỏi của Chương 13, Tốc độ.

::: check chk:f6-12-work-by-hand
Hãy kiểm tra hai chỗ trong bảng: 4 triệu giây là bao nhiêu ngày, và làm sao có được 65 triệu ở dòng cuối?
:::
