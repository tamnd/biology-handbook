---
title: Những người lên dây đàn piano ở Chicago
source: content/F1-biology-by-the-numbers/03-the-envelope/01-the-piano-tuners-of-chicago.md
source_hash: 9384f381
translator: agent:f1-ch03
reviewed_by: ""
---

Câu hỏi thoạt đầu trông như không thể trả lời. Có bao nhiêu người lên dây đàn piano làm việc ở Chicago? Bạn không phải nhạc công, bạn chưa bao giờ đếm một cây đàn piano, và không có bảng nào để đọc. Cái bẫy là cảm thấy rằng vì bạn không biết gì chính xác, bạn không biết gì cả. Bạn biết rất nhiều: đại khái bao nhiêu người sống trong một thành phố lớn, đại khái một cây đàn piano phổ biến tới đâu, đại khái một người làm được bao nhiêu việc trong một ngày. Không cái nào chính xác, nhưng mỗi cái đúng tới trong vòng một hệ số vài lần, và thế là đủ. Kĩ năng là xâu những sự kiện thô như vậy lại với nhau sao cho các độ bất định vẫn nhỏ trong khi đáp số thành hình.

::: definition def:f1-03-fermi-estimate (Ước lượng Fermi)
**Ước lượng Fermi** là một giá trị thô cho một đại lượng không ai đo, đạt tới bằng cách tách nó thành các thừa số mà mỗi cái có một phỏng đoán hợp lí rồi nhân các phỏng đoán lại với nhau. Nó nhắm tới việc ghim [[order-of-magnitude]] của đáp số, luỹ thừa của mười, chứ không phải các chữ số chính xác của nó. Nó được đặt tên theo Enrico Fermi, người nổi tiếng vì đạt tới những con số vững theo cách này từ gần như không có dữ liệu [@weinstein2008].
:::

Hãy xem phương pháp làm việc trên những cây đàn piano. Chuỗi đi từ một con số bạn chắc chắn, số người trong thành phố, tới con số bạn muốn, số người lên dây, qua vài bước mà mỗi bước thu nhỏ hay kéo giãn số đếm theo một hệ số đáng tin. Mỗi mũi tên là một phỏng đoán.

::: estimate est:f1-03-piano-tuners (Những người lên dây đàn piano ở Chicago)
Bắt đầu từ số người. Chicago có khoảng $\qty{3e6}{}$ người. Mỗi hộ có khoảng ba người, nên số hộ là khoảng một triệu. Khoảng một hộ trong ba mươi sở hữu một cây đàn piano, nên số đàn piano là
$$ N_\mathrm{piano} = \qty{3e6}{} \times \frac{1}{3} \times \frac{1}{30} \approx 3 \times 10^{4}, $$
khoảng ba mươi nghìn. Giờ tới phần việc. Một cây đàn piano được lên dây khoảng mỗi năm một lần, nên có khoảng ba mươi nghìn lượt lên dây phải làm mỗi năm. Một người lên dây làm vài cây đàn một ngày trong có lẽ hai trăm ngày làm việc, tức khoảng một nghìn cây đàn một năm. Vậy số người lên dây là
$$ N_\mathrm{tuner} = 3 \times 10^{4} \times \frac{1}{1000} = 30. $$
Đáp số là vài chục người lên dây. Chắc chắn nó không phải ba, và chắc chắn không phải ba nghìn. Mỗi thừa số là một phỏng đoán thô, vậy mà tích rơi vững vàng xuống một bậc của thang, và bậc đó là đáp số mà câu hỏi muốn.
:::

Hãy để ý ước lượng khẳng định điều gì và không khẳng định điều gì. Nó không khẳng định rằng có đúng ba mươi người lên dây; con số thật có thể là hai mươi hay sáu mươi. Nó khẳng định bậc độ lớn, hàng chục chứ không phải hàng trăm hay hàng đơn vị, và ở điểm đó nó mạnh. Đây là hình dạng chung của một ước lượng Fermi: một luỹ thừa của mười vững, một chữ số dẫn đầu lỏng, và không giả vờ có chữ số thứ hai. Đó chính là tri thức trung thực bạn đã gặp ở Chương 2, giờ đạt tới bằng cách đoán chứ không phải bằng cách đo.

Vì sao xâu các phỏng đoán thô lại không chất thành một đáp số vô dụng? Vì các sai lệch có xu hướng chỉ theo những hướng khác nhau và triệt tiêu một phần. Nếu bạn đoán hơi cao số đàn piano mỗi hộ, bạn có thể đã đoán hơi thấp số đàn piano mỗi người lên dây, và hai cú trượt kéo tích trở về phía sự thật. Một thừa số hoang dại đơn lẻ vẫn có thể làm hỏng một ước lượng, và đó là lí do các mục tiếp theo cẩn thận với từng cái. Nhưng một nắm các thừa số trung thực, mỗi cái đúng tới trong vòng một hệ số vài lần, nhân thành một đáp số đúng tới trong vòng một hệ số vài lần, tức là một bậc của thang. Đó thường là tất cả những gì bạn cần để ra một quyết định hay để kiểm một tuyên bố.

Phương pháp không phải một mẹo cho đàn piano. Nó là cách một nhà khoa học gặp bất kì đại lượng nào chưa được đo, hay kiểm một đại lượng đã được đo. @fig:f1-03-factor-tree cho thấy cùng chuỗi ấy vẽ thành một cây thừa số, và phần còn lại của chương biến các bước lỏng lẻo ở trên thành một tay nghề cẩn thận.

::: check chk:f1-03-why-not-look-up
Một bạn cùng lớp nói ước lượng người lên dây đàn piano là vô ích, vì bạn có thể tra cứu con số đó. Hãy cho hai lí do một nhà khoa học coi trọng ước lượng ngay cả khi con số thật đã có sẵn.
:::

::: check chk:f1-03-piano-sanity
Giả sử bạn đã đạt tới "khoảng ba nghìn người lên dây" thay vì ba mươi. Thừa số đơn nào trong chuỗi bạn sẽ nghi nhất là đã sai một lượng lớn, và bạn sẽ kiểm nó ra sao?
:::
