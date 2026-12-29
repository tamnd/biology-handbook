---
title: Hạt trên một sợi dây
source: content/M1-proteins-and-enzymes/05-folds-and-partners/03-beads-on-titin.md
source_hash: "96d97f3a"
translator: agent:m1-ch05
reviewed_by: ""
---

Hãy ngồi xuống, gập một cánh tay và thả lỏng nó. Giờ để ai đó kéo bàn tay bạn chậm rãi cho tới khi cánh tay thẳng ra. Cơ ở mặt trước cánh tay trên dài ra và kéo lại một chút, dù bạn không làm gì. Một phần lực kéo ấy đến từ một protein, titin. Nó là một cái lò xo trong mỗi tế bào cơ, và nó là chuỗi protein dài nhất trong cơ thể bạn.

Gene titin của người cho một chuỗi 34 350 gốc có khối lượng gần \qty{3.8}{Mg/mol}, tức là 3,8 triệu gam cho mỗi mol [@uniprotm1ch05]. Nếu kéo căng tới gốc cuối cùng, nó sẽ dài \qty{13}{\micro m}, dài hơn bề ngang của một tế bào hồng cầu. Một chuỗi như thế có gấp lại thành một quả bóng khổng lồ không?

Không. Nó gấp thành khoảng 280 quả bóng nhỏ xếp hàng, với chuỗi chạy từ quả này sang quả kế tiếp. Các quả bóng thuộc hai loại. Trong cơ sở dữ liệu, 152 quả thuộc kiểu immunoglobulin và 132 quả thuộc một kiểu gọi là fibronectin 3 [@uniprotm1ch05]. Mỗi quả có khoảng 90 đến 100 gốc, và mỗi quả là một cái bánh kẹp nhỏ gồm hai phiến beta.

::: definition def:m1-05-protein-domain (Miền protein) {lean="none: a term of biochemistry, not a statement of mathematics"}
Một **miền protein** là một phần của chuỗi protein gấp lại thành một khối gọn của riêng nó. Nhiều miền vẫn gấp được khi bị cắt rời khỏi chuỗi.
:::

(Trong tiếng Anh, chữ *domain* của miền protein cũng là chữ chỉ ba nhánh lớn của sự sống, ba lãnh giới, ở Tập C1. Hai thứ ấy không liên quan gì với nhau.)

Hãy nhìn hai nửa của định nghĩa. Nửa thứ nhất nói về hình dạng: có nhiều chỗ tiếp xúc bên trong phần ấy hơn là giữa nó và phần còn lại. Bản đồ tiếp xúc cho thấy điều đó thành những khối tách rời dọc đường chéo. Nửa thứ hai là một phép thử mà bạn làm được trong phòng thí nghiệm. Donald Wetlaufer gộp cả hai lại năm 1973, khi người ta mới biết vài nếp gấp. Một số trong đó có những vùng tách rời trên một chuỗi, và Wetlaufer đề xuất rằng mỗi vùng tự bắt đầu gấp [@wetlaufer1973].

## Kéo cho tới khi nó nhượng bộ

Đây là một phép thử gần như bằng tay không. Hãy dán một đầu của một phân tử titin lên một bề mặt và bắt lấy đầu kia bằng một cái kim mảnh có lò xo. Rồi kéo. Cái kim cong đi, và độ cong cho biết lực. Dụng cụ ấy là kính hiển vi lực nguyên tử. @fig:m1-05-titin-pull cho thấy chuyện gì xảy ra.

::: mechanism mech:m1-05-titin-pull (Một hàng miền nhượng bộ thế nào khi bị kéo)
1. Cái kim đi lên. Phần chuỗi lỏng giữa các quả bóng thẳng ra, và lực vẫn thấp.
2. Chuỗi đã căng. Lực tăng dốc, và mọi quả bóng trong hàng chịu cùng một lực.
3. Một quả bóng nhượng bộ. Quả nào thì do ngẫu nhiên. Khoảng 90 gốc của nó tuột ra thành chuỗi lỏng, nên cả hàng đột ngột dài hơn, và lực giảm xuống.
4. Cái kim đi tiếp. Nó kéo hết phần chuỗi mới lỏng ra, lực lại tăng, và quả bóng tiếp theo nhượng bộ.

::: figure fig:m1-05-titin-pull {fig=m1-05-titin-pull width=1 alt="Bốn hình đánh số xếp thành một hàng phía trên một đồ thị. Mỗi hình có một bề mặt ở dưới, ba quả bóng trên một chuỗi và một cái kim trên một cánh tay lò xo ở trên cùng. 1: chuỗi chùng. 2: chuỗi căng, cánh tay cong. 3: quả bóng ở giữa đã mở thành một vòng dài, và cánh tay lại thẳng. 4: chuỗi dài hơn lại căng và cánh tay cong. Bên dưới, một đồ thị của lực theo chiều dài với một đường răng cưa: tăng chậm, đỉnh, giảm đột ngột, lặp đi lặp lại. Các số từ 1 đến 4 đánh dấu các chỗ trên đường. Một thanh giữa hai đỉnh ghi 25 đến 28 nanômét."}
Kéo một hàng miền ra, trong bốn thời điểm. Đồ thị bên dưới được vẽ theo các đường răng cưa của thí nghiệm và không phải là số liệu đo. Các số cho biết hình nào thuộc về phần nào của đường.
:::
:::

Vì vậy lực lên rồi xuống như răng của một cái cưa. Mỗi răng là một miền. Bạn có thể đếm số miền bằng cách đếm số răng.

::: example ex:m1-05-one-tooth (Một răng phải dài bao nhiêu?)
Một miền của titin, mục 1TIT, có 89 gốc, và hai đầu của nó cách nhau \qty{4.3}{nm} trong nếp gấp [@improta1996]. Khi kéo căng, 88 bước, mỗi bước \qty{0.38}{nm}, cho
$$ 88 \times 0.38 = 33.4 $$
nanômét. Hàng dài thêm một đoạn bằng chiều dài mới trừ chiều dài cũ,
$$ 33.4 - 4.3 = 29.1 $$
nanômét. Thí nghiệm tìm thấy 25 đến 28 nanômét giữa hai răng [@rief1997]. Ước lượng hơi cao, và có lí do chính đáng. Vào lúc một miền nhượng bộ, phần chuỗi lỏng chưa được kéo thẳng hoàn toàn.
:::

::: evidence ev:m1-05-sawtooth (Các răng có đến từ từng miền một không?)
*Câu hỏi.* Một lực nhảy lên nhảy xuống có thể có những nguyên nhân tầm thường. Các phân tử có thể trượt trên bề mặt, hoặc hai phân tử dính nhau rồi rời ra. Các răng có phải là từng miền một bung ra không?

*Phương pháp.* Matthias Rief và cộng sự kéo từng phân tử titin bằng kính hiển vi lực nguyên tử và ghi lại lực cùng chiều dài [@rief1997].

*Đối chứng.* Họ làm hai đoạn titin ngắn hơn, dài ngắn khác nhau, chỉ gồm các miền immunoglobulin, và cũng kéo chúng. Kết quả có cùng một kiểu. Trong một nghiên cứu sau đó của một nhóm khác, một chuỗi gồm các bản sao của cùng một miền cho những răng gần như cùng chiều cao và cùng khoảng cách [@carrionvazquez1999].

*Kết quả.* Các răng cách nhau 25 đến 28 nanômét, đúng như phải có ở một chuỗi 89 gốc. Các đỉnh nằm giữa 150 và 300 piconewton, và kéo nhanh hơn thì đỉnh cao hơn. Khi cái kim quay về, các miền gấp lại, và lần kéo thứ hai lại cho các răng.

*Loại trừ.* Khả năng một răng là một lần trượt trên bề mặt, vì một lần trượt không có chiều dài cố định. Cũng loại trừ ý rằng một miền không gấp được khi thiếu láng giềng, vì nó gấp lại trong khi các miền khác vẫn như cũ.

*Còn bỏ ngỏ.* Một bắp cơ kéo chậm hơn và với lực nhỏ hơn trên mỗi phân tử. Một miền của titin bung ra thường xuyên đến mức nào trong cơ sống thì vẫn đang được tìm hiểu.
:::

Miền bung ra gần như trong một bước, hoặc tất cả hoặc không gì cả. Điều đó đáng ghi nhớ. Một nếp gấp không phải là chỗ này có chút trật tự và chỗ kia có chút trật tự. Các chỗ tiếp xúc chống đỡ lẫn nhau, và khi vài chỗ mất đi thì những chỗ còn lại cũng mất theo. Chương 6 đo điều này bằng nhiệt.

## Cùng những mảnh ấy trong nhiều protein

Titin là trường hợp cực đoan của một điều phổ biến. Hơn 70% protein của sinh vật nhân thực có từ hai miền trở lên [@han2007]. Và cùng những loại miền ấy trở lại trong hết protein này đến protein khác, theo thứ tự mới. @fig:m1-05-domain-maps cho thấy ba protein của người mang tín hiệu bên trong tế bào.

::: figure fig:m1-05-domain-maps {fig=m1-05-domain-maps width=1 alt="Ba thanh ngang vẽ theo cùng một tỉ lệ, từ gốc 1 đến 536. SRC có 536 gốc: một đoạn đầu lỏng, rồi một miền SH3 là một hình tròn nhỏ, một miền SH2 là một ô bo góc và một miền kinase dài. GRB2 có 217 gốc: SH3, SH2, SH3. NCK1 có 377 gốc: SH3, SH3, SH3, SH2. Bảng chú giải nói rằng SH3 giữ một đoạn có nhiều proline, SH2 giữ một tyrosine mang phosphate, và kinase chuyển một phosphate."}
Ba protein của người như những hàng miền, vẽ theo cùng một tỉ lệ [@uniprotm1ch05]. Cùng hai miền nhỏ, SH2 và SH3, có mặt ở cả ba theo những thứ tự khác nhau. Đường mảnh là phần chuỗi nằm ngoài các miền.
:::

Mỗi miền nhỏ giữ nguyên công việc của nó dù đứng ở đâu. Một miền SH2 liên kết với một tyrosine mang phosphate. Một miền SH3 liên kết với một đoạn có nhiều proline. GRB2 chỉ gồm toàn những tay nắm như thế: hai SH3 và một SH2. Nó không cắt liên kết nào và cũng không tạo liên kết nào. Nó nắm một bạn ghép bằng tay này và một bạn ghép khác bằng tay kia, và nhờ thế đưa hai bên lại gần nhau.

Chuyện này xảy ra như thế nào? Trong DNA, một đoạn mã hoá một miền có thể được sao chép và rơi vào một gene khác. Phần lớn những tai nạn như thế cho một protein vô dụng. Đôi khi có một cái hoạt động được, và chọn lọc giữ nó lại. Chương 16, Các họ protein, kể vì sao ta biết điều đó.

Một kháng thể cho thấy cùng nguyên tắc ấy trong một phân tử. Gerald Edelman và cộng sự đọc toàn bộ trình tự của một kháng thể năm 1969. Họ thấy những đoạn khoảng 110 gốc giống nhau, lặp đi lặp lại dọc các chuỗi. Từ trình tự ấy, họ đề xuất rằng mỗi đoạn gấp thành một miền gọn [@edelman1969]. Về sau các tinh thể cho thấy họ đúng. Cái bánh kẹp của kháng thể cũng là cái bánh kẹp của titin, và thế là một protein của máu đã cho tên của nó, immunoglobulin, cho hơn một nửa số hạt trên cái lò xo của cơ.

::: check chk:m1-05-one-or-two
Một protein 300 gốc bị một enzyme cắt một lần ở giữa. Cả hai nửa vẫn gấp và mỗi nửa vẫn liên kết với bạn ghép của nó. Bạn kết luận gì? Bạn sẽ chờ đợi điều gì nếu 300 gốc ấy làm thành một miền duy nhất?
:::

::: check chk:m1-05-count-the-teeth
Trong một thí nghiệm kéo, bạn thấy bảy răng, mỗi răng cách răng kế tiếp khoảng \qty{28}{nm}, rồi phân tử tuột khỏi kim. Bao nhiêu miền đã bung ra? Phân tử dài thêm bao nhiêu?
:::

::: check chk:m1-05-longer-domain
Một protein khác có những miền 160 gốc với hai đầu cách nhau \qty{4}{nm}. Hãy ước lượng chiều dài của một răng.
:::
