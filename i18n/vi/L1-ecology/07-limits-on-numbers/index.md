---
title: Điều gì chặn các con số lại
source: content/L1-ecology/07-limits-on-numbers/index.md
source_hash: "c6714c26"
translator: agent:l1-ch07
reviewed_by: ""
---

::: figure fig:l1-07-opening-plate {fig=l1-07-opening-plate width=1 alt="Hình vẽ một sườn đảo xanh nhô trên mặt biển. Phía trước có ba con cừu nhỏ màu nâu, chân dài và sừng cong, một con đang gặm cỏ. Phía sau, bên trái, là một căn chòi thấp hình tròn xếp bằng đá, mái phủ cỏ. Bên phải, hai mỏm đá dốc nhô lên khỏi mặt biển."}
Cừu Soay trên đảo Hirta, giữa Đại Tây Dương, phía tây Scotland. Không ai nuôi những con cừu này và không có sói săn chúng, còn hòn đảo thì đủ nhỏ để người ta đếm được hết đàn. Đây là hình vẽ.
:::

Tháng 8 năm 2008, một nhóm người dàn hàng ngang đi qua đảo Hirta và đếm cừu. Họ đếm được 1 909 con. Hòn đảo rộng hơn 6 kilômét vuông một chút, gồm cỏ, thạch nam và đá [@scottishplaces2026]. Có những năm trước đó, hơn một nửa đàn cừu đã chết trong một mùa đông [@soayreports2023]. Vì vậy nhóm nghiên cứu đưa số đếm vào một mô hình nhỏ. Năm trước, cũng mô hình ấy chỉ sai 3,4 phần trăm. Lần này nó cảnh báo: tháng 8 năm 2009 sẽ còn 911 con [@soayreport2008]. Một năm sau, họ lại dàn hàng đi qua đảo và đếm được 2 208 con.

Sai ở đâu? Mỗi con cừu ăn đi phần cỏ mà con khác sẽ không còn tìm thấy, nên phải có một giới hạn, và mô hình có giới hạn ấy. Nhưng một giới hạn có thể dịch chuyển. Mùa đông năm đó cỏ mọc tốt hơn hẳn mọi khi [@soayreport2009], còn mô hình thì không biết gì về chuyện này.

Chương 6, Những con số tăng lên, theo dõi những quần thể không gặp giới hạn nào. Chương này hỏi điều gì giữ các con số lại. Thức ăn là một phần của câu trả lời. Chỗ ở, bóng che, kẻ thù, bệnh tật và thời tiết cũng vậy.

## Mục tiêu

Sau chương này bạn có thể:

- chỉ ra sự phụ thuộc mật độ trong một bảng số sinh và số chết ở mật độ thấp và mật độ cao;
- giải thích cây mọc chen chúc tự tỉa thưa như thế nào, và vì sao gieo hạt nhiều gấp mười không cho thu hoạch gấp mười;
- dựng mô hình logistic từ số sinh và số chết, tính toán với nó, và nói nó bỏ qua những gì;
- kể ra những cách mà một đường cong khớp tốt với số đếm vẫn có thể đánh lừa ta;
- phân biệt nguyên nhân kéo một quần thể trở lại với nguyên nhân làm nó xáo động;
- giải thích việc mất kẻ thù và một sự chậm trễ, mỗi thứ có thể dẫn đến một trận bùng phát như thế nào, và đánh giá bằng chứng.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu chưa trả lời được, hãy đọc lại chỗ ghi sau câu hỏi. Đáp án nằm ở đầu phần lời giải.

::: check chk:l1-07-ready
1. Một quần thể 200 cá thể có 60 lượt sinh và 20 lượt chết trong một năm. Tốc độ tăng trưởng trên mỗi cá thể là bao nhiêu? (Chương 6.)
2. Lúa mạch được bón thêm đạm mà không mọc tốt hơn, nhưng được thêm nước thì mọc tốt hơn. Thứ nào trong hai thứ giới hạn nó? (Chương 3.)
3. Hai con số cùng lên cùng xuống trong 20 năm. Có phải cái này gây ra cái kia không? Bạn cần biết thêm gì? (Tập F4.)
4. Vì sao một thí nghiệm cần có đối chứng? (Tập F4.)
5. Mỗi đôi chim cổ đỏ để lại nhiều hơn hai con, vậy mà khu vườn không đầy chim cổ đỏ. Điều đó cho biết gì? (Tập E1, Chương 2.)
:::

## Bản đồ của chương

Đường đi qua chương nằm trong @fig:l1-07-chapter-map.

::: figure fig:l1-07-chapter-map {fig=l1-07-chapter-map width=0.95 alt="Một con đường với bảy điểm dừng xếp thành hai hàng. Hàng trên: một con cá nhỏ, bốn con suối cá bảy màu; một bông hoa, một đám đông hướng dương; một đường cong hình chữ S dưới một đường gạch, mô hình đầu tiên về giới hạn; một con hải cẩu trên tảng đá, hải cẩu trở lại. Hàng dưới: một con cừu với bông tuyết, cừu và mùa đông; một khóm lúa với con nhện, ruộng lúa vắng nhện; một con bướm trên cành thông rụng lá, loài bướm chín năm một lần."}
Bảy điểm dừng. Hai điểm cho thấy sự chen chúc gây ra điều gì, hai điểm dựng một mô hình rồi kiểm tra nó, và ba điểm cho thấy những gì khác làm các con số thay đổi.
:::

## Tiên đoán

Hãy viết câu trả lời cho ba câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy lại.

1. Có tháng một con suối có 1 con cá bảy màu trên mỗi mét vuông, và có tháng nó có 4 con. Theo bạn, trong tháng đông thì cái gì thấp hơn: tỉ lệ cá cái trưởng thành sống được đến tháng sau, số cá con tính trên mỗi cá cái, hay cả hai?
2. Một cái ao có thức ăn cho 100 con ốc. Khi ao có bao nhiêu ốc thì số ốc tăng thêm trong một năm là nhiều nhất: 10, 50 hay 90?
3. Một thửa lúa được phun thuốc ba lần để diệt một loài côn trùng nhỏ hút nhựa cây. Thửa bên cạnh không phun. Mười tám ngày sau lần phun cuối, thửa nào có nhiều côn trùng ấy hơn?

@sec:four-streams-of-guppies trả lời câu thứ nhất, @sec:a-first-model-of-a-limit câu thứ hai, và @sec:a-rice-field-without-spiders câu thứ ba.
