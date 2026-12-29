---
title: Bàn giao qua nhiều thang đo
source: content/F5-mathematical-models-in-biology/16-a-model-that-others-can-run/08-a-hand-over-across-scales.md
source_hash: "4d3735a0"
translator: agent:f5-ch16
reviewed_by: ""
---

Một cây hướng dương nằm vừa trên một tờ giấy. Còn một phân tử, một tế bào, một cánh đồng, một thành phố thì sao? Bảy dòng vẫn là bảy dòng ấy, chỉ sức nặng của chúng thay đổi.

| Cỡ của sự sống | Dòng khó | Người lạ cần gì nhất |
| --- | --- | --- |
| Một phân tử | chương trình và phiên bản | các tệp đầu vào, và thứ tự chúng được đọc |
| Một dây thần kinh | cách tính và bước | các tốc độ ở gần $0/0$, điện thế lúc đầu |
| Một tế bào với 200 đại lượng | các tham số | một tệp cho máy, vì không ai gõ 500 con số mà không nhầm |
| Một khuẩn lạc mười tế bào | may rủi | số mầm, và trung bình cùng độ tản của nhiều lần chạy |
| Một cánh đồng cây | dữ liệu | đã đo ai, ở đâu, và số trung bình che đi điều gì |
| Một thị trấn có bệnh | dữ liệu và quyền | một ví dụ với những người bịa ra, và phải hỏi ai để xin hồ sơ thật |

Một tế bào với 200 đại lượng có nhiều tham số hơn mức ai đó đọc thành tiếng nổi, nên ở đó tệp cho máy không phải là thứ xa xỉ. Trong một khuẩn lạc nhỏ, không có hai lần chạy nào giống nhau (Chương 12, Những con số nhỏ), và một đường cong là một giá trị kiểm tra tồi. Tỉ lệ khuẩn lạc chết hết trong 10 000 lần chạy thì tốt, kèm theo khoảng mà may rủi cho phép. Trong một thị trấn, các phương trình thì ngắn còn thế giới phía sau chúng thì lớn: hãy hỏi ai đã được đếm và ai thì không.

Hãy đi xuống cột thứ hai. Dòng khó nhất là dòng mà ở đó mô hình của bạn gặp một thứ không do bạn làm ra: một chương trình, một cái máy, may rủi, một cánh đồng, con người. Hãy viết dòng ấy trước tiên.

::: check chk:f5-16-my-hard-line
Đây là ba mô hình: (a) thuỷ triều trên một bãi bùn và các con giun trong đó, (b) một enzyme với hai hằng số tốc độ, (c) sự lan của một lời đồn trong một lớp học có nêu tên. Với mỗi mô hình, dòng nào sẽ khó nhất?
:::
