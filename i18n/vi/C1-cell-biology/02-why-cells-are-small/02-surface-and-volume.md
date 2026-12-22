---
title: Diện tích bề mặt và thể tích
source: content/C1-cell-biology/02-why-cells-are-small/02-surface-and-volume.md
source_hash: bc5ecf06
translator: agent:vi-c1-02
reviewed_by: ""
---

Hãy gọt một củ khoai tây lớn. Rồi gọt cùng khối lượng đó bằng các củ nhỏ xíu. Mấy củ nhỏ ngốn cả buổi tối, và đống vỏ của chúng lớn hơn nhiều. Khối lượng vẫn như nhau, vậy chỗ vỏ dôi ra đó từ đâu mà có?

Một tế bào gặp đúng sự thật đó. Da của nó là [[cell-membrane>|màng sinh chất]], và mọi thứ tế bào lấy vào hay thải ra đều phải đi qua nó. Thức ăn được dùng ở bên trong. Vậy diện tích bề mặt giới hạn tốc độ thức ăn đi vào, còn thể tích quy định lượng thức ăn cần có. Để thấy hai đại lượng này thay đổi thế nào theo kích thước, hãy lấy một hình lập phương và cắt nó, như trong @fig:cube-strip.

::: figure fig:cube-strip {fig=c1-02-cube-strip width=1 alt="Ba bảng cùng tỉ lệ. Thứ nhất, một hình lập phương cạnh 40 micrômét. Thứ hai, chính hình đó cắt thành 8 hình lập phương cạnh 20 micrômét, vẽ tách nhau một chút. Thứ ba, 64 hình lập phương cạnh 10 micrômét. Tổng diện tích bề mặt in dưới mỗi bảng: 9 600, 19 200 và 38 400 micrômét vuông. Tổng thể tích là 64 000 micrômét khối ở mỗi lần."}
Một hình lập phương, rồi 8, rồi 64. Không có gì thêm vào và không có gì mất đi. Các mặt mà mỗi lần cắt mở ra được tô màu. Hãy để ý tổng diện tích bề mặt: nó tăng gấp đôi từ bảng này sang bảng kia.
:::

::: example ex:cut-the-cube (Một hình lập phương thành 64)
Một hình lập phương cạnh $a = \qty{40}{\micro m}$ có sáu mặt vuông. Diện tích bề mặt $S$ và thể tích $V$ của nó là
$$ S = 6a^2 = \qty{9600}{\micro m^2}, \qquad V = a^3 = \qty{64000}{\micro m^3}. $$
Chia cái này cho cái kia. Kết quả là $S/V = \qty{0.15}{\micro m^{-1}}$: mỗi micrômét khối bên trong có 0,15 micrômét vuông da để phục vụ nó.

Bây giờ cắt hình lập phương thành $64$ hình nhỏ, với bốn hình dọc mỗi cạnh. Cạnh của một hình nhỏ là $a/4 = \qty{10}{\micro m}$, nên tất cả chúng cộng lại có diện tích bề mặt
$$ 64 \cdot 6 \left(\frac{a}{4}\right)^2 = \qty{38400}{\micro m^2}. $$
Thể tích vẫn là \qty{64000}{\micro m^3}. Cùng một phần bên trong ấy nay có da gấp bốn lần.
:::

Kết quả này không cần đến con số 40. Hãy cắt một hình lập phương bất kì thành các mảnh nhỏ hơn $k$ lần dọc mỗi cạnh. Có $k^3$ mảnh, và mỗi mảnh có diện tích bề mặt nhỏ hơn $k^2$ lần. Vậy tổng diện tích bề mặt trở nên lớn gấp $k^3/k^2 = k$ lần.

::: proposition prop:cube-surface-volume (Diện tích bề mặt và thể tích của một hình lập phương)
Một hình lập phương cạnh $a > 0$ có diện tích bề mặt $6a^2$ và thể tích $a^3$. Vậy $S/V = 6/a$.
:::

::: proposition prop:cube-cut (Cắt một hình lập phương)
Cắt một hình lập phương cạnh $a$ thành $k^3$ hình lập phương bằng nhau cạnh $a/k$, với $k$ là một số nguyên và không mất vật chất. Khi đó tổng thể tích giữ nguyên, và tổng diện tích bề mặt lớn gấp $k$ lần.
:::

## Một con số cho da của tế bào

**Tỉ lệ diện tích bề mặt trên thể tích** là diện tích bề mặt của một vật chia cho thể tích của nó. Nó cho biết bao nhiêu da phục vụ mỗi đơn vị bên trong. Ít tế bào là hình lập phương, và nhiều tế bào rời gần như hình cầu, nên ta cũng cần tỉ lệ của một hình cầu.

::: proposition prop:sphere-surface-volume (Diện tích bề mặt và thể tích của một hình cầu)
Một hình cầu bán kính $r > 0$ có diện tích bề mặt $4\pi r^2$ và thể tích $\frac{4}{3}\pi r^3$. Vậy $S/V = 3/r$.
:::

Một hình cầu rộng \qty{10}{\micro m}, như một tế bào nhỏ trong cơ thể bạn, có $r = \qty{5}{\micro m}$. Tỉ lệ của nó là $3/5 = 0.6$ micrômét vuông da cho mỗi micrômét khối. Một hình cầu rộng \qty{1}{mm} có 0,006, nhỏ hơn một trăm lần. @fig:surface-volume-curve cho thấy toàn dải, với bốn tế bào thật trên đường cong.

::: figure fig:surface-volume-curve {fig=c1-02-surface-volume-curve width=0.85 alt="Một biểu đồ với lũy thừa của mười trên cả hai trục. Trục ngang: chiều rộng của một hình cầu từ 1 đến 1 000 micrômét. Trục dọc: diện tích bề mặt chia thể tích. Một đường thẳng hạ từ 6 xuống 0,006 trên mỗi micrômét. Các điểm trên nó đánh dấu một tế bào nấm men, một tế bào ung thư, một trứng người và một trứng ếch. Một hồng cầu người được vẽ thành một điểm nằm trên đường."}
Diện tích bề mặt chia thể tích cho các hình cầu mọi chiều rộng. Mỗi bước dọc một trục là một hệ số mười. Một điểm không nằm trên đường: hồng cầu người. Nó có nhiều da hơn một hình cầu cùng thể tích, vì nó dẹt. @sec:cells-that-escape sẽ quay lại với nó.
:::

## Hình dạng nào cũng được

Một tế bào thật không phải hình lập phương cũng không phải hình cầu. Quy tắc vẫn đúng chứ? Hãy lấy một vật bất kì, với mọi chỗ lồi và nếp gấp của nó. Giờ hãy vẽ nó lớn hơn, với mỗi chiều dài gấp $k$ lần, như trong @fig:same-shape. Mỗi mảng da nhỏ lớn lên theo hai chiều, nên nó trở nên lớn gấp $k^2$ lần. Mỗi mảnh nhỏ bên trong lớn lên theo ba chiều, nên nó trở nên lớn gấp $k^3$ lần. Hình dạng không quan trọng. Điều quan trọng là nó giữ nguyên.

::: figure fig:same-shape {fig=c1-02-same-shape width=0.8 alt="Một tế bào không đều có các chỗ lồi, và bên cạnh là chính đường viền đó dài gấp đôi. Một mảng vuông nhỏ trên da trở thành bốn mảng. Một hình lập phương nhỏ bên trong trở thành tám hình."}
Cùng một hình dạng ở hai kích thước, với $k = 2$. Một mảng da trở thành bốn, và một khối bên trong trở thành tám. Mỗi khối bên trong còn lại một nửa lượng da.
:::

::: theorem thm:surface-volume-scaling (Da tụt lại sau khối)
Cho mọi chiều dài của một vật tăng theo hệ số $k > 0$, không đổi hình dạng. Khi đó diện tích bề mặt của vật chia cho thể tích của nó bằng $1/k$ lần giá trị trước đó.
:::

::: proof
Diện tích bề mặt tăng theo $k^2$ và thể tích theo $k^3$. Vậy tỉ số của chúng tăng theo $k^2/k^3 = 1/k$.
:::

Hãy đọc lại cụm từ "không đổi hình dạng". Chúng chính là lối thoát. Một tế bào vừa lớn lên vừa trở nên dẹt, hoặc dài, hoặc gấp nếp, thì không nằm trong định lí này chút nào. Nhiều tế bào khổng lồ của @sec:cells-that-escape đi qua khe hở đó.

## Một quả trứng tự cắt mình

Bạn có thể xem điều này trong một cái ao vào mùa xuân. Trứng của ếch vuốt (*Xenopus laevis*) là một tế bào hình cầu, rộng khoảng \qty{1.2}{mm} [@milo2015]. Sau khi được thụ tinh, nó phân chia mười hai lần, nhanh và gần như đồng loạt, và nó không lớn lên trong thời gian đó [@newport1982]. Vậy nó là hình lập phương của @fig:cube-strip, nhưng sống. @fig:frog-egg-strip cho thấy nó.

::: figure fig:frog-egg-strip {fig=c1-02-frog-egg-strip width=1 alt="Năm hình cầu cùng kích thước ở một tỉ lệ, với một thước 1 milimét. Hình thứ nhất là một tế bào. Các hình kia được cắt thành 2, 4, 8 rồi 4 096 tế bào, nên hình cuối trông như cát mịn."}
Trứng của một con ếch vuốt ở 1, 2, 4, 8 và khoảng 4 096 tế bào. Cả hình cầu giữ nguyên kích thước. Các hình vẽ bỏ qua khoảng rỗng hình thành bên trong.
:::

::: example ex:frog-egg (Trứng ếch tạo ra bao nhiêu màng?)
Mười hai lần phân chia cho $2^{12} = 4096$ tế bào, nếu mỗi tế bào phân chia mỗi lần. Tổng thể tích vẫn như nhau, nên mỗi tế bào có $1/4096$ thể tích của trứng. Chiều rộng của nó nhỏ hơn theo căn bậc ba:
$$ k = \sqrt[3]{4096} = \qty{16}{}. $$
Theo lập luận của @prop:cube-cut, vốn đúng cho mọi hình dạng được giữ nguyên, tổng diện tích bề mặt gấp $16$ lần của trứng. Một quả trứng rộng $x = \qty{1200}{\micro m}$ trở thành các tế bào rộng khoảng $x/k = \qty{75}{\micro m}$.
:::

Quy tắc về hình dạng giờ đã rõ: khi một tế bào lớn lên, mỗi phần bên trong của nó có ít da hơn. Nhưng còn một vấn đề thứ hai. Ngay cả khi đủ thức ăn đi qua da, nó vẫn phải đi từ da vào giữa.

::: check chk:potato-again
Bạn cắt một khối phô mai lập phương cạnh \qty{3}{cm} thành các khối lập phương cạnh \qty{1}{cm}. Có bao nhiêu khối, và tổng diện tích bề mặt tăng lên gấp bao nhiêu lần?
:::

::: check chk:same-ratio
Tế bào A là một hình cầu, rộng \qty{10}{\micro m}. Tế bào B là một hình cầu, rộng \qty{20}{\micro m}. B có nhiều màng hơn A. Vì sao B vẫn có thể là tế bào thiếu màng?
:::

::: check chk:grow-flat
Một tế bào tăng gấp đôi thể tích. Nó làm vậy bằng cách lớn thành một tấm có diện tích gấp đôi và cùng độ dày. Tỉ lệ diện tích bề mặt trên thể tích của nó ra sao? Điều này có phá vỡ @thm:surface-volume-scaling không?
:::
