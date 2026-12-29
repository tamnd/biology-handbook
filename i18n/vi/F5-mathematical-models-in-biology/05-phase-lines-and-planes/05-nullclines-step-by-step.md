---
title: Đường nullcline, từng bước một
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/05-nullclines-step-by-step.md
source_hash: "e68e3222"
translator: agent:f5-ch05
reviewed_by: ""
---

Vẽ kín một trang mũi tên là việc chậm, với hai phép tính nhỏ cho mỗi điểm. Có một cách nhanh hơn. Trước hết chỉ hỏi các mũi tên đổi hướng ở đâu.

Giữa một nơi lá tăng và một nơi lá giảm phải có những chỗ lá không tăng cũng không giảm. Các chỗ ấy làm thành một đường. Với rễ cũng vậy. Hai đường này cắt mặt phẳng thành vài vùng, và trong mỗi vùng mọi mũi tên nghiêng về cùng một phía.

::: definition def:f5-05-nullcline (Đường nullcline) {lean="none: a name for a set of points"}
**Đường nullcline** của một biến trạng thái là tập hợp mọi điểm của mặt phẳng pha mà ở đó tốc độ thay đổi của biến này bằng không.
:::

Đường nullcline không phải là một đường đi. Thường thì trạng thái cắt qua nó rồi đi tiếp.

## Công thức vẽ

Hãy lấy cây củ của @eq:f5-05-bulb, một cây bút chì và bốn hình vẽ nhỏ. @fig:f5-05-nullcline-strip cho thấy chúng.

::: mechanism mech:f5-05-nullclines (Cách vẽ đường nullcline và mũi tên)
1. *Lá đứng yên ở đâu?* Cho tốc độ thứ nhất bằng không rồi giải ra $y$: từ $4 + 0.5 y - x = 0$ suy ra $0.5 y = x - 4$, nên $y = 2x - 8$. Vẽ đường này. Trên nó không có gì đi sang phải hay sang trái, nên các mũi tên trên nó đứng thẳng. Lên hay xuống? Hãy hỏi phương trình thứ hai tại một điểm: tại $(5, 2)$ nó cho $1 + 2.5 - 2 = 1.5$, nên đi lên. Sau $x = 6$ chúng chỉ xuống.
2. *Rễ đứng yên ở đâu?* Cho tốc độ thứ hai bằng không: $1 + 0.5 x - y = 0$, nên $y = 1 + 0.5 x$. Vẽ đường này. Trên nó không có gì đi lên hay đi xuống, nên các mũi tên trên nó nằm ngang. Tại $(2, 2)$ phương trình thứ nhất cho $4 + 1 - 2 = 3$, nên sang phải. Sau $x = 6$ chúng chỉ sang trái.
3. *Điền vào các vùng.* Hai đường cắt mặt phẳng thành bốn vùng. Hãy thử một điểm trong mỗi vùng, như trong bảng của mục trước, và vẽ một mũi tên xiên. Hai đường cắt nhau ở nơi cả hai tốc độ bằng không. Đó là một điểm bất động.
4. *Thả một trạng thái ra.* Bắt đầu ở bất cứ đâu và đi theo các mũi tên. Cắt đường thứ nhất theo chiều thẳng đứng và cắt đường thứ hai theo chiều nằm ngang. Đường đi từ $(9, 1)$ đi sang trái và lên cho tới gần chỗ cắt.

::: figure fig:f5-05-nullcline-strip {fig=f5-05-nullcline-strip width=1 alt="Bốn bản sao của một mặt phẳng với lá sang phải và rễ lên trên. Phần a: một đường dốc từ 4 trên cạnh dưới, với các mũi tên thẳng đứng chỉ lên ở bên trái chỗ cắt và chỉ xuống ở bên phải. Phần b: một đường thoai thoải đi lên từ 1 trên cạnh trái, với các mũi tên nằm ngang chỉ sang phải trước chỗ cắt và sang trái sau đó. Phần c: cả hai đường, một vòng tròn đặc ở chỗ chúng cắt nhau tại 6 và 4, và một mũi tên xiên trong mỗi vùng của bốn vùng. Phần d: vẫn hai đường ấy với ba đường đi kết thúc ở vòng tròn."}
Bốn hình vẽ cho một mặt phẳng pha. Đường nét liền: lá đứng yên. Đường đứt nét: rễ đứng yên. Trong (d) ba điểm xuất phát dẫn tới vòng tròn đặc.
:::
:::

Hãy kiểm tra chỗ cắt bằng đại số. Cả hai đường cho $y$, nên hãy cho chúng bằng nhau: $2x - 8 = 1 + 0.5x$. Khi ấy $1.5 x = 9$, nên $x = 6$ và $y = 2 \times 6 - 8 = 4$.

Có hai lỗi thường gặp. Có người đặt mũi tên nằm ngang lên đường mà lá đứng yên. Nhưng $x$ không thay đổi nghĩa là không có bước nào sang bên, nên mũi tên đứng thẳng. Và có người tìm điểm bất động ở nơi một đường gặp một trục. Điểm bất động cần cả hai tốc độ bằng không, nên ở đó phải có một đường của mỗi loại gặp nhau.

## Một loài hoa và loài ong duy nhất của nó

Bây giờ hãy dùng công thức ấy ở nơi mà câu trả lời không thấy ngay từ đầu. Trên một hòn đảo bịa ra, một loài cây chỉ có một loài ong, và loài ong ấy chỉ thăm một loài cây này. Gọi $x$ là số cây và $y$ là số ong, cả hai tính bằng trăm, và $t$ là thời gian tính bằng năm.

*Bằng lời.* Mỗi lần ong thăm thì có hạt, nên cây mới tới theo tỉ lệ với số ong. Ong non cần hoa. Khi có ít hoa, bữa ăn khó tìm, nên ít ong non ra đời. Khi có nhiều hoa hơn, chúng tới nhanh, rồi chỗ làm tổ khan hiếm và con số chững lại. Cây và ong chết với tốc độ 1 mỗi năm. Viết bằng kí hiệu:
$$ \frac{dx}{dt} = y - x, \qquad \frac{dy}{dt} = \frac{10\,x^2}{16 + x^2} - y. $$ {#eq:f5-05-flower}

*Đường thứ nhất.* Cây đứng yên ở nơi $y = x$.

*Đường thứ hai.* Ong đứng yên ở nơi $y = \frac{10 x^2}{16 + x^2}$. Với $x$ = 0, 1, 2, 4, 8 và 10, nó cho 0; 0,6; 2; 5; 8 và 8,6.

*Các chỗ cắt.* Đặt $y = x$ vào đường thứ hai rồi nhân với $16 + x^2$: $x(16 + x^2) = 10 x^2$. Một đáp số là $x = 0$. Với các đáp số khác hãy chia cho $x$: $x^2 - 10x + 16 = 0$, tức là $(x - 2)(x - 8) = 0$. Vậy có ba điểm bất động: $(0, 0)$, $(2, 2)$ và $(8, 8)$.

@fig:f5-05-flower-and-bee có cả hai đường và vài đường đi.

::: figure fig:f5-05-flower-and-bee {fig=f5-05-flower-and-bee width=0.8 alt="Một mặt phẳng pha với số cây từ 0 tới 10 trăm sang phải và số ong từ 0 tới 10 trăm lên trên. Một đường thẳng nét liền và một đường cong đứt nét cắt nhau ở các vòng tròn đặc tại 0 và 0 và tại 8 và 8, và ở một vòng tròn rỗng tại 2 và 2. Một đường chấm chạy qua vòng tròn rỗng từ phía trên bên trái xuống phía dưới bên phải. Các đường đi bắt đầu dưới nó kết thúc ở số không, và các đường đi bắt đầu trên nó kết thúc ở 8 và 8."}
Một loài hoa bịa ra và loài ong duy nhất của nó. Đường nét liền: cây đứng yên. Đường đứt nét: ong đứng yên. Đường chấm là đường tới hạn. Điểm xuất phát dưới nó kết thúc ở số không, và điểm xuất phát trên nó kết thúc ở 800 cây và 800 con ong.
:::

Hãy theo các đường đi. Điểm ở số không hút, và điểm ở 800 cây và 800 con ong cũng hút. Qua điểm ở giữa có một đường tới hạn, nó chia những điểm xuất phát đi về số không với những điểm đi tới hòn đảo đầy. Tên chuyên môn của nó là **đường phân cách** (tiếng Anh: separatrix), đường chia đôi hai phía.

Vậy với hai con số, kích thước tới hạn của chim biển trở thành một đường. Và điều đó trả lời câu hỏi thứ hai ở đầu chương. Với 100 cây và 300 con ong, trong mô hình cả hai chết hết. Với 100 cây và 400 con ong, cả hai sống. Có ít cây thì nhiều ong có thể bù lại. "Ta cần bao nhiêu cây?" không có câu trả lời cho tới khi có người đếm số ong.

::: check chk:f5-05-upright-or-level
Trên đường nét liền của cây củ, tại điểm $(7, 6)$, hãy tính cả hai tốc độ. Mũi tên đứng thẳng hay nằm ngang, và nó chỉ về phía nào?
:::

::: check chk:f5-05-island-start
Hòn đảo bắt đầu với 300 cây và 100 con ong. Hãy tính cả hai tốc độ ngay lúc đầu. Trạng thái đi theo hướng nào trước? Hãy dùng hình để nói nó kết thúc ở đâu.
:::
