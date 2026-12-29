---
title: Cái phanh đến trễ của tăng trưởng
source: content/F5-mathematical-models-in-biology/08-rhythms/02-a-late-brake-on-growth.md
source_hash: "ed296a5b"
translator: agent:f5-ch08
reviewed_by: ""
---

Dê đến một hòn đảo có cỏ tốt. Lúc đầu chúng sinh sôi. Khi dê đã đông, cỏ thấp dần, và con dê ăn ít hơn thì đẻ ít con hơn. Nhưng cỏ bị ăn hôm nay thì về sau mới thấy thiếu, khi lứa dê con của mùa sau không ra đời. Cái phanh có làm việc, và nó làm việc trễ.

Năm 1948 G. Evelyn Hutchinson viết điều này vào phương trình tăng trưởng có giới hạn [@hutchinson1948]. Chương 4, Giới hạn của tăng trưởng, có phương trình ấy: khi còn chỗ, mỗi cá thể thêm vào với tốc độ $r$, và tốc độ này giảm về không khi số cá thể $N$ đạt tới $K$.

## Thêm một chữ cái

Hãy vẽ nó bằng ô và mũi tên. Có một ô, $N$, và một dòng đi vào ô. Một mũi tên đứt nét có dấu trừ đi từ ô trở lại dòng ấy, vì đông đúc làm tăng trưởng chậm lại. Thay đổi của Hutchinson là một đoạn ống đặt trong mũi tên đứt nét đó. Đám đông làm chậm tăng trưởng bây giờ là đám đông của một khoảng thời gian $\tau$ trước, $N(t - \tau)$.

::: model mod:f5-08-late-logistic (Tăng trưởng với cái phanh đến trễ) {lean="none: a set of assumptions about a population, written as an equation"}
*Giả định.* Mọi con vật đều giống nhau. Mức tăng trên mỗi cá thể giảm theo đường thẳng với số con vật của một độ trễ trước. Độ trễ là như nhau cho mọi tác động, và bên ngoài không có gì thay đổi.

*Phương trình.*
$$ \frac{dN}{dt} = r N(t) \left( 1 - \frac{N(t - \tau)}{K} \right) $$ {#eq:f5-08-late-logistic}

*Mô hình hỏng ở đâu.* Một độ trễ duy nhất, sắc nét, đứng thay cho nhiều tác động chậm. Và nếu đám đông ngày trước lớn, phương trình để con vật biến mất với tốc độ bao nhiêu cũng được, dù trong một ngày chỉ có ít con có thể chết.
:::

Muốn chạy phương trình này, một con số ban đầu là chưa đủ. Bạn cần các con số của cả một độ trễ vừa qua, vì cái phanh lần lượt nhìn vào từng số ấy. Đó là cái giá của độ trễ.

Khi $\tau$ bằng không, đây lại là phương trình cũ. Các con số đứng yên cũng không đổi: ở $N = 0$ và ở $N = K$ không có gì tăng, độ trễ là bao nhiêu cũng vậy. Độ trễ không dời chỗ cân bằng. Nó quyết định cân bằng có giữ được hay không.

@fig:f5-08-late-brake cho thấy ba lần chạy từ một phần mười của $K$. Điều có ý nghĩa không phải là riêng độ trễ hay riêng tốc độ tăng, mà là cả hai cùng nhau, tích $r\tau$. Nó cho biết trong một độ trễ, quần thể còn nhiều chỗ sẽ tăng theo luỹ thừa bậc mấy của $e$.

::: figure fig:f5-08-late-brake {fig=f5-08-late-brake width=1 alt="Ba đường cong của một quần thể theo thời gian tính bằng độ trễ, đều đi từ một phần mười của K. Đường liền cho 0,3 leo tới K rồi ở lại. Đường đứt nét cho 1,0 vượt K, dao động vài lần rồi lắng lại. Đường chấm cho 1,8 cứ dao động mãi giữa 0,2 và 2,3 lần K."}
Tăng trưởng với cái phanh đến trễ, tính cho ba giá trị của $r\tau$. Trong suốt thời gian trước lúc bắt đầu, con số là một phần mười của $K$.
:::

Với $r\tau = 0.3$, khó phân biệt đường cong với đường cũ. Với 1,0, quần thể vượt $K$ 28 phần trăm rồi đứng yên sau vài lần dao động. Với 1,8 nó không hề đứng yên. Nó leo tới 2,3 lần $K$, rơi xuống một phần năm của $K$, và lặp lại y như thế cứ sau 4,2 độ trễ.

## Ở gần chỗ cân bằng

Sự thay đổi xảy ra ở đâu giữa 1,0 và 1,8? Bạn có thể tìm ra chính xác. Hãy nhìn một quần thể ở gần $K$, và theo dõi độ lệch.

::: derivation der:f5-08-gap (Quy tắc cho một độ lệch nhỏ) {lean="none: one product is dropped as small, which is a step of modelling and not of proof"}
Viết $N = K + x$, trong đó $x$ là độ lệch. Độ lệch của một độ trễ trước là $x(t - \tau)$, nên $N(t-\tau) = K + x(t - \tau)$. Thay cả hai vào @eq:f5-08-late-logistic. Dấu ngoặc trở thành
$$ 1 - \frac{K + x(t-\tau)}{K} = -\frac{x(t-\tau)}{K}. $$
Vế trái là $\frac{dN}{dt} = \frac{dx}{dt}$, vì $K$ không đổi. Vậy
$$ \frac{dx}{dt} = -r \left(K + x(t)\right) \frac{x(t-\tau)}{K} = -r\, x(t-\tau) - \frac{r\, x(t)\, x(t-\tau)}{K}. $$
Khi độ lệch bằng một phần trăm của $K$, số hạng cuối chỉ bằng một phần trăm số hạng đứng trước nó. Hãy bỏ nó đi:
$$ \frac{dx}{dt} = -r\, x(t - \tau). $$ {#eq:f5-08-small-gap}
:::

Đây chính là cái vòi sen. Tốc độ sửa chữa do độ lệch của một độ trễ trước ấn định. Khi đó độ lệch dương thì bây giờ con số giảm.

::: remark rem:f5-08-waves (Những gì bạn cần về sin và cos)
Hãy nghĩ tới một cái kim đi quanh vòng tròn. Ta đo góc sao cho một vòng đầy là $2\pi$, khoảng 6,28. Nếu kim quay $\omega$ trong mỗi đơn vị thời gian (chữ Hi Lạp omega), thì sau thời gian $t$ góc là $\omega t$, và một vòng đầy mất thời gian $2\pi/\omega$. Thời gian này là chu kì. Độ cao của đầu kim đi theo sin, còn vị trí từ trái sang phải đi theo cos. Hai cái là cùng một sóng, lệch nhau một phần tư vòng: $\cos(a - \frac{\pi}{2}) = \sin a$. Đạo hàm của $\cos \omega t$ là $-\omega \sin \omega t$.
:::

Bây giờ hãy nghĩ tới một dao động của $x$ không lớn lên cũng không tắt đi, một sóng thuần. Khi độ lệch đi qua không trên đường đi lên, nó thay đổi nhanh nhất. Theo phương trình, độ lệch của một độ trễ trước khi ấy phải ở chỗ thấp nhất. Từ chỗ thấp nhất đến số không là một phần tư vòng. Vậy độ trễ phải bằng một phần tư chu kì, như trong @fig:f5-08-quarter-turn.

::: figure fig:f5-08-quarter-turn {fig=f5-08-quarter-turn width=1 alt="Một sóng nét liền là độ lệch bây giờ, và một sóng đứt nét cùng dạng nằm lùi về bên phải một độ trễ. Ở một đường chấm, sóng nét liền cắt số không trên đường đi lên, còn sóng đứt nét ở đó đang ở chỗ thấp nhất."}
Một dao động tự nuôi mình. Ở đường chấm, con số đã vừa, nhưng cái phanh vẫn cảm thấy độ lệch của một độ trễ trước, ở chỗ thấp nhất của nó. Nên con số vẫn tăng tiếp. Cả sóng dài bốn độ trễ.
:::

::: proposition prop:f5-08-quarter-turn (Dao động có độ lớn không đổi) {lean="none: a calculus statement about a delay equation; the library has no equations with a delay at this level"}
Cho $r$ và $\tau$ lớn hơn không. Sóng $x(t) = A \cos \omega t$, với $A \neq 0$ và $\omega > 0$, thoả mãn $\frac{dx}{dt} = -r\, x(t - \tau)$ ở mọi thời điểm khi và chỉ khi $\omega = r$ và $r\tau$ là một trong các số $\frac{\pi}{2}, \frac{5\pi}{2}, \frac{9\pi}{2}$, v.v. Với số nhỏ nhất trong đó, chu kì là $4\tau$.
:::

::: proof
Vế trái là $-\omega A \sin \omega t$. Với vế phải, dùng công thức cos của một hiệu:
$$ -r A \cos(\omega t - \omega\tau) = -r A \left( \cos \omega\tau \, \cos \omega t + \sin \omega\tau \, \sin \omega t \right). $$
Hai vế phải bằng nhau ở mọi thời điểm. Ở $t = 0$, sin bằng 0 và cos bằng 1, nên còn lại $0 = \cos\omega\tau$. Một phần tư vòng sau đó, cos bằng 0 và sin bằng 1, nên còn lại $\omega = r \sin\omega\tau$. Nếu hai điều này đúng thì hai vế bằng nhau ở mọi thời điểm.

Cos bằng không ở các góc $\frac{\pi}{2}, \frac{3\pi}{2}, \frac{5\pi}{2}$, v.v. Ở đó sin lần lượt là $1, -1, 1$. Vì $\omega$ và $r$ lớn hơn không, chỉ còn lại các góc có sin bằng 1, và khi đó $\omega = r$. Vậy $r\tau = \omega\tau$ là một trong các số $\frac{\pi}{2}, \frac{5\pi}{2}, \frac{9\pi}{2}$, v.v. Với số đầu tiên, $\omega = \frac{\pi}{2\tau}$, và chu kì là $2\pi/\omega = 4\tau$.
:::

Chứng minh này tìm ra ranh giới và không nói gì về hai phía của nó. Độ lệch nhỏ tắt dần khi $r\tau$ nhỏ hơn $\frac{\pi}{2}$, khoảng 1,57, và lớn lên khi nó lớn hơn: điều này cần nhiều công hơn, và đã được chứng minh [@bianca2014]. Các lần chạy cho kết quả hợp với nó: ở 1,4 dao động tắt, ở 1,6 nó còn mãi.

::: example ex:f5-08-goats (Dê với cái phanh đến trễ)
Khi còn chỗ, dê trên một hòn đảo tăng với $r = \qty{0.7}{yr^{-1}}$. Cái phanh trễ $\tau = \qty{1.5}{yr}$. (Các con số là bịa ra.) Khi đó
$$ r \tau = \qty{0.7}{yr^{-1}} \times \qty{1.5}{yr} = 1.05. $$
Số này nhỏ hơn 1,57, nên đàn dê vượt $K$ rồi đứng yên. Với cái phanh trễ $\qty{2.5}{yr}$, tích là $0.7 \times 2.5 = 1.75$, và đàn dê dao động mãi, mỗi vòng dài hơn $4 \times 2.5 = 10$ năm một chút.
:::

Hãy thử phát biểu này ở các mép. Không có độ trễ thì tích bằng không, và $r$ lớn đến đâu cũng không cho dao động. Tăng trưởng chậm thì cùng độ trễ ấy không gây hại, vì trong một độ trễ chẳng có mấy điều xảy ra. Công thức của rắc rối là tăng thật nhiều trước khi cảm thấy cái phanh.

Ở phía trên ranh giới, độ lệch nhỏ không lớn lên mãi. Số hạng mà ta đã bỏ quay trở lại, và cái phanh không bao giờ lấy đi được nhiều con vật hơn số đang có. Nên dao động đạt tới một độ lớn cố định. @sec:a-loop-that-draws-itself đặt tên cho loại dao động này.

::: check chk:f5-08-island-period
Một quần thể chuột đồng có $r\tau$ lớn hơn 1,57 một chút, và số chuột có một đỉnh cứ 3 năm một lần. Độ trễ khoảng bao lâu? Bạn muốn loại trừ nguyên nhân nào khác của dao động 3 năm?
:::

::: check chk:f5-08-same-balance
Hai hòn đảo có cùng $K$ và cùng $r$. Trên một đảo cái phanh đến trễ. Hai đảo chắc chắn khác nhau ở điều nào sau đây: con số đứng yên, tốc độ tăng lúc đầu từ vài con, hay cách đi tới $K$?
:::
