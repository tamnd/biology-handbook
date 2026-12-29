---
title: Vòng kín tự vẽ ra mình
source: content/F5-mathematical-models-in-biology/08-rhythms/04-a-loop-that-draws-itself.md
source_hash: "ca0b32e3"
translator: agent:f5-ch08
reviewed_by: ""
---

Hãy đẩy một đứa trẻ trên xích đu rồi buông tay. Xích đu đi tới đi lui, mỗi lần gần hơn một chút, vì không khí và dây lấy bớt đi. Trái tim thì không như vậy. Nó đập trước khi bạn chạy lên cầu thang, đập nhanh hơn khi bạn chạy, rồi trở về nhịp của mình và sức của mình.

Có gì đó trong tim chỉnh lại độ lớn của nhịp đập. Đàn ruồi tính ra ở mục trước cũng có tính chất ấy. Hãy bắt đầu mô hình với 100 con hoặc với 5 000 con, và sau vài vòng không ai phân biệt được hai lần chạy nữa, trừ giờ của đỉnh.

## Trạng thái đi vòng quanh

Muốn thấy điều đó, hãy vẽ trạng thái và bỏ thời gian ra. Hai con số mô tả trạng thái, nên nó là một điểm trong [[phase-plane|mặt phẳng pha]], và một lần chạy là đường đi của điểm ấy. Dao động lặp lại là một vòng kín. Câu hỏi là một đường đi bắt đầu ở cạnh cái vòng sẽ làm gì.

Hãy lấy quy tắc đơn sơ nhất có thể viết cho chuyện này. Hai con số ấn định điểm ấy: khoảng cách $A$ tới chính giữa, và góc $\theta$ (theta) mà nó đã quay tới. Góc tăng đều. Khoảng cách lớn lên theo quy tắc logistic mà bạn đã biết từ sự tăng trưởng của một quần thể:
$$ \frac{d\theta}{dt} = \omega, \qquad \frac{dA}{dt} = r A \left( 1 - \frac{A}{A_0} \right). $$ {#eq:f5-08-clock-rule}

Phương trình đầu nói rằng việc quay có một tốc độ. Phương trình sau nói rằng dao động nhỏ hơn $A_0$ thì lớn lên, và dao động lớn hơn nó thì co lại. Không con vật nào tuân theo quy tắc này từng chữ. Đây là mô hình của một tính chất, không phải của một cơ chế. Phần (a) của @fig:f5-08-limit-cycle có các đường đi của nó.

::: example ex:f5-08-back-to-size (Dao động trở lại nhanh đến đâu)
Một nhịp có chu kì một ngày, và $r = \qty{1.5}{d^{-1}}$ (các con số là bịa ra). Một sự quấy rầy làm nó còn một nửa độ lớn, tức là $A = 0.5 A_0$. Hãy đọc phần còn trống như ở một quần thể: lúc đó khoảng cách tăng với tốc độ $1.5 \times 0.5 = 0.75$ mỗi ngày. Ở gần độ lớn đầy đủ, mỗi vòng độ lệch khép lại theo thừa số $e^{-1.5} = 0.22$. Sau ba ngày, một độ lệch nhỏ còn $0.22 \times 0.22 \times 0.22 = 0.011$ của lúc đầu, khoảng một phần trăm.
:::

::: figure fig:f5-08-limit-cycle {fig=f5-08-limit-cycle width=1 alt="Hai mặt phẳng. Trong phần a, một đường đi bắt đầu gần một vòng tròn rỗng ở giữa và xoắn ra ngoài, một đường khác bắt đầu xa ở ngoài và xoắn vào trong, cả hai kết thúc trên một vòng kín nét đậm. Trong phần b, ba vòng kín nằm lồng nhau quanh một điểm, và không vòng nào dẫn sang vòng khác."}
(a) Một vòng cho mọi nơi xuất phát. Đường đi từ trong và từ ngoài kết thúc trên cùng một vòng nét đậm. Vòng tròn rỗng là một trạng thái đứng yên biết đẩy. (b) Mỗi nơi xuất phát một vòng. Một cú đẩy dời trạng thái sang vòng khác, và nó ở lại đó.
:::

::: definition def:f5-08-limit-cycle (Chu trình giới hạn) {lean="none: a term for a kind of path of a system; the statements about it are in Math 3.0"}
**Chu trình giới hạn** là một vòng kín của các trạng thái mà ở sát nó không có vòng kín nào khác. Nó ổn định nếu mọi đường đi bắt đầu đủ gần nó đều ngày càng tới gần nó.
:::

Khi chương này nói một nhịp là chu trình giới hạn, đó là chu trình ổn định. Chữ giới hạn được hiểu như trong toán học: các đường đi tới gần bao nhiêu tuỳ bạn muốn.

Phần (b) cho thấy những vòng thuộc loại kia. Ở đó mỗi nơi xuất phát có vòng riêng, và một cú đẩy để lại dấu vết mãi mãi. Chương 9, Hai loài, gặp chúng trong những phương trình lâu đời nhất về kẻ săn và con mồi.

## Ba dấu hiệu để tìm

Có thể phân biệt chu trình giới hạn ổn định với những dao động khác bằng những gì bạn đo được.

| Loại dao động | Độ lớn của nó | Sau một cú đẩy |
| --- | --- | --- |
| Chu trình giới hạn | của riêng nó, như nhau với mọi nơi xuất phát | trở về độ lớn cũ, có thể sớm hoặc muộn hơn trước |
| Mỗi nơi xuất phát một vòng | là độ lớn lúc bắt đầu | ở lại với độ lớn mới |
| Dao động tắt dần | mỗi vòng một nhỏ đi | lại tắt dần |
| Bị bên ngoài lái | do cái lái nó ấn định | quay về đúng bước với cái lái nó |

Giờ của đỉnh là chuyện khác. Một cú đẩy dọc theo vòng thì không được sửa lại, vì không điểm nào trên vòng hơn điểm nào. Nhờ thế mới chỉnh được đồng hồ: một cú đẩy đúng lúc dời cái kim, còn đồng hồ vẫn giữ cách chạy của nó.

Trạng thái ở giữa cũng vẫn còn. Trong @eq:f5-08-late-logistic nó là $N = K$, còn trong cái lồng nó là khoảng 2 050 con ruồi. Nó là một [[fixed-point|điểm bất động]], và khi độ trễ dài thì nó đẩy. Về lí thuyết, một quần thể có thể đứng yên ở đó. Một độ lệch nhỏ bất kì, thêm một quả trứng là đủ, sẽ đưa nó lên đường đi tới vòng kín.

Hãy thử ý này ở một mép. Cho độ trễ ngắn dần. Trong mô hình của đàn ruồi, vòng kín co lại quanh điểm giữa, tới 7,4 ngày thì mất hẳn, và điểm giữa hút. Vậy một nhịp có thể tắt vì một tham số thay đổi chút ít, dù không có gì hỏng. Và nó cũng có thể bắt đầu theo cách ấy.

Còn một hệ chỉ có một con số và không có độ trễ thì sao, chẳng hạn @eq:f5-08-late-logistic với $\tau = 0$? Trên một đường thẳng không có lối đi vòng: muốn quay lại, trạng thái phải đi qua cùng một điểm theo chiều ngược lại, mà quy tắc cho mỗi điểm chỉ một chiều. Một vòng kín cần con số thứ hai. Độ trễ đem lại điều đó, vì khi ấy trạng thái là cả một đoạn quá khứ vừa qua.

Các chứng minh nằm ở chỗ khác. Math 3.0, Tập N4, có định lí Poincaré và Bendixson. Nó nói khi nào một đường đi bị giữ trong một phần của mặt phẳng, nơi không có điểm bất động, phải chạy tới một vòng kín.

::: check chk:f5-08-which-loop
Một mẻ tế bào nuôi có nhịp trong ánh sáng của nó. Bạn cho nước lạnh vào trong chốc lát, và độ lớn của dao động tụt còn một phần ba. Bốn vòng sau nó có lại độ lớn cũ, nhưng các đỉnh đến muộn sáu giờ so với mẻ bên cạnh. Những dòng nào của bảng hợp với điều này, những dòng nào không?
:::

::: check chk:f5-08-one-number
Phương trình $\frac{dN}{dt} = f(N)$, với một con số $N$ và không có độ trễ, có thể có dao động lặp lại không? Hãy nêu lí do trong một câu.
:::
