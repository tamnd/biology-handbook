---
title: Lời giải
source: content/F5-mathematical-models-in-biology/08-rhythms/solutions.md
source_hash: "fc268b1c"
translator: agent:f5-ch08
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f5-08-ready
1. Số ruồi đang tăng, ở thời điểm đó là 5 con mỗi ngày.
2. Ở $N = K$ nó bằng không. Trên $K$ nó nhỏ hơn không, nên con số giảm.
3. Một điểm là một trạng thái: hai con số ở một thời điểm. Một đường đi cho thấy trạng thái đi tiếp từ đó ra sao.
4. Độ dốc của đường cong. Với $n$ lớn hơn, lúc đầu nó phẳng rồi quặt đi trong một khoảng ngắn.
5. $-\sin t$ và $\cos t$.
:::

## Tự kiểm tra

::: answer chk:f5-08-strength-of-the-hand
Ở mỗi bước trong bốn bước đầu, tay cảm thấy $-8$ và cộng thêm 0,8. Các độ lệch là $-7.2$, $-6.4$, $-5.6$ và $-4.8$: nước đã ấm lên 3,2 độ. Trước khi tin đầu tiên tới, chỉ có ít thay đổi, nên chẳng có mấy để mà đi quá đà.
:::

::: answer chk:f5-08-find-the-pipe
Trạng thái là số ổ bánh được nướng. Ít quá thì làm thêm, nhiều quá thì làm bớt: một vòng điều hoà ngược âm tính. Độ trễ là hai ngày. Sau khi khách tăng, số bánh leo lên, leo tiếp thêm hai ngày dù đã đủ, và để thừa bánh. Rồi nó dao động quanh con số vừa.
:::

::: answer chk:f5-08-island-period
Một phần tư của 3 năm, khoảng chín tháng. Cần loại trừ một nguyên nhân từ bên ngoài hoặc từ loài khác, chẳng hạn một kẻ săn mà số lượng cũng dao động.
:::

::: answer chk:f5-08-same-balance
Chỉ ở cách chúng đi tới $K$. Con số đứng yên ở cả hai đảo là $K$. Từ vài con, cả hai tăng với tốc độ $r$, vì lúc ấy cái phanh yếu, trễ hay không cũng vậy.
:::

::: answer chk:f5-08-nobody-new
$gt = 0.161 \times 14 = 2.25$, và $e^{-2.25} = 0.105$. Trong 5 000 con ruồi còn lại khoảng 525 con.
:::

::: answer chk:f5-08-other-larvae
Cái phanh nằm ở ấu trùng: nhiều trứng nghĩa là mỗi con được ít thức ăn, và ít con lớn lên được. Nó vẫn đến trễ, vì đám trứng chen chúc mà ruồi hôm nay đẻ ra chỉ lộ ra khi vài con sống sót chui ra.
:::

::: answer chk:f5-08-which-loop
Chu trình giới hạn thì hợp: độ lớn trở lại còn giờ thì không. Nếu mỗi nơi xuất phát một vòng thì độ lớn nhỏ đã được giữ lại, còn dao động tắt dần thì đã không lớn lên. Một cái lái từ bên ngoài thì đã kéo các đỉnh về đúng bước.
:::

::: answer chk:f5-08-one-number
Không: muốn trở lại, $N$ phải đi qua một giá trị một lần theo chiều lên và một lần theo chiều xuống, mà $f(N)$ cho mỗi giá trị chỉ một chiều.
:::

::: answer chk:f5-08-count-the-brakes
Năm là số lẻ: cái phanh tự hãm mình, và có thể có nhịp. Bốn là số chẵn: cú đẩy có lợi cho chính mình, và vòng đứng yên ở một trong hai trạng thái, với các protein ức chế lần lượt cao và thấp.
:::

::: answer chk:f5-08-longer-life
Nó dài gấp đôi. Trong @eq:f5-08-ring tốc độ $g$ đứng trước mỗi dấu ngoặc, nên nó chỉ đặt đơn vị thời gian, và chu kì là một số tuổi thọ cố định.
:::

::: answer chk:f5-08-which-part-is-late
Điều hoà ngược: KaiC ở dạng S khiến KaiB giữ KaiA, thứ mà bước đầu tiên cần. Độ trễ: một phần của KaiC phải qua dạng T và dạng cả hai trước khi tới dạng S. Không có KaiB thì cái phanh biến mất, và tỉ lệ phosphate sẽ tăng rồi ở mức cao.
:::

::: answer chk:f5-08-no-fading
Mỗi đồng hồ chạy nhanh hoặc chậm hơn một chút, nên sau một thời gian có chiếc ở đỉnh trong khi chiếc khác ở đáy, và số trung bình phẳng. Việc trao đổi trộn các phần đang ở những giờ khác nhau, và nhờ thế các vòng trở lại cùng bước.
:::

::: answer chk:f5-08-fourth-scale
Đàn bò: khoảng tám năm nếu một vòng mất bốn độ trễ; cái phanh là giá thấp khi chợ đầy hàng; độ trễ là hai năm để con bê lớn. Muốn có chu kì hai năm, trạng thái phải lên rồi xuống trong vòng một độ trễ.
:::

::: answer chk:f5-08-recall
1. Một vòng điều hoà ngược âm tính đủ mạnh, và một độ trễ.
2. Không. Nó quyết định sự đứng yên có giữ được không.
3. Tích $r\tau$. Ranh giới là $\frac{\pi}{2}$, khoảng 1,57.
4. Con số thay đổi nhanh nhất khi độ lệch của một độ trễ trước ở chỗ thấp nhất, tức là trước đó một phần tư vòng.
5. Trong lúc đám đông còn ở trong lồng. Hai tuần sau mới thấy, khi không có con mới nào ra.
6. Nó trả lại cho dao động độ lớn cũ và để nguyên giờ đã bị dời.
7. Hai cái phanh nối nhau là một cú đẩy có lợi cho chính mình: một công tắc.
8. $\ln 2 / 0.7 = 0.99$, khoảng một năm.
9. Một trạng thái mà quy tắc để nguyên. Nó ổn định nếu mọi nơi xuất phát đủ gần đều trở về nó.
10. Một cú đẩy có lợi cho chính mình, đủ mạnh và đủ dốc để có hai trạng thái đứng yên. Nó ở lại trạng thái mà lần cuối nó được đặt vào.
:::

## Bài tập

::: solution exr:f5-08-two-steps-late
Trong ba bước đầu tay cảm thấy $-8$ và mỗi lần cộng thêm 4: $-4$, $0$, $+4$. Rồi nó cảm thấy $-4$ và cộng thêm 2: $+6$. Rồi nó cảm thấy 0: $+6$. Rồi nó cảm thấy $+4$, $+6$ và $+6$, và bớt đi 2, 3 và 3: $+4$, $+1$, $-2$.
:::

::: answer exr:f5-08-two-steps-late
$-4, 0, 4, 6, 6, 4, 1, -2$. Nó vượt 38 °C 6 độ. Số này nhỏ hơn 8 của lúc đầu, nên dao động không lớn lên.
:::

::: solution exr:f5-08-three-brakes
Voi: $0.06 \times 10 = 0.6$. Chuột đồng: $0.02 \times 60 = 1.2$. Mọt: $0.3 \times 7 = 2.1$. Chỉ số cuối lớn hơn 1,57. Chu kì là bốn độ trễ hoặc hơn, nên ít nhất 28 ngày.
:::

::: answer exr:f5-08-three-brakes
0,6, 1,2 và 2,1; chỉ có mọt, với chu kì 28 ngày hoặc hơn.
:::

::: solution exr:f5-08-one-more-crowd
$1020/680 = 1.5$ và $e^{-1.5} = 0.223$. Con trưởng thành mới: $3.28 \times 1020 \times 0.223 = 746$ mỗi ngày. Số chết: $0.161 \times 1020 = 164$ mỗi ngày.
:::

::: answer exr:f5-08-one-more-crowd
Khoảng 750 con ra và 164 con chết. Mỗi ngày số ruồi tăng khoảng 580 con.
:::

::: solution exr:f5-08-count-the-gaps
Đầu: $(144 - 26)/3 = 39.3$ ngày. Cuối: $(334 - 220)/3 = 38$ ngày. Một khoảng riêng lẻ 30 hay 48 ngày cho biết một vòng tản ra bao nhiêu. Trong trung bình của nhiều vòng, sự tản ra bù trừ nhau một phần, nên số trung bình được biết rõ hơn một khoảng riêng lẻ.
:::

::: answer exr:f5-08-count-the-gaps
39,3 và 38 ngày. Khoảng ngắn nhất và dài nhất mô tả một vòng, không phải số trung bình.
:::

::: solution exr:f5-08-name-the-swing
(a) Tắt dần: đẩy nó và xem độ lớn giảm sau mỗi vòng. (b) Bị bên ngoài lái: đặt hòn đá vào một phòng có độ ấm không đổi, và dao động dừng. (c) Chu trình giới hạn: quấy rầy nó theo những cách khác, và xem độ lớn và nhịp cũ có trở lại không.
:::

::: answer exr:f5-08-name-the-swing
(a) dao động tắt dần; (b) bị bên ngoài lái; (c) chu trình giới hạn.
:::

::: solution exr:f5-08-back-in-two-days
Sau hai ngày $e^{-3} = 0.0498$. Từ một nửa: $c = 1$ và $1/1.0498 = 0.953$. Từ gấp đôi: $c = -0.5$ và $1/(1 - 0.0249) = 1.026$. Với phần cuối $c = 9$, và chín phần mười cần $9 e^{-rt} = \frac{1}{9}$, nên $rt = \ln 81 = 4.39$.
:::

::: answer exr:f5-08-back-in-two-days
0,953 và 1,026 của độ lớn đầy đủ; 2,9 ngày.
:::

::: solution exr:f5-08-twice-the-liver
Với $N = N_\mathrm{m} u$, mỗi số hạng chứa một thừa số $N_\mathrm{m}$. Chia cho nó:
$$ \frac{du}{dt} = P\, u(t-\tau)\, e^{-u(t-\tau)} - g\, u(t). $$
Vậy lần chạy của $u$ là như nhau với mọi lượng gan. $N$ lớn hơn $N_\mathrm{m}$ lần, khi đứng yên cũng như ở mỗi đỉnh và mỗi đáy, còn chu kì không đổi. Nhiều gan hơn cho nhiều ruồi hơn và dao động lớn hơn.
:::

::: answer exr:f5-08-twice-the-liver
Con số đứng yên và dao động tăng gấp đôi, chu kì giữ nguyên. Trong mô hình này, thêm thức ăn không làm cái lồng yên đi.
:::

::: solution exr:f5-08-how-steep
Phân số $q/(1+q)$ nhỏ hơn 1 với mọi $q > 0$, nên $s < n$. Với $n = 2$ điều này cho $s < 2$, và dao động tắt. Ở ranh giới $n q = 2 (1 + q)$, nên $q = 2/(n-2)$. Với $n = 3$: $q = 2$, $p^* = 2^{1/3} = 1.26$, $\alpha = p^*(1+q) = 3.78$. Với $n = 4$: $q = 1$, $p^* = 1$, $\alpha = 2$.
:::

::: answer exr:f5-08-how-steep
$n = 3$: $q = 2$, $p^* = 1.26$, $\alpha = 3.78$. $n = 4$: $q = 1$, $p^* = 1$, $\alpha = 2$. Cái phanh dốc hơn thì cần tạo ra ít hơn.
:::

::: solution exr:f5-08-dying-flies
Cả đoạn: $\ln(948/146)/18 = 0.104$ mỗi ngày. Từ ngày 10, với 676 con: $\ln(676/146)/8 = 0.192$ mỗi ngày. Lúc đầu có thể vẫn còn vài con trưởng thành mới ra, và điều đó che bớt số chết. Về sau đàn ruồi trung bình già hơn, và con già có thể chết sớm hơn. Giá trị khớp nằm giữa hai số này.
:::

::: answer exr:f5-08-dying-flies
0,104 và 0,192 mỗi ngày, nằm hai bên 0,161.
:::

::: solution exr:f5-08-ring-in-minutes
Tuổi thọ trung bình là $10/0.693 = 14.4$ phút. Vòng quay hết 6,5 tuổi thọ, tức là $6.5 \times 14.4 = 94$ phút. Mô hình không có RNA thông tin, thứ phải tích lại rồi mất đi trước, và không có thời gian để protein được làm ra và gấp lại. Tăng $\alpha$ cũng làm vòng dài hơn.
:::

::: answer exr:f5-08-ring-in-minutes
14,4 phút; khoảng 90 phút; RNA thông tin, và việc làm ra protein.
:::

::: solution exr:f5-08-embryo-delay
$30/4 = 7.5$ và $30/2.7 = 11$ phút. Trong thời gian ấy gene được đọc, RNA thông tin được cắt nối và rời nhân, protein được làm ra, rồi trở vào nhân và tích lại ở đó. Trong lạnh, bước nào cũng chậm hơn, nên chu kì sẽ dài hơn. Cái ống thì giữ gần như cùng một chu kì.
:::

::: answer exr:f5-08-embryo-delay
Khoảng 8 đến 11 phút. Phôi mát hơn sẽ chạy chậm hơn, khác với cái ống.
:::

::: solution exr:f5-08-lake-test
Các mùa: không có mùa thì các đỉnh dừng lại hoặc mất giờ. Cái phanh đến trễ: các đỉnh vẫn tiếp tục. Kế hoạch: mười hai bể có rận nước và tảo, sáu bể chọn bằng rút thăm có ánh sáng và độ ấm không đổi, sáu bể kia theo như trong hồ. Mỗi tuần đếm rận nước và tảo, trong hai năm. Bị bác bỏ: không bể không đổi nào dao động, dù sáu bể kia có đủ hai đỉnh.
:::

::: answer exr:f5-08-lake-test
Các bể không đổi vẫn dao động nếu do cái phanh, và đứng yên nếu do mùa. Đối chứng: các bể theo như trong hồ.
:::

::: hint exr:f5-08-without-a-swing
Đạo hàm của $u e^{-u}$ là $(1 - u) e^{-u}$. Nó đổi dấu ở đâu?
:::

::: answer exr:f5-08-without-a-swing
$m e^{-mt} = r e^{-m(t - \tau)}$ cho $m = r e^{m\tau}$, rồi suy ra phần 1. Giá trị lớn nhất là $1/e = 0.368$, ở $u = 1$. Vậy có đường giảm không dao động khi $r\tau \le 0.368$: có với 0,3, không với 1,0.
:::

::: hint exr:f5-08-border-of-the-cage
Khi đứng yên $P e^{-N^*/N_\mathrm{m}} = g$ và $N^*/N_\mathrm{m} = \ln(P/g)$. Với phần 2, so các số hạng có $\cos \omega t$ với nhau và các số hạng có $\sin \omega t$ với nhau, như trong chứng minh của @prop:f5-08-quarter-turn. Với phần 3, dùng $\omega^2 = b^2 - g^2$.
:::

::: answer exr:f5-08-border-of-the-cage
$b = 0.161 \times 2.01 = 0.324$ và $\omega = 0.282$ mỗi ngày, $\cos \omega\tau = -0.496$, nên $\omega\tau = 2.09$ và $\tau = 7.4$ ngày, khoảng một nửa của 14. Khi $P/g < e^2 = 7.39$ thì $b < g$, và không góc nào có cos nhỏ hơn $-1$.
:::

::: hint exr:f5-08-longer-rings
Nếu protein thứ $k$ là $A \cos \omega t$, protein làm dừng nó là $A \cos(\omega t + \pi + \frac{\pi}{m})$. Cú đẩy của nó là $-g s$ lần biểu thức này. Phần nào của nó đi cùng nhịp với $\cos \omega t$?
:::

::: answer exr:f5-08-longer-rings
Sau $m$ bước bạn trở về cùng một protein, nên các góc phải cộng lại thành vòng trọn: $m\pi + \pi = (m+1)\pi$, và $m + 1$ là số chẵn. Độ lớn tăng với tốc độ $g (s \cos\frac{\pi}{m} - 1)$. Với $m = 3$: $s > 2$. Với $m = 5$: $s > 1.24$, nên vòng dài hơn cần cái phanh ít dốc hơn.
:::

::: hint exr:f5-08-run-it
Điền 0,1 vào 21 ô cho quá khứ từ $-1$ đến 0. Nếu các con số bùng lên, hãy xem cái phanh có đọc đúng hàng không.
:::

::: answer exr:f5-08-run-it
Đỉnh đầu tiên khoảng 1,29 ở 4,0 độ trễ; chu kì khoảng 4,35 độ trễ. Với bước nhỏ bằng một nửa bạn được 1,28 và 4,27, còn hình vẽ, với bước mịn, có 1,28 và 4,19. Hai chữ số đầu đứng vững.
:::
