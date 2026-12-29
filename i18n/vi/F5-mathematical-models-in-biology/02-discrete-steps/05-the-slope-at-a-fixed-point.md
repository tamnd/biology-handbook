---
title: Độ dốc tại điểm bất động
source: content/F5-mathematical-models-in-biology/02-discrete-steps/05-the-slope-at-a-fixed-point.md
source_hash: "5a2d7951"
translator: agent:f5-ch02
reviewed_by: ""
---

Một đợt sương giá muộn giết 50 trong 1 000 cây. Chuyện gì xảy ra với khoảng lệch này trong những năm sau? Hãy chạy quy tắc cho ba loài cây, và chỉ ghi khoảng cách tới 1 000. Dấu trừ nghĩa là thiếu cây.

| Năm | $\lambda = 1.5$ | $\lambda = 2.6$ | $\lambda = 3.3$ |
| --- | --- | --- | --- |
| 0 | $-50$ | $-50$ | $-50$ |
| 1 | $-26.2$ | $+26.0$ | $+59.2$ |
| 2 | $-13.5$ | $-16.7$ | $-85.1$ |
| 3 | $-6.8$ | $+9.6$ | $+94.0$ |

Ở cột đầu, khoảng lệch giảm còn khoảng một nửa mỗi năm. Ở cột thứ hai nó đổi phía và co lại còn khoảng sáu phần mười. Ở cột thứ ba nó đổi phía và lớn lên. Vậy mỗi năm quy tắc nhân khoảng lệch với gần như cùng một số. Đó là số nào?

## Đường cong gần chỗ cắt

Ở gần chỗ cắt, một đường cong trơn trông giống một đường thẳng. Độ dốc của đường thẳng ấy là đạo hàm.

::: remark rem:f5-02-derivative (Những gì bạn cần về đạo hàm)
Đạo hàm $f'(x)$ là độ dốc (hệ số góc của tiếp tuyến) của đồ thị $f$ tại $x$. Nếu bạn rời $x$ một đoạn nhỏ $h$ thì $f$ thay đổi khoảng $f'(x)\, h$. Nói cho chính xác: thương $\frac{f(x+h) - f(x)}{h}$ đến gần $f'(x)$ bao nhiêu tuỳ ý khi $h$ đủ nhỏ. Đạo hàm của $cx$ là $c$. Đạo hàm của $c x^2$ là $2 c x$.
:::

Bây giờ gọi $x^*$ là một điểm bất động và cho điểm xuất phát lệch đi $h$. Sau một bước trạng thái là $f(x^* + h)$. Nó vào khoảng $f(x^*) + f'(x^*)\, h$, và $f(x^*) = x^*$. Vậy con số nhân với khoảng lệch là độ dốc của đường cong tại điểm bất động.

Hãy tìm nó cho bãi cỏ.

::: derivation der:f5-02-slope-at-k (Độ dốc của quy tắc đông đúc) {lean="none: two derivatives of a polynomial, done in full in the text"}
Nhân quy tắc của @eq:f5-02-crowding ra, rồi lấy đạo hàm từng số hạng:
$$ f(N) = \lambda N - \frac{(\lambda - 1)}{K} N^2, \qquad f'(N) = \lambda - \frac{2(\lambda - 1)}{K} N. $$
Ở bãi cỏ trống, $N = 0$, độ dốc là $f'(0) = \lambda$. Ở bãi cỏ đầy, $N = K$, hai chữ $K$ triệt tiêu, và $f'(K) = \lambda - 2(\lambda - 1) = 2 - \lambda$.
:::

Hãy so sánh với bảng. Với $\lambda = 1.5$ độ dốc là $0.5$: khoảng lệch còn một nửa. Với $\lambda = 2.6$ nó là $-0.6$: sang phía kia, sáu phần mười. Với $\lambda = 3.3$ nó là $-1.3$: sang phía kia, và lớn hơn. Cột đầu có các thương 0,525, 0,513 và 0,507, càng gần 0,5 khi khoảng lệch co lại.

Điều quyết định hút hay đẩy là độ lớn của độ dốc khi bỏ dấu, viết là $\lvert f'(x^*) \rvert$. @fig:f5-02-four-slopes đặt các trường hợp cạnh nhau.

::: figure fig:f5-02-four-slopes {fig=f5-02-four-slopes width=1 alt="Bốn đồ thị nhỏ có đường chéo đứt nét và một đường thẳng đi qua một điểm bất động ở giữa. Phần a, độ dốc 0,5: bậc thang đi lên tới một vòng tròn đặc. Phần b, độ dốc 1,5: bậc thang rời xa một vòng tròn rỗng. Phần c, độ dốc âm 0,6: đường xoắn ốc khép vào một vòng tròn đặc. Phần d, độ dốc âm 1,3: đường xoắn ốc mở ra từ một vòng tròn rỗng."}
Quy tắc ở gần một điểm bất động, vẽ thành đường thẳng. (a) và (c): độ lớn của độ dốc nhỏ hơn 1. (b) và (d): nó lớn hơn 1. Độ dốc lớn hơn không cho bậc thang, độ dốc nhỏ hơn không cho đường xoắn ốc.
:::

## Quy tắc của độ dốc

::: proposition prop:f5-02-stable-fixed-point (Điểm bất động có độ dốc nhỏ thì hút)
Cho $x^*$ là một điểm bất động của ánh xạ $f$, và cho $f$ có đạo hàm tại $x^*$ với $\lvert f'(x^*) \rvert < 1$. Khi đó mọi điểm xuất phát $x_0$ đủ gần $x^*$ đều cho một dãy $x_{t+1} = f(x_t)$ đi tới $x^*$.
:::

::: proof
Chọn một số $m$ với $\lvert f'(x^*) \rvert < m < 1$. Nếu độ lớn là 0,6, bạn có thể lấy $m = 0.7$.

*Một bước.* Thương $\frac{f(x) - f(x^*)}{x - x^*}$ đến gần $f'(x^*)$ bao nhiêu tuỳ ý khi $x$ ở gần $x^*$. Vậy có một khoảng cách $\delta$ sao cho độ lớn của thương không quá $m$ với mọi $x \neq x^*$ gần $x^*$ hơn $\delta$. Nhân với $\lvert x - x^* \rvert$, và dùng $f(x^*) = x^*$:
$$ \lvert f(x) - x^* \rvert \le m\, \lvert x - x^* \rvert. $$

*Nhiều bước.* Bắt đầu từ $x_0$ gần $x^*$ hơn $\delta$. Bước này làm khoảng cách nhỏ đi, vì $m < 1$. Vậy $x_1$ cũng gần hơn $\delta$, và điều đó đúng cho mọi bước về sau. Sau $t$ bước
$$ \lvert x_t - x^* \rvert \le m^t\, \lvert x_0 - x^* \rvert. $$
Các luỹ thừa của một số không âm nhỏ hơn 1 đi tới không. Vậy khoảng cách đi tới không, và $x_t$ đi tới $x^*$.
:::

Một điểm bất động như thế gọi là ổn định. Khi độ lớn của độ dốc lớn hơn 1, cùng lập luận ấy chạy theo chiều ngược lại: ở gần điểm bất động, mỗi bước làm khoảng cách lớn hơn. Điểm bất động đó không ổn định. Khi độ lớn đúng bằng 1, độ dốc không phân định được.

"Đủ gần" không nói gần bao nhiêu, và mệnh đề không nói gì về một điểm xuất phát ở xa.

::: example ex:f5-02-stable-range (Với loài cây nào thì bãi cỏ đầy có sức hút?)
Độ dốc tại $K$ là $2 - \lambda$. Mệnh đề cần $-1 < 2 - \lambda < 1$. Phần bên phải cho $\lambda > 1$, và phần bên trái cho $\lambda < 3$. Vậy bãi cỏ đầy ổn định khi $1 < \lambda < 3$. Độ dốc tại 0 là $\lambda$, nên với mọi $\lambda$ lớn hơn 1 bãi cỏ trống không ổn định: vài hạt giống là đủ để rời khỏi nó. Kết quả không chứa $K$.
:::

Vậy tăng trưởng quá nhanh có thể làm chao đảo một quần thể mà tăng trưởng chậm hơn sẽ để yên. Sự đông đúc của năm nay được đáp lại sau một năm, tất cả cùng một lúc. Nếu sự đáp lại quá mạnh, nó vượt quá đích.

::: check chk:f5-02-stable-or-not
Quy tắc $N_{t+1} = 0.8 N_t + 30$ có điểm bất động 150. Độ dốc ở đó là bao nhiêu? Nó có ổn định không, và chuyến đi là bậc thang hay đường xoắn ốc?
:::

::: check chk:f5-02-gap-after-frost
Một loài cây với $\lambda = 2.2$ đang ở $K = 1000$. Một đợt sương giá giết 10 cây. Hãy dùng độ dốc để ước lượng khoảng lệch sau một năm và sau hai năm.
:::
