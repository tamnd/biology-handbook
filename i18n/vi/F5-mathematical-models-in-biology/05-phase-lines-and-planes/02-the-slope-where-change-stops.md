---
title: Độ dốc nơi sự thay đổi dừng lại
source: content/F5-mathematical-models-in-biology/05-phase-lines-and-planes/02-the-slope-where-change-stops.md
source_hash: "218c759e"
translator: agent:f5-ch05
reviewed_by: ""
---

Một con diệc tới ao và bắt 40 trong số 800 con ốc. Ao có hồi phục không, và mất bao lâu? Đường pha trả lời câu thứ nhất: mũi tên ở 760 chỉ về 800. Với câu thứ hai bạn phải nhìn kĩ đường cong ở gần điểm bất động.

Hãy tính sự thay đổi cho vài con số gần 800. Ghi độ lệch $u = N - 800$ bên cạnh. Dấu trừ nghĩa là thiếu.

| Số ốc $N$ | Độ lệch $u$ | Thay đổi mỗi tháng | Thay đổi chia cho độ lệch |
| --- | --- | --- | --- |
| 760 | $-40$ | $+19.0$ | $-0.475$ |
| 780 | $-20$ | $+9.75$ | $-0.488$ |
| 820 | $+20$ | $-10.25$ | $-0.512$ |
| 840 | $+40$ | $-21.0$ | $-0.525$ |

Cột cuối gần như là cùng một con số ở mỗi hàng, và nó tiến gần $-0.5$ hơn khi độ lệch nhỏ đi. Vậy ở gần 800, sự thay đổi bằng khoảng $-0.5$ lần độ lệch.

Bạn đã biết một quy tắc như thế từ Chương 3, Tốc độ thay đổi: sự thay đổi là một phần cố định của những gì đang có. Đó là [[exponential-decay|suy giảm theo hàm mũ]]. Ở đây chính độ lệch suy giảm, không phải số ốc.

## Con số ấy là một độ dốc

Con số $-0.5$ từ đâu ra? Hãy nhìn đường cong trong @fig:f5-05-slope-test. Ở sát chỗ nó cắt số không, một đường cong trơn trông như một đường thẳng. Độ dốc của đường thẳng ấy là đạo hàm của đường cong.

::: remark rem:f5-05-derivative (Những gì bạn cần về đạo hàm)
Đạo hàm $f'(N)$ là độ dốc của đồ thị của $f$ tại $N$. Khi bạn dịch khỏi $N$ một khoảng nhỏ $u$, thì $f$ thay đổi khoảng $f'(N)\,u$. $u$ càng nhỏ thì sai số so với $u$ càng nhỏ. Đạo hàm của $c N$ là $c$, và đạo hàm của $c N^2$ là $2 c N$.
:::

::: figure fig:f5-05-slope-test {fig=f5-05-slope-test width=1 alt="Hai phần hình. Phần a: hình vòm của cái ao với một đoạn thẳng ngắn đặt lên nó ở 0, đi lên, bên cạnh một vòng tròn rỗng, và một đoạn ở 800, đi xuống, bên cạnh một vòng tròn đặc. Phần b: hai đường cong của độ lệch theo thời gian tính bằng tháng từ 0 tới 8. Một đường bắt đầu ở âm 40 và co dần về số không. Một đường bắt đầu ở 5 và lớn lên tới 37 trong bốn tháng."}
(a) Độ dốc của đường cong tốc độ tại hai điểm bất động của nó. (b) Điều xảy ra với một độ lệch nhỏ. Ở 800, độ lệch 40 con ốc co lại. Ở 0, độ lệch 5 con ốc lớn lên. Các đường trong (b) theo quy tắc đường thẳng.
:::

Hãy viết $f(N)$ cho tốc độ thay đổi, để $\frac{dN}{dt} = f(N)$, và gọi $N^*$ là một điểm bất động. Điều đó nghĩa là $f(N^*) = 0$. Cho trạng thái lệch đi một khoảng nhỏ $u$.

::: derivation der:f5-05-small-gap (Một độ lệch nhỏ làm gì) {lean="none: a calculation with the straight line that touches the curve; Mathematics 3.0, Volume N4, proves when the curve follows it"}
*Bước 1.* Trạng thái là $N = N^* + u$. Điểm bất động đứng yên, nên độ lệch thay đổi nhanh đúng bằng trạng thái: $\frac{du}{dt} = \frac{dN}{dt} = f(N^* + u)$.

*Bước 2.* Với một độ lệch nhỏ, $f(N^* + u)$ bằng khoảng $f(N^*) + f'(N^*)\,u$. Số hạng thứ nhất bằng không.

*Bước 3.* Viết $s$ cho độ dốc $f'(N^*)$. Khi ấy
$$ \frac{du}{dt} = s\,u, \qquad \text{so} \qquad u(t) = u_0\, e^{s t}, $$ {#eq:f5-05-gap}
trong đó $u_0$ là độ lệch lúc đầu.
:::

Nếu $s$ dưới không, độ lệch co lại và điểm ấy ổn định. Nếu $s$ trên không, độ lệch lớn lên và điểm ấy không ổn định. Nếu $s$ bằng không, đường thẳng không nói gì, và bạn phải nhìn các mũi tên ở hai bên.

Với cái ao, hãy nhân ra: $f(N) = r N - \frac{r}{K} N^2$. Đạo hàm là $f'(N) = r - \frac{2 r}{K} N$. Ở ao trống nó bằng $r$. Ở ao đầy nó bằng $r - 2 r = -r$. Vậy ao trống không ổn định và ao đầy ổn định, với mọi $r$ lớn hơn không.

::: example ex:f5-05-after-the-heron (Ao cần bao lâu)
Độ dốc ở 800 là $-0.5$ mỗi tháng. Sau khi con diệc tới, độ lệch là $-40$ con ốc. Sau hai tháng nó còn khoảng $-40 \times e^{-0.5 \times 2} = -14.7$, nên có khoảng 785 con ốc. Thời gian $1/0.5 = 2$ tháng là thang thời gian của sự trở về: cứ mỗi khoảng như thế độ lệch giảm còn khoảng 37 phần trăm.
:::

## Bước và tốc độ có hai phép thử khác nhau

Chương 2, Những bước rời rạc, có một phép thử trông giống phép thử này mà không phải là một. Hãy đặt chúng cạnh nhau.

| | Quy tắc theo bước, $N_{t+1} = f(N_t)$ | Quy tắc theo tốc độ, $dN/dt = f(N)$ |
| --- | --- | --- |
| Điểm bất động | $f(N^*) = N^*$ | $f(N^*) = 0$ |
| Ổn định khi | độ dốc nằm giữa $-1$ và $1$ | độ dốc nhỏ hơn $0$ |
| Có vượt quá đích được không? | có, khi độ dốc nhỏ hơn $0$ | không |

Quy tắc theo bước một năm sau mới trả lời, nên nó có thể nhảy qua đích. Quy tắc theo tốc độ lúc nào cũng nhìn: khi con số tới gần 800, sự thay đổi đã nhỏ rồi.

::: check chk:f5-05-slope-of-egrets
Hãy lấy lại đàn cò, $\frac{dN}{dt} = 30 - 0.2\,N$. Độ dốc của tốc độ là bao nhiêu? 150 có ổn định không, và trong bao lâu thì độ lệch 50 con giảm còn khoảng 18?
:::
