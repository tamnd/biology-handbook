---
title: Xung chạy nhanh cỡ nào
source: content/F5-mathematical-models-in-biology/11-the-spike/06-how-fast-the-spike-runs.md
source_hash: "9a0bdaef"
translator: agent:f5-ch11
reviewed_by: ""
---

Chạm vào một con mực thì cả lớp áo co lại cùng một lúc. Muốn vậy, thông điệp phải chạy dọc con vật trong vài mili giây. Xung phải di chuyển.

Cho đến giờ có một dây dẫn chạy dọc bên trong, và màng có cùng một điện thế ở mọi nơi. Hãy rút dây ra. Bây giờ dòng điện có thể chạy *dọc theo* sợi trục, từ đoạn này sang đoạn kế tiếp.

## Một hàng các mảnh

Hãy cắt sợi trục trong tưởng tượng thành những vòng ngắn. Trong mỗi vòng, bốn phương trình đều đúng. Ở vòng đang phát xung, bên trong cao hơn vòng bên cạnh 90 mV. Dòng điện chạy sang vòng bên cạnh, đẩy nó qua ngưỡng, và nó lại đẩy vòng kế tiếp. Đó là một hàng quân domino biết tự đứng dậy.

Xung không chạy ngược lại, vì vòng phía sau nó có các cổng $h$ đóng và các cửa $n$ mở.

Gọi bán kính của sợi trục là $a$ và *điện trở suất* của nước muối bên trong là $\rho$. Con đường cho dòng điện dọc bên trong lớn theo diện tích mặt cắt ngang, $\pi a^2$. Lớp màng phải nạp điện lớn theo chu vi của nó, $2\pi a$.

::: derivation der:f5-11-cable (Các vòng bên cạnh thêm vào điều gì) {lean="none: a limit of short rings, from Ohm's law and the conservation of charge"}
*Bước 1.* Dòng điện dọc bên trong là độ giảm điện thế chia cho điện trở, và một vòng dài $\Delta x$ có điện trở $\rho\,\Delta x/(\pi a^2)$.

*Bước 2.* Một vòng nhận dòng từ bên trái và đưa dòng sang bên phải. Phần ở lại trong vòng là *hiệu* của hai độ dốc, tức là đạo hàm bậc hai:
$$ \frac{\pi a^2}{\rho}\,\frac{\partial^2 V}{\partial x^2}\,\Delta x. $$

*Bước 3.* Chia cho diện tích màng của vòng, $2\pi a\,\Delta x$. Đó là dòng mà các vòng bên cạnh cung cấp cho mỗi đơn vị diện tích. Nó thế chỗ cho điện cực:
$$ I_\mathrm{s} = \frac{a}{2\rho}\,\frac{\partial^2 V}{\partial x^2}. $$ {#eq:f5-11-cable}

*Bước 4.* Giả sử một xung chạy với tốc độ không đổi $\theta$ và giữ nguyên hình dạng. Một vòng ở xa hơn thấy đúng đường cong ấy muộn hơn, một khoảng thời gian $x/\theta$. Khi đó mỗi độ dốc theo không gian là độ dốc theo thời gian chia cho $\theta$, và đạo hàm bậc hai theo không gian là đạo hàm bậc hai theo thời gian chia cho $\theta^2$.
:::

Một hình dạng cứ chạy tới mà không thay đổi là một [[travelling-wave>|sóng chạy]]. Hãy đưa dòng cuối vào phương trình của điện thế:

::: law law:f5-11-running (Xung đang chạy) {evidence=lab:f5-11-run-the-squid lean="none: the equation of the voltage for a wave of constant shape"}
$$ \frac{a}{2\rho\,\theta^2}\,\frac{d^2V}{dt^2} = C\,\frac{dV}{dt} + g_\mathrm{Na}(V - E_\mathrm{Na}) + g_\mathrm{K}(V - E_\mathrm{K}) + g_\mathrm{L}(V - E_\mathrm{L}). $$ {#eq:f5-11-running}
:::

Nói bằng lời: *phần mà các vòng bên cạnh gửi đến hoặc nằm lại trên lớp màng, hoặc đi ra qua ba lối.*

## Tốc độ vừa khớp

Tốc độ $\theta$ chưa biết, nên phải đoán. Các tác giả gom những thứ chưa biết vào một con số,
$$ K = \frac{2\rho\,\theta^2 C}{a}, $$ {#eq:f5-11-k}
chọn một giá trị, rồi quay tay quay từ chân xung đi lên. Nếu $K$ quá nhỏ, điện thế chạy tuột xuống dưới. Nếu nó quá lớn, điện thế chạy tuột lên trên. Chỉ ở một giá trị thì đường cong mới đi lên, đi xuống rồi nằm yên ở mức nghỉ. Chúng tôi làm lại việc này bằng một chương trình.

| $K$, trên ms | Điện thế làm gì |
|---|---|
| 10,40 | đi lên một chút, rồi chạy xuống |
| 10,4395 | một xung 90,6 mV trở về mức nghỉ |
| 10,44 | gần thành một xung, rồi chạy lên |

Bằng tay, các tác giả đã tìm được 10,47 trên mili giây cho một dây thần kinh ở 18,5 °C [@hodgkin1952].

::: example ex:f5-11-speed (Tốc độ 18,8 mét trên giây)
Giải @eq:f5-11-k theo tốc độ:
$$ \theta = \sqrt{\frac{K\,a}{2\rho\,C}}. $$ {#eq:f5-11-speed}
Sợi trục ấy có $a = \qty{238}{\micro m}$ và $\rho = \qty{0.354}{\ohm.m}$, còn $C = \qty{0.01}{F/m^2}$. Với $K = \qty{10470}{s^{-1}}$, tốc độ là
$$ \sqrt{\frac{10470 \times 0.000238}{2 \times 0.354 \times 0.01}} = \sqrt{352} = 18.8 $$
mét trên giây. Xung trong sợi trục này đã được bấm giờ: 21,2 mét trên giây [@hodgkin1952].
:::

Không ai đưa một tốc độ nào vào con số này. Nó ra thấp hơn 11 %, và một dự đoán tốt trông như thế đấy.

## Dày thì nhanh, nhưng chưa đủ nhanh

Con số $K$ thuộc về màng và không phụ thuộc vào độ dày. Vậy @eq:f5-11-speed cho biết cách so sánh các dây thần kinh cùng loại: *tốc độ tăng theo căn bậc hai của độ dày.* Dày gấp bốn thì nhanh gấp hai. Đó là lời đáp cho câu hỏi thứ hai ở đầu chương.

::: example ex:f5-11-thick (Hai thiết kế cho một dây thần kinh nhanh)
Một tế bào thần kinh của thú có thể có sợi trục bán kính 0,5 µm. Với màng của mực, xung của nó sẽ chạy $18.8 \times \sqrt{0.5/238} = 0.86$ mét trên giây. Từ ngón chân lên đến lưng bạn sẽ mất hơn một giây.

Để đạt 100 mét trên giây, bán kính phải lớn hơn theo hệ số $(100/18.8)^2 = 28.3$, tức là một sợi trục dày 13 mm. Cách kia trong @eq:f5-11-speed là làm cho $C$ nhỏ, bằng một lớp mỡ dày quấn quanh sợi trục. Đó là [[myelin>|myelin]], và Tập N1 kể chuyện của nó.
:::

Hơi ấm làm bức tranh thay đổi. Các tốc độ $\alpha$ và $\beta$ tăng khoảng ba lần cho mỗi 10 °C. Ở 18,5 °C, chúng lớn gấp 3,8 lần so với ở 6,3 °C. Khi đó xung ngắn hơn và thấp hơn một chút: 97 mV chứ không phải 105 sau một cú đẩy 15 mV.

::: check chk:f5-11-no-return
Bạn đẩy một sợi trục ở giữa. Các xung chạy về phía nào? Hai xung bắt đầu ở hai đầu và gặp nhau ở giữa. Điều gì xảy ra?
:::
