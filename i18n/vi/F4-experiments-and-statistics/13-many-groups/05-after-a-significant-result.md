---
title: Sau một kết quả có ý nghĩa
source: content/F4-experiments-and-statistics/13-many-groups/05-after-a-significant-result.md
source_hash: 76801f30
translator: agent:f4-ch13
reviewed_by: ""
---

Phân tích phương sai trả lời một câu hỏi: các nhóm có đều giống nhau không, hay không? Một F có ý nghĩa nói là không. Nó không nói nhóm nào khác nhóm nào. Trong ví dụ xuyên suốt F bằng 23 bảo bạn bốn loại phân không đều như nhau, nhưng nó không bảo bạn liệu phân C có thắng đối chứng, liệu A và B có khác nhau, hay ranh giới rơi vào đâu. Với điều đó bạn cần so sánh các nhóm theo cặp, và giờ bạn trở lại vấn đề nhiều phép thử của phần đầu. Khác biệt là phép thử toàn cục đã cho bạn vào cửa rồi, và nó dẫn cách bạn gõ lên các cửa trong.

Nước đi đầu tiên và tốt nhất là một so sánh định trước. Một so sánh định trước là một khác biệt giữa các nhóm mà bạn đặt tên trước khi bạn thấy dữ liệu, vì câu hỏi của bạn chỉ vào nó. Nếu nghiên cứu được dựng để hỏi liệu mỗi loại phân có thắng đối chứng, thì ba so sánh của mỗi loại phân với đối chứng là định trước, và bạn chỉ thử ba cái đó, không phải cả sáu cặp. Lập kế hoạch thu hẹp bộ phép thử từ danh sách đầy đủ các cặp xuống còn vài cái nghiên cứu nhắm tới, cái giữ đống cơ hội báo động giả nhỏ. Quy tắc là viết các so sánh có ý nghĩa vào kế hoạch trước thí nghiệm, sao cho các phép thử ít và được chọn có lí do, không phải câu ra từ dữ liệu về sau.

::: check chk:f4-13-planned
Một thử nghiệm trồng cây dưới một đối chứng và ba loại phân, và mục tiêu duy nhất của nó là tìm ra liệu mỗi loại phân có thắng đối chứng. Mục tiêu đó đòi bao nhiêu so sánh, và vì sao cái đó ít hơn thử mọi cặp của bốn nhóm?
:::

Khi dù sao bạn cũng phải làm vài so sánh, hãy làm mỗi cái khắt khe hơn sao cho cả bộ vẫn chỉ mang một rủi ro báo động giả một phần hai mươi. Cách giản dị nhất là hiệu chỉnh Bonferroni: chia mức của mỗi phép thử cho số so sánh. Ý là tấm gương của phần đầu. Ở đó bạn thấy cơ hội báo động giả của một bộ tăng theo số phép thử; ở đây bạn co cơ hội riêng của mỗi phép thử theo cùng số đếm đó, nên bộ trở lại mức bạn muốn.

::: example ex:f4-13-bonferroni (Một mức đã hiệu chỉnh cho sáu so sánh)
Sáu so sánh sẽ chia nhau một tổng rủi ro báo động giả năm phần trăm. Hiệu chỉnh Bonferroni thử mỗi cái ở $0.05 / 6 = 0.008$ thay cho $0.05$. Một cặp được gọi là khác nhau chỉ khi giá trị p riêng của nó rơi dưới $0.008$, không phải chỉ dưới $0.05$. Mỗi phép thử giờ khắt khe hơn, nên vài khác biệt thật có thể lọt qua không được gọi, đó là cái giá của việc canh cả bộ chống lại một báo động giả.
:::

Hiệu chỉnh đổi một rủi ro lấy một rủi ro khác. Làm mỗi phép thử khắt khe hơn hạ cơ hội một báo động giả qua cả bộ, nhưng nó nâng cơ hội bỏ lỡ một khác biệt thật, vì một khoảng cách thật giờ phải vượt một thanh cao hơn. Với vài so sánh định trước thanh hầu như không lên và sự đánh đổi là dễ; với tất cả các cặp của nhiều nhóm thanh lên xa đến mức các khác biệt thật thường bị bỏ lỡ. Đó là một lí do nữa để lập kế hoạch vài so sánh thay vì thử mọi cặp: ít so sánh hơn nghĩa là một hiệu chỉnh nhẹ hơn và nhiều lực hơn để thấy cái có ở đó.

Vậy thứ tự công việc là cố định. Vẽ các nhóm và nhìn, như Chương 6 dạy. Chạy một phân tích phương sai để hỏi liệu các nhóm có khác nhau chút nào. Nếu F có ý nghĩa, đi tiếp tới các so sánh bạn đã định, hiệu chỉnh theo số bạn làm. Nếu không, dừng lại: dữ liệu không cho bạn giấy phép đi câu qua các cặp tìm một khác biệt mà phép thử toàn cục không tìm ra. Cả chương này là một lớp canh chống lại sai lầm xưa nhất trong so sánh các nhóm, là cứ thử mãi cho tới khi cái gì đó lộ ra.
