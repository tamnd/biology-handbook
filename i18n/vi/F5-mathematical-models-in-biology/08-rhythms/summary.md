---
title: Tóm tắt
source: content/F5-mathematical-models-in-biology/08-rhythms/summary.md
source_hash: "721b9a98"
translator: agent:f5-ch08
reviewed_by: ""
---

@fig:f5-08-summary gói chương này trong bốn bức tranh.

::: figure fig:f5-08-summary {fig=f5-08-summary width=1 alt="Bốn ô nối nhau bằng mũi tên. Ô thứ nhất có một ô trạng thái với mũi tên đứt nét quay về trễ, mang dấu trừ. Ô thứ hai có một sóng quanh một đường đứt nét. Ô thứ ba có hai đường đi xoắn tới một vòng kín. Ô thứ tư có ba vòng tròn nối nhau thành vòng bằng mũi tên."}
Một cái phanh đến trễ làm trạng thái dao động. Nếu dao động có độ lớn của riêng nó, đường đi của nó là một vòng cho mọi nơi xuất phát ở gần. Trong tế bào, sự trễ được làm từ nhiều bước nhỏ.
:::

Độ trễ là thời gian cho đến khi một phản ứng có tác dụng (@def:f5-08-time-delay). Một sự sửa chữa đúng với quá khứ thì đi quá đà: cùng một bàn tay ở cùng một cái vòi tìm được chỗ đứng yên khi ống ngắn và dao động khi ống dài (@sec:a-shower-that-answers-late).

Trong tăng trưởng với cái phanh đến trễ, @eq:f5-08-late-logistic, cân bằng vẫn ở $K$, và tích $r\tau$ quyết định nó có giữ được không. Ở gần $K$, dao động có độ lớn không đổi cần $r\tau = \frac{\pi}{2}$ và có chu kì $4\tau$ (@prop:f5-08-quarter-turn, @sec:a-late-brake-on-growth).

Đàn ruồi của Nicholson có cùng thức ăn mỗi ngày, vậy mà số ruồi lên xuống cứ 38 ngày một lần. Con non cần hai tuần, nên đám đông của hôm nay được cảm thấy trễ. Một mô hình với độ trễ ấy cho 37,6 ngày, còn độ cao của các đỉnh và nhiều điều khác thì nó sai (@ev:f5-08-blowflies, @sec:blowflies-in-a-cage).

Chu trình giới hạn ổn định là một vòng mà các đường đi ở gần đều trở về (@def:f5-08-limit-cycle). Nó có độ lớn và chu kì của riêng nó. Sau một cú đẩy, độ lớn được sửa lại, còn giờ thì không (@sec:a-loop-that-draws-itself).

Ba protein ức chế xếp thành vòng là cái phanh tự hãm mình, trễ ba bước. Vòng dao động nếu phản ứng ở trạng thái nghỉ đủ dốc, $s > 2$, và chu kì của nó đo bằng tuổi thọ của các protein (@der:f5-08-ring, @sec:three-genes-in-a-ring).

KaiA, KaiB và KaiC với ATP giữ một nhịp khoảng một ngày trong ống. Dạng KaiC đến muộn trong vòng khiến KaiB giữ KaiA lại, và như thế làm dừng chỗ khởi đầu của vòng (@sec:a-clock-in-a-tube).

Từ nửa giờ trong phôi đến nhiều tuần trong lồng, chu kì là do chỗ chờ chậm trong vòng (@sec:rhythms-across-scales). Không cần nhịp từ bên ngoài, và một chu kì khớp tốt không cho thấy cơ chế là đúng (@sec:rhythms-wrong-ideas).

## Thuật ngữ mới

| Thuật ngữ | Mục |
| --- | --- |
| độ trễ | @sec:a-shower-that-answers-late |
| chu trình giới hạn | @sec:a-loop-that-draws-itself |

## Kí hiệu

| Kí hiệu | Nghĩa | Mục |
| --- | --- | --- |
| $\tau$ | độ trễ giữa một trạng thái và phản ứng với nó | @sec:a-shower-that-answers-late |
| $N$ | số ruồi hoặc số con vật khác | @sec:a-late-brake-on-growth |
| $t$ | thời gian từ lúc bắt đầu chạy mô hình | @sec:a-late-brake-on-growth |
| $r$ | tốc độ tăng trưởng trên mỗi cá thể khi còn nhiều chỗ | @sec:a-late-brake-on-growth |
| $K$ | số con vật mà ở đó tăng trưởng dừng lại | @sec:a-late-brake-on-growth |
| $x$ | độ lệch giữa một số và giá trị nghỉ của nó | @sec:a-late-brake-on-growth |
| $\omega$ | góc quay được trong một đơn vị thời gian | @sec:a-late-brake-on-growth |
| $A$ | độ lớn của một dao động | @sec:a-late-brake-on-growth |
| $P$ | số ruồi trưởng thành mới trên mỗi con ruồi mỗi ngày khi không chen chúc | @sec:blowflies-in-a-cage |
| $g$ | tốc độ mất đi | @sec:blowflies-in-a-cage |
| $\theta$ | góc trên một vòng kín | @sec:a-loop-that-draws-itself |
| $p$ | lượng protein ức chế tính bằng lượng làm dừng một nửa | @sec:three-genes-in-a-ring |
| $\alpha$ | tốc độ tạo ra tối đa của một protein ức chế, tính bằng lượng làm dừng một nửa trong một tuổi thọ | @sec:three-genes-in-a-ring |
| $n$ | độ dốc của sự dừng | @sec:three-genes-in-a-ring |
| $s$ | độ dốc của phản ứng ở trạng thái nghỉ | @sec:three-genes-in-a-ring |

## Nhớ lại

Ba câu cuối trở lại các chương trước.

::: check chk:f5-08-recall
1. Hai điều gì cùng nhau biến cân bằng thành dao động?
2. Độ trễ có dời con số đứng yên không?
3. Trong tăng trưởng với cái phanh đến trễ, điều gì quyết định giữa đứng yên và dao động?
4. Vì sao ở đó dao động có độ lớn không đổi dài bốn độ trễ?
5. Trong vòng của đàn ruồi, trứng cạn đi ở bước nào, và khi nào thì thấy được?
6. Chu trình giới hạn ổn định làm gì với một cú đẩy?
7. Vì sao vòng hai protein ức chế không tạo ra nhịp?
8. Thời gian nhân đôi của một quần thể tăng với $\qty{0.7}{yr^{-1}}$ là bao nhiêu? (Tập F1, chương Tăng trưởng.)
9. Điểm bất động là gì, và khi nào nó ổn định? (Chương 5, Đường pha và mặt phẳng pha.)
10. Điều gì làm một công tắc nhớ được? (Chương 7, Công tắc.)
:::
