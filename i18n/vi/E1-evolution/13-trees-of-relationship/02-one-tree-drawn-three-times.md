---
title: Một cây, vẽ ba lần
source: content/E1-evolution/13-trees-of-relationship/02-one-tree-drawn-three-times.md
source_hash: 1dcb50c1
translator: agent:e1-ch13
reviewed_by: ""
---

Hãy treo một món đồ chơi xoay phía trên nôi em bé. Một cái que mang một con cá giấy ở một đầu và một cái que thứ hai ở đầu kia, còn cái que thứ hai mang hai con chim. Bây giờ hãy thổi vào nó. Các que xoay, con cá lúc ở bên trái lúc ở bên phải, và hai con chim đổi chỗ cho nhau. Không ai tháo một sợi dây nào, nên nó vẫn là món đồ chơi ấy.

Một cây quan hệ cũng là một món đồ chơi treo như thế. Nút nào cũng xoay được. Cái gì buộc với cái gì thì giữ nguyên, còn thứ tự các ngọn thì thay đổi. @fig:e1-13-three-drawings cho thấy một cây ở ba tư thế như vậy.

## Xoay một nút

::: figure fig:e1-13-three-drawings {fig=e1-13-three-drawings width=1 alt="Ba hình vẽ của một cây. Trong hình thứ nhất, các ngọn từ trái sang phải là lợn, bò, hà mã, cá voi. Trong hình thứ hai, nút của hà mã và cá voi cùng nút của bò đã xoay, và các ngọn là lợn, cá voi, hà mã, bò. Trong hình thứ ba, cây nằm ngang với thời gian từ trái sang phải và các góc vuông, và các ngọn từ trên xuống dưới là hà mã, cá voi, bò, lợn. Trong cả ba hình, một vòng tròn đánh dấu nút của hà mã và cá voi."}
Một cây, vẽ ba lần. Các mũi tên chỉ thời gian. Từ hình thứ nhất sang hình thứ hai, hai nút đã xoay. Trong hình thứ ba, cây nằm ngang và có các góc vuông. Vòng tròn lần nào cũng là cùng một tổ tiên.
:::

Hãy đọc ba hình vẽ bằng ngón tay. Trong hình nào hà mã và cá voi cũng gặp nhau ở vòng tròn. Trong hình nào bò cũng nhập vào kế tiếp và lợn cuối cùng. Vậy cả ba nói đúng cùng một điều.

Hãy nhìn lại hình thứ hai. Lợn và cá voi đứng cạnh nhau. Nếu đọc hàng ngọn từ trái sang phải, bạn sẽ gọi chúng là láng giềng. Các đường cho bạn biết không phải thế: từ lợn, bạn phải đi xuống tận nút cổ nhất mới gặp được cá voi.

Đây là quy tắc. **Hai hình vẽ cho thấy cùng một cây khi mỗi nút có cùng những ngọn ở phía trên nó.** Thứ tự các ngọn trong hàng không nói gì về quan hệ họ hàng.

Một cây có thể có bao nhiêu cách xếp hàng? Mỗi nút có thể đứng theo hai cách, xoay hoặc không xoay. Một cây mà nút nào cũng có hai nhánh thì có số nút ít hơn số ngọn một đơn vị. Vậy ta nhân với hai cho mỗi nút.

::: example ex:e1-13-count-the-rows (Năm ngọn có bao nhiêu cách xếp hàng?)
Cây của lạc đà, lợn, bò, hà mã và cá voi có năm ngọn, nên nó có $5 - 1 = 4$ nút. Mỗi nút có thể đứng theo hai cách, và ta được $2 \times 2 \times 2 \times 2 = 2^4 = 16$ cách xếp hàng. Với mười loài thì có $2^9 = 512$ cách. Tất cả đều là cùng một khẳng định về quá khứ.

Vậy ai vẽ một cây cũng phải chọn một trong các cách xếp ấy. Nếu con người đứng ở đầu bên phải, đó là lựa chọn của người đã vẽ.
:::

Đó là lí do vì sao không ngọn nào là đích đến của cây. Một ngọn ở đầu bên phải hoặc ở đầu trang có thể được đưa vào giữa bằng một hai lần xoay nút, mà không mất gì cả. Các hàng trong chương này thường đặt hà mã ở giữa, cũng vì lí do ấy: phải có ai đó chọn.

## Các ngọn là anh em họ

Hãy chuyển sang bốn con vật mà mọi người quan tâm hơn: khỉ macaque, khỉ đột, tinh tinh và người. Dòng của người và dòng của tinh tinh gặp nhau trước. Khỉ đột nhập vào kế tiếp, và khỉ macaque cuối cùng. Hệ gene của khỉ đột cho niên đại khoảng 6 triệu năm đối với lần gặp thứ nhất và 10 triệu năm đối với lần thứ hai [@scally2012].

Bây giờ hãy đọc nút nơi người và tinh tinh gặp nhau. Đó là một quần thể vượn sống khoảng sáu triệu năm trước. Con của chúng lại có con, và một phần dẫn đến chúng ta, phần kia dẫn đến tinh tinh. Quần thể ấy không phải là một quần thể tinh tinh. Tinh tinh đứng ở một ngọn, hôm nay, và một ngọn không thể là tổ tiên của ngọn bên cạnh.

Hãy thử câu "người sinh ra từ tinh tinh" trên món đồ chơi treo. Câu ấy cần một đường đi từ ngọn "tinh tinh" lên ngọn "người". Trong hình không có đường nào như thế. Theo cùng cái sai ấy, một con tinh tinh có thể nói rằng tinh tinh sinh ra từ người. Cả hai câu đều nhầm một người chị họ với một người bà.

Trong thời gian ấy tinh tinh có đứng yên không? Dòng của nó có cùng sáu triệu năm, và các allele của nó cũng trải qua đột biến, ngẫu nhiên và chọn lọc như của ta. Ở nhiễm sắc thể 2, dòng của người đã thay đổi còn dòng của tinh tinh giữ con số cũ (Chương 3). Ở những đặc điểm khác thì ngược lại. Không ngọn nào, xét toàn bộ, "cổ" hơn ngọn khác. Một *đặc điểm* thì có thể cổ hơn.

::: compare cmp:e1-13-what-counts (Đọc gì ở một cây, và bỏ qua gì)
| | Nó có cho thấy quan hệ họ hàng không? | Vì sao |
| --- | --- | --- |
| hai dòng gặp nhau ở một nút muộn | có | chúng là họ hàng gần |
| hai ngọn đứng cạnh nhau | không | xoay một nút là chúng rời nhau |
| một ngọn đứng ở đầu bên phải hoặc trên cùng | không | người vẽ đã chọn cách xếp hàng |
| có nhiều nút trên đường đến một ngọn | không | điều đó tuỳ thuộc vào những loài được đưa vào |
| đường xiên hay góc vuông | không | đó là một kiểu vẽ |
| đường dài và đường ngắn | tự chúng thì không | phải có thước nói độ dài nghĩa là gì |
:::

Hàng cuối cần được đọc cẩn thận. Trong phần lớn các cây của chương này, các đường chỉ cho biết thứ tự. Ở những cây khác, một đường dài nghĩa là nhiều thay đổi trong DNA, hoặc nhiều năm. Chú thích phải nói rõ là nghĩa nào.

::: check chk:e1-13-same-or-new
Ở một cây, hàng ngọn là A, B, C, D. Ở một cây khác là D, C, A, B. Trong cả hai, A và B gặp nhau trước, rồi C nhập vào, rồi D. Hai cây có giống nhau không? Phải đổi điều gì để có một cây mới?
:::

::: check chk:e1-13-side-by-side
Trên một cây ở bảo tàng, ếch đứng cạnh cá hồi. Một người khách nói rằng vì thế ếch là họ hàng gần nhất của cá hồi. Bạn sẽ chỉ cho người khách đưa ngón tay như thế nào?
:::

::: check chk:e1-13-chimpanzee-in-museum
Một tờ báo viết: "Tổ tiên của chúng ta, con tinh tinh, sống trong những khu rừng châu Phi." Hãy sửa câu ấy theo hai cách.
:::
