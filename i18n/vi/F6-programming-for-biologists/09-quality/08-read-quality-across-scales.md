---
title: Chất lượng đoạn đọc qua các thang
source: content/F6-programming-for-biologists/09-quality/08-read-quality-across-scales.md
source_hash: "f1cd9eea"
translator: agent:f6-ch09
reviewed_by: ""
---

Chiếc máy trong phòng thí nghiệm không phải là thứ đầu tiên sao chép DNA từng chữ cái một. Mỗi tế bào làm việc đó trước khi phân chia, và nó cũng mắc lỗi. Ta có thể cho mỗi bộ máy sao chép của sự sống một điểm Phred, bằng đúng công thức trong @sec:a-letter-for-a-doubt.

Một lỗi còn lại trong DNA sau khi sao chép là một [[mutation>|đột biến]]. Với vi khuẩn *E. coli*, tốc độ là khoảng 2 trong mười tỉ chữ cái cho mỗi thế hệ [@lee2012]. Đó là điểm 97. Ở người, nó là khoảng 1,2 trong một trăm triệu chữ cái từ cha mẹ sang con, qua nhiều vòng phân chia tế bào [@kong2012], tức là điểm 79. Với virus và vi sinh vật có DNA, một quy tắc ước chừng nói rằng có khoảng một thay đổi trong 300 lần sao chép cả hệ gene [@drake1998]. Với 48 502 chữ cái của phage lambda, điều đó cho điểm khoảng 72. HIV, một virus sao chép RNA thành DNA, làm đổi khoảng 3,4 chữ cái trong 100 000 ở mỗi vòng [@mansky1995], tức là điểm 45. @fig:f6-09-scales đặt chúng trên một chiếc thước.

::: figure fig:f6-09-scales {fig=f6-09-scales width=1 alt="Một chiếc thước điểm Phred từ 20 đến 100, bên dưới là xác suất chữ cái sai. Trên thước có một chiếc máy đọc DNA ở điểm 30, virus HIV ở 45, phage lambda ở 72, một hình người ở 79 và vi khuẩn E. coli ở 97."}
Một chiếc thước cho mọi bên sao chép hoặc đọc DNA. Điểm của máy đọc là một số tròn cho loại máy trong chương này, còn các điểm khác được tính từ những tốc độ đã đo [@lee2012; @kong2012; @drake1998; @mansky1995]. Tốc độ ở người tính cho cả một thế hệ, còn các tốc độ khác tính cho một vòng sao chép.
:::

Máy đọc đứng ở đầu kém, khoảng điểm 30. Hãy đọc một vi khuẩn có vài triệu chữ cái một lần, ở điểm 30, và bạn nhận được hàng nghìn chỗ khác. Gần như tất cả là lỗi của việc đọc.

Vì vậy không ai tin vào một đoạn đọc. Mỗi chỗ được đọc đi đọc lại, như với sáu đoạn đọc của chữ cái 37 742. Sự sống cũng làm thế: bộ máy sao chép của nó kiểm tra chữ cái vừa thêm và lấy chữ sai ra. Cả hai con đường tới điểm cao đều đi qua một lần nhìn lại. Để đọc mỗi chữ cái của một hệ gene người 30 lần thì cần hàng trăm triệu đoạn đọc. Quy tắc vẫn như cũ, và nó phải được viết ra, vì sẽ không có ai nhìn từng đoạn đọc một.
