---
title: Một đồng hồ nhanh và một đồng hồ chậm
source: content/F5-mathematical-models-in-biology/06-binding-and-enzymes/03-a-fast-and-a-slow-clock.md
source_hash: "49dfa5b4"
translator: agent:f5-ch06
reviewed_by: ""
---

Một hàng oải hương đứng dưới nắng, đầy ong. Một con ong đậu xuống, hút vài giây rồi bay đi. Cứ mười giây hãy đếm số ong trên hàng hoa một lần, con số ấy hầu như không đổi. Nhưng tới chiều thì mật hoa cạn dần, và ít ong ở lại hơn. Trong hàng hoa ấy có hai đồng hồ. Ong tới rồi đi trong vài giây, còn mật thì vơi đi trong vài giờ. Với lũ ong, lượng mật trong phút tới coi như không đổi. Với mật hoa, lũ ong lúc nào cũng đã ở đúng mức của chúng rồi.

Một [[enzyme>|enzyme]] chính là một hàng hoa như thế. Những phân tử mà nó xử lí tới rồi đi rất nhanh, còn kho của chúng thì vơi đi chậm chạp.

## Ba bước, ba phương trình

Enzyme E gặp phân tử S, cơ chất của nó. Chúng tạo thành một cặp C. Cặp ấy lại tan ra, hoặc đi tiếp thành sản phẩm P và enzyme tự do:

$$ \mathrm{E} + \mathrm{S} \rightleftharpoons \mathrm{C} \longrightarrow \mathrm{E} + \mathrm{P}. $$

Hai bước đầu là liên kết của @sec:binding-comes-to-rest, với các hằng số tốc độ $k_1$ và $k_{-1}$. Cái mới là thêm một lối ra khỏi cặp, với $k_2$. Chữ nghiêng là nồng độ, và $E_0$ là toàn bộ enzyme, tự do hay nằm trong cặp. Enzyme tự do là $E = E_0 - C$. Mỗi dòng có mặt một lần ở nơi nó rời đi và một lần ở nơi nó đi tới:

$$ \frac{\mathrm{d}S}{\mathrm{d}t} = -k_1 E S + k_{-1} C, \qquad \frac{\mathrm{d}C}{\mathrm{d}t} = k_1 E S - (k_{-1} + k_2)\,C, \qquad \frac{\mathrm{d}P}{\mathrm{d}t} = k_2 C. $$ {#eq:f5-06-three}

Hãy cộng ba vế phải lại. Mọi số hạng triệt tiêu nhau, nên $S + C + P$ giữ nguyên giá trị đầu $S_0$. Không phân tử nào mất đi.

Không có công thức nào bằng những hàm thông thường của thời gian giải được @eq:f5-06-three. Vậy hãy để máy tính đi từng bước nhỏ. @fig:f5-06-enzyme-strip cho thấy kết quả với một enzyme có các con số bịa ra: $E_0 = \qty{0.2}{µmol/L}$, $S_0 = \qty{30}{µmol/L}$, $k_1 = 2$ cho mỗi µmol/L và mỗi giây, $k_{-1} = \qty{50}{1/s}$ và $k_2 = \qty{10}{1/s}$.

::: mechanism mech:f5-06-one-flask (Một cái bình, từ khoảnh khắc đầu tới khoảnh khắc cuối)
1. **Trộn.** Toàn bộ enzyme đang tự do. Kho S đầy.
2. **Enzyme được lấp đầy.** Trong vòng 50 phần nghìn giây, một nửa số enzyme nằm trong cặp. Kho hầu như không đổi: nó mất chưa tới 1 phần trong 200.
3. **Đoạn trượt dài.** Sau 18 giây, một nửa kho đã dùng hết. Chỉ còn một phần ba số enzyme nằm trong cặp, vì một enzyme tự do phải đợi S tiếp theo lâu hơn.
4. **Đoạn cuối.** Sau một phút, kho còn 1,4 trong số 30. Cứ một trăm phân tử enzyme thì năm phân tử đang bận.

::: figure fig:f5-06-enzyme-strip {fig=f5-06-enzyme-strip width=1 alt="Bốn cái bình với mười enzyme và những chấm cơ chất, dưới mỗi bình có hai thanh cho cơ chất và enzyme đang bận. 1: nhiều chấm, không enzyme nào bận, thời điểm 0. 2: số chấm gần như cũ, năm enzyme bận, 0,05 giây. 3: một nửa số chấm, ba enzyme bận, 18 giây. 4: một chấm, không enzyme nào bận, 60 giây."}
Cái bình ở bốn thời điểm (hình vẽ; các thanh được tính ra, số đếm được làm tròn, và sản phẩm không được vẽ).
:::
:::

## Hai đồng hồ mà bạn tính được

*Đồng hồ nhanh.* Hãy giữ $S$ đứng yên một lát. Đặt $E = E_0 - C$ vào phương trình ở giữa:

$$ \frac{\mathrm{d}C}{\mathrm{d}t} = k_1 E_0 S - (k_1 S + k_{-1} + k_2)\,C. $$

Đây lại là phương trình liên kết, với $k_{-1} + k_2$ ở chỗ của $k_\mathrm{off}$. Vậy khoảng cách tới mức cân bằng co lại với tốc độ $k_1 S + k_{-1} + k_2$. Với các con số của ta, đó là $2 \times 30 + 50 + 10 = 120$ mỗi giây, và một nửa khoảng cách khép lại trong $0.693/120 = 0.0058$ giây.

*Đồng hồ chậm.* Kho chứa \qty{30}{µmol/L}. Trong một giây, enzyme làm ra nhiều nhất $k_2 E_0 = 10 \times 0.2 = 2$ µmol/L sản phẩm. Vậy kho dùng được ít nhất 15 giây, dài gấp hơn hai nghìn lần.

::: definition def:f5-06-qss (Trạng thái tựa ổn định) {lean="none: the name of an approximation; the size of its error needs a theorem on two time scales"}
Một phần nhanh của mô hình ở trong **trạng thái tựa ổn định** khi nó luôn đứng gần một mức nhất định. Đó là mức mà ở đó dòng vào và dòng ra của nó cân bằng nhau, nếu các phần chậm được giữ đứng yên. Mức ấy có di chuyển, nhưng chỉ nhanh bằng các phần chậm.
:::

"Tựa" nghĩa là "giống như thể". Các cặp không đứng yên: trong một phút, số của chúng giảm từ 0,1 xuống gần không. Nhưng hãy nhìn độ lớn. Mười giây sau lúc bắt đầu, các cặp được tạo ra với \qty{4.9}{µmol/L} trong một giây và mất đi cũng với tốc độ ấy, chỉ lệch nhau chưa tới một phần 2 000. Khoảng chênh nhỏ xíu đó là sự giảm chậm của $C$. Vậy ta được phép đặt hai dòng bằng nhau, dù $\mathrm{d}C/\mathrm{d}t$ không bằng không.

## Đường đi trong mặt phẳng

Hãy vẽ trạng thái của cái bình thành một điểm, với $S$ sang phải và $C$ lên trên, như trong [[phase-plane|mặt phẳng pha]] của Chương 5, Đường pha và mặt phẳng pha. Đường mà trên đó các dòng của $C$ cân bằng nhau là [[nullcline|đường nullcline]] của $C$. @fig:f5-06-phase-path cho thấy điều gì xảy ra. Điểm bắt đầu ở góc dưới bên phải. Nó vọt lên tới đường ấy, gần như thẳng đứng, vì $S$ không kịp thay đổi. Rồi nó bò sang trái dọc theo đường ấy cho tới khi kho cạn.

::: figure fig:f5-06-phase-path {fig=f5-06-phase-path width=1 alt="Các cặp theo cơ chất, từ 0 tới 30. a: một đường cong đứt nét uốn lên tới 0,1. Đường đi vẽ liền đi thẳng lên từ góc dưới bên phải tới đường ấy rồi nằm trên nó xuống tới không. b: nhiều enzyme, đường đứt nét lên tới 15. Đường đi vẽ liền chạy về phía trên bên trái, cắt nó ở gần cơ chất 17 và cặp 11, rồi nằm ở phía trên nó."}
Cái bình là một điểm trong mặt phẳng, tính với các con số bịa ra. Đường liền: mô hình đầy đủ. Đường đứt nét: đường mà trên đó các dòng của cặp cân bằng nhau. (a) Ít enzyme, \qty{0.2}{µmol/L}. Đường đi nhảy lên đường đứt nét rồi chạy theo nó. (b) Enzyme nhiều bằng cơ chất, \qty{30}{µmol/L}. Đường đi không nằm trên đường đứt nét.
:::

Ở hình (a), chỉ một đường cong là đủ để biết trạng thái: bạn cho tôi $S$, tôi cho bạn $C$. Ba phương trình đã thành một. Hình (b) là một lời cảnh báo, và ta sẽ trở lại với nó.

::: check chk:f5-06-name-clocks
Trong một ly nước chanh có ga, mỗi bọt khí lớn lên và nổi lên trong vài giây, còn cả ly thì hết ga trong một giờ. Trong một mô hình của cái ly này, phần nhanh là gì và phần chậm là gì? Bạn được phép đặt phần nào vào trạng thái tựa ổn định?
:::
