---
title: Khối phổ
source: content/F3-organic-chemistry-for-biology/16-who-is-it/02-mass-spectrometry.md
source_hash: 5054cb84
translator: agent:f3-ch16
reviewed_by: ""
---

Câu hỏi thứ nhất là đơn giản nhất: phân tử nặng bao nhiêu? Một cái cân không thể cân một phân tử, vì một phân tử đơn độc quá nhẹ để làm nhúc nhích một đĩa cân. Khối phổ cân nó bằng một mẹo. Nó biến phân tử thành một hạt mang điện, một ion, rồi phân loại các ion theo khối lượng trong một điện trường và một từ trường. Một ion nặng khó bẻ cong hơn một ion nhẹ, nên các ion khác khối lượng rơi ở những chỗ khác nhau, và máy đếm bao nhiêu ion rơi ở đâu. Năm 1919 Francis Aston chế tạo máy đầu tiên như vậy và dùng nó để cân các đồng vị của các nguyên tố [@aston1919]. Cùng ý tưởng ấy nay cân các phân tử của sự sống.

## Ion phân tử cho ra khối lượng

Trong phương pháp thường gặp, một phân tử trong thể khí gặp một chùm electron nhanh. Một electron bị đánh bật khỏi phân tử, điều này để lại cho phân tử một điện tích dương và một electron chưa ghép đôi. Toàn phân tử mang điện này là ion phân tử. Vì nó là toàn phân tử bớt một electron nhẹ, khối lượng của nó là khối lượng của phân tử. Máy báo khối lượng chia cho điện tích, viết là $m/z$; với điện tích bằng một, con số đọc được là khối lượng.

::: definition def:f3-16-mass-spectrometry (Khối phổ) {lean="none: a term of chemistry, not a statement of mathematics"}
**Khối phổ** cân một phân tử và các mảnh của nó. Nó tạo các ion từ mẫu, phân loại chúng theo khối lượng chia cho điện tích, $m/z$, và đếm bao nhiêu ion rơi ở mỗi giá trị. Biểu đồ là một phổ khối: một dãy vạch dọc, mỗi vạch ở một $m/z$, cao bằng số ion ở đó. Vạch cao nhất là đỉnh gốc.
:::

::: definition def:f3-16-molecular-ion (Ion phân tử) {lean="none: a term of chemistry, not a statement of mathematics"}
**Ion phân tử** là toàn phân tử bị lấy đi một electron, viết là $\mathrm{M}^{+}$. $m/z$ của nó là khối lượng của phân tử, vì một electron nặng gần như không đáng kể so với một nguyên tử. Ion phân tử là vạch xa nhất bên phải trong một phổ đơn giản, và đọc $m/z$ của nó là bước đầu tiên: nó cho ra khối lượng phân tử.
:::

@fig:f3-16-mass-spectrum là phổ khối của ethanol. Vạch xa nhất bên phải nằm ở $m/z$ 46, ion phân tử, và 46 là khối lượng của ethanol, $\mathrm{C_2H_6O}$: hai carbon ở 12, sáu hydrogen ở 1, một oxygen ở 16, cộng lại thành 46. Lần đọc thứ nhất, khối lượng, đã xong.

::: figure fig:f3-16-mass-spectrum {fig=f3-16-mass-spectrum width=0.92 alt="Một phổ khối được vẽ thành những vạch dọc trên một trục ghi khối lượng trên điện tích từ 10 đến 50 theo chiều ngang trang và số đếm tương đối theo chiều dọc trang từ 0 đến 100. Một vạch cao đứng ở 31, đỉnh gốc, đạt tới 100. Một vạch ở 45 đạt khoảng 40, một vạch ở 46 đạt khoảng 25 và được khoanh tròn và ghi là ion phân tử, khối lượng 46. Những vạch thấp hơn đứng ở 29 và 15. Một ghi chú viết ion phân tử cho ra khối lượng; khoảng cách từ 46 đến 31 là một nhóm methyl khối lượng 15 đã mất. Một cấu trúc ethanol nhỏ nằm ở góc."}
Phổ khối của ethanol, một minh hoạ đã dựng với các vạch chính từ phổ chuẩn [@mcmurry2023]. Ion phân tử ở $m/z$ 46 cho ra khối lượng. Đỉnh gốc ở 31 là mảnh còn lại khi một nhóm methyl khối lượng 15 tách đi. Mỗi vạch là một mảnh mang điện của phân tử.
:::

## Các mảnh gọi tên các phần

Chùm electron làm nhiều hơn là đánh bật một electron. Nó để lại cho ion phân tử năng lượng dư, và ion vỡ ở các liên kết yếu hơn thành những mảnh nhỏ hơn. Mỗi mảnh mang điện rơi ở $m/z$ riêng của nó, nên phổ là một dãy vạch dưới ion phân tử. Mẫu hình các chỗ vỡ là một vân tay của cấu trúc, vì một phân tử vỡ ở chỗ nó dễ vỡ nhất, thường cạnh một nhóm có thể mang điện tốt.

Hãy đọc các khoảng cách. Trong phổ ethanol, ion phân tử ở 46 có một mảnh-hàng xóm mạnh ở 31, một khoảng cách là 15. Một khối lượng 15 là một nhóm methyl, $\mathrm{CH_3}$. Vậy phân tử đã mất một nhóm methyl, và mảnh còn lại, ở 31, là $\mathrm{CH_2{=}OH^{+}}$, một carbon nối với oxygen và hai hydrogen. Khoảng cách gọi tên mảnh đã rời đi, và mảnh ở lại gọi tên một phần của khung. Đây là câu trả lời cho dự đoán ở đầu chương: các mảnh vỡ nhẹ hơn 46, và các khoảng cách giữa chúng cho ra khối lượng của các nhóm đã rơi ra.

::: example ex:f3-16-read-a-gap (Đọc một khoảng cách trong một phổ)
Một ion phân tử nằm ở $m/z$ 60. Một vạch mạnh nằm ở 45, và một vạch khác ở 15. Các khoảng cách gọi tên những nhóm nào?

Khoảng cách từ 60 đến 45 là 15, một nhóm methyl, $\mathrm{CH_3}$. Khoảng cách từ 60 đến 15 là 45, và vạch ở 15 tự nó là một nhóm methyl. Vậy phân tử mang ít nhất một nhóm methyl tách đi, và nó để lại một mảnh khối lượng 45. Một khối lượng 60 với các mảnh này khớp với acetic acid, $\mathrm{CH_3COOH}$: toàn acid là 60, mất $\mathrm{OH}$ cho ra 43 và mất các mảnh khác cho ra phần còn lại. Các khoảng cách chỉ vào các phần; tên đầy đủ cần cả các biểu đồ khác.
:::

## Đếm carbon và phát hiện chlorine

Lần đọc thứ hai đến từ các đồng vị. Carbon phần lớn là carbon-12, nhưng khoảng 1,1 trong 100 nguyên tử carbon là carbon-13 nặng hơn [@mcmurry2023]. Nên cạnh ion phân tử ở $\mathrm{M}$ có một vạch nhỏ nặng hơn một đơn vị, ở $\mathrm{M}{+}1$, từ những phân tử giữ một carbon-13. Một phân tử càng nhiều carbon thì vạch $\mathrm{M}{+}1$ này càng cao, nên chiều cao của nó đếm số carbon.

::: estimate est:f3-16-count-carbons (Đếm số carbon từ vạch M+1)
Vạch $\mathrm{M}{+}1$ đứng ở khoảng 2,2 phần trăm của ion phân tử. Có bao nhiêu carbon?

Mỗi carbon thêm khoảng 1,1 phần trăm vào vạch $\mathrm{M}{+}1$, vì khoảng 1,1 trong 100 nguyên tử carbon là carbon-13. Chia chiều cao của vạch cho chiều cao ứng với một carbon:
$$\text{số carbon} \approx \frac{2.2\%}{1.1\%} = 2.$$
Vậy phân tử giữ khoảng hai carbon. Số đếm là một chỉ dẫn, không phải một chứng minh, vì các nguyên tử khác cũng thêm chút ít vào vạch, nhưng với một phân tử chỉ gồm carbon, hydrogen và oxygen thì nó khá sát.
:::

Một số nguyên tử thì la lớn. Chlorine đến ở hai đồng vị thường gặp, chlorine-35 và chlorine-37, theo tỉ lệ gần 3 trên 1. Một phân tử có một chlorine do đó cho thấy hai vạch ion phân tử cách nhau hai đơn vị, $\mathrm{M}$ và $\mathrm{M}{+}2$, theo tỉ lệ 3 trên 1. Bromine đến ở bromine-79 và bromine-81 theo tỉ lệ gần 1 trên 1, nên một bromine cho hai vạch cao gần bằng nhau cách nhau hai đơn vị. Một cái liếc lên đỉnh của phổ cho bạn biết ngay có một chlorine hay một bromine hay không. @fig:f3-16-isotope-pattern vẽ mẫu hình carbon và chlorine cạnh nhau.

::: figure fig:f3-16-isotope-pattern {fig=f3-16-isotope-pattern width=0.92 alt="Hai phổ khối nhỏ cạnh nhau, mỗi phổ chỉ cho thấy đầu trên gần ion phân tử. Bên trái, ghi là carbon, một vạch cao ở M và một vạch rất ngắn cách một đơn vị về bên phải ở M cộng 1, với một ghi chú vạch M cộng 1 khoảng 1,1 phần trăm cho mỗi carbon. Bên phải, ghi là một chlorine, một vạch cao ở M và một vạch cách hai đơn vị về bên phải ở M cộng 2 cao khoảng một phần ba, với một ghi chú chlorine cho M và M cộng 2 gần 3 trên 1. Một lời chú thích ghi các đồng vị đếm số carbon và phát hiện một chlorine hay một bromine."}
Các vạch đồng vị cạnh ion phân tử. Carbon-13 tạo một vạch $\mathrm{M}{+}1$ nhỏ mà chiều cao đếm số carbon. Chlorine tạo một vạch $\mathrm{M}$ và một vạch $\mathrm{M}{+}2$ gần 3 trên 1; bromine tạo chúng gần 1 trên 1. Đầu trên của phổ báo các nguyên tử nặng.
:::

## Khối lượng chính xác phân biệt hai công thức

Một máy đơn giản đọc các khối lượng số nguyên, và hai công thức khác nhau có thể chung một số nguyên. Carbon monoxide, $\mathrm{CO}$, và khí nitrogen, $\mathrm{N_2}$, đều đọc là 28. Một máy độ phân giải cao đọc khối lượng đến vài chữ số thập phân, và ở đó hai công thức tách đường, vì khối lượng chính xác của các nguyên tử không phải là số nguyên: carbon là 12,000, oxygen là 15,995 và nitrogen là 14,003 [@mcmurry2023]. Nên $\mathrm{CO}$ là 27,995 và $\mathrm{N_2}$ là 28,006, và các chữ số thập phân chọn đúng công thức. Với một phân tử của sự sống, một lần đọc này thường tự mình chốt công thức.

::: check chk:f3-16-molecular-ion
Trong một phổ khối đơn giản, vạch nào cho ra khối lượng phân tử, và nó nằm ở đâu?
:::

::: check chk:f3-16-gap
Một ion phân tử ở $m/z$ 46 có một vạch mạnh ở 31. Khối lượng của mảnh đã tách đi là bao nhiêu, và nó là nhóm nào?
:::

::: check chk:f3-16-chlorine
Một phân tử cho thấy hai vạch ở đỉnh phổ của nó, cách nhau hai đơn vị, theo tỉ lệ gần 3 trên 1. Nguyên tố nào có mặt?
:::
