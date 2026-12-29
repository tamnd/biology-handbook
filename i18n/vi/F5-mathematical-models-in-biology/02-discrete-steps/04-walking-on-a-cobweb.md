---
title: Dạo trên mạng nhện
source: content/F5-mathematical-models-in-biology/02-discrete-steps/04-walking-on-a-cobweb.md
source_hash: "ae7e1801"
translator: agent:f5-ch02
reviewed_by: ""
---

Một con nhện vườn đi từ sợi tơ này sang sợi tơ khác, và cái mạng khép lại quanh một tâm. Bạn có thể đi trên đồ thị của một quy tắc theo cách ấy, với một cây bút chì và không cần máy tính, và thấy quần thể đi về đâu. @fig:f5-02-cobweb-attracts cho thấy một chuyến đi như vậy.

Hãy lấy đường cong của bãi cỏ với $\lambda = 1.5$. Trục ngang là số cây năm nay, trục đứng là số cây năm sau. Đường chéo chứa những điểm mà hai số bằng nhau.

::: definition def:f5-02-cobweb-diagram (Biểu đồ mạng nhện) {lean="none: a way of drawing, with no statement to prove"}
**Biểu đồ mạng nhện** là đồ thị của một quy tắc $N_{t+1} = f(N_t)$ cùng với đường chéo. Các bước của quần thể được vẽ trên đó thành một đường, đi lên hoặc xuống tới đường cong rồi đi ngang tới đường chéo.
:::

::: mechanism mech:f5-02-cobweb (Đi trên mạng nhện như thế nào)
1. Đánh dấu con số đầu tiên trên trục ngang, ở đây là 289. Đi thẳng lên tới đường cong. Độ cao của điểm đó là số cây của năm sau, 392.
2. Đi ngang tới đường chéo. Ở đó hai số bằng nhau, nên bạn đứng phía trên 392: năm sau đã trở thành năm nay.
3. Làm lại như thế: lên tới đường cong, ngang tới đường chéo. Bạn được 511, rồi 636.
4. Đi tiếp cho đến khi thấy chuyến đi dẫn tới đâu. Ở đây các bước nhỏ dần và kết thúc ở nơi đường cong cắt đường chéo.

::: figure fig:f5-02-cobweb-attracts {fig=f5-02-cobweb-attracts width=1 alt="Bốn bản của một đồ thị có một đường chéo và một đường cong cắt nó ở 1 000 cây. Phần a: một đường thẳng đứng ở 289 đi lên đường cong ở 392. Phần b: một đường ngang đi tiếp tới đường chéo. Phần c: bậc thang với thêm hai năm, tới 636. Phần d: bậc thang kết thúc bằng những bước nhỏ ở một vòng tròn đặc tại 1 000."}
Một mạng nhện trong bốn hình, với $\lambda = 1.5$. Đường đứt nét mảnh: năm sau bằng năm nay. Chuyến đi bắt đầu ở 289 cây. Trong (d) nó kết thúc ở vòng tròn đặc, một điểm bất động có sức hút.
:::
:::

## Nơi chuyến đi đứng yên

Đường cong gặp đường chéo ở hai chỗ, ở 0 và ở 1 000. Ở đó năm sau có cùng con số với năm nay.

::: definition def:f5-02-fixed-point (Điểm bất động) {lean="none: a definition that the proposition of the next section uses as a hypothesis"}
**Điểm bất động** của một quy tắc $N_{t+1} = f(N_t)$ là một số $N^*$ mà quy tắc biến thành chính nó: $f(N^*) = N^*$.
:::

Để tìm các điểm bất động của @eq:f5-02-crowding, hãy đặt cùng một số vào hai vế:
$$ N^* = N^* + (\lambda - 1)\, N^* \left(1 - \frac{N^*}{K}\right). $$
Bớt $N^*$ ở cả hai vế. Phần còn lại là số cây thêm vào, và nó phải bằng không. Một tích bằng không khi một thừa số của nó bằng không, và với $\lambda$ lớn hơn 1 thì thừa số đầu không bằng không. Vậy hoặc $N^* = 0$, bãi cỏ trống, hoặc $1 - N^*/K = 0$, cho $N^* = K$, bãi cỏ đầy. Không còn điểm nào khác.

Điểm bất động không phải là nơi không có gì xảy ra. Trên bãi cỏ đầy, cả 1 000 cây chết mỗi năm và 1 000 cây khác mọc lên. Chỉ có con số đứng yên. Và một quần thể không nhất thiết tới đó: chuyến đi từ 289 rời xa một điểm bất động và đi về phía điểm kia.

## Một cái mạng mở ra

Bây giờ hãy đổi một con số. Một loài cây khác, trên cùng bãi cỏ với $K = 1000$, có $\lambda = 3.3$. Đường cong lên dốc, có một đỉnh và đi xuống ở bên phải. Giờ thì sau một năm nhiều cây là một năm ít cây.

Hãy bắt đầu ở 950, gần điểm bất động. Bước đầu đi tới 1 059, vượt qua điểm bất động. Bước thứ hai đi tới 915, xa hơn cả lúc bắt đầu. Cái mạng mở ra, như @fig:f5-02-cobweb-repels cho thấy.

::: figure fig:f5-02-cobweb-repels {fig=f5-02-cobweb-repels width=1 alt="Bốn bản của một đồ thị có một đường chéo và một đường cong đi xuống cắt nó ở 1 000 cây. Phần a: một đường ở 950 đi lên đường cong ở 1 059. Phần b và c: một đường xoắn ốc mở ra. Phần d: chuyến đi chạy quanh một hình chữ nhật có các góc ở 688 và 1 182, với một vòng tròn rỗng ở giữa."}
Cùng bãi cỏ đó với $\lambda = 3.3$. Chuyến đi bắt đầu ở 950 cây, gần điểm bất động 1 000. Mỗi vòng đưa nó ra xa hơn, cho đến khi nó chạy trên một khung kín giữa 688 và 1 182 cây. Vòng tròn rỗng là một điểm bất động đẩy ra. Các trục bắt đầu ở 600.
:::

Điểm bất động vẫn còn đó: từ đúng 1 000 cây thì ra 1 000 cây. Nhưng 999 cây thì không ở lại gần nó. Cũng theo nghĩa ấy, một cây bút chì có thể đứng trên đầu nhọn của nó, và bạn không gặp cây bút chì nào làm thế.

::: check chk:f5-02-find-the-fixed-points
Quy tắc của một tập đoàn chim là $N_{t+1} = 0.8 N_t + 30$: cứ mười con thì tám con trở lại, và mỗi năm có 30 con từ nơi khác đến. Hãy tìm điểm bất động, và nói bằng lời cái gì cân bằng với cái gì ở đó.
:::
