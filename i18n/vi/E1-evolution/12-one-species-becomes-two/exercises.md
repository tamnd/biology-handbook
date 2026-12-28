---
title: Bài tập
source: content/E1-evolution/12-one-species-becomes-two/exercises.md
source_hash: 88c29031
translator: agent:e1-ch12
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi con số hãy viết thêm một câu về các con vật hay cây đó. Những con số không có nguồn là do bịa ra cho bài tập.

::: exercise exr:e1-12-which-barrier {level=1 kind=context}
Hãy gọi tên rào cản trong mỗi trường hợp và nói nó là trước hợp tử hay sau hợp tử.

1. Hai loại đom đóm chớp sáng theo nhịp khác nhau, và con cái chỉ đáp lại nhịp của loại mình.
2. Hai loài thông tung phấn vào tháng Hai và tháng Tư.
3. Một cây lai của hai loài hướng dương lớn tốt, nhưng một nửa hạt phấn của nó bị chết.
4. Trứng của một loài cầu gai không cho tinh trùng của một loài cầu gai khác trong cùng vịnh đi vào.
:::

::: exercise exr:e1-12-three-barriers {level=1 kind=computation}
Hai loài lan mọc trong một thung lũng. Mùa hoa khác nhau chặn 60 phần trăm sự trộn lẫn. Các loài bướm đêm khác nhau chặn 90 phần trăm của phần còn lại. Trong số hạt lai, 70 phần trăm không mọc.

1. Còn lại bao nhiêu phần trộn lẫn?
2. Một người bạn cộng $60 + 90 + 70$ và được 220 phần trăm. Phép cộng này sai ở đâu?
:::

::: exercise exr:e1-12-weigh-a-barrier {level=2 kind=computation}
Hãy dùng hai loài hoa khỉ với $b_1 = 0.587$ cho nơi sống, $b_2 = 0.976$ cho khách thăm và $b_3 = 0.708$ cho hạt phấn.

1. Mỗi rào cản chặn bao nhiêu trong toàn bộ sự trộn lẫn, khi chúng tác động theo thứ tự này?
2. Hãy hình dung một năm không còn khách thăm và gió mang hạt phấn đi, nên $b_2 = 0$. Còn lại bao nhiêu phần?
3. Trong hai rào cản đầu, rào cản nào có vẻ quan trọng hơn theo kết quả của câu 1, và rào cản nào tự nó mạnh hơn? Hãy giải thích sự khác nhau.
:::

::: exercise exr:e1-12-more-boxes {level=1 kind=computation}
Trong hai hộp với *Drosophila pseudoobscura*, số lần giao phối như sau [@dodd1989].

| Hộp | cùng loại | khác loại |
| --- | --- | --- |
| một lồng tinh bột với một lồng maltose | 55 | 19 |
| một lồng tinh bột với một lồng tinh bột khác | 33 | 27 |

Hãy tính chỉ số cách li cho mỗi hộp. Hộp nào là đối chứng, và nó cho bạn biết điều gì?
:::

::: exercise exr:e1-12-lizards-in-cages {level=2 kind=data}
Bốn quần thể của một loài thằn lằn đã sống mười năm trên bốn hòn đảo nhỏ. Đảo P và Q khô. Đảo R và S ẩm. Sinh viên cho thằn lằn của hai đảo vào chung một chỗ và đếm số lần giao phối.

| Cặp đảo | cùng đảo | khác đảo |
| --- | --- | --- |
| P và Q (khô, khô) | 26 | 24 |
| R và S (ẩm, ẩm) | 23 | 27 |
| P và R (khô, ẩm) | 36 | 14 |
| Q và S (khô, ẩm) | 33 | 17 |

1. Hãy tính bốn chỉ số cách li.
2. Hai hàng đầu loại trừ điều gì?
3. Sinh viên bắt thằn lằn trên đảo và thử chúng ngay trong ngày. Bước nào trong thiết kế của Dodd bị thiếu, và điều gì có thể sai?
:::

::: exercise exr:e1-12-clock {level=1 kind=estimation}
Hai dạng của một loài tôm gõ mõ, mỗi dạng từ một phía của Panama, khác nhau ở 9,8 trên mỗi 100 chữ cái của một đoạn DNA ti thể. Hãy dùng tốc độ 1,4 khác biệt trên mỗi 100 chữ cái cho mỗi triệu năm.

1. Hãy ước lượng thời điểm hai dạng tách ra.
2. Dải đất khép kín khoảng 2,8 triệu năm trước. Làm sao chúng có thể tách ra trước đó?
3. Giả sử tốc độ đúng là 2,0. Ước lượng mới là bao nhiêu? Điều này cho bạn biết gì về ước lượng đầu?
:::

::: exercise exr:e1-12-order-in-one-line {level=2 kind=derivation}
Một loài có kiểu gene $AA\,BB$. Một allele mới $a$ có hại khi đi cùng $b$, một allele mới ở gene thứ hai, và vô hại khi đi cùng $B$. Allele $b$ vô hại khi đi cùng $A$.

1. Hãy viết bốn tổ hợp gồm một allele của mỗi gene vào một bảng, và đánh dấu tổ hợp có hại.
2. Hãy vẽ một con đường gồm các bước đơn từ $A, B$ đến $a, B$ và một con đường khác từ $A, B$ đến $A, b$. Có bước nào gây hại không?
3. Một quần thể có thể đi từ $a, B$ đến $a, b$ không? Hãy nói vì sao cặp có hại cần hai quần thể.
:::

::: exercise exr:e1-12-count-the-pairs {level=2 kind=computation}
Hai quần thể đã tách rời một thời gian. Mỗi quần thể có $n$ allele mới, ở các gene khác nhau. Giả sử mỗi cặp gồm một allele mới của bên này và một allele mới của bên kia gây hại với xác suất 1 trên 200.

1. Có bao nhiêu cặp với $n = 10$, với $n = 20$ và với $n = 40$?
2. Bạn chờ đợi bao nhiêu cặp gây hại trong mỗi trường hợp?
3. Các allele mới đến với tốc độ đều. Sau thời gian gấp mấy lần thời gian đầu thì bạn chờ đợi số cặp gây hại gấp 16 lần?
:::

::: exercise exr:e1-12-goatsbeard-sets {level=1 kind=computation}
*Tragopogon dubius*, *T. pratensis* và *T. porrifolius* mỗi loài có 12 nhiễm sắc thể.

1. Cây lai của *T. dubius* và *T. porrifolius* có bao nhiêu nhiễm sắc thể trước khi nhân đôi, và *T. mirus* có bao nhiêu?
2. Một hạt phấn của *T. mirus* rơi lên *T. miscellus* và tạo thành hạt. Cây con có bao nhiêu nhiễm sắc thể?
3. Bao nhiêu bộ của nó đến từ *T. dubius*, và những bộ nào không có bạn cặp cùng loại?
:::

::: exercise exr:e1-12-spokane-search {level=2 kind=data}
Năm 1949 người ta biết hai quần thể *T. miscellus*, mỗi quần thể có dưới 100 cây [@kovarik2005]. Năm 1990 một cuộc tìm kiếm ở 90 nơi thấy nó ở 38 nơi [@novak1991]. Cũng cuộc tìm kiếm ấy thấy *T. mirus* ở 9 nơi.

1. Bao nhiêu phần số nơi có *T. miscellus*, và bao nhiêu phần có *T. mirus*?
2. Râu dê cần khoảng hai năm từ hạt đến hạt. Có bao nhiêu thế hệ giữa năm 1949 và năm 1990?
3. Hãy nêu hai lí do vì sao số nơi đếm được không cho thấy *T. miscellus* là loài thích nghi hơn trong hai loài.
:::

::: exercise exr:e1-12-apple-orchard {level=2 kind=context}
Trong một thung lũng có táo gai, một người nông dân trồng những cây táo đầu tiên. Giống táo này chín *sau* quả táo gai bốn tuần.

1. Hãy tiên đoán những con ruồi táo gai nào có nhiều khả năng dùng táo nhất: những con chui lên sớm hay muộn trong mùa?
2. Chọn lọc sẽ thay đổi tính trạng nào ở ruồi sống trên táo, và theo hướng nào?
3. Hãy nêu hai phép đo cho thấy sau 100 năm một rào cản đã bắt đầu hình thành hay chưa.
:::

::: exercise exr:e1-12-crow-line {level=2 kind=data}
Hai dạng của một loài quạ, một dạng đen và một dạng xám, gặp nhau dọc một đường chạy qua một đất nước. Sinh viên ghi tỉ lệ allele lông đen ở các làng trên một con đường cắt ngang đường ấy.

| Khoảng cách tính từ đường, km | -60 | -30 | -10 | 0 | 10 | 30 | 60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tỉ lệ allele đen | 0,99 | 0,96 | 0,72 | 0,49 | 0,30 | 0,05 | 0,01 |

1. Hãy vẽ đồ thị. Tỉ lệ giảm từ 0,9 xuống 0,1 trên khoảng cách chừng bao nhiêu?
2. Một gene thứ hai, cho một enzyme của gan, có cùng tỉ lệ 0,5 ở cả bảy nơi. Điều này cho bạn biết gì về sự trộn lẫn giữa hai dạng?
3. Con lai của những con quạ này sống và sinh sản được. Hãy nêu một cách giải thích cho sự thay đổi dốc ở bộ lông mà hợp với cả hai gene.
:::

::: exercise exr:e1-12-reinforce-test {level=3 kind=context}
Hai loài dế sống trong một đất nước có một dãy núi. Ở phía bắc chỉ có loài X, ở phía nam chỉ có loài Y, và ở giữa có cả hai. Con lai của chúng bất thụ. Bạn ngờ rằng có sự tăng cường cách li ở việc con cái lựa chọn tiếng hát.

1. Hãy viết ra bạn sẽ đo gì, ở những nơi nào, và ở bao nhiêu nơi.
2. Hãy nêu kết quả bạn chờ đợi nếu sự tăng cường cách li đã tác động, và kết quả nếu nó không tác động.
3. Hãy nêu một cách giải thích khác cho ra cùng kiểu kết quả, và một phép đo có thể phân biệt hai cách.
4. Đối chứng của bạn là gì?
:::

::: exercise exr:e1-12-barriers-in-any-order {level=2 kind=derivation}
Rào cản 1 chặn phần $b_1$ của những gì đến được nó, và rào cản 2 chặn phần $b_2$.

1. Hãy chứng tỏ rằng phần còn lại không phụ thuộc vào việc rào cản nào tác động trước.
2. Hãy chứng tỏ rằng phần trộn lẫn mà rào cản 2 chặn *có* phụ thuộc vào thứ tự.
3. Một sinh viên nói rằng các rào cản trước khi có hạt mới là đáng kể, vì chúng làm 99 phần trăm công việc. Điều gì đúng trong câu này, và điều gì chỉ là chuyện thứ tự?
:::

::: exercise exr:e1-12-hybrid-shares {level=3 kind=data}
Ở một con suối, bạn trồng 1200 hạt của hai loài anh túc mọc cạnh nhau. Bạn thấy 594 cây loại 1, 600 cây loại 2 và 6 cây lai. Giả sử khi không có rào cản nào thì hai loại trộn lẫn tự do, và số cây bố mẹ của hai loại bằng nhau.

1. Nếu không có rào cản nào, bạn chờ đợi bao nhiêu cây lai?
2. Hãy so sánh với điều bạn thấy, và ước lượng độ mạnh tổng cộng của các rào cản.
3. Trong nhà kính, hạt phấn khác loại cho số hạt bằng hạt phấn cùng loại, và hạt lai mọc tốt như những hạt khác. Rào cản phải tác động giữa những bước nào trong đời của cây?
4. Hãy lập kế hoạch một ngày quan sát ở con suối để kiểm tra câu trả lời của bạn.
:::
