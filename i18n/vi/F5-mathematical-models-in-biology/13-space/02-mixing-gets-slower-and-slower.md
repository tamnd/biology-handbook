---
title: Trộn ngày càng chậm
source: content/F5-mathematical-models-in-biology/13-space/02-mixing-gets-slower-and-slower.md
source_hash: "91749078"
translator: agent:f5-ch13
reviewed_by: ""
---

Trước hết, hãy bỏ việc sinh con. Đặt 16 con ốc sên ở giữa một bãi cỏ. Mỗi con đi một chút về phía này, một chút về phía kia, và sau một giờ chúng tản ra quanh chỗ bắt đầu.

Tập C1 gọi đó là [[diffusion>|khuếch tán]]: sự lan ra do [[random-walk>|bước đi ngẫu nhiên]] của từng hạt. Ở đây ta cần nó như một quy tắc cho *mật độ* trên bản đồ, nên ta bắt đầu với một dãy ô.

## Mười sáu con ốc sên trong một dãy ô

Hãy vẽ một dãy ô, mỗi ô rộng một bước. Ô giữa chứa 16 con ốc sên. Quy tắc của một bước thời gian: từ mỗi ô, một phần tư sang trái, một phần tư sang phải, và một nửa ở lại.

Sau một bước, ô giữa còn 8, và hai ô bên cạnh mỗi ô có 4. Hãy tự tính bước thứ hai bằng tay. Một ô giữ lại một nửa số ốc của nó và nhận một phần tư từ mỗi ô bên cạnh:

$$ \tfrac12 \times 4 + \tfrac14 \times 8 + \tfrac14 \times 0 = 4. $$

| Bước | | | | | | | |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 16 | 0 | 0 | 0 |
| 1 | 0 | 0 | 4 | 8 | 4 | 0 | 0 |
| 2 | 0 | 1 | 4 | 6 | 4 | 1 | 0 |
| 3 | 0,25 | 1,5 | 3,75 | 5 | 3,75 | 1,5 | 0,25 |

Hãy cộng từng hàng: lúc nào cũng là 16. Những phần tư con ốc ở hàng cuối là số trung bình của nhiều bãi cỏ, và quy tắc nói về những số trung bình như thế. @fig:f5-13-boxes đi tiếp đến bước 8.

::: figure fig:f5-13-boxes {fig=f5-13-boxes width=1 alt="Ba khung có các cột trên một dãy ô. Khung a, lúc đầu: một cột cao 16. Khung b, sau 2 bước: các cột 1, 4, 6, 4, 1. Khung c, sau 8 bước: một ngọn đồi thấp và rộng, ở giữa là 3,1. Dưới mỗi khung, một mũi tên hai đầu cho thấy bề rộng của đám ốc: 0, 1 ô và 2 ô về mỗi phía."}
Mười sáu con ốc sên, mỗi bước trộn một phần tư sang mỗi phía. Thời gian gấp bốn cho bề rộng gấp đôi. Các mũi tên hai đầu cho thấy căn của trung bình bình phương khoảng cách.
:::

Đám ốc rộng bao nhiêu? Trái và phải được tính như nhau, nên ta bình phương các khoảng cách trước khi lấy trung bình. Sau hai bước

$$ \frac{1 \times 2^2 + 4 \times 1^2 + 6 \times 0 + 4 \times 1^2 + 1 \times 2^2}{16} = 1, $$

và căn của 1 là 1 ô. Đây là [[mean-square-displacement>|độ dịch chuyển bình phương trung bình]] của Tập C1. Mỗi bước nó tăng thêm một nửa. Vậy sau 8 bước nó là 4, và bề rộng là 2 ô. Muốn có bề rộng 4 ô, bạn phải đợi đến bước 32.

Vậy một đám chỉ trộn thì rộng ra ngày càng chậm. Đường của chuột xạ hương không cong như thế.

## Một ô thấy gì

Vì sao một ô được thêm hay mất đi? Gọi $N$ là số của chính nó, và $m$ là phần đi sang mỗi phía, ở đây là một phần tư. Trong một bước, ô nhận $m$ lần số bên trái và $m$ lần số bên phải, và nó cho đi $2mN$. Gộp lại:

$$ \text{change of } N = m \, (N_{\text{left}} - 2N + N_{\text{right}}). $$

Ở đây *change of* là phần thay đổi của $N$, *left* là bên trái và *right* là bên phải. Một ô ở đỉnh đồi mất đi, một ô ở chỗ trũng được thêm. Còn một ô trên con dốc đều, với hai ô bên cạnh là 3 và 7 và chính nó là 5, thì không thay đổi gì, dù ốc sên đi qua nó suốt.

::: definition def:f5-13-bend (Độ uốn của mật độ) {lean="none: a name for one bracket of the rule above it, not a statement"}
*Độ uốn* của mật độ tại một nơi cho biết hai nơi bên cạnh cộng lại nhiều hơn hai lần chính nơi ấy bao nhiêu. Nó lớn hơn không ở chỗ trũng, nhỏ hơn không trên đồi, và bằng không trên một con dốc thẳng.
:::

::: example ex:f5-13-calculus-box (Một chút giải tích: chữ d cong và đạo hàm bậc hai)
Bây giờ $N$ phụ thuộc vào vị trí $x$ và vào thời gian $t$. Nếu ta đứng một chỗ và nhìn đồng hồ, tốc độ thay đổi là $\partial N/\partial t$. Nếu ta dừng đồng hồ và đi dọc theo đường, độ dốc là $\partial N/\partial x$. Chữ d cong nói rằng biến còn lại được giữ yên.

Đạo hàm *bậc hai* $\partial^2 N/\partial x^2$ là độ dốc của độ dốc. Với các ô nhỏ, nó là độ uốn chia cho bình phương bề rộng của một ô. Hãy thử với chỗ trũng $x^2$. Độ dốc của nó là $2x$, nên đạo hàm bậc hai của nó bằng 2 ở mọi nơi. Với các ô rộng 1 quanh vị trí 3, độ uốn là $2^2 - 2 \times 3^2 + 4^2 = 2$. Cùng một con số.
:::

Lấy các ô có bề rộng $\Delta x$ và các bước dài $\Delta t$. Chia hai vế của quy tắc cho $\Delta t$, và viết độ uốn thành đạo hàm bậc hai nhân với $(\Delta x)^2$:

$$ \frac{\partial N}{\partial t} = \frac{m (\Delta x)^2}{\Delta t} \, \frac{\partial^2 N}{\partial x^2}. $$

Phân số đứng trước chứa mọi điều đáng kể về chuyến đi. Nó là [[diffusion-coefficient>|hệ số khuếch tán]]:

$$ D = \frac{m (\Delta x)^2}{\Delta t}. $$ {#eq:f5-13-d-from-boxes}

::: model mod:f5-13-diffusion (Khuếch tán dọc một đường thẳng) {lean="none: a model of movement; what follows from it is checked with numbers"}
Các con vật hay phân tử đi lang thang ngẫu nhiên, mỗi cá thể đi riêng, ở đâu cũng như nhau, và không có cá thể nào sinh ra hay chết đi. Khi đó mật độ tuân theo
$$ \frac{\partial N}{\partial t} = D \, \frac{\partial^2 N}{\partial x^2}. $$
Nói bằng lời: *mật độ ở một nơi tăng khi đường biểu diễn trũng ở đó, và giảm khi nó là một ngọn đồi.*
:::

Hãy kiểm tra đơn vị. $D$ phải là bình phương chiều dài chia cho thời gian, chẳng hạn kilômét vuông mỗi năm. Và hãy kiểm tra độ lớn. Trong dãy ô, $D = \frac14$. Tập C1 nói rằng trung bình bình phương khoảng cách dọc một đường thẳng là $2Dt$, tức $\frac12$ trong mỗi bước, đúng như bạn đã tính bằng tay.

::: example ex:f5-13-muskrats-that-only-wander (Chuột xạ hương chỉ đi lang thang, không sinh con)
Ở phần sau của chương ta cần một giá trị $D$ cho chuột xạ hương, và $D = \qty{27.5}{km^2/yr}$ là một giá trị hợp lí. Sau 22 năm, đám chuột rộng bao nhiêu?
$$ \sqrt{2 \times \qty{27.5}{km^2/yr} \times \qty{22}{yr}} = \qty{34.8}{km}. $$
Rìa thật của năm 1927 nằm ở 252 kilômét. Chỉ đi lang thang thì chậm hơn thế rất nhiều, và nó còn chậm dần.
:::

Tăng trưởng mà không đi lang thang cũng tệ như vậy: một cái ao đầy chuột xạ hương, còn cái ao kế bên trống mãi mãi.

::: check chk:f5-13-hill-hollow-slope
Ba ô liền nhau chứa (a) 2, 6, 2, (b) 2, 4, 6, (c) 5, 1, 5. Một phần tư của mỗi ô đi sang mỗi phía. Trong một bước, ô giữa thay đổi bao nhiêu?
:::

::: check chk:f5-13-nine-times
Một đám muỗi mắt đi lang thang ngẫu nhiên, sau 10 giây thì rộng 2 mét. Khi nào nó rộng 6 mét?
:::
