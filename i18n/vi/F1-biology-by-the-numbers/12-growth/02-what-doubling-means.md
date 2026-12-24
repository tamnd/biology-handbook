---
title: Nhân đôi nghĩa là gì
source: content/F1-biology-by-the-numbers/12-growth/02-what-doubling-means.md
source_hash: a287d94d
translator: agent:f1-ch12
reviewed_by: ""
---

Nhân đôi có một số học gọn gàng, và cả chương dựa trên nó. Hãy bắt đầu với một tế bào và để nó nhân đôi trong mỗi bước thời gian. Sau một bước có 2 tế bào, sau hai bước 4, sau ba bước 8. Sau $n$ bước số đếm là 2 nhân với chính nó $n$ lần, viết là $2^n$. Vậy quy tắc ngắn hết mức một quy tắc có thể: sau $n$ lần nhân đôi, một số ban đầu $N_0$ trở thành

$$ N = N_0 \, 2^n. $$

Tăng trưởng loại này, nơi một lượng được nhân với cùng một hệ số trong mỗi bước thời gian bằng nhau, là [[exponential-growth>]]. Hệ số ở đây là 2 và bước là một lần nhân đôi, nhưng hình dáng vẫn thế dù hệ số là 2 cho một con vi khuẩn, 1,02 cho tiền theo lãi, hay một phần mười cho cái gì co lại. Dấu hiệu của nó là cú lên tự nuôi chính nó: con số càng lớn, nó càng tăng nhanh, vì mỗi bước nhân lên bất cứ cái gì đã có sẵn.

Thời gian một lần nhân đôi mất có một tên. **Thời gian nhân đôi**, viết $t_d$, là thời gian một lượng đang tăng cần để nhân đôi. Với *E. coli* trong thức ăn dồi dào nó khoảng 20 phút. Với một mẻ nuôi tế bào người trong đĩa nó khoảng một ngày. Với số người trên Trái Đất, qua những năm nhanh nhất của thế kỉ trước, nó khoảng 40 năm. Thời gian nhân đôi là một tính chất của thứ đó và điều kiện của nó, và như mọi con số trong cuốn sách này nó nghĩa được ít nếu thiếu điều kiện đi kèm: 20 phút, đúng, nhưng chỉ khi thức ăn dồi dào ở thân nhiệt.

Một khi có thời gian nhân đôi, đếm số lần nhân đôi thì đơn giản. Trong một khoảng thời gian $t$, số lần nhân đôi là thời gian chia cho thời gian nhân đôi, $n = t / t_d$. Với *E. coli* ở $t_d = \qty{20}{min}$, một giờ chứa $n = \qty{60}{min} / \qty{20}{min} = 3$ lần nhân đôi, và một ngày chứa $n = \qty{1440}{min} / \qty{20}{min} = 72$ lần nhân đôi.

::: estimate est:f1-12-doublings-a-day (Bao nhiêu lần nhân đôi trong một ngày?)
Một ngày là $\qty{24}{h} = \qty{1440}{min}$. Ở thời gian nhân đôi $t_d = \qty{20}{min}$ số lần nhân đôi trong một ngày là

$$ n = \frac{t}{t_d} = \frac{\qty{1440}{min}}{\qty{20}{min}} = 72. $$

Vậy một tế bào đơn độc thành $2^{72}$ tế bào trong một ngày, nếu không có gì làm nó chậm. Đó là khoảng $5 \times 10^{21}$ tế bào, gấp vài nghìn lần số ngôi sao được cho là nằm trong vũ trụ quan sát được. Trong một ngày. Từ một tế bào.
:::

Bước từ $2^{72}$ sang một cảm nhận về con số dùng một sự thật đáng giữ bằng tim: $2^{10} = 1024$, gần một nghìn, $10^3$. Vậy mười lần nhân đôi nhân một con số lên khoảng một nghìn, và mỗi mười lần nhân đôi tiếp theo lại nhân thêm một nghìn. Hai mươi lần nhân đôi cho khoảng một triệu, ba mươi khoảng một tỉ, và cứ thế: mỗi khối mười lần nhân đôi thêm ba con số không. Đây là cây cầu giữa đếm theo lần nhân đôi, điều sự sống làm, và đếm theo lũy thừa của mười, điều trang giấy làm, và @sec:the-132-doublings bước qua nó để tới Trái Đất.

@fig:f1-12-exponential cho thấy vì sao cú lên đánh lừa mắt. Trên một trục thẳng thường, nơi các bước bằng nhau nghĩa là các lượng bằng nhau, đường cong của $2^n$ nằm bẹp và nhạt dọc đáy suốt phần lớn chiều dài của nó rồi, gần cuối, vọt gần như thẳng đứng. Có vẻ không có gì xảy ra, rồi mọi thứ xảy ra cùng một lúc. Trên một trục lôgarit, nơi các bước bằng nhau nghĩa là các hệ số bằng nhau, cùng tăng trưởng đó là một đường thẳng leo lên với một góc đều, vì mỗi lần nhân đôi thêm cùng một độ cao. Hai bức tranh là của cùng những con số. Trục thẳng giấu cú lên lúc đầu và làm bạn choáng ở cuối; trục lôgarit cho thấy cú lên như cái gì đều đặn, không ngơi nghỉ ngay từ đầu.

::: figure fig:f1-12-exponential {fig=f1-12-exponential width=0.95 alt="Hai khung cạnh nhau, mỗi khung cho thấy số tế bào theo số lần nhân đôi từ không tới hai mươi. Ở khung trái trục đứng là một thang thẳng thường của số tế bào. Đường cong ôm sát đáy, gần như bẹp, cho đến khoảng lần nhân đôi thứ mười lăm, rồi bắn gần như thẳng đứng lên góc trên bên phải. Ở khung phải trục đứng là lôgarit, đánh dấu ở một, một nghìn và một triệu. Cùng tăng trưởng đó giờ là một đường thẳng leo đều từ dưới bên trái lên trên bên phải với một góc không đổi. Một ghi chú nêu rằng cả hai khung cho thấy cùng những con số. Bức tranh cho thấy một trục thẳng giấu tăng trưởng mũ cho đến khi nó đột ngột vọt, trong khi một trục lôgarit để lộ nó như một cú leo thẳng đều."}
Cùng tăng trưởng nhân đôi trên hai trục. Trái, một thang thẳng thường: đường cong nằm bẹp, rồi vọt gần cuối, đó là cách tăng trưởng mũ đánh lừa mắt. Phải, một thang lôgarit: cùng những con số tạo thành một đường thẳng, một bước lên cho mỗi lần nhân đôi, cho thấy cú lên là đều ngay từ đầu. Hãy đọc mọi đường cong tăng trưởng trên một trục lôgarit trước khi bạn tin mắt mình.
:::

::: check chk:f1-12-two-to-the-n
Sau $n$ lần nhân đôi, một số ban đầu được nhân lên với hệ số nào? Dùng quy tắc để tìm một tế bào thành bao nhiêu tế bào sau 10 lần nhân đôi và sau 20, và nói mỗi số gần với lũy thừa tròn nào của mười.
:::

::: check chk:f1-12-doubling-time
Thời gian nhân đôi là gì? Cho thời gian nhân đôi của *E. coli* trong thức ăn dồi dào, và dùng nó để tính số lần nhân đôi trong sáu giờ.
:::
