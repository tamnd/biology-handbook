---
title: Sổ nguyên tử
source: content/P1-plant-biology/01-a-plant-is-made/04-the-account-of-atoms.md
source_hash: "88f0d9ad"
translator: agent:p1-ch01
reviewed_by: ""
---

Một chủ cửa hàng khi làm sổ không hỏi từng đồng xu đã đi đường nào. Cái đi vào phải bằng cái đi ra cộng với cái còn trong ngăn kéo. Ta có thể tính với một chiếc lá theo cùng cách ấy. Carbon dioxide và nước đi vào. Đường ở lại, và oxygen đi ra. Các đồng xu là nguyên tử, và trên đường đi không nguyên tử nào sinh ra hay mất đi. Tập F2 gọi điều này là [[conservation-of-mass>|bảo toàn khối lượng]].

## Phương trình

Hãy lấy một loại đường có sáu nguyên tử carbon, chẳng hạn glucose, $\mathrm{C_6H_{12}O_6}$. Sáu nguyên tử carbon của nó cần sáu phân tử carbon dioxide, vì mỗi phân tử có một nguyên tử. Mười hai nguyên tử hydrogen của nó cần sáu phân tử nước. Bây giờ hãy đếm oxygen đã đi vào: mười hai nguyên tử cùng với chất khí và sáu cùng với nước, cộng lại là mười tám. Đường giữ sáu nguyên tử trong số đó. Còn lại mười hai, và chúng rời đi thành sáu phân tử khí oxygen.
$$ 6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \rightarrow \mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2} $$

::: proposition prop:p1-01-atoms-balance (Các nguyên tử cân bằng)
Trong $6\,\mathrm{CO_2} + 6\,\mathrm{H_2O} \rightarrow \mathrm{C_6H_{12}O_6} + 6\,\mathrm{O_2}$, số nguyên tử carbon, hydrogen và oxygen ở hai vế bằng nhau. Không có bộ số nguyên nào nhỏ hơn đặt trước bốn công thức mà làm được điều đó.
:::

::: proof
*Phép đếm.* Carbon: $6$ ở vế trái và $6$ ở vế phải. Hydrogen: $6 \times 2 = 12$ ở cả hai vế. Oxygen: $6 \times 2 + 6 = 18$ ở vế trái và $6 + 6 \times 2 = 18$ ở vế phải.

*Không có số nhỏ hơn.* Gọi bốn số là $a$, $b$, $c$ và $d$, nguyên và lớn hơn không, theo thứ tự của phương trình. Carbon đòi hỏi $a = 6c$. Hydrogen đòi hỏi $2b = 12c$, nên $b = 6c$. Oxygen đòi hỏi $2a + b = 6c + 2d$. Tức là $18c = 6c + 2d$, nên $d = 6c$. Số nguyên nhỏ nhất lớn hơn không cho $c$ là 1, và nó cho 6, 6, 1 và 6.
:::

Phương trình này nói cái gì đi vào và cái gì đi ra. Nó không nói rằng sáu và sáu phân tử gặp nhau ở cùng một chỗ. Lục lạp làm việc qua nhiều bước nhỏ, và glucose thậm chí không phải là loại đường đầu tiên mà nó làm ra.

## Từ nguyên tử đến gam

Cái cân không đếm nguyên tử. Nó cân. Một nguyên tử carbon có khối lượng gấp khoảng 12 lần một nguyên tử hydrogen, và một nguyên tử oxygen gấp 16 lần. Vậy một phân tử carbon dioxide có khối lượng tương đối $12 + 2 \times 16 = 44$, và một phân tử nước $2 + 16 = 18$. Khí oxygen có $2 \times 16 = 32$.

Hãy chia phương trình cho sáu. Ứng với một nguyên tử carbon, có một đơn vị đường, $\mathrm{CH_2O}$, được làm ra, với khối lượng tương đối $12 + 2 + 16 = 30$.

::: example ex:p1-01-four-masses (Bốn khối lượng khớp nhau)
Một cái cây lấy vào \qty{44}{g} carbon dioxide và \qty{18}{g} nước. Nó xây nên \qty{30}{g} đường và thải ra \qty{32}{g} oxygen:
$$ \qty{44}{g} + \qty{18}{g} = \qty{62}{g}, \qquad \qty{30}{g} + \qty{32}{g} = \qty{62}{g}. $$
Vậy với mỗi gam đường, cây đã lấy vào
$$ \frac{\qty{44}{g}}{30} = \qty{1.47}{g} $$
carbon dioxide, và
$$ \frac{\qty{18}{g}}{30} = \qty{0.60}{g} $$
nước. Nó trả lại \qty{1.07}{g} oxygen, vì $1.47 + 0.60 - 1.00 = 1.07$.
:::

Bây giờ hãy thử phương trình trên những cây thật. Các cây *Vinca minor* của de Saussure đã hút 431 xentimét khối carbon dioxide. Thể tích của một chất khí cho biết nó có bao nhiêu phân tử.

::: example ex:p1-01-test-with-periwinkles (Phương trình có khớp với các cây trong bình không?)
Một [[mole>|mol]] chất khí chiếm khoảng 24 lít ở 20 °C. Chúng ta không biết căn phòng ấy ấm đến đâu, nên đây là một giả định. Cái bình đã mất
$$ n = \frac{\qty{0.431}{L}}{\qty{24.0}{L/mol}} = \qty{0.0180}{mol} $$
carbon dioxide. Mỗi mol chất này cho \qty{30}{g} đường, nên phương trình tiên đoán khối lượng khô tăng thêm
$$ m = \qty{0.0180}{mol} \times \qty{30}{g/mol} = \qty{0.54}{g}. $$
Cái cân của de Saussure cho khoảng \qty{0.53}{g} [@desaussure1804]. Năm 1804 người ta chưa biết phương trình này, vậy mà những con số cũ khớp với nó trong vòng vài phần trăm.
:::

::: simulation sim:p1-01-massbalance (Sổ thu chi của một cây đậu đang lớn) {sim=massbalance}
Chương trình `massbalance` đếm các phân tử đi vào và đi ra khỏi một cây đậu, từng giờ một trong 60 ngày. Tính theo khối lượng, 44 g carbon dioxide và 18 g nước tạo thành 30 g đơn vị đường và 32 g oxygen, còn hô hấp thì đi theo chiều ngược lại. Các con số của cây đậu là tự đặt ra, và nó nặng hơn cây đậu ở @fig:p1-01-sixty-days, vốn là một ví dụ khác. Chương trình ghi sổ thu chi vào `sims/P1/massbalance/out/`. Một hạt khô nặng 0,4 g trở thành 25,8 g cây khô. Lá lấy vào 63,3 g carbon dioxide và 25,9 g nước, rồi tạo ra 43,1 g đường và 46,0 g oxygen. Hô hấp dùng 17,8 g trong số đường ấy, gần một nửa là trong bóng tối. Ngày nào sổ cũng khớp, đến từng phần tỉ của một gam.

*Điều nó bỏ qua.* Mọi chất khô đều được tính là đường, nên thiếu chất khoáng, protein và chất béo. Lượng nước đi qua cây rồi bay vào không khí lớn hơn nhiều so với con số trong sổ. Không lá nào rụng, không có quả, và ngày nào cũng có ánh sáng và độ ấm như nhau.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./P1/massbalance -light 0`. Trong bóng tối, cây nhẹ đi mỗi ngày, và đến ngày 12 thì nó hết đường. Khi ấy nó nặng 0,281 g. Sau đó hãy chạy với `-light 16`. Trước khi xem kết quả, hãy nói bốn giờ sáng thêm làm cây nặng thêm một phần ba hay nhiều hơn.
:::

## Cái gì từ đâu đến

Bây giờ bạn có thể trả lời câu hỏi của chương bằng những con số. Trong \qty{30}{g} đường có \qty{12}{g} carbon, \qty{2}{g} hydrogen và \qty{16}{g} oxygen. Carbon chỉ có thể đến từ chất khí, và hydrogen chỉ có thể đến từ nước. Với oxygen thì có hai nguồn, và việc đếm nguyên tử không phân biệt được chúng. Mục tiếp theo thì làm được.

Ánh sáng không có nguyên tử, nên nó không có trong sổ. Một ngày nắng không thêm vào gam nào mà cái cân có thể cho thấy. Ánh sáng thúc đẩy sự biến đổi, như bàn tay lên dây cót cho một cái lò xo. Cái lò xo không nặng thêm theo cách nào mà bạn cân được, và bây giờ nó có thể sinh công. Đường và oxygen cùng nhau có thể trả lại dưới dạng nhiệt những gì ánh sáng đã đưa vào. Bạn thấy điều đó mỗi lần một khúc gỗ cháy.

::: check chk:p1-01-ninety-grams
Một cái cây đã xây được \qty{90}{g} đường. Nó đã lấy vào bao nhiêu gam carbon dioxide và bao nhiêu gam nước, và đã thải ra bao nhiêu gam oxygen?
:::

::: check chk:p1-01-smoke-and-ash
Một khúc gỗ khô \qty{10}{kg} cháy và để lại \qty{0.1}{kg} tro. \qty{9.9}{kg} kia ở đâu? Khối lượng của khói và các chất khí nhiều hơn \qty{9.9}{kg}, bằng hay ít hơn?
:::
