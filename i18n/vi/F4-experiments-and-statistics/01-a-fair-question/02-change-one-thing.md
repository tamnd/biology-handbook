---
title: Đổi một thứ
source: content/F4-experiments-and-statistics/01-a-fair-question/02-change-one-thing.md
source_hash: 4ffec33e
translator: agent:f4-ch01
reviewed_by: ""
---

Bạn đã có phép so sánh. Giờ bạn phải làm nó công bằng. Quy tắc ngắn gọn: đổi đúng một thứ bạn đang hỏi, và giữ mọi thứ khác như nhau. Dựng hai nhóm giống nhau ở đất, ánh sáng, nước, tuổi, cách chăm và mọi thứ khác có thể chạm đến kết quả, và để chúng khác nhau ở đúng một thứ, phân bón cây. Rồi nếu nhóm được cho ăn cuối cùng cao hơn, thì phân bón là thứ duy nhất được tự do gây ra điều đó, vì nó là thứ duy nhất đã khác.

@fig:f4-01-two-groups cho thấy bản kế hoạch. Hai khay khởi đầu giống nhau. Một khay, nhóm xử lí, được cho phân bón cây. Khay kia, nhóm so sánh, được cho mọi thứ nhóm xử lí được cho trừ phân bón. Ở cuối bạn đo chiều cao của mỗi khay và so sánh. Khác biệt duy nhất đi vào là phân bón, nên khác biệt đi ra thuộc về phân bón.

::: figure fig:f4-01-two-groups {fig=f4-01-two-groups width=0.85 alt="Một sơ đồ của một phép thử công bằng. Ở trên cùng, một nhóm cây con, tất cả giống nhau, được chẻ bằng một chạc đi xuống thành hai nhóm bằng nhau. Nhóm bên trái ghi nhãn xử lí và nhận một thìa phân bón cây, vẽ như một cái thìa nhỏ. Nhóm bên phải ghi nhãn so sánh và nhận mọi thứ nhóm xử lí nhận trừ phân bón, vẽ như cùng cái thìa bị gạch chéo. Dưới mỗi nhóm một khay cây con bằng nhau cho thấy cùng đất, cùng nước và cùng ánh sáng cho cả hai. Ở dưới cùng một cái thước đo chiều cao cuối cùng của mỗi nhóm, và một mũi tên hai đầu giữa hai chiều cao ghi nhãn khác biệt thuộc về phân bón. Một ghi chú bên lề ghi một thứ khác, mọi thứ khác được giữ như nhau."}
Một phép thử công bằng về phân bón cây. Một nhóm cây con giống nhau được chẻ thành một nhóm xử lí, nhận phân bón, và một nhóm so sánh, nhận mọi thứ khác như nhau. Khác biệt duy nhất đi vào là phân bón, nên khác biệt về chiều cao đi ra thuộc về phân bón.
:::

Một phép thử dựng theo cách này có một cái tên trong sách này.

::: definition def:f4-01-fair-test (Một phép thử công bằng)
Một **phép thử công bằng** so sánh hai hay nhiều nhóm giống nhau ở mọi thứ có thể chạm đến kết quả, trừ đúng một thứ đang hỏi, thứ khác nhau giữa chúng một cách có chủ ý. Vì thứ đó là khác biệt duy nhất đi vào, bất kì khác biệt nào đi ra đều có thể quy cho nó.
:::

Nhóm nhận thứ đang hỏi là nhóm xử lí. Nhóm bị giữ lại không cho nhận nó, để cho thấy điều gì xảy ra khi không có nó, bạn sẽ gặp ở chương sau dưới tên nhóm đối chứng, và dựng nó cho khéo là một nghề riêng [[control-group>|nhóm đối chứng]]. Giờ hãy giữ lấy đòi hỏi rằng hai nhóm khởi đầu giống nhau. Đó là điều làm phép thử công bằng, và đó là điều mà phép thử rối bên phải @fig:f4-01-opening-plate đã vứt bỏ.

Giữ mọi thứ như nhau khó hơn nghe tưởng, vì thế giới có nhiều cách để khác nhau. Hai khay phải ngồi trong cùng ánh sáng, nên bạn không đặt một khay trên bệ và một khay trong góc. Chúng phải được cùng lượng nước, vào cùng những ngày. Chúng phải cùng tuổi và cùng loại cây con. Người đo chúng không nên biết khay nào là khay nào, để một hi vọng vào phân bón không len vào phép đọc. Mỗi điều này là một thứ bạn phải giữ như nhau một cách có chủ ý. Các chương phía trước cho bạn công cụ cho những thứ bạn không giữ được bằng tay, ngẫu nhiên cho các khác biệt bạn không thấy ở @sec:when-causes-tangle, và về sau là nhóm đối chứng, phân bổ ngẫu nhiên và lấy mẫu.

::: example ex:f4-01-warm-tadpoles (Nòng nọc ấm làm cho công bằng)
Bạn hỏi liệu một bể ấm hơn có làm nòng nọc lớn nhanh hơn không. Phép thử công bằng giữ mọi thứ như nhau trừ sự ấm. Bạn lấy nòng nọc từ một lứa, để chúng chung bố mẹ và tuổi, và chia chúng vào hai bể. Hai bể có cùng nước, cùng độ sâu, cùng thức ăn vào cùng những ngày, và cùng số nòng nọc. Một bể được giữ ở \qty{25}{^{\circ}C} và bể kia ở \qty{18}{^{\circ}C}, và đó là khác biệt duy nhất giữa chúng. Sau hai tuần bạn so chiều dài. Vì sự ấm là thứ duy nhất đã khác, một khác biệt về chiều dài thuộc về sự ấm.
:::

::: check chk:f4-01-hold-same
Trong phép thử nòng nọc ở trên, hãy nêu ba thứ bạn giữ như nhau giữa hai bể, và nói vì sao việc giữ số nòng nọc như nhau lại quan trọng.
:::

::: check chk:f4-01-one-difference
Một người làm vườn thử phân bón cây bằng cách cho nó vào các cây trên một ban công nắng và cho nước lã vào các cây trong một sân rợp bóng. Đây có phải một phép thử công bằng về phân bón không? Hãy nói nó phạm quy tắc nào và chữa thế nào.
:::
