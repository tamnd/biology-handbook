---
title: Từ môlan sang số bản
source: content/F1-biology-by-the-numbers/05-counting-molecules/04-from-molar-to-copies.md
source_hash: 8794fdaa
translator: agent:f1-ch05
reviewed_by: ""
---

Giờ hãy ghép ba công cụ lại. Bạn có cây cầu đếm phân tử, hệ thức $N = c \, V \, \const{N_A}$ của @eq:f1-05-count, và các thể tích tế bào của @sec:the-volumes-to-know. Đặt một nồng độ và một thể tích tế bào vào hệ thức, và ra một số đếm phân tử trong một tế bào. Số đếm này có một tên gọi, và nó là ý tưởng cốt lõi của chương.

::: definition def:f1-05-molecules-per-cell (Số phân tử mỗi tế bào)
**Số phân tử mỗi tế bào** của một chất là số đếm phân tử của nó trong một tế bào. Nó được tìm từ nồng độ $c$ của chất và thể tích $V$ của tế bào bằng $N = c \, V \, \const{N_A}$ (@eq:f1-05-count), và chạy theo chiều ngược lại bằng $c = N / (V \, \const{N_A})$. Một nồng độ là như nhau trong một thùng lớn và trong một tế bào, nhưng số phân tử mỗi tế bào phụ thuộc vào thể tích, nên chúng nhỏ trong một vi khuẩn và lớn hơn trong một tế bào lớn hơn.
:::

Hãy giải câu hỏi neo của chương. Một phân tử được giữ ở một nanômôlan trong một *E. coli*. Một nanômôlan là \qty{1e-9}{mol/L}, và tế bào vào khoảng một femtôlít. Đặt cả hai vào @eq:f1-05-count.

::: estimate est:f1-05-nanomolar (Một nanômôlan là bao nhiêu phân tử trong một vi khuẩn?)
Lấy một nồng độ $c = \qty{1}{nM}$ trong một tế bào có thể tích $V = \qty{1}{fL}$, thể tích của một *E. coli*. Số đếm phân tử là
$$ N = c \, V \, \const{N_A} = \qty{1}{nM} \times \qty{1}{fL} \times \const{N_A} \approx \qty{0.6}{}. $$
Vậy một nanômôlan là khoảng một phân tử trong một vi khuẩn: nhỉnh hơn nửa bản một chút, làm tròn thành một. Ở nồng độ này tế bào chứa đại khái một phân tử đơn lẻ, chứ không phải một biển phân tử mịn màng.
:::

Kết quả này đáng giữ làm một quy tắc. Một nanômôlan là khoảng một phân tử trong thể tích của một vi khuẩn, đúng đến một hệ số hai [@milo2015; @phillips2012]. Hãy học nó, và bạn có thể đọc bất kỳ nồng độ nào trong một *E. coli* thành một số đếm chỉ trong một cái liếc. Hệ số chính xác là khoảng 0,6 bản cho mỗi nanômôlan, nên quy tắc làm tròn hơi cao, nhưng một con số mốc chỉ hứa hẹn một hệ số hai và con số này nằm gọn trong đó. @fig:f1-05-molar-to-copies trải quy tắc ra thành một cái thang, với một nồng độ bên trái và một số đếm trong một *E. coli* bên phải.

::: figure fig:f1-05-molar-to-copies {fig=f1-05-molar-to-copies width=0.85 alt="Hai trục dọc cạnh nhau, cả hai theo lũy thừa của mười, nối bằng các đường ngang. Trục trái là nồng độ trong một Escherichia coli, đánh dấu ở một nanômôlan, một micrômôlan, một milimôlan và hai trăm milimôlan. Trục phải là số đếm phân tử trong tế bào, đánh dấu ở một, khoảng sáu trăm, khoảng sáu trăm nghìn, và khoảng một trăm triệu. Một đường ngang nối một nanômôlan với khoảng một bản, một đường khác nối một micrômôlan với khoảng sáu trăm, và một đường nữa nối hai trăm milimôlan với khoảng một trăm triệu. Một nhãn ghi nhân với sáu trăm triệu, thể tích của tế bào nhân số Avogadro. Cái thang cho thấy rằng trong một vi khuẩn một nồng độ và một số đếm là cùng một thông tin, đọc trên hai thang."}
Từ một nồng độ sang một số đếm trong một *E. coli*. Mỗi bậc bên trái là một nồng độ; bậc bên cạnh nó bên phải là số đếm trong một tế bào một femtôlít. Cả cái thang là một phép nhân, với thể tích của tế bào nhân số Avogadro, khoảng sáu trăm triệu. Một nanômôlan nằm cạnh một bản.
:::

Leo cái thang để thấy dải. Một protein giữ ở một micrômôlan, gấp một nghìn lần bậc nanômôlan, có số đếm gấp khoảng một nghìn lần.

::: estimate est:f1-05-micromolar (Một protein ở một micrômôlan trong *E. coli*)
Một protein giữ nhà nằm ở khoảng $c = \qty{1}{\micro M}$ trong một *E. coli* có thể tích $V = \qty{1}{fL}$. Số đếm là
$$ N = c \, V \, \const{N_A} = \qty{1}{\micro M} \times \qty{1}{fL} \times \const{N_A} \approx \qty{600}{}. $$
Vậy một protein ở micrômôlan hiện diện ở khoảng sáu trăm bản, mà quy tắc nanômôlan làm tròn thành khoảng một nghìn. Nhiều protein làm việc của một vi khuẩn nằm gần nồng độ này, nên vài trăm đến vài nghìn bản là một số đếm thường gặp cho một loài protein [@milo2013].
:::

Ở đầu kia là các ion và phân tử nhỏ, giữ ở các nồng độ milimôlan, gấp một triệu lần bậc nanômôlan. Kali, ion dương chính bên trong một tế bào, nằm gần hai trăm milimôlan.

::: estimate est:f1-05-ions (Các ion kali trong một vi khuẩn)
Kali được giữ ở khoảng $c = \qty{200}{mM}$ trong một *E. coli* đang sinh trưởng có thể tích $V = \qty{1}{fL}$ [@milo2015]. Số đếm là
$$ N = c \, V \, \const{N_A} = \qty{200}{mM} \times \qty{1}{fL} \times \const{N_A} \approx \qty{1e8}{}. $$
Vậy một vi khuẩn chứa khoảng một trăm triệu ion kali. Một phân tử nhỏ ở milimôlan là một đám đông, không phải một nhúm. Cùng một tế bào chứa một bản của một protein ở nanômôlan lại chứa một trăm triệu ion ở milimôlan.
:::

Cái thang chạy cả hai chiều, và chiều ngược lại cũng hữu ích như vậy. Một phân tử đơn lẻ trong một tế bào là một nồng độ. Chia một bản cho thể tích của một *E. coli* và cho số Avogadro, và bạn đến nồng độ nhỏ nhất mà một tế bào có thể chứa.

::: estimate est:f1-05-one-copy (Nồng độ của một phân tử đơn lẻ)
Một bản, $N = \qty{1}{}$, nằm trong một *E. coli* có thể tích $V = \qty{1}{fL}$. Theo @eq:f1-05-conc nồng độ là
$$ c = \frac{N}{V \, \const{N_A}} = \frac{\qty{1}{}}{\qty{1}{fL} \times \const{N_A}} \approx \qty{1.7}{nM}. $$
Vậy một phân tử đơn lẻ trong một vi khuẩn là một nồng độ khoảng một đến hai nanômôlan. Không có nồng độ nào trong tế bào ấy thấp hơn một phân tử, nên nanômôlan là sàn: dưới nó tế bào không chứa gì cả của chất đó.
:::

Giờ bốn số đếm treo trên cái thang, mỗi số từ cùng một phép nhân. Một phân tử ở một nanômôlan, vài trăm ở một micrômôlan, một trăm triệu ion ở vài trăm milimôlan, và một bản đơn lẻ làm sàn gần một nanômôlan. Điều này trả lời câu hỏi Dự đoán thứ nhất: một protein ở một nanômôlan trong một *E. coli* là khoảng một bản, không phải một nghìn và không phải một triệu. Mục sau hỏi một bản đơn lẻ ấy có nghĩa gì khi một nồng độ đo được chỉ là một trung bình.

::: check chk:f1-05-nanomolar-rule
Phát biểu quy tắc nanômôlan trong một câu. Dùng nó để nói, không cần máy tính, có khoảng bao nhiêu bản của một protein giữ ở \qty{10}{nM} trong một *E. coli*.
:::

::: check chk:f1-05-in-a-human-cell
Một protein nằm ở \qty{1}{nM} trong một tế bào người khoảng \qty{2000}{fL}, không phải trong một vi khuẩn. Đó là khoảng bao nhiêu bản? Vì sao câu trả lời không phải "khoảng một"?
:::

::: check chk:f1-05-floor
Vì sao một vi khuẩn không thể chứa một chất ở một nồng độ dưới khoảng một nanômôlan, trừ phi là không có gì cả? Dùng ý rằng số đếm phải là một số nguyên.
:::
