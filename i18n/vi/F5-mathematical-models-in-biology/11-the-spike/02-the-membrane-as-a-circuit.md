---
title: Màng là một mạch điện
source: content/F5-mathematical-models-in-biology/11-the-spike/02-the-membrane-as-a-circuit.md
source_hash: "566be6a1"
translator: agent:f5-ch11
reviewed_by: ""
---

Hãy lấy hai lá kim loại mỏng và đặt giữa chúng một tấm màng bọc thực phẩm. Nối chúng với một cục pin. Không dòng điện nào đi qua tấm màng, nhưng điện tích tụ lại ở hai phía: cộng ở lá này, trừ ở lá kia. Một vật như thế là tụ điện. [[lipid-bilayer>|Lớp kép lipid]] là tấm màng bọc, còn nước muối bên trong và bên ngoài là hai lá kim loại.

## Bao nhiêu điện tích

*Điện dung* $C$ cho biết lớp màng giữ bao nhiêu điện tích ứng với mỗi vôn. Với màng của sợi trục mực, nó gần bằng $\qty{1}{\micro F/cm^2}$ [@hodgkin1952].

::: estimate est:f5-11-ions (Bao nhiêu ion làm nên một xung?)
Điện thế tăng $V = \qty{0.105}{V}$, và mỗi xăng-ti-mét vuông có $C = \qty{1e-6}{F/cm^2}$. Điện tích phải di chuyển là $C\,V = \qty{1.05e-7}{C/cm^2}$. Một mol ion mang mỗi ion một điện tích thì chở $\const{F}$, hằng số Faraday. Vậy lượng chất là
$$ \frac{C\,V}{\const{F}} = \qty{1.1e-12}{mol/cm^2}. $$
Đây là lượng sodium ít nhất phải đi vào, khoảng một picômol cho mỗi xăng-ti-mét vuông. Lượng đo được là 3 đến 4 picômol, vì sodium vẫn còn đi vào khi potassium đã đi ra [@hodgkin1952]. Như thế có nhiều không? Dưới một xăng-ti-mét vuông màng của sợi trục dày 0,5 mm có $\qty{0.0125}{cm^3}$ chất bên trong, chứa khoảng 4 micrômol potassium. Một xung lấy đi khoảng một phần triệu số đó.
:::

Một xung không làm dây thần kinh cạn đi và cũng không làm nó đầy lên.

## Một chỗ rò cho một loại ion

Bây giờ hãy đục một lỗ mà chỉ potassium đi qua được. Có hai thứ đẩy các ion: điện thế, và chênh lệch nồng độ. Chúng triệt tiêu nhau ở điện thế $E_\mathrm{K}$ của potassium. Vậy cái đáng kể là *khoảng cách đến* $E_\mathrm{K}$. Dòng điện tăng tỉ lệ với khoảng cách ấy, ít ra trong một khoảng nhỏ.

::: definition def:f5-11-conductance (Độ dẫn của màng) {lean="none: a measured ratio of two physical quantities"}
**Độ dẫn của màng** đối với một loại ion là dòng của ion ấy qua một đơn vị diện tích, chia cho khoảng cách từ điện thế đến điểm mà dòng này dừng:
$$ g_\mathrm{K} = \frac{I_\mathrm{K}}{V - E_\mathrm{K}}. $$
Đơn vị của nó là siemens trên một đơn vị diện tích.
:::

Hãy đọc nó như một quy tắc cho dòng điện: $I_\mathrm{K} = g_\mathrm{K}(V - E_\mathrm{K})$. *Dòng điện là độ mở nhân với lực đẩy.* Dòng đưa điện tích dương ra khỏi tế bào được tính là dương.

Trong chương này, $V$ được tính *từ mức nghỉ*. Lúc nghỉ $V = 0$, và $V = 100$ mV nghĩa là bên trong đã tăng 100 mV. (Bài báo năm 1952 đếm theo chiều ngược lại, nên các xung của nó đi xuống. Chúng tôi đã đổi dấu.)

Có ba lối qua màng: một cho sodium, một cho potassium, và một *kênh rò* nhỏ cho tất cả phần còn lại. @tbl:f5-11-constants ghi các con số của bài báo.

| Lối | Dòng của nó dừng ở, tính từ mức nghỉ | Độ dẫn lớn nhất, mS/cm² |
|---|---|---|
| Sodium | +115 mV | 120 |
| Potassium | -12 mV | 36 |
| Kênh rò | +10,6 mV | 0,3 |

: Ba lối qua màng, với các giá trị của bài báo năm 1952 [@hodgkin1952]. {#tbl:f5-11-constants}

Lúc nghỉ, hai lối đầu gần như đóng. Lấy độ mở nhân với lực đẩy thì được các dòng.

| Lối | Độ dẫn, mS/cm² | Lực đẩy $V - E$, mV | Dòng, µA/cm² |
|---|---|---|---|
| Sodium | 0,0106 | -115 | -1,2 |
| Potassium | 0,367 | 12 | 4,4 |
| Kênh rò | 0,3 | -10,6 | -3,2 |
| Tổng | | | 0,0 |

Tổng bằng không. Nghỉ không phải là trạng thái không có dòng. Potassium rò ra, sodium và các ion khác rò vào, và các điện tích cân bằng nhau. (Trong nhiều giờ, một cái bơm đưa các ion trở lại.)

## Phương trình của điện thế

Khi tổng khác không, điện tích tụ trên lớp màng và điện thế thay đổi. @fig:f5-11-circuit đặt hai bức tranh cạnh nhau: cái màng, và mạch điện thay cho nó.

::: figure fig:f5-11-circuit {fig=f5-11-circuit width=1 alt="Bên trái, một màng lipid với ba kênh: sodium đi vào, potassium đi ra, và một kênh nhỏ thứ ba ghi là kênh rò. Bên phải, một mạch điện: một dây cho bên ngoài ở trên và một dây cho bên trong ở dưới, nối với nhau bằng bốn nhánh: một tụ điện C, và ba điện trở, mỗi điện trở có một cục pin. Pin của sodium và pin của potassium quay ngược chiều nhau."}
Một cái màng, hai bức tranh. Mỗi loại kênh là một điện trở có giá trị thay đổi được, mắc nối tiếp với một cục pin không bao giờ đổi. Cục pin thay cho chênh lệch nồng độ. Năm 1952 chỉ vẽ được nửa bên phải.
:::

::: remark rem:f5-11-derivative (Phần giải tích mà bạn cần)
Đạo hàm $dV/dt$ là tốc độ thay đổi của điện thế. Dòng điện là điện tích trong mỗi giây. Điện tích trên lớp màng là $C\,V$, và $C$ không đổi. Vậy dòng chảy lên lớp màng là $C\,dV/dt$.
:::

Điện tích không mất đi. Phần mà một điện cực đưa vào, $I_\mathrm{s}$, hoặc nằm lại trên lớp màng, hoặc đi ra qua ba lối:

::: law law:f5-11-voltage (Phương trình của điện thế) {evidence=lab:f5-11-run-the-squid lean="none: the conservation of charge, a law of physics, with measured conductances"}
$$ C\,\frac{dV}{dt} = I_\mathrm{s} - g_\mathrm{Na}(V - E_\mathrm{Na}) - g_\mathrm{K}(V - E_\mathrm{K}) - g_\mathrm{L}(V - E_\mathrm{L}). $$ {#eq:f5-11-voltage}
Màng có cùng một điện thế ở mọi nơi, và mọi dòng đều tính cho một đơn vị diện tích.
:::

Nói bằng lời: *điện thế tăng khi điện tích dương đi vào nhiều hơn đi ra.* Đây là một [[rate-equation|phương trình tốc độ]], tức phương trình cho tốc độ của một sự thay đổi, như trong Chương 3. Nếu các độ dẫn giữ nguyên, điện thế sẽ nghỉ ở đâu?

::: derivation der:f5-11-pull (Ba lực kéo lên một điện thế) {lean="none: three lines of algebra that are written out here"}
*Bước 1.* Cho dòng của điện cực bằng không, $I_\mathrm{s} = 0$, và đặt vế phải bằng không.

*Bước 2.* Chuyển mọi số hạng có $V$ về một vế, rồi chia cho tổng các độ dẫn:
$$ V_\mathrm{rest} = \frac{g_\mathrm{Na}E_\mathrm{Na} + g_\mathrm{K}E_\mathrm{K} + g_\mathrm{L}E_\mathrm{L}}{g_\mathrm{Na} + g_\mathrm{K} + g_\mathrm{L}}. $$ {#eq:f5-11-pull}

*Bước 3.* Khoảng cách đến mức này giảm theo những phần bằng nhau, như trong Chương 3. Hằng số thời gian $\tau$ của nó là $C$ chia cho tổng các độ dẫn.
:::

Mức ấy là một trung bình. *Mỗi ion kéo điện thế về phía điểm của riêng nó, và lối mở nhất kéo mạnh nhất.* Nếu chỉ potassium có lối mở, $V$ đi đến $E_\mathrm{K}$. Nếu chỉ sodium có lối mở, nó đi đến $E_\mathrm{Na}$.

::: example ex:f5-11-top (Đỉnh của xung nằm ở đâu?)
Gần đỉnh, các độ dẫn là $g_\mathrm{Na} = \qty{33.2}{mS/cm^2}$, $g_\mathrm{K} = \qty{3.1}{mS/cm^2}$ và $g_\mathrm{L} = \qty{0.3}{mS/cm^2}$. Cộng lại chúng là $\qty{36.6}{mS/cm^2}$. Ba lực kéo cho, tính bằng mili vôn,
$$ \frac{33.2 \times 115 - 3.1 \times 12 + 0.3 \times 10.6}{36.6} = 103.4. $$
Vậy điện thế bị kéo về 103 mV, gần điểm của sodium và nằm dưới điểm ấy. Hằng số thời gian là $1/36.6 = 0.027$ ms. Lúc nghỉ nó là $1/0.68 = 1.5$ ms, nên trong một xung điện thế đi theo các lực kéo nhanh hơn trên năm mươi lần.
:::

Các độ dẫn lúc nghỉ và trong một xung không giống nhau. Cái gì làm chúng thay đổi?

::: check chk:f5-11-pull-by-hand
Giả sử độ dẫn của sodium, potassium và kênh rò là 1, 1 và 0. Điện thế sẽ nghỉ ở đâu? Còn với 0, 12 và 0,3 thì sao?
:::
