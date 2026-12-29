---
title: Oxygen trong thịt đỏ
source: content/M1-proteins-and-enzymes/08-holding-on-to-a-partner/01-oxygen-in-red-meat.md
source_hash: "797cc14a"
translator: agent:m1-ch08
reviewed_by: ""
---

Hãy cắt đôi một miếng thịt bò tươi dày và nhìn mặt cắt mới. Nó sẫm, tím hơn là đỏ. Để nó trên đĩa và nửa giờ sau nhìn lại. Bây giờ mặt cắt đỏ tươi. Người bán thịt gọi đó là thịt "nở màu".

Màu đỏ và màu tím là hai trạng thái của một protein, myoglobin. Trong không khí của căn phòng, oxygen đi vào lớp ngoài của miếng thịt và nằm vào các túi của myoglobin ở đó. Myoglobin không có oxygen thì tím, myoglobin có oxygen thì đỏ tươi [@knecht2021]. (Thịt để lâu ngả sang nâu xám. Ở trạng thái thứ ba này, iron đã mất một electron và không giữ oxygen.)

## Được giữ, và không bị đổi

Phân tử mà một protein giữ là [[ligand>|ligand]] của nó, một từ bạn đã gặp cùng các thụ thể ở Tập C1. Oxygen là ligand của myoglobin. Ta viết Mb cho protein và dùng hai mũi tên, vì bước này đi được cả hai chiều:

$$ \mathrm{Mb + O_2 \rightleftharpoons MbO_2}. $$

*Gắn* một ligand nghĩa là giữ nó ở một chỗ xác định bằng những tiếp xúc có thể mở ra trở lại. Từ đó suy ra ba điều.

Thứ nhất, ligand đi ra vẫn y như lúc đi vào, và protein sẵn sàng cho ligand kế tiếp. Một bước biến ligand thành thứ khác thì không còn là sự gắn nữa (Chương 10, Enzyme tăng tốc phản ứng như thế nào).

Thứ hai, số chỗ là cố định. Một myoglobin có một chỗ cho oxygen. Khi mọi chỗ đã bị chiếm, thêm oxygen vào nước cũng không thay đổi gì.

Thứ ba, với một đám đông, việc giữ không bao giờ là tất cả hoặc không có gì. Mỗi túi lúc này đầy, lúc khác rỗng. Cái không đổi là *tỉ phần* các túi đang đầy.

::: definition def:m1-08-fractional-saturation (Tỉ phần bão hoà) {lean="none: a term of chemistry, not a statement of mathematics"}
**Tỉ phần bão hoà** của một protein là số chỗ gắn đang giữ một ligand, chia cho tổng số chỗ gắn của nó. Kí hiệu là $Y$. Nó đi từ 0, khi mọi chỗ đều rỗng, đến 1, khi mọi chỗ đều đầy.
:::

Lấy một trăm myoglobin và giả sử 80 trong số đó đang giữ một oxygen. Khi ấy $Y = 80/100 = 0.8$. Hãy nghĩ đến một quán ăn đông khách: người ra người vào suốt, mà vẫn có 80 trong 100 ghế có người ngồi.

## Màu sắc đếm các túi

Bạn không thể nhìn vào từng túi một. Nhưng hai trạng thái có hai màu, nên một dung dịch có $Y = 0.5$ mang màu nằm đúng giữa hai màu ấy. Một máy đo [[spectroscopy|phổ học]], như bạn đã gặp ở Tập F3, biến màu này thành một con số.

Vậy hãy đặt một dung dịch myoglobin dưới một chất khí có ít oxygen. Chờ đến khi màu đứng yên, rồi đọc $Y$. Lấy một chất khí nhiều oxygen hơn, chờ, và đọc lần nữa. [[partial-pressure|Áp suất riêng phần]] của oxygen trong chất khí là thứ bạn đặt, và $Y$ là thứ bạn đọc.

::: evidence ev:m1-08-horse-curve (Myoglobin đầy lên như thế nào?)
*Câu hỏi.* Khi áp suất oxygen tăng, myoglobin đầy lên theo một đường thẳng, đầy cùng một lúc ở một áp suất nào đó, hay theo một cách khác?

*Phương pháp.* Kenneth Schenkman và các cộng sự đặt myoglobin của ngựa dưới 16 hỗn hợp oxygen và nitrogen, mỗi hỗn hợp có phần oxygen đã biết. Sau mỗi lần đổi, họ chờ đến cân bằng và đo ánh sáng đi qua ở nhiều bước sóng [@schenkman1997].

*Đối chứng.* Một phần myoglobin luôn chuyển sang trạng thái nâu, vốn không giữ oxygen. Họ đo phần này từ màu riêng của nó và hiệu chỉnh kết quả. Họ cũng lặp lại cả đường cong ở năm nhiệt độ và ở ba giá trị pH.

*Kết quả.* Tỉ phần túi đầy lúc đầu tăng nhanh, rồi tăng chậm dần. Ở \qty{37}{°C} và pH 7,0, một nửa số túi đầy ở \qty{2.39}{mmHg}. Một công thức ngắn với đúng một con số này khớp với mọi điểm: áp suất, chia cho áp suất cộng 2,39.

*Loại trừ.* Một đường thẳng, vì khi ấy áp suất gấp đôi sẽ luôn cho tỉ phần gấp đôi. Kết quả cũng loại trừ một cái công tắc mở tung mọi túi ở cùng một áp suất.

*Còn bỏ ngỏ.* Protein nằm trong một dung dịch sạch đựng trong lọ thuỷ tinh. Trong một sợi cơ sống, giữa mọi protein khác, nó có cùng điểm nửa ấy không là một câu hỏi riêng.
:::

@fig:m1-08-binding-curve cho thấy đường cong ấy.

::: figure fig:m1-08-binding-curve {fig=m1-08-binding-curve width=1 alt="Bên trái, tỉ phần túi đầy, 0 đến 1, theo áp suất riêng phần của oxygen, 0 đến 40 mmHg. Đường cong lên dốc rồi ngả dần về phía 1. Các đường đứt nét đánh dấu điểm nửa ở 2,39. Bên phải, ba ô vuông, mỗi ô 25 túi: ở 2,39 mmHg có 12 túi đầy, ở 10 mmHg có 20, ở 30 mmHg có 23."}
Đường cong gắn của myoglobin ngựa ở \qty{37}{°C} và pH 7,0, vẽ từ công thức và điểm nửa của Schenkman và các cộng sự [@schenkman1997]. Các ô vuông cho thấy 25 túi ở ba áp suất. Một chấm đặc là một túi có oxygen. Túi nào đầy thì thay đổi từ lúc này sang lúc khác.
:::

## Một đường cong, một con số

::: definition def:m1-08-binding-curve (Đường cong gắn) {lean="none: a term of chemistry, not a statement of mathematics"}
Một **đường cong gắn** cho thấy tỉ phần bão hoà của một protein theo lượng ligand tự do quanh nó, ở một nhiệt độ và một pH. Lượng ấy là một nồng độ, hoặc là một áp suất riêng phần nếu ligand là chất khí.
:::

Bằng lời, đường cong của myoglobin nói thế này:

> tỉ phần túi đầy là áp suất oxygen, chia cho áp suất oxygen cộng với áp suất làm đầy một nửa.

Áp suất làm đầy một nửa có tên riêng, $P_{50}$, đọc là "P năm mươi". Với $P$ là áp suất riêng phần của oxygen, câu trên trở thành

$$ Y = \frac{P}{P + P_{50}}. $$

::: example ex:m1-08-four-pressures (Làm đầy myoglobin từng bước)
Lấy myoglobin ngựa ở \qty{37}{°C}, đầy một nửa ở \qty{2.39}{mmHg}.

*Ở* \qty{1}{mmHg}: $Y = 1/(1 + 2.39) = 0.295$. Cứ mười túi thì ba túi đầy.

*Ở* \qty{2.39}{mmHg}: $Y = 2.39/(2.39 + 2.39) = 0.5$.

*Ở* \qty{10}{mmHg}: $Y = 10/(10 + 2.39) = 0.807$.

*Ở* \qty{100}{mmHg}, xấp xỉ áp suất trong máu rời phổi bạn: $Y = 100/(100 + 2.39) = 0.977$.

*So sánh.* Từ 1 đến 10, áp suất làm đầy 51 trong 100 túi, còn từ 10 đến 100 chỉ thêm 17 túi. Những oxygen đầu tiên gặp nhiều túi rỗng. Những oxygen đến sau thấy phần lớn các túi đã có chủ.
:::

Vậy một áp suất thấp làm đầy phần lớn myoglobin, và cả một áp suất cao cũng để lại vài túi rỗng. Đường cong tiến ngày càng gần 1 mà không chạm tới, vì lúc nào cũng có oxygen đang rời túi của nó.

Haemoglobin, protein của máu, cũng gắn oxygen, và Tập F2 đã cho thấy đường cong hình chữ S của nó. Myoglobin không có chữ S. Mỗi phân tử của nó có một túi. Chương 9, Haemoglobin đổi trạng thái, hỏi điều gì thay đổi khi bốn túi nằm trong một protein.

::: check chk:m1-08-wrapped-meat
Một miếng thịt đỏ được bọc trong lớp màng không cho không khí đi qua. Mô thịt còn tiêu thụ oxygen thêm một thời gian. Phản ứng $\mathrm{Mb + O_2 \rightleftharpoons MbO_2}$ đi theo chiều nào, và bạn chờ đợi màu gì?
:::

::: check chk:m1-08-line-or-curve
Một người bạn chỉ đo hai điểm, ở 0,1 và ở \qty{0.2}{mmHg}, thấy $Y$ tăng gấp đôi, và nói: "Đó là một đường thẳng." Bạn trả lời thế nào?
:::
