---
title: Tệp và bảng qua các thang bậc
source: content/F6-programming-for-biologists/07-files-and-tables/07-files-and-tables-across-scales.md
source_hash: "135c1eb1"
translator: agent:f6-ch07
reviewed_by: ""
---

Một hàng của bảng chim cánh cụt là một con chim, nhưng các ô của nó đến từ nhiều cỡ khác nhau của thế giới sống. Hãy đọc hàng của một con chim từ trái sang phải, rồi đọc lại từ thứ nhỏ nhất đến thứ lớn nhất.

**Nguyên tử trong máu.** Hai ô giữ tỉ lệ giữa nguyên tử nặng và nguyên tử nhẹ, một ô cho nitơ và một ô cho cacbon, đo trong hồng cầu. Nitơ nặng tích dần từ con bị ăn sang con ăn. Vì vậy con số nói điều gì đó về bậc của thức ăn trong chuỗi, trong khoảng 30 đến 60 ngày gần nhất [@gorman2014]. Một con chim ăn nhiều cá hơn và ít *krill* (loài giáp xác nhỏ giống tôm) hơn thì có nhiều nitơ nặng hơn.

**Một đoạn DNA.** Ô `Sex` ghi MALE (đực) hoặc FEMALE (cái). Ở các loài này con đực và con cái trông giống nhau, nên người ta đọc giới tính từ DNA trong máu [@gorman2014]. Ở 11 hàng, ô này là NA.

**Một phần cơ thể.** Mỏ và cánh chèo, tính bằng milimét. Thước kẹp được đọc đến \qty{0.1}{mm} và thước thẳng đến \qty{1}{mm} [@gorman2014].

**Cả con chim.** Khối lượng cơ thể, tính bằng gam, lấy từ một cân lò xo có vạch chia 25 hoặc 50 g [@gorman2014]. Không con chim nào trong bảng nặng 3 710 g.

**Chiếc tổ.** Cái tên N2A2 là một chiếc tổ và một trong hai con trưởng thành của nó. Ngày có trứng và cột "Clutch Completion" (đẻ đủ ổ trứng) thuộc về chiếc tổ, nên hai con trong đôi mang cùng một giá trị. Ở đây hai hàng không độc lập với nhau: đó là câu hỏi về [[experimental-unit|đơn vị thí nghiệm]] của Tập F4.

**Hòn đảo và mùa hè.** Ba hòn đảo, ba mùa. Cái tên N1A1 trở lại mỗi mùa hè, cho một con chim khác hoặc cho chính con cũ, và bảng không nói rõ. Trong 344 hàng chỉ có 190 cái tên khác nhau, nên đếm tên không phải là đếm chim. Muốn tìm đúng một hàng, cần ba ô cùng lúc: loài, mùa và tên.

Vậy một hàng vươn từ nguyên tử đến hòn đảo, và mỗi ô có đơn vị riêng, độ chính xác riêng và lí do bị khuyết riêng. Dòng tiêu đề giữ được vài điều trong số đó, như ở `Body Mass (g)`. Phần còn lại phải nằm trong một văn bản cạnh bảng, một tệp README nói mỗi cột nghĩa là gì, ai đã đo và NA thay cho điều gì.
