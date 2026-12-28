---
title: Bài tập
source: content/E1-evolution/10-why-sex/exercises.md
source_hash: ba213300
translator: agent:e1-ch10
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Khi một bài cho tỉ lệ, trước hết hãy đổi chúng thành tỉ số. Khi bài đưa ra một ý tưởng về lí do sinh sản hữu tính tồn tại, hãy hỏi hai điều: nó có tác động đủ nhanh không, và bạn sẽ thấy gì nếu nó sai?

::: exercise exr:e1-10-sort-the-cases {level=1 kind=context}
Hãy xếp loại từng trường hợp: sinh sản không trộn gene, trộn gene không sinh sản, hoặc cả hai cùng lúc.

1. Một con rệp cây đẻ con cái vào tháng Sáu.
2. Hai vi khuẩn chạm nhau, và một đoạn DNA truyền từ con này sang con kia.
3. Một con ốc bùn có hai bộ nhiễm sắc thể giao phối và sinh con.
4. Một cây bồ công anh có ba bộ nhiễm sắc thể tạo hạt.
:::

::: exercise exr:e1-10-doublings {level=1 kind=computation}
Các giả thiết của @prop:e1-10-cost-of-sex đều đúng. Trong một cái ao có 8 con cái vô tính và 1024 con cái hữu tính.

1. Hãy cho tỉ số của con cái vô tính trên con cái hữu tính.
2. Sau bao nhiêu thế hệ thì tỉ số bằng 1?
3. Hai thế hệ sau đó, dòng vô tính chiếm tỉ lệ bao nhiêu trong số con cái?
:::

::: exercise exr:e1-10-name-the-assumption {level=1 kind=context}
Trong mỗi trường hợp, một dòng vô tính không tăng nhanh như @prop:e1-10-cost-of-sex nói. Hãy nêu tên giả thiết không đúng.

1. Ở một loài cá nhỏ, con bố canh trứng, và trứng không có ai canh thì bị ăn mất.
2. Một dòng vô tính của một loài cỏ có ít hạt trong mỗi bông hơn những cây hữu tính.
3. Một con ong đẻ hai trứng thành con cái cho mỗi trứng thành con đực.
4. Một loài sán làm vô sinh phần lớn dòng vô tính và ít con ốc hữu tính.
:::

::: exercise exr:e1-10-harmful-company {level=1 kind=context}
Trong một quần thể nấm men không trộn gene, một tế bào có thêm một đột biến có ích. Tế bào ấy vốn đã mang hai đột biến có hại với tác động nhỏ.

1. Điều gì xảy ra với hai đột biến có hại nếu đột biến có ích lan đến mọi tế bào?
2. Việc trộn gene có thể thay đổi kết cục như thế nào?
3. Kết quả nào trong @ev:e1-10-yeast khớp với câu trả lời của bạn?
:::

::: exercise exr:e1-10-tank-shares {level=2 kind=computation}
Trong một ví dụ với những con số được bịa ra, 200 con ốc được thả vào một bể, và 60 con trong đó là vô tính. Ở thế hệ sau, 168 trên 400 con ốc là vô tính.

1. Hãy cho hai tỉ lệ và hai tỉ số.
2. Tỉ số đã thay đổi bao nhiêu lần?
3. So thừa số ấy với cái giá 2,14 và khoảng của nó trong @ev:e1-10-tanks. Bể này có khớp không?
4. Bạn của bạn chia hai tỉ lệ cho nhau và nói "thừa số chỉ là 1,4, nên cái giá không phải gấp đôi". Người bạn ấy đã bỏ sót điều gì?
:::

::: exercise exr:e1-10-care-of-fathers {level=2 kind=derivation}
Cho một cặp bố mẹ nuôi được $c\,n$ con sống đến lúc sinh sản, trong khi một bà mẹ vô tính nuôi $n$ con mà không có ai giúp. Một nửa số con của cặp bố mẹ là con đực.

1. Làm lại phép đếm của @sec:the-price-of-sons và tìm thừa số mà tỉ số của con cái vô tính trên con cái hữu tính được nhân với trong một thế hệ.
2. Với giá trị nào của $c$ thì dòng vô tính không được gì?
3. Ở một loài chim, một cặp nuôi được 5 con, và một bà mẹ không có ai giúp nuôi được 3. Dòng vô tính có lợi không? Nhanh đến đâu?
:::

::: exercise exr:e1-10-more-daughters {level=2 kind=derivation}
Ở một số côn trùng, con cái sinh ra nhiều hơn con đực. Cho một tỉ lệ $m$ của số con hữu tính là con đực, và giữ mọi giả thiết khác của @prop:e1-10-cost-of-sex.

1. Hãy chỉ ra rằng tỉ số được nhân với $1/(1-m)$ ở mỗi thế hệ.
2. Kiểm tra công thức với $m = 1/2$ và với $m = 0$. Hãy nói bằng lời trường hợp thứ hai nghĩa là gì.
3. Sau bao nhiêu thế hệ thì một con cái vô tính giữa 1000 con cái hữu tính đạt tỉ số 1, với $m = 1/2$ và với $m = 1/5$?
:::

::: exercise exr:e1-10-fixed-or-lost {level=2 kind=data}
Hãy dùng bảng số đếm trong @sec:what-mixing-breaks-and-makes.

1. Giả sử việc trộn gene không làm thay đổi gì ở những cái được cố định. Hãy gộp hai cột lại. Tỉ lệ được cố định trong cả 350 đột biến là bao nhiêu?
2. Khi đó bạn dự kiến có bao nhiêu đột biến được cố định trong số 183 và trong số 167?
3. So với các số đếm. Chúng lệch về phía nào, và lệch bao nhiêu?
4. Các quần thể có trộn gene thích nghi nhanh hơn dù ít đột biến được cố định hơn. Làm sao có thể như thế?
:::

::: exercise exr:e1-10-best-class {level=2 kind=computation}
Hãy dùng công thức $N\, e^{-U/s}$ của @ex:e1-10-five-in-a-hundred-thousand.

1. Tìm cỡ của nhóm tốt nhất với $N = 1\,000\,000$, $U = 0.2$ và $s = 0.02$.
2. Tìm nó với $N = 100\,000$, $U = 0.1$ và $s = 0.02$.
3. Thay đổi nào giúp nhiều hơn: số cá thể gấp mười lần, hay số đột biến giảm một nửa?
4. Với một quần thể nào đó công thức cho 0,05. Một nhóm có 0,05 cá thể nghĩa là gì?
:::

::: exercise exr:e1-10-read-ratchet {level=2 kind=context}
Hãy nhìn @fig:e1-10-ratchet-strip.

1. Giữa ô (a) và ô (b), một cột biến mất. Có phải do chọn lọc không? Hãy giải thích.
2. Ngọn đồi dịch sang phải từ (b) đến (c). Điều đó nghĩa là gì với cơ hội sinh sản trung bình?
3. Trong ô (d), mũi tên dẫn từ nhóm 1 đến nhóm 0. Với điều kiện nào thì hai bố mẹ thuộc nhóm 1 có thể có một đứa con như thế, và với điều kiện nào thì không?
:::

::: exercise exr:e1-10-survey-doubts {level=2 kind=context}
Một học sinh đọc @ev:e1-10-survey và viết: "Nghiên cứu này là một chứng minh rằng kí sinh trùng gây ra sinh sản hữu tính ở ốc."

1. Hãy nêu hai điều sai trong câu ấy.
2. Hãy gợi ý một nguyên nhân khác có thể làm cho cả con đực và kí sinh trùng cùng phổ biến ở cùng những hồ.
3. Những nghiên cứu nào về sau trong chương này làm cho kí sinh trùng thành một ứng viên tốt hơn so với năm 1987? Hãy kể hai nghiên cứu, và nói mỗi nghiên cứu bổ sung điều gì.
:::

::: exercise exr:e1-10-how-choosy {level=2 kind=computation}
Hãy dùng thừa số $2(1-x)/(1-y)$ của @ex:e1-10-how-many-must-fall.

1. Trong một năm, 30 trên 100 con cái vô tính và 10 trên 100 con cái hữu tính bị nhiễm. Dòng vô tính được hay thua?
2. Trong một năm khác, hai số ấy là 70 và 10. Lần này thì sao?
3. Hai năm ấy cứ nối tiếp nhau hết lần này đến lần khác. Về lâu dài dòng vô tính có lợi không? Hãy dùng tích của hai thừa số.
4. Điều này nói gì về một nghiên cứu chỉ kéo dài một năm?
:::

::: exercise exr:e1-10-frozen-strain {level=2 kind=context}
Trong thí nghiệm của @ev:e1-10-morran, chủng không đổi được lấy từ tủ đông.

1. Vì sao nó được giữ trong tủ đông mà không phải trên đĩa nuôi từ tuần này sang tuần khác?
2. Bạn dự đoán gì cho những con giun chỉ biết giao phối, khi sống với chủng thay đổi?
3. Giả sử tỉ lệ giao phối giữ ở mức cao với cả hai chủng. Bạn sẽ kết luận gì về Nữ hoàng Đỏ?
:::

::: exercise exr:e1-10-age-of-clones {level=2 kind=estimation}
Hai dòng của một loài ốc khác nhau ở một tỉ lệ $d$ các chữ cái của một gene. Giả sử cứ một triệu năm thì giữa hai dòng tích tụ một khác biệt 2 trên 100 chữ cái. Tốc độ này là một giả định cho bài tập.

1. Hãy ước lượng tuổi của một dòng vô tính khác họ hàng hữu tính của nó 1 chữ cái trong 1000.
2. Hãy ước lượng tuổi của một dòng vô tính khác 12 chữ cái trong 1000.
3. Con ốc hữu tính gần nhất có thể đã không nằm trong mẫu của bạn. Điều này làm cho ước lượng của bạn quá già hay quá trẻ?
:::

::: exercise exr:e1-10-plan-a-test {level=3 kind=context}
Bạn nghĩ rằng các dòng bồ công anh vô tính sống tốt ở phía bắc vì ở đó hiếm kẻ thù của chúng, chứ không phải vì khí hậu. Hãy lập kế hoạch một thí nghiệm với bồ công anh hữu tính và vô tính trong các khu vườn.

1. Bạn cần ít nhất bao nhiêu khu vườn, và ở đâu?
2. Bạn đặt hai nghiệm thức nào trong mỗi khu vườn, và đối chứng là gì?
3. Bạn đếm gì, và trong bao lâu?
4. Hãy viết ra kết quả sẽ ủng hộ ý tưởng của bạn, và một kết quả sẽ chống lại nó.
:::

::: exercise exr:e1-10-two-pools {level=3 kind=computation}
Trong một ví dụ với những con số được bịa ra, một hồ có hai dòng vô tính, A và B, và những con ốc hữu tính không bị nhiễm. Ở dòng phổ biến hơn vào năm trước đó, 80 trên 100 con cái bị nhiễm. Ở dòng kia là 10 trên 100. Vậy mỗi năm tỉ số của một dòng so với ốc hữu tính được nhân với $2 \times 0.2$ hoặc với $2 \times 0.9$. Ở năm 0, trong số con cái có 80 con thuộc dòng A, 10 con thuộc dòng B và 10 con hữu tính.

1. Hãy tính tỉ số của A và của B so với ốc hữu tính cho các năm từ 1 đến 4, và tỉ lệ ốc hữu tính ở mỗi năm.
2. Mỗi năm dòng nào phổ biến hơn?
3. Qua bốn năm ốc hữu tính được hay thua? Hãy giải thích bằng tích của hai thừa số.
4. Phần nào của @mech:e1-10-moving-target do bạn tự tay đặt vào quy tắc, và phần nào tự nó hiện ra?
:::

::: exercise exr:e1-10-judge-a-claim {level=3 kind=context}
Một bài báo nói: "Các nhà khoa học đã phát hiện rằng các loài sinh sản hữu tính vì điều đó bảo vệ chúng khỏi tuyệt chủng. Thằn lằn toàn con cái đã bị kết án, và một ngày kia chúng sẽ không còn."

1. Hãy đánh dấu từng phần của đoạn văn đi xa hơn bằng chứng của chương này.
2. Phần nào có chút cơ sở, và từ những quan sát nào?
3. Hãy viết lại đoạn văn trong nhiều nhất bốn câu, sao cho nó nói rõ điều gì đã thấy, điều gì là suy luận và điều gì còn bỏ ngỏ.
:::
