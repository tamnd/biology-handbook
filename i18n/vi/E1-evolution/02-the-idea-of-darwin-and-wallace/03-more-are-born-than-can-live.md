---
title: Số sinh ra nhiều hơn số có thể sống
source: content/E1-evolution/02-the-idea-of-darwin-and-wallace/03-more-are-born-than-can-live.md
source_hash: 6134927f
translator: agent:e1-ch02
reviewed_by: ""
---

Ngày 20 tháng 8 năm 1944, Lực lượng Tuần duyên Hoa Kỳ đưa 29 con tuần lộc, *Rangifer tarandus*, lên đảo St Matthew, một hòn đảo không có cây, rộng khoảng \qty{330}{km^2} trong biển Bering. Có 24 con cái và 5 con đực [@klein1968]. Đảo có một tấm thảm địa y dày, không có sói, và sau chiến tranh thì không có người. Năm 1957 có 1350 con tuần lộc [@griffin2004]. Mùa hè năm 1963 có 6000 con [@klein1968]. Rồi đến một mùa đông nhiều tuyết. Khi David Klein trở lại năm 1966, ông đếm được 42 con, và tất cả trừ một con là con cái [@klein1968]. @fig:e1-02-malthus-reindeer vẽ bốn lần đếm.

::: figure fig:e1-02-malthus-reindeer {fig=e1-02-malthus-reindeer width=1 alt="Hai biểu đồ. Biểu đồ trái cho thấy hai dãy số của Malthus qua sáu bước. Các chấm đỏ cho người đi theo 1, 2, 4, 8, 16, 32, 64 và cong lên. Các chấm xám cho lương thực đi theo 1, 2, 3, 4, 5, 6, 7 trên một đường thẳng thấp. Biểu đồ phải cho thấy số tuần lộc trên đảo St Matthew theo năm. Các chấm ở 29 năm 1944, 1350 năm 1957, 6000 năm 1963 và 42 năm 1966. Một đường nối các chấm, lên ngày càng nhanh đến đỉnh năm 1963 rồi rơi gần như thẳng đứng."}
Sự tăng bằng phép nhân gặp một giới hạn. **(a)** Hai dãy số của Malthus: mỗi bước số người nhân hai, còn lương thực cộng một. **(b)** Tuần lộc trên đảo St Matthew, với bốn lần đếm là các chấm [@klein1968; @griffin2004]. Các đường giữa các chấm chỉ để dẫn mắt.
:::

Mười chín năm đầu cho thấy quy tắc, và ba năm cuối cho thấy điều mà mọi quy tắc như vậy phải gặp. Hãy xem quy tắc trước.

## Cộng và nhân

Một cặp con vật để lại hai con thì đã thay thế chính mình. Một cặp để lại nhiều hơn thì khởi đầu một sự tăng tự nuôi lấy nó, vì các con cũng có con. Khi mỗi bước nhân số lượng với cùng một hệ số, các con số tạo thành một cấp số nhân.

::: definition def:e1-02-geometric-increase (Tăng theo cấp số nhân) {lean="none: a name for a series, with nothing to prove"}
**Tăng theo cấp số nhân** là sự tăng trong đó số lượng được nhân với cùng một hệ số trong mỗi bước thời gian bằng nhau. Nói bằng lời: số lượng sau một số bước là số lượng đầu nhân với hệ số, mỗi bước một lần. Bằng kí hiệu, với số lượng đầu $N_0$, hệ số $R$ và $n$ bước,
$$ N_n = N_0 R^n. $$ {#eq:e1-02-geometric}
:::

Tập F1, Chương 12 gọi cùng quy tắc này là [[exponential-growth>]] khi thời gian trôi liên tục. Hệ số có thể nhỏ mà kết cục vẫn vậy.

::: example ex:e1-02-reindeer (Hệ số của đàn tuần lộc)
Đàn tăng từ 29 lên 6000 con trong 19 năm. Mỗi năm nó tăng theo hệ số nào, nếu hệ số năm nào cũng như nhau?

Toàn bộ sự tăng là $6000/29 \approx 207$ lần. Hệ số mỗi năm, nhân với chính nó 19 lần, phải cho 207. Vậy
$$ R = 207^{1/19} \approx 1.32. $$
Đó là mức tăng khoảng 32 phần trăm mỗi năm. Cứ khoảng hai năm rưỡi đàn lại tăng gấp đôi.

Bây giờ hãy để cùng hệ số ấy chạy thêm 37 năm, đến năm 2000. Đàn sẽ có $6000 \times 1.32^{37}$ con, tức khoảng 170 triệu, hay nửa triệu con trên mỗi kilômét vuông. Không hòn đảo nào chứa nổi. Sự tăng phải dừng lại, và câu hỏi duy nhất còn bỏ ngỏ là dừng bằng cách nào.
:::

Thomas Malthus nêu điểm này về con người năm 1798. "Dân số, khi không bị kìm hãm, tăng theo cấp số nhân. Phương tiện sinh sống chỉ tăng theo cấp số cộng" [@malthus1798]. Phương tiện sinh sống ở đây là lương thực. Trong các con số của ông, một dân tộc tăng gấp đôi mỗi hai mươi lăm năm, như 1, 2, 4, 8, 16, còn lương thực may lắm thì thêm được một phần bằng nhau, như 1, 2, 3, 4, 5. Sau một thế kỉ, một xứ có 7 triệu dân sẽ có 112 triệu miệng ăn và lương thực cho 35 triệu.

Malthus đã sai ở vài chỗ. Lương thực cho con người đã tăng nhanh hơn ông nghĩ, và ở nhiều nước người ta chọn có ít con. Nhưng hãy nhìn xem Darwin và Wallace lấy phần nào trong lập luận của ông. Động vật hoang dã không thể gieo thêm ruộng và không thể kế hoạch hoá gia đình. Với chúng, nửa đầu của lập luận là đủ: mọi quần thể nhân lên đều phải gặp một giới hạn về thức ăn, chỗ ở hay kẻ thù.

::: example ex:e1-02-elephants (Loài sinh sản chậm nhất của Darwin)
Darwin chọn con voi, vì ông cho rằng nó sinh sản chậm nhất trong mọi loài vật. Ông để một cặp có ba lứa con đôi trong khoảng từ 30 đến 90 tuổi, và ông viết rằng sau năm trăm năm sẽ có mười lăm triệu con voi [@darwin1859]. Hãy kiểm tra ông. Giả sử mỗi cặp có một cặp con lúc 30 tuổi, một cặp lúc 60 và một cặp lúc 90. Hãy đếm số cặp sinh ra ở mỗi bước 30 năm. Mỗi số mới là tổng của ba số đứng trước nó:
$$ 1,\ 1,\ 2,\ 4,\ 7,\ 13,\ 24,\ 44,\ 81,\ \ldots $$
Sau mười sáu bước, ở năm 480, dãy này cho khoảng 21 nghìn cặp còn sống, tức khoảng 42 nghìn con voi. Con số đó cách xa mười lăm triệu. Trong lần xuất bản cuối, ông đổi thành gần mười chín triệu sau khoảng 750 năm [@darwin1872], điều này cũng không suy ra được từ các quy tắc của ông [@podani2018]. Kết luận của ông vẫn đứng vững, vì nó không dựa vào năm chính xác. Bất kì hệ số nào lớn hơn một cũng đủ.
:::

## Ai lấp khoảng cách giữa sinh ra và sống sót

Trong một quần thể giữ cỡ gần như không đổi, trung bình mỗi cặp để lại hai con sống được đến lúc sinh sản. Một cặp có hàng trăm trứng thì mất gần hết số trứng ấy. Darwin đã quan sát điều này trên một mảnh đất nhỏ. Ông xới và dọn sạch một mảnh dài ba foot và rộng hai foot, rồi đánh dấu mọi cây con hoang mọc lên. Trong 357 cây con, 295 cây bị diệt, "chủ yếu bởi sên và côn trùng" [@darwin1859]. Chỉ còn lại 62 cây, khoảng một trong sáu.

::: definition def:e1-02-struggle (Đấu tranh sinh tồn) {lean="none: a term for what happens to living things, not a mathematical statement"}
**Đấu tranh sinh tồn** là toàn bộ các giới hạn khiến phần lớn con non của một loài không sống được và không sinh sản được. Trong số đó có đói, rét, hạn hán, bệnh tật, kẻ thù, và những cá thể khác cùng loài.
:::

Từ "đấu tranh" dễ gây hiểu lầm. Darwin yêu cầu người đọc hiểu nó theo nghĩa rộng. Một cái cây ở rìa sa mạc "được nói là đấu tranh với hạn hán để sống" [@darwin1859], và nó chẳng đánh nhau với ai. Con sên ăn cây con này và bỏ qua cây kế bên là một phần của cuộc đấu tranh, và tuyết trên đảo St Matthew cũng vậy. Phần lớn cuộc đấu tranh không có trận đánh nào.

::: evidence ev:e1-02-reindeer-crash (Cái gì đã chặn đàn tuần lộc?)
*Câu hỏi.* Đàn tuần lộc trên đảo St Matthew ngừng tăng vì đã chạm một giới hạn về thức ăn, hay một tai hoạ thời tiết đã giết nó?

*Phương pháp.* Klein nghiên cứu đàn tuần lộc và cây cỏ của nó vào các năm 1957, 1963 và 1966. Ông đếm tuần lộc, cân những con trưởng thành, và ghi lại có bao nhiêu con cái có con đi cùng và còn lại bao nhiêu địa y [@klein1968].

*Quan sát.* Đàn tuần lộc không phải một thí nghiệm và không có hòn đảo đối chứng. Tình trạng của các con vật trước mùa đông thế vào chỗ đó.

*Kết quả.* Từ 1957 đến 1963, khối lượng cơ thể trung bình của con trưởng thành giảm 38 phần trăm ở con cái và 43 phần trăm ở con đực. Mức tăng mỗi năm của đàn giảm từ khoảng 29 phần trăm xuống 17 phần trăm. Địa y, thức ăn của mùa đông, gần như đã hết. Trong mùa đông 1963 đến 1964, gần như cả đàn chết đói [@klein1968].

*Loại trừ.* Nó loại trừ việc mùa đông là toàn bộ nguyên nhân. Ngay mùa hè trước đợt tuyết, con trưởng thành đã nhẹ hơn và có ít con hơn.

*Còn bỏ ngỏ.* Không ai có mặt ở đó trong mùa đông ấy. Các tháng xảy ra cái chết và phần do tuyết gây ra được suy từ xác còn lại và từ số liệu thời tiết của các đảo khác.
:::

Vậy là tự nhiên có một cái gì đó ở chỗ của người gây giống. Nó không phải một con người và nó không cầm thước đo. Nó là sự thật đơn giản rằng phần lớn mất đi. Bây giờ còn lại một câu hỏi, và đó là câu hỏi của Wallace trong cơn sốt: những con sống có phải là một mẫu ngẫu nhiên của những con đã sinh ra không?

::: check chk:e1-02-factor
Một cặp chim sẻ lập nên một quần thể trên một hòn đảo. Mỗi năm số lượng nhân với 3. Sau bốn năm có bao nhiêu con chim? Sau bao nhiêu năm thì có hơn một nghìn con?
:::

::: check chk:e1-02-any-factor
Một người bạn nói rằng lập luận của Malthus đúng cho chuột và ruồi, nhưng không đúng cho cá voi, vốn hai hay ba năm mới có một con. Bạn trả lời thế nào?
:::
