---
title: Vì sao nó đánh lừa bạn
source: content/F4-experiments-and-statistics/04-the-unit/04-why-it-fools-you.md
source_hash: 8f329ba7
translator: agent:f4-ch04
reviewed_by: ""
---

Vì sao đếm các lần nhìn làm co các thanh sai số khi sinh học không đổi? Câu trả lời ở một chữ: các lần nhìn vào một đơn vị thì giống nhau. Hai tế bào từ cùng con chuột giống nhau hơn hai tế bào từ hai con chuột khác nhau, vì chúng chung con chuột. Khi các phép đo đến theo cụm như vậy, mỗi lần nhìn thêm bên trong một cụm nói cho bạn ít hơn một lần nhìn vào một cụm mới sẽ nói, vì nó phần lớn lặp lại điều cụm đã nói.

Hãy đặt một con số lên cái giống nhau. Gọi r là tương quan bên trong một đơn vị, một số từ 0 đến 1 nói hai lần nhìn vào cùng một đơn vị giống nhau đến đâu. Nếu r bằng 0 thì các tế bào của một con chuột không giống nhau hơn các tế bào của những con chuột khác nhau, và một tế bào tốt ngang một con chuột. Nếu r bằng 1 thì các tế bào của một con chuột đồng hệt, và một trăm tế bào mang không hơn một. Mô thật nằm giữa, thường khá trên 0, vì các tế bào của một con vật chung gen, hoóc môn và trạng thái trong ngày của nó.

Độ tản của một trung bình tùy vào r. Nếu bạn lấy trung bình m lần nhìn từ một đơn vị, phương sai của trung bình ấy không phải cái $\sigma^2/m$ gọn gàng bạn sẽ có từ m lần rút độc lập. Nó mang một thừa số thêm:

::: proposition prop:f4-04-alike-looks (Phương sai của trung bình các lần nhìn giống nhau)
Lấy trung bình $m$ lần nhìn vào một đơn vị. Cho mỗi lần nhìn có phương sai $\sigma^2$, và cho hai lần nhìn khác nhau bất kì có tương quan $r$. Khi đó
$$ \operatorname{Var}(\bar{x}) = \frac{\sigma^2}{m}\,\bigl(1 + (m-1)\,r\bigr). $$
:::

::: proof
Phương sai của một tổng là tổng các hiệp phương sai trên mọi cặp lần nhìn có thứ tự. Mỗi cặp trong $m$ cặp gồm một lần nhìn với chính nó cho $\sigma^2$. Mỗi cặp trong $m(m-1)$ cặp còn lại cho $r\sigma^2$. Vậy tổng các lần nhìn có phương sai $m\sigma^2\bigl(1 + (m-1)r\bigr)$. Trung bình là tổng này chia cho $m$, và phép chia đó chia phương sai cho $m^2$.
:::

::: lean prop:f4-04-alike-looks
:::

Hãy đọc thừa số $1 + (m-1)r$. Khi r bằng 0 nó bằng 1, và phương sai giảm như $1/m$, phần thưởng trung thực cho m lần nhìn độc lập. Khi r trên 0 thừa số lớn hơn 1, nên phương sai giảm chậm hơn, và cái lợi từ mỗi lần nhìn thêm nhạt đi. Khi r bằng 1 thừa số là m, vốn triệt tiêu $1/m$ hẳn, nên một trăm lần nhìn đáng một. Thừa số này là vì sao tế bào thêm sớm ngừng giúp ích, và vì sao phép đếm gộp nói dối: phép thử cho nghiên cứu gộp dùng $\sigma^2/300$, độ tản trung thực lớn hơn theo thừa số, và khoảng cách giữa chúng là sự chắc chắn giả.

::: simulation sim:f4-04-pseudo (Lần lặp đánh lừa phép đếm) {sim=pseudo}
Mô phỏng `pseudo` làm các con vật với nhiều tế bào mỗi con, với một độ tản chọn giữa các con vật và một độ tản chọn bên trong một con vật, nên tương quan r bên trong một con vật là biết. Rồi nó đo độ tản của trung bình nhóm theo hai cách, một lần đếm mỗi tế bào là đơn vị của riêng nó và một lần đếm mỗi con vật là một đơn vị, và so sánh chúng. Phép kiểm: phương sai của trung bình lớn lên, trên giá trị đếm độc lập, theo thừa số $1 + (m-1)r$, với m tế bào cho mỗi con vật và tương quan r bên trong con vật. Lần chạy cho thấy với r khá trên 0 phép đếm gộp nói độ tản ít đi tệ hại, và rằng quá một nhúm tế bào mỗi con vật các tế bào thêm gần như không làm nhúc nhích độ tản trung thực.
:::

Ảnh hưởng lên giá trị p theo cùng một đường. Một phép thử biến một khác biệt thành một giá trị p bằng cách cân nó với độ tản. Cho nó độ tản gộp nhỏ và một khác biệt bậc trung vượt lằn ranh vào ý nghĩa; cho nó độ tản trung thực và cùng khác biệt ấy có thể không vượt. Giá trị p sắc của nghiên cứu mở đầu, gần không trên ba trăm tế bào, sẽ mềm thành một con số thường, không chắc, trên ba con chuột. Không gì về thuốc đã đổi. Chỉ phép đếm đổi, và cùng với nó độ tản mà phép thử được trao.

Có một cách giản dị để thấy cả rắc rối: hãy hỏi nghiên cứu của bạn thật ra có bao nhiêu lần rút mới từ sự biến thiên bạn quan tâm. Con số ấy là phép đếm đơn vị, không phải phép đếm lần nhìn. Nó đôi khi được gọi là cỡ mẫu hữu hiệu, số phép đo thật sự độc lập mà dữ liệu theo cụm của bạn đáng giá. Với nghiên cứu mở đầu nó gần ba mỗi bên, không phải ba trăm, và không lượng tế bào thêm nào nâng nó qua số con chuột.

::: check chk:f4-04-read-the-factor
Trong thừa số $1 + (m-1)r$, lấy m là 100 tế bào mỗi con chuột. (a) Thừa số là bao nhiêu nếu r bằng 0? (b) Nó là bao nhiêu nếu r bằng 0,1? (c) Độ tản trung thực của trung bình khác ước lượng gộp chừng theo con số nào khi r bằng 0,1, và điều ấy làm gì với thanh sai số?
:::

::: check chk:f4-04-effective-n
Một nghiên cứu đo 50 tế bào từ mỗi con trong 4 con chuột, 200 tế bào cả thảy, và tương quan bên trong một con chuột cao. Cỡ mẫu hữu hiệu gần 200 hay gần 4? Hãy nói vì sao trong một câu.
:::
