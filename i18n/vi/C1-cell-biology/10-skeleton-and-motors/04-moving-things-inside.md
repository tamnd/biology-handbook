---
title: Chở các thứ bên trong
source: content/C1-cell-biology/10-skeleton-and-motors/04-moving-things-inside.md
source_hash: 13bf9fcf
translator: agent:vi-2027-01
reviewed_by: ""
---

Một động cơ thì chậm. Với \qty{1}{\micro m/s} nó băng qua một tế bào thường mất hai mươi giây, trong khi một phân tử nhỏ băng qua nó bằng khuếch tán trong một phần nhỏ của một giây. Nhiên liệu không miễn phí, và một bước tốn ATP. Vậy sao tế bào vẫn giữ động cơ, khi khuếch tán nhanh hơn và chẳng tốn gì?

Câu trả lời là quãng đường. Một bước đi ngẫu nhiên và một bước đi có đích tăng theo quãng đường theo hai cách khác nhau, và sự khác nhau đó quyết định mọi thứ.

## Hai cách băng qua một quãng đường

Hãy nhớ lại định luật của [[Chapter 2>]]. Bằng khuếch tán một phân tử đi hết một quãng đường $L$ trong một thời gian tăng theo bình phương của $L$:
$$ t_{\text{diffuse}} = \frac{L^2}{2D}. $$
Một động cơ thì khác. Nó đi với một tốc độ đều $v$ theo một hướng, nên thời gian nó cần tăng cùng nhịp với $L$, chứ không phải với bình phương của nó:
$$ t_{\text{motor}} = \frac{L}{v}. $$
Trên một quãng đường ngắn thì bình phương nhỏ và khuếch tán thắng. Trên một quãng đường dài thì bình phương khổng lồ và động cơ thắng. Đâu đó giữa hai bên có một quãng đường mà chúng bằng nhau.

::: derivation der:motor-or-diffusion (Quãng đường mà một động cơ bắt đầu thắng)
Đặt hai thời gian bằng nhau:
$$ \frac{L}{v} = \frac{L^2}{2D}. $$
Chia cả hai vế cho $L$, vốn khác không, và nhân với $2D$:
$$ L = \frac{2D}{v}. $$ {#eq:crossover}
Dưới quãng đường này khuếch tán là cách nhanh hơn. Trên nó động cơ nhanh hơn, và xa trên nó thì động cơ là cách duy nhất tới được đích.
:::

Hãy thay các con số cho một protein, $D = \qty{10}{\micro m^2/s}$ và một động cơ ở $v = \qty{1}{\micro m/s}$. Khi đó
$$ L = \frac{2 \cdot 10}{1} = \qty{20}{\micro m}, $$
khoảng chiều rộng của một tế bào thường. Vậy bên trong một tế bào nhỏ, khuếch tán đã làm xong việc, và một động cơ sẽ không giúp gì cho một protein lỏng lẻo. Động cơ chỉ đáng với nhiên liệu của nó trên những quãng đường dài hơn, hoặc khi kiện hàng lớn tới mức $D$ của nó tí hon. Một túi nặng có $D$ nhỏ hơn nhiều so với một protein lỏng lẻo, nên với một túi thì quãng đường giao nhau ngắn và một động cơ đáng giá cả bên trong một tế bào nhỏ. @fig:c1-10-motor-or-diffusion đặt hai thời gian cạnh nhau.

::: figure fig:c1-10-motor-or-diffusion {fig=c1-10-motor-or-diffusion width=0.85 alt="Một biểu đồ với luỹ thừa của mười trên cả hai trục: quãng đường từ 1 micrômét tới 1 mét theo chiều ngang, và thời gian theo chiều dọc. Một đường khuếch tán lên hai bậc cho mỗi bậc đi ngang. Một đường động cơ lên một bậc cho mỗi bậc đi ngang. Hai đường cắt nhau ở 20 micrômét. Ở 1 mét đường khuếch tán đọc được khoảng 1 600 năm và đường động cơ khoảng 12 ngày. Một hình vẽ một tế bào thần kinh với một sợi trục dài nằm dọc trục quãng đường. Một mũi tên mỏng ngoằn ngoèo đánh dấu khuếch tán và một mũi tên dài trơn tru đánh dấu động cơ."}
Thời gian để chở một protein đi một quãng đường $L$, bằng khuếch tán và bằng một động cơ ở \qty{1}{\micro m/s}. Hai đường cắt nhau ở \qty{20}{\micro m}. Mũi tên ngoằn ngoèo là bước đi ngẫu nhiên của [[Chapter 2]], mũi tên trơn tru là động cơ. Hãy theo cả hai tới chiều dài của một tế bào thần kinh ở chân bạn.
:::

## Tế bào dài nhất trong cơ thể bạn

Các tế bào thần kinh làm bàn chân bạn cử động có thân của chúng ở phần lưng dưới, và một cánh tay duy nhất, *axon* (phần kéo dài của tế bào thần kinh), chạy suốt tới bàn chân. Một *axon* như vậy dài tới một mét [@maday2014]. Hầu hết mọi protein của nó được làm ra trong thân, ở đầu xa, vậy mà chúng cần suốt cả chiều dài và ở chóp. Ở đây khuếch tán không phải chậm. Nó vô vọng.

::: example ex:c1-10-axon (Một mét bằng lang thang, một mét bằng động cơ)
Một protein có $D = \qty{10}{\micro m^2/s}$, tức là \qty{1.0e-11}{m^2/s}, và *axon* có $L = \qty{1.0}{m}$. Bằng khuếch tán,
$$ t = \frac{L^2}{2D} = \qty{5.0e10}{s}, $$
tức là khoảng 1 600 năm. Bằng động cơ, ở $v = \qty{1.0e-6}{m/s}$,
$$ t = \frac{L}{v} = \qty{1.0e6}{s}, $$
tức là khoảng 12 ngày. Động cơ biến một việc băng qua bất khả thi thành một việc mà tế bào có thể chờ cho qua. Quãng đường giao nhau của @eq:crossover với protein này là \qty{20}{\micro m}, nên trên cả một mét động cơ thắng với một khoảng cách khổng lồ.
:::

Dọc theo *axon* hai động cơ chia việc theo chiều. *Kinesin* chở hàng mới ra từ thân về phía chóp, dọc theo các vi ống hướng đầu cộng của chúng theo chiều đó. *Dynein* chở các bộ phận đã mòn và các thông điệp về lại từ chóp tới thân [@maday2014]. *axon* là một con đường hai chiều, với *kinesin* ở làn đi ra và *dynein* ở làn trở về. Một loại thuốc tháo rời các vi ống cắt cả hai làn cùng lúc, và cái chóp, xa thân nhất, chết đói trước tiên.

::: principle prin:motors-for-distance (Động cơ dùng cho quãng đường, không phải cho tốc độ) {scope="eukaryotic cells"}
Một protein động cơ chậm hơn khuếch tán trên một quãng đường ngắn, và nó tốn nhiên liệu. Giá trị của nó là thời gian nó cần chỉ tăng cùng nhịp với quãng đường, trong khi thời gian của khuếch tán tăng theo bình phương của quãng đường. Vậy một tế bào dùng động cơ ở nơi con đường dài, hoặc nơi kiện hàng lớn tới mức nó hầu như không khuếch tán được chút nào. Trên một con đường ngắn, với một phân tử nhỏ, tế bào để khuếch tán làm việc miễn phí.
:::

::: figure fig:c1-10-cargo-walk {fig=c1-10-cargo-walk width=0.8 alt="Một tế bào rộng với các đường ray vi ống chạy từ một điểm gần nhân ra tới rìa. Trên một đường ray một động cơ kéo một túi tròn theo một đường thẳng trơn tru về phía rìa. Bên cạnh, một phân tử nhỏ tự do được vẽ với một con đường ngắn ngoằn ngoèo quay ngược lại chính nó và tiến được rất ít. Một vạch tỉ lệ đọc được 5 micrômét."}
Trong một tế bào rộng, một động cơ kéo một túi dọc theo một đường ray vi ống theo một đường thẳng, trong khi một phân tử nhỏ tự do lang thang. Với cái túi, vốn hầu như không khuếch tán, động cơ là cách duy nhất băng qua.
:::

Vậy bộ khung xương gồm các sợi cũng là một mạng lưới đường sá, và các động cơ là xe cộ của nó, như trong @fig:c1-10-cargo-walk. Tế bào đặt các đường ray vi ống từ trung tâm ra rìa, và gửi các túi đi ra trên *kinesin* và trở về trên *dynein*. Chính mẹo giúp chở một protein đi một mét xuống chân bạn cũng chở những túi màu giúp một con cá đổi sắc, và những mảnh mà một tế bào thần kinh cần để chuyển một tín hiệu. Chuyển động bên trong tế bào là công dụng thứ nhất của sợi và động cơ. Công dụng thứ hai là làm cả tế bào di chuyển, và đó là cuộc đuổi bắt.

::: check chk:c1-10-big-cargo
Một protein lỏng lẻo trong một tế bào rộng \qty{15}{\micro m} không cần một động cơ, nhưng một túi lớn trong cùng tế bào đó thì cần. Hãy dùng @eq:crossover để giải thích sự khác nhau. Cái túi có gì khác?
:::
