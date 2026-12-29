---
title: Mã di truyền
source: content/G2-molecular-biology/07-the-genetic-code/index.md
source_hash: "e942cb04"
translator: agent:g2-ch07
reviewed_by: ""
---

::: figure fig:g2-07-opening-plate {fig=g2-07-opening-plate width=1 alt="Hai đĩa tròn với thảm vi khuẩn màu xám vàng. Ở đĩa bên trái, thảm phủ kín từ mép này sang mép kia. Ở đĩa bên phải, thảm có mười hai lỗ tròn trong suốt. Dưới mỗi đĩa là một hàng ô nhỏ xếp thành nhóm ba. Ở hàng bên trái, hai ô màu đỏ đã được thêm vào, và mọi nhóm phía sau đều lệch. Ở hàng bên phải, ba ô đỏ đã được thêm vào, và các nhóm cuối lại đứng đúng nhịp."}
Hai cái đĩa và điều chúng nói về một gene. Bên trái: phage có hai chữ thêm vào, và thảm không có lỗ nào. Bên phải: phage có ba chữ thêm vào, và có lỗ. Đây là hình vẽ, và số lỗ là số bịa ra.
:::

Cambridge, một đêm cuối tháng Chín năm 1961, khoảng mười giờ. Trong một căn phòng của Bảo tàng Động vật học, hai người lấy ra một cái đĩa. Trên đĩa mọc một thảm vi khuẩn mỏng. Trong thảm có thể có những cái lỗ, hoặc không có lỗ nào.

Nếu có, những lỗ ấy đến từ một phage (thực khuẩn thể), một virus giết vi khuẩn. Phage này có một gene hỏng. Đúng ra gene ấy hỏng ở ba chỗ gần nhau, và chỉ một trong ba lỗi cũng đủ làm hỏng nó. Gene có một lỗi không hoạt động, gene có hai lỗi như thế cũng không. Ai lại đi thêm lỗi thứ ba vào một gene hỏng rồi mong nó chạy lại?

Có lỗ thật. Francis Crick nhìn và nói với Leslie Barnett: "Để tôi kiểm tra; có thể ta đã để lẫn đĩa." Không có đĩa nào bị lẫn. Rồi đến câu mà Crick kể lại về sau: "Chúng ta là hai người duy nhất biết rằng đó là mã bộ ba!" [@cobb2021].

Năm 1961 chưa ai đọc được một chữ nào của một gene. Hai người ấy có vi khuẩn, phage, vài cái đĩa và một lối suy nghĩ. **Làm sao đếm số chữ của một từ mà bạn không nhìn thấy?**

Bạn sẽ làm việc ấy bằng bốn nước đi. Bạn *đếm* những gì có thể. Bạn học cách *làm hỏng và chữa* một câu. Bạn *đọc* lần lượt từng từ trong ống nghiệm. Cuối cùng bạn *so sánh*, và tìm thấy một bộ mã thứ hai ngay trong mỗi tế bào của mình. Kĩ năng bạn cần là lòng kiên nhẫn, và con mắt tinh để thấy một phỏng đoán cấm điều gì.

## Mục tiêu

Sau chương này bạn có thể:

- chứng tỏ bằng cách đếm vì sao một từ của thông điệp có ít nhất ba chữ;
- nói các chữ thêm vào và mất đi đã chứng tỏ một từ có ba chữ như thế nào, và tiên đoán những cặp lỗi nào chữa được cho nhau;
- đánh giá thí nghiệm với poly(U) qua các đối chứng của nó, và nói nó không cho thấy điều gì;
- tìm một từ trong bảng và trên bánh xe, và dùng hai loại thí nghiệm để điền một chỗ trống;
- giải thích từ dừng UAG đã được tìm ra từ bảy amino acid như thế nào;
- theo dõi một thông điệp trong cả ba khung của nó, và tính xem văn bản ngẫu nhiên gặp từ dừng sau bao lâu;
- đọc một gene ti thể của người bằng đúng bảng, và nói bảng chuẩn sai ở đâu.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:g2-07-ready
1. RNA thông tin được chép từ một mạch của DNA. Nó dài ra ở đầu nào, và base nào đứng trong nó ở chỗ của T? (Chương 5, Phiên mã.)
2. Có bao nhiêu trình tự khác nhau gồm $n$ base? (Chương 2, Chuỗi xoắn kép.)
3. Cấu trúc bậc một của một protein là gì, và ta bắt đầu viết nó từ đầu nào? (Tập M1, Protein và enzyme.)
4. Một phage tạo ra một vết tan. Bạn thấy gì, và điều gì đã xảy ra ở đó? (Tập G1, Di truyền học.)
5. Đột biến ở một chỗ có thể quay trở lại. *Đột biến nghịch* khác gì với một đột biến thứ hai ở một chỗ khác? (Tập G1, Di truyền học.)
:::

## Bản đồ của chương

@fig:g2-07-chapter-map cho thấy lối đi. Mục 1 và 2 *đếm*: trước hết bằng con số, sau đó bằng những gene hỏng. Các mục 3 đến 5 *đọc* các từ: từ đầu tiên, các từ còn lại, và những từ mở đầu và dừng. Mục 6 và 7 *so sánh*: ba khung của một thông điệp, và bộ mã của hai phần trong một tế bào.

::: figure fig:g2-07-chapter-map {fig=g2-07-chapter-map width=1 alt="Một bản đồ có bảy ô đánh số trong ba hàng. Đếm: 1 từ dài mấy chữ, với hai và ba ô nhỏ, và 2 thêm và bớt, với một dấu cộng và một dấu trừ trên một dải. Đọc: 3 từ đầu tiên, với một ống nghiệm, 4 các từ còn lại, với một bánh xe nhỏ, và 5 mở đầu và dừng, với một dấu xanh và một dấu đỏ trên một dải. So sánh: 6 ba khung đọc, với ba hàng khối lệch nhau, và 7 bộ mã thứ hai, với một ti thể. Các mũi tên dẫn từ hàng này sang hàng kia."}
Lối đi qua chương. Các số là các mục. Các mũi tên cho biết bạn cần gì trước khi đi tiếp.
:::

## Tiên đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy.

1. Một câu gồm những từ ba chữ được viết liền không có dấu cách. Bạn thêm một chữ ở gần đầu câu và bỏ một chữ ở phía sau. Phần nào của câu bị hỏng?
2. Một ống nghiệm có đủ mọi thứ vi khuẩn cần để làm ra protein, nhưng thông điệp duy nhất trong đó là một chuỗi toàn U. Protein của nó sẽ có bao nhiêu loại amino acid?
3. Bạn lấy một gene người từ ti thể và đọc nó bằng cái bảng dùng được cho beta-globin. Bạn chờ đợi đúng protein ấy, một protein ngắn hơn, hay không có protein nào?

@sec:one-letter-in-and-one-letter-out trả lời câu thứ nhất, @sec:uuu-makes-phenylalanine trả lời câu thứ hai, và @sec:exceptions-in-mitochondria trả lời câu thứ ba.
