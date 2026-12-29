---
title: Mỗi lớp lấy phần của nó
source: content/F7-laboratory-methods/08-light-as-a-ruler/02-each-layer-takes-its-share.md
source_hash: "950771a7"
translator: agent:f7-ch08
reviewed_by: ""
---

Hãy lấy ba cái lọ dẹt đựng nước xanh, giống hệt nhau, và đặt chúng nối tiếp trong một chùm sáng đỏ. Lọ đầu tiên lấy một nửa ánh sáng. Lọ thứ hai lấy bao nhiêu?

Nhiều người nói: nửa còn lại, và thế là không còn gì cho lọ thứ ba. Nhưng lọ thứ hai chứa cùng thứ phẩm như lọ thứ nhất. Nó gặp ít ánh sáng hơn, và nó lấy một nửa của *thứ đi tới nó*. Vậy một phần tư ánh sáng ra khỏi lọ thứ hai, và một phần tám ra khỏi lọ thứ ba.

## Phần bằng nhau, không phải lượng bằng nhau

@fig:f7-08-stack-of-layers đi theo chùm sáng. Mỗi lớp nhân ánh sáng với cùng một số. Ở đây con số ấy là một nửa.

::: figure fig:f7-08-stack-of-layers {fig=f7-08-stack-of-layers width=1 alt="Ở trên, một chùm sáng vàng đi qua ba lớp xanh bằng nhau và hẹp đi một nửa trong mỗi lớp. Ở dưới bên trái, bốn cột cho thấy phần ánh sáng sau 0, 1, 2 và 3 lớp: 1, 0,5, 0,25 và 0,125. Ở dưới bên phải, bốn điểm trên một đường thẳng cho thấy số bậc mười đã mất: 0, 0,3, 0,6 và 0,9."}
Một chồng các lớp bằng nhau, mỗi lớp cho một nửa ánh sáng đi qua. Bề rộng của chùm sáng chỉ lượng ánh sáng. Các phần giảm theo một đường cong, còn logarit của chúng nằm trên một đường thẳng.
:::

Các bậc giữa những cột ngày càng nhỏ, dù mỗi lớp chứa cùng một lượng phẩm. Ta muốn một con số tăng thêm cùng một bậc với mỗi lớp. Nhân đi nhân lại là việc của luỹ thừa, nên công cụ là logarit. Bạn đã biết bước này từ pH, nơi một luỹ thừa của mười trở thành một con số bình thường (Tập F2, Acid và base).

::: definition def:f7-08-absorbance (Độ hấp thụ) {lean="none: a definition; its rule for a stack of layers is a proposition of its own"}
**Độ hấp thụ** của một mẫu là trừ logarit cơ số mười của phần ánh sáng $T$ đi qua được:
$$ A = -\log_{10} T. $$ {#eq:f7-08-absorbance}
Nó không có đơn vị.
:::

Nói bằng lời: độ hấp thụ đếm xem ánh sáng đã mất bao nhiêu lần thừa số mười. Khi một phần mười đi qua, $A = 1$. Khi một phần trăm đi qua, $A = 2$. Một nửa ứng với $A = 0.301$, vì $10^{-0.301} = 0.5$.

| Độ hấp thụ $A$ | 0 | 0,1 | 0,3 | 0,6 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Phần $T$ đi qua | 1 | 0,79 | 0,50 | 0,25 | 0,10 | 0,01 | 0,001 |

Với chồng lọ, các độ hấp thụ là 0,301, 0,602 và 0,903. Mỗi lọ thêm vào 0,301. Đó không phải chuyện tình cờ của con số một nửa.

::: proposition prop:f7-08-absorbances-add (Các độ hấp thụ cộng lại)
Giả sử lớp $i$ của một chồng cho đi qua phần $T_i > 0$ của ánh sáng tới nó, dù ánh sáng ấy nhiều hay ít. Giả sử không có ánh sáng nào bị tán xạ hay sinh ra trên đường đi. Với $A_i = -\log_{10} T_i$, một chồng $n$ lớp có độ hấp thụ $A_1 + A_2 + \dots + A_n$. Vậy quãng đường gấp đôi qua cùng một dung dịch cho độ hấp thụ gấp đôi.
:::

::: proof
Hãy cho lượng ánh sáng $I_0$ đi vào chồng. Sau lớp thứ nhất còn $I_0 T_1$. Lớp thứ hai cho phần $T_2$ của lượng này đi qua, nên sau nó còn $I_0 T_1 T_2$. Cứ thế cho đến lớp cuối cùng. Sau lớp ấy còn $I_0 T_1 T_2 \cdots T_n$, và phần đi qua cả chồng là
$$ T = T_1 T_2 \cdots T_n. $$
Mỗi $T_i$ lớn hơn 0, nên mỗi số đều có logarit. Logarit của một tích là tổng các logarit:
$$ -\log_{10} T = -\log_{10} T_1 - \log_{10} T_2 - \dots - \log_{10} T_n = A_1 + A_2 + \dots + A_n. $$
Với câu cuối cùng, hãy cắt quãng đường gấp đôi ở chính giữa. Hai nửa là hai lớp của cùng một dung dịch, dài bằng nhau. Chúng có cùng độ hấp thụ $A$, và cả chồng có $A + A = 2A$.
:::

Đây là toán học. Không chứng minh nào nói được cái ống trong tay bạn có theo đúng các giả định hay không, và Mục 3 nói về những ống không theo.

## Ba cái tên, ba phần việc

Định luật của chương này mang hai cái tên, còn câu chuyện của nó có ba người [@gerward2007].

*Pierre Bouguer* năm 1729 viết về ánh sáng đi qua các lớp của một vật trong. Bouguer thấy rằng các lớp bằng nhau lấy những *phần* bằng nhau, nên ánh sáng mỗi lần giảm theo cùng một thừa số. Bouguer vẽ đường cong ấy, và không đưa ra công thức ngắn nào.

*Johann Heinrich Lambert* đưa ra công thức năm 1760, bằng phép tính vi tích phân. Vậy quy luật về *độ dài quãng đường* thuộc về hai người này.

*August Beer* năm 1852 hỏi về *lượng chất màu*. Câu hỏi của Beer là một dung dịch đặc so với một dung dịch loãng thì ra sao.

::: experiment xp:f7-08-beer (Ánh sáng đỏ của Beer trong các muối màu)
Beer cho ánh sáng đỏ đi qua dung dịch các muối có màu trong nước, đựng trong những ống có độ dài biết trước. Beer đo phần ánh sáng đi qua được với các dung dịch đậm nhạt khác nhau. Phần ấy giữ nguyên chừng nào nồng độ nhân độ dài còn giữ nguyên: nửa nồng độ trong độ dài gấp đôi cho cùng một độ tối. Vậy từ một dung dịch loãng bạn có thể tính cho một dung dịch đặc [@beer1852; @gerward2007; @mayerhofer2020].
:::

Beer không viết ra công thức mang tên mình. Hai phần chỉ đứng chung trong một phương trình vào khoảng năm 1913 [@mayerhofer2020].

::: law law:f7-08-beer-lambert (Định luật Beer và Lambert) {evidence=xp:f7-08-beer lean="none: an empirical law; its rule for layers is a proposition of its own"}
**Định luật Beer và Lambert** nói rằng độ hấp thụ của một dung dịch tỉ lệ thuận với nồng độ $c$ của chất tan và với độ dài $\ell$ của quãng đường đi qua dung dịch:
$$ A = \varepsilon\, c\, \ell. $$ {#eq:f7-08-beer-lambert}
Nó đúng với ánh sáng một màu, với một dung dịch trong và không quá đặc, và với một chất không thay đổi khi bị pha loãng.
:::

Thừa số $\varepsilon$ (epsilon) là **hệ số hấp thụ mol**. Nó nói một mol trong một lít hấp thụ mạnh đến mức nào trên một xentimét. Nó thuộc về một chất *và* một màu ánh sáng: một chất màu lấy màu đỏ rất mạnh có thể gần như không lấy màu xanh lam.

## Trong ống có bao nhiêu protein?

Với mắt thường, protein trong suốt. Nhưng ánh sáng tử ngoại có sóng ngắn hơn ánh sáng tím, và một số vòng trong protein nhận nó ở bước sóng \qty{280}{nm}. Đó là vòng của tryptophan và, yếu hơn, của tyrosine. Một [[disulfide-bond>|liên kết disulfide]] góp thêm một chút. Nick Pace và các cộng sự gom 116 giá trị đo được của 80 protein và tìm ra phần góp của mỗi thứ [@pace1995]:

| Thứ hấp thụ ở 280 nm | Phần góp vào $\varepsilon$, tính bằng L/(mol cm) |
| --- | --- |
| một tryptophan | 5 500 |
| một tyrosine | 1 490 |
| một liên kết disulfide | 125 |

Vậy bạn có thể tính hệ số của một protein tinh sạch từ trình tự của nó.

::: example ex:f7-08-lysozyme (Từ một trình tự và một số đọc đến nồng độ)
Lysozyme từ lòng trắng trứng gà có 6 tryptophan, 3 tyrosine và 4 liên kết disulfide [@uniprotlysozymehen]. Một dung dịch trong của nó cho $A = 0.53$ ở 280 nm trong một cuvette \qty{1}{cm}. Số đọc này là số đặt ra.

*Bước 1. Hệ số.*
$$ 6 \times 5500 + 3 \times 1490 + 4 \times 125 = 37970. $$
Vậy $\varepsilon$ là 37 970 lít trên mol và xentimét.

*Bước 2. Nồng độ.* Giải @eq:f7-08-beer-lambert để tìm $c$. Độ hấp thụ được chia cho $\varepsilon$ và cho quãng đường:
$$ \frac{0.53}{37970 \times 1} = 1.4 \times 10^{-5}, $$
tính bằng mol trên lít. Đó là \qty{14}{\micro mol/L}.

*Bước 3. Tính ra gam.* Một mol lysozyme là \qty{14305}{g}, nên một lít chứa $1.4 \times 10^{-5} \times 14305 = 0.20$ gam.

*Bước 4. Có hợp lí không?* Phần đi qua là $T = 10^{-0.53} = 0.30$. Khoảng một phần ba ánh sáng đến nơi, và máy đo tốt được chừng ấy.
:::

Ta đã đo cái gì? Ánh sáng ở 280 nm, và không gì khác. Bước đi tới chữ "lysozyme" cần các giả định: protein tinh sạch, trong ống không có DNA, và hệ số là đúng.

::: check chk:f7-08-no-tryptophan
Một protein dài 100 amino acid không có tryptophan, có 1 tyrosine và không có liên kết disulfide. Dung dịch của nó cho $A = 0.07$ ở 280 nm, còn cùng khối lượng lysozyme trong mỗi lít cho $A = 1.3$. Có phải ống thứ nhất gần như rỗng không?
:::
