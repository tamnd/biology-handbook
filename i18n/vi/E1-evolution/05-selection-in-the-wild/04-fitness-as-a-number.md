---
title: Giá trị thích nghi là một con số
source: content/E1-evolution/05-selection-in-the-wild/04-fitness-as-a-number.md
source_hash: 48d0b569
translator: agent:e1-ch05
reviewed_by: ""
---

Hãy theo dõi hai con chim sẻ suốt cả đời. Một con sống mười năm, nuôi nhiều chim non, và ba con trong số đó sống đến lúc sinh sản. Con kia to và khoẻ, chết vào năm thứ hai, và không để lại gì. Ở thế hệ sau, con thứ nhất được tính ba lần và con thứ hai không được tính lần nào. Các nhà sinh học trên Daphne Major chấm điểm một cuộc đời theo cách ấy: họ đếm số con gia nhập quần thể sinh sản [@grant2011]. Sống lâu và có nhiều chim non rời tổ đều có ích, nhưng chỉ vì chúng dẫn đến con số đó.

Số đếm ấy có một cái tên, và cái tên này làm nhiều người hiểu lầm. Nó không có nghĩa là sức khoẻ, sức mạnh hay tốc độ.

::: definition def:e1-05-fitness (Giá trị thích nghi) {lean="none: a definition of life science with no formal content"}
**Giá trị thích nghi** của một kiểu sinh vật là số con trung bình mà một cá thể của kiểu ấy để lại ở thế hệ sau, đếm ở cùng một giai đoạn của đời sống, trong những điều kiện xung quanh được nêu rõ.
:::

Ba phần của định nghĩa có việc riêng. Nó nói về một kiểu, như "chim có mỏ dày", và về một trung bình, vì một con chim có thể gặp rủi. Nó đếm từ một giai đoạn đến chính giai đoạn ấy, chẳng hạn từ chim sinh sản đến chim sinh sản, nên cả sống sót lẫn sinh sản đều nằm bên trong. Và nó nêu rõ điều kiện xung quanh, vì con số thay đổi theo chúng. Cái mỏ dày đã nâng giá trị thích nghi vào năm 1977 thì không nâng nó vào năm 1985, như phần tiếp theo cho thấy.

Thường thì bạn không thể đếm hết số con, nhưng có thể so sánh hai kiểu. Dù sao, điều quan trọng cho thế hệ sau chính là phép so sánh. Nếu mỗi cá thể kiểu A để lại 1,26 con sinh sản và mỗi cá thể kiểu B để lại 1,20, thì A lấn dần B, bất kể tổng số ra sao.

::: definition def:e1-05-relative-fitness (Giá trị thích nghi tương đối) {lean="none: a definition of life science with no formal content"}
**Giá trị thích nghi tương đối** $w$ của một kiểu so với một kiểu khác là giá trị thích nghi của kiểu thứ nhất chia cho giá trị thích nghi của kiểu thứ hai. Một kiểu có $w = 1$ không tăng cũng không giảm so với kiểu kia.
:::

Trong ví dụ, $w = 1.26/1.20 = 1.05$. Nói bằng lời: cứ 100 con của kiểu B thì một số bố mẹ bằng như thế của kiểu A để lại 105 con. Khi $w$ nhỏ hơn 1, người ta thường nêu phần thiếu. Một kiểu có $w = 0.91$ chịu bất lợi 0,09, tức là 9 phần trăm.

## Hai dòng vô tính

Một giá trị thích nghi tương đối 1,05 làm được gì về lâu dài? Hãy lấy trường hợp dễ nhất, hai dòng vô tính. Vi khuẩn phân chia, và mỗi tế bào con là một bản sao của tế bào mẹ, nên một kiểu vẫn là kiểu ấy. Tất cả các tế bào sinh ra từ một tế bào theo cách này tạo thành một dòng vô tính. Đặt hai dòng vào một bình. Ở mỗi thế hệ, một tế bào của dòng thứ nhất để lại số tế bào gấp 1,05 lần một tế bào của dòng thứ hai.

Đừng theo dõi số tế bào. Hãy theo dõi tỉ số của chúng: số tế bào của dòng thứ nhất chia cho số tế bào của dòng thứ hai. Giả sử hôm nay tỉ số là $1/99$, tức là 1 tế bào trong 100 thuộc dòng thứ nhất. Sau một thế hệ, tử số của phân số đã tăng gấp 1,05 lần so với mẫu số, nên tỉ số là $1.05/99$. Sau hai thế hệ nó là $1.05 \times 1.05/99$. Cùng một thừa số trở lại ở mỗi thế hệ.

::: proposition prop:e1-05-odds-multiply (Chọn lọc nhân tỉ số lên)
Hai dòng vô tính sống cùng nhau, không có đột biến và không có may rủi, và dòng thứ nhất có giá trị thích nghi tương đối không đổi $w$ so với dòng thứ hai. Gọi $r_0$ là tỉ số của dòng thứ nhất trên dòng thứ hai lúc đầu. Sau $t$ thế hệ, tỉ số là
$$ r_t = r_0\, w^t. $$

::: proof
Giả sử có $a$ tế bào của dòng thứ nhất và $b$ tế bào của dòng thứ hai, với $b > 0$, nên tỉ số là $a/b$. Trong một thế hệ, mỗi tế bào của dòng thứ hai để lại $k$ tế bào, và mỗi tế bào của dòng thứ nhất để lại $wk$, vì giá trị thích nghi của nó lớn gấp $w$ lần. Các số trở thành $wka$ và $kb$. Tỉ số của chúng là $wka/(kb) = w\,(a/b)$, và $k$ đã bị triệt tiêu. Vậy một thế hệ nhân tỉ số với $w$, dù $k$ bằng bao nhiêu. Thức ăn có thể cạn và $k$ có thể giảm, nhưng cả hai dòng đều chịu điều đó. Sau $t$ thế hệ, tỉ số đã được nhân với $w$ tổng cộng $t$ lần, tức là $w^t$.
:::
:::

::: lean prop:e1-05-odds-multiply
:::

Chứng minh cho thấy vì sao tỉ số là thứ nên theo dõi. Tổng số có thể tăng, giảm hay giữ nguyên, và tỉ số không hề hay biết. Nó cũng cho thấy một con số nhỏ có sức mạnh nhờ được lặp lại. Thừa số 1,05 gần bằng 1, nhưng nhân với chính nó 95 lần thì được khoảng 103.

::: example ex:e1-05-half-way (Khi nào dòng thứ nhất đạt một nửa?)
Dòng thứ nhất bắt đầu với 1 tế bào trong 100, nên $r_0 = 1/99 = 0.0101$. Nó chiếm một nửa quần thể khi tỉ số bằng 1. Bao nhiêu thừa số 1,05 thì thành 99? Logarit cho $\log 99 / \log 1.05 = 94.2$, nên thế hệ 95 là thế hệ đầu tiên có hơn một nửa. Kiểm tra: $0.0101 \times 1.05^{95} = 1.04$, hơi lớn hơn 1.

Vậy đáp án cho câu hỏi thứ hai trong phần tiên đoán là khoảng 100. Với vi khuẩn phân chia mỗi giờ một lần, việc này mất bốn ngày. Với một loài chim sẻ có thế hệ dài khoảng 4,5 năm [@grant2002], cùng số thế hệ ấy sẽ mất hơn 400 năm.
:::

::: proposition prop:e1-05-fitter-clone-wins (Dòng thích nghi hơn chiếm chỗ)
Với cùng các giả thiết ấy, cho $w > 1$ và cho tỉ lệ của dòng thứ nhất lúc đầu lớn hơn 0. Khi đó tỉ lệ của nó tiến tới 1 khi số thế hệ tăng.

::: proof
Nếu dòng thứ nhất là tất cả ngay từ đầu, tỉ lệ của nó là 1 và vẫn là 1. Nếu không, tỉ số $r_0$ là một số lớn hơn 0. Tỉ lệ $p$ của dòng thứ nhất và tỉ số $r$ đi với nhau: $p = r/(1+r) = 1 - 1/(1+r)$. Viết $w = 1 + d$ với $d > 0$. Khai triển $t$ thừa số cho $w^t \ge 1 + td$, và vế phải vượt qua mọi giới hạn. Vậy $r_t = r_0 w^t$ vượt qua mọi giới hạn, $1/(1+r_t)$ tiến tới 0, và tỉ lệ tiến tới 1.
:::
:::

@fig:e1-05-clone-ratio cho thấy cả hai mệnh đề, với năm giá trị của $w$. Bên trái là thứ bạn sẽ thấy trong bình: trong một thời gian dài gần như không có gì, rồi tăng nhanh, rồi kết thúc chậm. Bên phải là tỉ số trên một trục mà mỗi bậc đi lên là gấp mười lần. Ở đó mỗi đường cong là một đường thẳng, vì mỗi thế hệ nhân với cùng một thừa số.

::: figure fig:e1-05-clone-ratio {fig=e1-05-clone-ratio width=1 alt="Hai đồ thị cạnh nhau với thế hệ từ 0 đến 300 dọc phía dưới. Ô a, tỉ lệ của dòng thứ nhất từ 0 đến 1: đường ứng với w bằng 1,2 đi lên ở gần thế hệ 26, đường của 1,05 ở gần 95, đường của 1,02 ở gần 233; các đường của 1 và 0,95 nằm gần 0. Ô b, tỉ số của dòng thứ nhất trên dòng thứ hai trên một trục theo luỹ thừa của mười: năm trường hợp ấy là những đường thẳng cùng bắt đầu ở một phần trăm. Ba đường đi lên, dốc nhất là 1,2, một đường nằm ngang, và một đường đi xuống."}
Hai dòng vô tính, tính bằng chương trình `selection-ratio`. (a) Tỉ lệ của dòng thứ nhất, bắt đầu ở 1 trong 100. (b) Tỉ số của dòng thứ nhất trên dòng thứ hai, trên một trục theo luỹ thừa của mười. Đường đi lên hình chữ S trong (a) đến từ một đường thẳng trong (b).
:::

::: simulation sim:e1-05-selection-ratio (Hai dòng vô tính trong một bình) {sim=selection-ratio}
Mô phỏng `selection-ratio` tạo hai dòng vô tính, cho chúng phân chia từng thế hệ một, và giữ cho chỗ luôn đầy. Phép kiểm tra: tỉ số được nhân với đúng $w$ ở mỗi thế hệ, và sau $t$ thế hệ nó là $r_0 w^t$. Lần chạy cho thấy dòng thứ nhất vượt một nửa ở thế hệ 26 khi $w = 1.2$, ở thế hệ 95 khi là 1,05, và ở thế hệ 233 khi là 1,02. Mô phỏng bỏ qua đột biến và may rủi, và $w$ giữ nguyên khi một dòng trở nên phổ biến. Hãy chạy với `-w 1.01`, và thời gian chờ dài khoảng gấp đôi so với 1,02. Hãy chạy với `-start 0.0001`, và đoạn đi lên đến muộn hơn nhưng vẫn dốc như trước.
:::

Các dòng vô tính dạy ta điều gì về chim sẻ? Hướng của thay đổi theo giá trị thích nghi tương đối, và một lợi thế nhỏ là đủ nếu nó kéo dài. Nhưng hãy nhìn các giả thiết, vì mỗi giả thiết đều có thể sai. Chim sẻ trộn gene ở mỗi thế hệ, nên một "kiểu" không giữ nguyên là một kiểu; Chương 6 xử lý việc đó. Một tế bào mới duy nhất có thể mất đi vì tình cờ, dù giá trị thích nghi của nó bằng bao nhiêu; đó là [[genetic-drift>|phiêu bạt di truyền]], và Chương 7 nói về nó. Và $w$ phải giữ nguyên. Trên Daphne Major nó đã không giữ nguyên, và đó là phần tiếp theo.

::: check chk:e1-05-fitness-word
Một tờ báo gọi con báo săn chạy nhanh nhất là "con thích nghi nhất". Bạn phải đếm gì trước khi có thể đồng ý, theo nghĩa của @def:e1-05-fitness?
:::

::: check chk:e1-05-ratio-step
Hai dòng vô tính bắt đầu với 200 tế bào của dòng thứ nhất và 800 của dòng thứ hai. Giá trị thích nghi tương đối của dòng thứ nhất là 1,1. Hãy cho tỉ số lúc đầu, sau một thế hệ và sau hai thế hệ. Bạn có cần biết có bao nhiêu tế bào sau hai thế hệ không?
:::

::: check chk:e1-05-below-one
Một dòng vô tính có $w = 0.95$. Tỉ lệ của nó ra sao qua nhiều thế hệ, và đường nào trong @fig:e1-05-clone-ratio cho thấy điều đó?
:::
