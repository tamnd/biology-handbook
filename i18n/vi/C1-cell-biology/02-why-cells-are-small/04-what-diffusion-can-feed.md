---
title: Khuếch tán có thể nuôi được gì
source: content/C1-cell-biology/02-why-cells-are-small/04-what-diffusion-can-feed.md
source_hash: 84970191
translator: agent:vi-c1-02
reviewed_by: ""
---

Hai quy tắc đã nằm trên bàn: da tụt lại sau khối, và đi lang thang thì tốn thời gian. Giờ hãy ghép chúng lại. Đặt một tế bào hình cầu vào nước yên có chứa thức ăn, và cho nó ăn mọi thức ăn chạm vào da của nó. Nó có thể lớn đến đâu trước khi chết đói?

::: model mod:fed-cell (Một tế bào hình cầu trong nước yên)
Tế bào là một hình cầu bán kính $r$. Không có gì khuấy động nước. Ở xa, thức ăn có nồng độ $c$, và tại da thì bằng không, vì tế bào lấy vào mỗi phân tử tới nơi. Mỗi mét khối của tế bào dùng lượng thức ăn $m$ trong mỗi giây. Mô hình bỏ qua các dòng chảy và sự bơi lội. Nó cũng bỏ qua con đường từ da vào giữa.
:::

## Cung so với cầu

Cầu thì đơn giản: mức dùng cho mỗi thể tích, nhân với thể tích, tức là $\frac{4}{3}\pi r^3 m$.

Cung thì kém đơn giản hơn. Thức ăn đi từ nơi nhiều tới nơi ít, và dòng lớn hơn khi nồng độ giảm dốc hơn. Quanh một tế bào nhỏ, thức ăn cạn trong một quãng ngắn, nên độ giảm dốc. Quanh một tế bào lớn, nó trải trên một quãng dài. Với một hình cầu, độ giảm tại da là $c/r$. Vậy dòng qua mỗi mét vuông là $Dc/r$. Da có $4\pi r^2$ mét vuông, và cả hai cùng cho ra cung:

$$ 4\pi r^2 \cdot \frac{Dc}{r} = 4\pi Drc. $$ {#eq:supply}

Hãy nhìn cái còn lại: $r$, không phải $r^2$. Tế bào lớn có nhiều da hơn, nhưng mỗi mảng da của nó được nuôi chậm hơn. Một tế bào rộng gấp đôi nhận gấp đôi thức ăn, mà nó cần gấp tám lần. @fig:supply-need vẽ cả hai.

::: figure fig:supply-need {fig=c1-02-supply-need width=0.8 alt="Hai đường cong theo bán kính của tế bào. Cung là một đường thẳng từ gốc. Cầu bắt đầu thấp hơn nó rồi cong lên ngày càng dốc. Chúng cắt nhau tại một bán kính, được đánh dấu là tế bào được nuôi lớn nhất. Về bên trái, vùng giữa chúng ghi là đủ, về bên phải ghi là đói."}
Cung và cầu của một tế bào hình cầu, khi bán kính lớn lên. Bên trái điểm cắt thì có thức ăn dư. Bên phải điểm cắt thì tế bào dùng nhiều hơn lượng nó nhận.
:::

::: theorem thm:largest-fed-cell (Tế bào lớn nhất mà khuếch tán có thể nuôi)
Trong mô hình @mod:fed-cell, cung $4\pi Drc$ đủ cho cầu $\frac{4}{3}\pi r^3m$ đúng khi
$$ r \le \sqrt{\frac{3Dc}{m}}. $$
:::

::: proof
Cung đủ cho cầu khi $\frac{4}{3}\pi r^3 m \le 4\pi Drc$. Chia cả hai vế cho $4\pi r$, một số dương: $r^2m/3 \le Dc$. Nhân với 3 và chia cho $m$: $r^2 \le 3Dc/m$. Lấy căn bậc hai.
:::

## Thử với oxygen

Đừng tin định lí một cách vô điều kiện. Hãy đưa các con số cho một tế bào thật vào và xem nó nói gì.

::: example ex:oxygen-limit (Oxygen cho một tế bào ung thư)
Các tế bào từ một khối ung thư ruột người, nuôi trong phòng thí nghiệm, là những hình cầu bán kính khoảng \qty{7}{\micro m}. Từ mức dùng oxygen đo được, mỗi mét khối của chúng dùng khoảng $m = \qty{0.037}{mol/(m^3 s)}$ [@grimes2014]. Nước tiếp xúc với không khí chứa $c = \qty{0.23}{mol/m^3}$ oxygen, chất này di chuyển với $D = \qty{2.0e-9}{m^2/s}$ [@kihara2014]. Tế bào được nuôi lớn nhất có bán kính
$$ r = \sqrt{\frac{3Dc}{m}} = \qty{1.9e-4}{m}. $$
Đó là \qty{0.19}{mm}, khoảng 27 lần bán kính của tế bào thật.
:::

Bạn có ngờ không? Tế bào có thể rộng gấp 27 lần trước khi oxygen trong nước quanh nó trở nên quá ít. Vậy thiếu oxygen không phải là cái giữ tế bào này ở \qty{14}{\micro m}. Hãy nhớ điều đó: @sec:the-limits-of-the-rule sẽ quay lại với nó.

Một cục gồm những tế bào như vậy thì có chạm giới hạn. Chính các nhà nghiên cứu đó nuôi các tế bào thành những khối cầu mô và xem oxygen tới đâu, như trong @fig:spheroid. Một khối cầu bán kính tới \qty{233}{\micro m} có oxygen tới tận tâm, với độ bất định 22. Các khối cầu lớn hơn có một lõi chết [@grimes2014]. Mô hình của ta cho 190. Hai con số không trả lời cùng một câu hỏi: ta hỏi bao nhiêu tới được da, còn họ hỏi oxygen đi sâu vào mô đến đâu. Nhưng cả hai đến từ cùng một cuộc so kè, và cả hai đều nói khoảng \qty{0.2}{mm}.

::: figure fig:spheroid {fig=c1-02-spheroid width=0.8 alt="Hai khối cầu tế bào, cắt qua giữa, với một thước 200 micrômét. Khối cầu nhỏ hơn, bán kính 200 micrômét, sống tới tận tâm. Khối lớn hơn, bán kính 400 micrômét, có một viền sống và một lõi chết với hoa văn khác."}
Các khối cầu tế bào ung thư, cắt đôi. Vượt quá bán kính khoảng \qty{233}{\micro m}, oxygen bị dùng hết trước khi tới giữa. Vẽ từ các con số trong bài báo; từng tế bào riêng không được vẽ.
:::

Đó là một lí do vì sao một cơ thể gồm nhiều tế bào không thể sống chỉ bằng khuếch tán. Trong cơ thể bạn, máu mang oxygen tới gần hầu như mỗi tế bào, nên phần cuối của con đường ngắn.

## Khi thức ăn hiếm

Oxygen trong không khí và nước thì dồi dào. Nhiều loại thức ăn thì không. Giới hạn thay đổi thế nào khi thức ăn hiếm?

::: example ex:rare-food (Thức ăn hiếm hơn một nghìn lần)
Vẫn giữ tế bào đó, với $D = \qty{2.0e-9}{m^2/s}$ và $m = \qty{0.037}{mol/(m^3 s)}$. Cho thức ăn hiếm hơn oxygen một nghìn lần, $c = \qty{2.3e-4}{mol/m^3}$. Khi đó
$$ r = \sqrt{\frac{3Dc}{m}} = \qty{6.1e-6}{m}. $$
Giới hạn là \qty{6.1}{\micro m}, nhỏ hơn một chút so với bán kính thật \qty{7}{\micro m}. Tế bào này bây giờ sẽ là quá lớn.
:::

Thức ăn ít đi một nghìn lần chỉ cho một giới hạn nhỏ hơn $\sqrt{1000} \approx 32$ lần. Dù vậy, 32 lần là bước từ một chấm mà bạn thấy được tới một tế bào bình thường. Đây là lí do vì sao kích thước quan trọng nhất với các tế bào sống tự do trong nước nghèo, như nhiều vi khuẩn. Những tế bào nhỏ được nuôi ở nơi mà những tế bào lớn chết đói.

::: check chk:double-need
Một tế bào tăng gấp đôi mức dùng thức ăn, mọi thứ khác giữ nguyên. Bán kính lớn nhất thay đổi theo hệ số nào?
:::

::: check chk:supply-r
Trong @eq:supply, cung tăng theo $r$ chứ không theo $r^2$, dù da tăng theo $r^2$. Vì sao?
:::

::: check chk:stir
Bạn khuấy nước quanh một tế bào. Giả thiết nào của @mod:fed-cell bị phá vỡ, và giới hạn trở nên lớn hơn hay nhỏ hơn?
:::
