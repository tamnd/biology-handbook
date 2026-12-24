---
title: Hình vuông và khối lập phương
source: content/F1-biology-by-the-numbers/07-surface-to-volume/01-the-square-and-the-cube.md
source_hash: 44f61c0b
translator: agent:f1-ch07
reviewed_by: ""
---

Lấy một khối lập phương cạnh có chiều dài $a$. Nó có sáu mặt phẳng, và mỗi mặt là một hình vuông diện tích $a^2$. Vậy toàn bộ bề mặt $S$ của nó là sáu lần diện tích đó, và thể tích $V$ của nó là cạnh lấy ba lần:
$$ S = 6a^2, \qquad V = a^3. $$ {#eq:f1-07-cube}

Hai công thức này gánh cả chương. Hãy nhìn các số mũ. Bề mặt có $a^2$: nó là một diện tích, và nó tăng theo bình phương của chiều dài. Thể tích có $a^3$: nó tăng theo lập phương. Làm cạnh dài gấp đôi, và bề mặt tăng bốn lần còn thể tích tăng tám lần. Thể tích vượt lên trước.

::: figure fig:f1-07-square-and-cube {fig=f1-07-square-and-cube width=0.85 alt="Bên trái là một hình vuông phẳng cạnh a, với diện tích a bình phương ghi trên mặt. Bên phải là một khối lập phương đặc cạnh a, với thể tích a lập phương ghi bên trong và một mặt được tô để chỉ diện tích a bình phương của nó. Bên dưới, một khối lập phương cạnh một đơn vị và một khối lập phương cạnh hai đơn vị đứng cạnh nhau. Khối nhỏ có bề mặt sáu và thể tích một. Khối lớn có bề mặt hai mươi tư và thể tích tám. Một ghi chú ghi: tăng gấp đôi cạnh, và bề mặt tăng bốn lần còn thể tích tăng tám lần."}
Diện tích tăng theo bình phương của chiều dài, thể tích theo lập phương. Tăng gấp đôi cạnh của một khối lập phương, và mỗi mặt trong sáu mặt tăng bốn lần, nên bề mặt tăng bốn lần. Thể tích tăng tám lần. Thể tích luôn thắng khi kích thước đi lên.
:::

::: example ex:f1-07-double-the-cube (Tăng gấp đôi cạnh của một khối lập phương)
Một khối lập phương cạnh $a = \qty{1}{cm}$ có bề mặt $S = 6a^2 = \qty{6}{cm^2}$ và thể tích $V = a^3 = \qty{1}{cm^3}$. Bây giờ tăng gấp đôi cạnh lên $a = \qty{2}{cm}$. Bề mặt là $6 \times 2^2 = \qty{24}{cm^2}$, lớn gấp bốn lần. Thể tích là $2^3 = \qty{8}{cm^3}$, lớn gấp tám lần. Cạnh tăng gấp hai, bề mặt gấp $2^2 = 4$, và thể tích gấp $2^3 = 8$. Mỗi số mũ đếm số hướng mà hình dạng lớn lên: một mặt trải ra trong hai hướng, một khối lấp đầy trong ba hướng.
:::

## Cắt một khối lập phương và bề mặt hiện ra

Cùng phép tính chạy theo chiều ngược lại, và chiều ngược lại dễ thấy hơn. Giữ nguyên vật liệu và cắt nó nhỏ ra. Lấy một khối lập phương và cắt đôi nó theo mỗi chiều trong ba chiều của nó. Bây giờ bạn có tám khối lập phương nhỏ, mỗi khối có cạnh bằng một nửa. Vật liệu không đổi, nên thể tích vẫn vậy. Nhưng mỗi nhát cắt mở ra hai mặt mới vốn ở bên trong và giờ là da. @fig:f1-07-cube-split theo dõi các nhát cắt.

::: figure fig:f1-07-cube-split {fig=f1-07-cube-split width=1 alt="Ba khung ở cùng một tỉ lệ. Thứ nhất, một khối lập phương cạnh bốn đơn vị, bề mặt chín mươi sáu đơn vị vuông và thể tích sáu mươi tư đơn vị khối. Thứ hai, cùng khối đó cắt thành tám khối lập phương cạnh hai đơn vị, vẽ hơi tách ra, với các mặt trong mới mở được tô; tổng bề mặt là một trăm chín mươi hai đơn vị vuông và thể tích vẫn là sáu mươi tư. Thứ ba, khối cắt thành sáu mươi tư khối lập phương cạnh một đơn vị, tổng bề mặt ba trăm tám mươi tư đơn vị vuông, thể tích vẫn sáu mươi tư. Dưới mỗi khung in tỉ lệ bề mặt trên thể tích: một phẩy năm, rồi ba, rồi sáu trên mỗi đơn vị chiều dài. Tổng bề mặt tăng gấp đôi từ khung này sang khung kia còn thể tích thì giữ nguyên."}
Một khối lập phương, rồi tám, rồi sáu mươi tư. Không thêm gì và không mất gì, nên thể tích giữ ở sáu mươi tư đơn vị khối. Các mặt trong mà mỗi nhát cắt mở ra được tô. Tổng bề mặt tăng gấp đôi từ khung này sang khung kia, và bề mặt cho mỗi đơn vị thể tích leo từ một phẩy năm lên sáu.
:::

::: example ex:f1-07-cut-the-cube (Một khối lập phương thành sáu mươi tư)
Bắt đầu với một khối lập phương cạnh $a = \qty{4}{}$ đơn vị. Bề mặt của nó là $6 \times 4^2 = \qty{96}{}$ đơn vị vuông và thể tích là $4^3 = \qty{64}{}$ đơn vị khối. Cắt nó thành sáu mươi tư khối nhỏ, bốn khối dọc mỗi cạnh, mỗi khối cạnh $\qty{1}{}$ đơn vị. Mỗi khối nhỏ có bề mặt $6 \times 1^2 = \qty{6}{}$ đơn vị vuông, nên sáu mươi tư khối cộng lại có
$$ 64 \times 6 = \qty{384}{} \text{ đơn vị vuông}. $$
Thể tích vẫn là sáu mươi tư đơn vị khối, vì không mất vật liệu nào. Cùng lượng vật liệu đó giờ mang bốn lần bề mặt. Băm một vật cho mịn, và bạn tạo ra rất nhiều da từ không gì khác ngoài các nhát cắt.
:::

Đây là lý do một đống khoai tây nhỏ cho nhiều vỏ hơn hẳn một củ khoai lớn cùng khối lượng. Đây là lý do đường ở dạng bột mịn tan nhanh hơn một viên đường, và một dằm gỗ bắt lửa ở chỗ một khúc củi chỉ cháy sém. Nhỏ nghĩa là bề mặt lớn so với vật liệu bên trong. Mục sau biến điều này thành một con số duy nhất đo nó.

::: check chk:f1-07-triple-the-edge
Một khối lập phương có cạnh được làm dài gấp ba lần, giữ nguyên hình dạng. Bề mặt của nó tăng theo thừa số nào, và thể tích tăng theo thừa số nào?
:::

::: check chk:f1-07-eight-cubes
Bạn cắt một khối lập phương bằng gỗ cạnh \qty{6}{cm} thành các khối lập phương cạnh \qty{2}{cm}. Bạn được bao nhiêu khối nhỏ, và tổng bề mặt tăng theo thừa số nào? Thể tích không đổi: vì sao?
:::
