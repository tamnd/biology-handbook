---
title: Bộ bốn không trật tự ở nấm men
source: content/G1-genetics/10-tetrads/04-unordered-tetrads-in-yeast.md
source_hash: 193239a3
translator: agent:g1-c1-10
reviewed_by: ""
---

Nấm men bia, *Saccharomyces cerevisiae*, cũng giữ bốn sản phẩm của một lần giảm phân trong một nang, nhưng nang của nó là một cái túi tròn, không phải một cái ống. Thoi không bị giữ theo một trục, nên bốn bào tử nằm lỏng và không theo trật tự cố định nào. Một bộ bốn không trật tự như thế này không thể báo thời điểm của sự phân li, nên khoảng cách đến tâm động của @sec:the-centromere-distance nằm ngoài tầm với. Cái nó vẫn làm được thì không hề nhỏ. Hãy dõi theo hai gene cùng một lúc, và thành phần của bốn bào tử phân mỗi bộ bốn thành một trong ba loại, và ba số đếm đó đo xem các gene có liên kết hay không và chúng nằm cách nhau bao xa.

Hãy lấy một phép lai giữa một bố mẹ mang các allele $A$ và $B$ với một bố mẹ mang $a$ và $b$. Mỗi bộ bốn có bốn bào tử. Hãy chấm điểm cả bốn cho cả hai gene, và bộ bốn phải rơi vào một trong ba loại theo các kiểu gene mà nó chứa.

::: definition def:g1-10-parental-ditype (Lưỡng kiểu bố mẹ)
Một **lưỡng kiểu bố mẹ**, viết tắt PD, là một [[tetrad]] mà bốn bào tử của nó chỉ cho thấy hai kiểu gene bố mẹ, mỗi loại hai bào tử. Từ phép lai $AB \times ab$ một lưỡng kiểu bố mẹ giữ hai bào tử $AB$ và hai bào tử $ab$. Nó không chứa bào tử [[recombinant>|tái tổ hợp]] nào: mỗi bào tử mang một trong hai tổ hợp mà bố mẹ mang vào.
:::

::: definition def:g1-10-non-parental-ditype (Lưỡng kiểu không bố mẹ)
Một **lưỡng kiểu không bố mẹ**, viết tắt NPD, là một [[tetrad]] mà bốn bào tử của nó chỉ cho thấy hai kiểu gene tái tổ hợp, mỗi loại hai bào tử. Từ phép lai $AB \times ab$ một lưỡng kiểu không bố mẹ giữ hai bào tử $Ab$ và hai bào tử $aB$. Mỗi bào tử là một [[recombinant>|thể tái tổ hợp]]: các tổ hợp bố mẹ vắng mặt.
:::

::: definition def:g1-10-tetratype (Tứ kiểu)
Một **tứ kiểu**, viết tắt TT, là một [[tetrad]] mà bốn bào tử của nó cho thấy cả bốn kiểu gene, mỗi loại một bào tử. Từ phép lai $AB \times ab$ một tứ kiểu giữ một bào tử $AB$, một $ab$, một $Ab$ và một $aB$. Một nửa số bào tử của nó là bố mẹ và một nửa là [[recombinant>|tái tổ hợp]].
:::

Ba loại được vẽ ở @fig:g1-10-yeast-tetrads. Một phép lai cho ra loại nào, và theo những tỉ lệ nào, tuỳ thuộc vào việc hai gene nằm trên các nhiễm sắc thể khác nhau hay trên cùng một nhiễm sắc thể, và nếu cùng một thì cách nhau bao xa.

::: figure fig:g1-10-yeast-tetrads {fig=g1-10-yeast-tetrads width=1 alt="Ba cái túi tròn cạnh nhau, mỗi túi giữ bốn bào tử, từ phép lai A B với a b. Túi thứ nhất, ghi là lưỡng kiểu bố mẹ PD, giữ hai bào tử đánh dấu A B và hai đánh dấu a b. Túi thứ hai, ghi là lưỡng kiểu không bố mẹ NPD, giữ hai bào tử đánh dấu A b và hai đánh dấu a B. Túi thứ ba, ghi là tứ kiểu TT, giữ mỗi loại một bào tử A B, a b, A b và a B. Một chú giải nhỏ nêu rằng một chấm tô đầy là allele chữ hoa và một chấm để trống là allele chữ thường, với gene A hiện phía trên gene B trong mỗi bào tử."}
Ba loại bộ bốn không trật tự từ một phép lai hai gene. Một lưỡng kiểu bố mẹ chỉ giữ hai kiểu gene bố mẹ; một lưỡng kiểu không bố mẹ chỉ giữ hai kiểu gene tái tổ hợp; một tứ kiểu giữ cả bốn. Đếm ba loại trên nhiều bộ bốn đo được liên kết của hai gene.
:::

Phép thử liên kết dựa trên lưỡng kiểu không bố mẹ. Nếu hai gene nằm trên các nhiễm sắc thể khác nhau, chúng phân li độc lập, và hai sắp xếp bố mẹ và hai sắp xếp tái tổ hợp được tạo ra ngang nhau; lưỡng kiểu bố mẹ và lưỡng kiểu không bố mẹ khi đó ra với số lượng bằng nhau. Nếu các gene liên kết, một lưỡng kiểu không bố mẹ cần một trao đổi chéo dính tới cả bốn nhiễm sắc tử, một sự kiện kép hiếm, trong khi một lưỡng kiểu bố mẹ không cần trao đổi chéo nào. Nên liên kết tự lộ ra thành một sự vượt trội lớn của lưỡng kiểu bố mẹ so với lưỡng kiểu không bố mẹ.

::: principle prin:g1-10-linkage-test (Phân biệt liên kết từ các loại bộ bốn) {scope="two genes followed through unordered tetrads, as in yeast, from a cross of the form AB by ab"}
Hãy đếm lưỡng kiểu bố mẹ (PD) và lưỡng kiểu không bố mẹ (NPD) trên nhiều bộ bốn.

- Nếu PD và NPD xấp xỉ bằng nhau, hai gene không liên kết: chúng nằm trên các nhiễm sắc thể khác nhau, hoặc nằm quá xa nhau trên một nhiễm sắc thể đến mức chúng phân li như thể độc lập.
- Nếu PD vượt trội hẳn NPD, hai gene liên kết.

Khi phân li độc lập, các sắp xếp bố mẹ và tái tổ hợp đều khả dĩ như nhau, nên PD bằng NPD. Một lưỡng kiểu không bố mẹ từ các gene liên kết đòi hỏi một trao đổi chéo giữa cả bốn nhiễm sắc tử, điều này hiếm hơn nhiều so với lưỡng kiểu bố mẹ không trao đổi chéo; Perkins đã đặt ra phép thử này và cách dùng nó [@perkins1953].
:::

Khi các gene liên kết, cùng ba số đếm đó cho ra một khoảng cách. Một nửa số bào tử của một tứ kiểu là tái tổ hợp, và tất cả số bào tử của một lưỡng kiểu không bố mẹ là tái tổ hợp, nên phần bào tử tái tổ hợp tổng thể, tức [[recombination-frequency>|tần số tái tổ hợp]], suy ra ngay.

::: example ex:g1-10-yeast-distance (Chấm điểm bộ bốn nấm men cho liên kết và khoảng cách)
Một phép lai $AB \times ab$ cho 100 bộ bốn: 70 lưỡng kiểu bố mẹ, 5 lưỡng kiểu không bố mẹ, 25 tứ kiểu. (Các số đếm là một ví dụ minh hoạ.)

Liên kết trước. Lưỡng kiểu bố mẹ vượt trội hẳn không bố mẹ, 70 so với 5, nên hai gene liên kết.

Khoảng cách tiếp theo. Mỗi lưỡng kiểu không bố mẹ là bốn bào tử tái tổ hợp; mỗi tứ kiểu là hai. Tần số tái tổ hợp là số bào tử tái tổ hợp trên tất cả số bào tử:

$$ \text{RF} = \frac{\text{NPD} + \tfrac{1}{2}\,\text{TT}}{\text{total}} = \frac{5 + \tfrac{1}{2}(25)}{100} = \frac{17.5}{100} = 0.175. $$

Nên các gene nằm cách nhau khoảng 17,5 [[map-unit>|đơn vị bản đồ]]. Một hiệu chỉnh cho các trao đổi chéo kép ẩn bên trong các loại lưỡng kiểu, do Perkins, được cho trong phần ghi chú.
:::

Bộ bốn nấm men do đó làm cho hai gene điều mà nang có trật tự làm cho một gene và tâm động của nó: chúng biến sản phẩm của những lần giảm phân đơn lẻ thành một khoảng cách. Khác biệt chỉ ở cái mà túi giữ lại. Cái ống của *Neurospora* giữ trật tự và do đó đọc thời điểm của sự phân li; cái túi tròn của nấm men giữ cách gom nhóm và do đó đọc trực tiếp phần tái tổ hợp từ các bộ bốn nguyên cả. Cả hai đều là những cách đọc mà không đám đông bào tử tản mát nào có thể cho.

::: check chk:g1-10-three-classes
Từ phép lai $AB \times ab$, hãy viết ra các kiểu gene bào tử của một lưỡng kiểu bố mẹ, một lưỡng kiểu không bố mẹ và một tứ kiểu. Bào tử nào trong mỗi loại là tái tổ hợp?
:::

::: check chk:g1-10-linkage-call
Một phép lai nấm men cho 82 lưỡng kiểu bố mẹ, 4 lưỡng kiểu không bố mẹ và 14 tứ kiểu. Hai gene có liên kết không? Hãy đưa ra lập luận, rồi ước lượng khoảng cách của chúng bằng đơn vị bản đồ.
:::
