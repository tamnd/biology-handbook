---
title: Bốn đại lượng
source: content/F4-experiments-and-statistics/15-how-many/03-the-four-quantities.md
source_hash: 28783d55
translator: agent:f4-ch15
reviewed_by: ""
---

Lực, bạn đã thấy, dịch theo cỡ hiệu ứng, theo cỡ mẫu và theo mức ý nghĩa. Đây không phải ba quy tắc riêng mà là một. Bốn đại lượng, cỡ hiệu ứng, cỡ mẫu, mức ý nghĩa và lực, bị buộc bởi một quan hệ duy nhất, sao cho ba cái bất kì trong chúng định cái thứ tư. Đây là động cơ của cả chương: nó cho bạn giải ra đại lượng duy nhất bạn chưa biết.

Gọi tên bốn cái lần lượt. Cỡ hiệu ứng $\delta$ là khác biệt bạn muốn phát hiện, theo đơn vị độ trải, từ mục trước. Mức ý nghĩa $\alpha$ là vạch bạn kẻ cho một báo động giả, từ Chương 10, gần như luôn đặt ở năm trên một trăm. Lực $1 - \beta$ là cơ hội bắt được hiệu ứng, từ mục đầu, thường đặt ở một mục tiêu 0,80. Cái thứ tư là số đơn vị bạn đo.

::: definition def:f4-15-sample-size (Cỡ mẫu)
**Cỡ mẫu** là số đơn vị độc lập được đo trong một nghiên cứu, viết là $n$, đếm theo các lặp sinh học của Chương 4 chứ không theo các lần nhìn lặp lại vào một đơn vị. Với một so sánh hai nhóm thì chính số trong mỗi nhóm điều khiển lực, nên một nghiên cứu thường được mô tả bằng cỡ của một nhóm. Đó là đại lượng mà người lập kế hoạch hay giải ra nhất, vì ba cái kia đã được cố định bởi quy ước hay bởi sinh học trước khi nghiên cứu bắt đầu.
:::

Bốn cái khóa với nhau qua bức tranh hai đường cong ở @sec:the-power-of-a-test. Mỗi đại lượng là một tay nắm lên chỗ các đường cong ngồi, chúng rộng thế nào, và chỗ vạch rơi, và dịch một cái thì buộc những cái kia. @fig:f4-15-four-quantities vẽ bốn cái như một vòng, và chú thích của nó cho chiều của mỗi lực đẩy.

::: figure fig:f4-15-four-quantities {fig=f4-15-four-quantities width=0.9 alt="Bốn hộp đặt thành một vòng, nối bằng các đoạn thẳng, mỗi hộp một đại lượng. Hộp trên viết lực, cơ hội bắt được. Hộp phải viết cỡ mẫu, bao nhiêu đơn vị. Hộp dưới viết mức ý nghĩa, tỉ lệ báo động giả. Hộp trái viết cỡ hiệu ứng, tín hiệu chia cho độ trải. Ở giữa một ghi chú viết cố định ba cái bất kì thì cái thứ tư đã định. Vòng cho thấy bốn cái là một quan hệ nhìn từ bốn phía."}
Bốn đại lượng gắn với nhau. Cố định ba cái bất kì thì cái thứ tư đã định. Một hiệu ứng lớn hơn thì dễ bắt hơn, nên nó nâng lực. Một mẫu lớn hơn làm hẹp các đường cong, nên nó nâng lực. Một mức chặt hơn, một $\alpha$ nhỏ hơn, dịch vạch ra ngoài và hạ lực. Để đạt một lực cao hơn với cùng hiệu ứng và mức, bạn phải tăng mẫu. Các đoạn nối của vòng không có mũi tên, vì một quan hệ có thể giải ra cho bất cứ đại lượng nào bạn để chưa biết.
:::

Đọc bốn lực đẩy từng cái một, mỗi cái với những cái kia giữ yên. Tăng cỡ hiệu ứng thì lực lên, vì một khác biệt thật lớn hơn kéo hai đường cong ra xa nhau. Tăng cỡ mẫu thì lực lên, vì sai số chuẩn của Chương 8 giảm theo căn của mẫu, cái này làm hẹp cả hai đường cong. Làm mức chặt hơn, một $\alpha$ nhỏ hơn, thì lực xuống, vì vạch dịch ra ngoài và trao nhiều phần của đường cong hiệu ứng cho phía bỏ sót hiệu ứng. Đòi nhiều lực hơn thì, với hiệu ứng và mức đã cố định, bạn phải tăng mẫu để có nó.

::: example ex:f4-15-which-unknown (Đại lượng nào bạn giải ra)
Ba cách dùng của một quan hệ, mỗi cách để chưa biết một đại lượng khác. Trước một nghiên cứu, bạn cố định $\alpha$ ở 0,05, đặt một lực mục tiêu 0,80, gọi tên cỡ hiệu ứng đáng tìm, và giải ra cỡ mẫu: đây là lập kế hoạch nghiên cứu, chủ đề của @sec:a-sample-size-calculation. Sau một nghiên cứu với cỡ mẫu đã cố định bởi cái bạn kham nổi, bạn đặt vào $\alpha$, cỡ hiệu ứng đáng tìm và cỡ mẫu đó, và giải ra lực, để biết nghiên cứu từng có cơ hội nào. Đừng đặt vào hiệu ứng mà nghiên cứu tình cờ quan sát được, vì đó là một phỏng đoán đầy nhiễu về hiệu ứng thật. Cho mức, một cỡ mẫu và một lực mục tiêu, bạn có thể thay vào đó giải ra cỡ hiệu ứng nhỏ nhất mà nghiên cứu có thể bắt. Trường hợp của người lập kế hoạch, giải ra cỡ mẫu, là hữu ích nhất, vì đó là trường hợp bạn có thể hành động trước khi dùng con vật nào.
:::

::: check chk:f4-15-direction
Một đồng nghiệp muốn nâng lực của một nghiên cứu đã lên kế hoạch nhưng không thể thu thêm đơn vị và sẽ không nới lỏng mức ý nghĩa. Cỡ hiệu ứng được đặt bởi sinh học. Từ bốn đại lượng, giải thích vì sao đồng nghiệp bị kẹt.
:::

Vậy bốn đại lượng là một quan hệ nhìn từ bốn phía. Mục kế tiếp vẽ quan hệ như một đường cong của lực theo cỡ mẫu, cái này cho thấy ngay cần bao nhiêu đơn vị để đạt một cơ hội thành công tốt và vì sao quá ít đơn vị khiến một nghiên cứu không thể trả lời chính câu hỏi của nó.
