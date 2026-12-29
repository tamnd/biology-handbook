---
title: Caffeine giảm theo những phần bằng nhau
source: content/F5-mathematical-models-in-biology/03-rates-of-change/03-caffeine-fades-in-equal-shares.md
source_hash: "bb0419ba"
translator: agent:f5-ch03
reviewed_by: ""
---

Ly cà phê ở nông trại đã cạn. Trong giờ kế tiếp, caffeine đi từ ruột vào máu. Ở gan, các enzyme biến nó, từng phân tử một, thành những chất khác. Nó sẽ ở lại bao lâu? (Ta hỏi xem một chất rời khỏi máu ra sao. Mục này không khuyên bạn nên uống gì, và không nói liều của thuốc nào.)

Năm 1984, Ester Zylber-Katz, Liora Granit và Micha Levy theo dõi caffeine trong máu của mười hai người khoẻ mạnh. Trung bình, một nửa lượng đang có đã mất đi sau 5,7 giờ [@zylberkatz1984]. Bạn đã biết một khoảng thời gian như thế ở Tập F2, đó là thời gian bán huỷ của một chất phản ứng. Ở đó nó thuộc về các phản ứng bậc một. Ở đây, cũng định luật ấy có mặt trong một cơ thể sống. Nó từ đâu mà ra, và nó còn nói gì nữa?

## Phân tử nào cũng có cơ hội như nhau

Hãy nghĩ tới một phân tử caffeine. Mỗi lần đi qua gan, nó có thể gặp một enzyme đang rảnh, hoặc không. Chừng nào phần lớn enzyme còn rảnh, khả năng nó bị biến đổi trong phút tới cũng bằng khả năng của mọi phân tử khác, bây giờ cũng như về sau. Vậy khi số phân tử gấp đôi, số phân tử bị biến đổi mỗi phút cũng gấp đôi.

Đó là một số hạng thuộc loại "cho mỗi cái". Gọi $c$ là nồng độ caffeine trong máu, tính bằng miligam trên lít, và $g$ là tốc độ mất. Với thời gian bán huỷ 5,7 giờ, $g$ bằng khoảng 0,12 mỗi giờ, như bạn sẽ thấy ở dưới. Hãy bắt đầu từ 4 miligam trên lít, một con số bịa ra, và đi theo bước một giờ. Trong giờ đầu, lượng mất là $0.12 \times 4.00 = 0.48$. Bạn hãy tự điền các bước sau.

| Giờ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Mất trong bước vừa rồi | | 0,48 | 0,42 | 0,37 | 0,33 | 0,29 | 0,25 |
| Còn lại, theo bước một giờ | 4,00 | 3,52 | 3,10 | 2,73 | 2,40 | 2,11 | 1,86 |
| Còn lại, theo chính phương trình | 4,00 | 3,55 | 3,15 | 2,79 | 2,48 | 2,20 | 1,95 |

Lượng mất đi nhỏ dần từ giờ này sang giờ khác, còn phần mất đi thì giữ nguyên: 12 phần trăm lượng đang có. Đây là dấu hiệu của định luật.

::: definition def:f5-03-exponential-decay (Suy giảm theo hàm mũ) {lean="none: a name for the solutions of one equation; the derivation below finds them"}
**Suy giảm theo hàm mũ** là sự giảm trong đó mọi thứ đang có mặt đều có cùng một tốc độ mất $g$, dù đang có bao nhiêu và dù chúng đã ở đó bao lâu. Phương trình tốc độ của nó là
$$ \frac{dc}{dt} = -g\,c. $$ {#eq:f5-03-decay}
:::

## Đường cong tuân theo định luật

Ta muốn biết nồng độ tại mỗi thời điểm, chứ không chỉ nó giảm nhanh chừng nào.

::: derivation der:f5-03-decay-solution (Lượng còn lại sau một thời gian) {lean="none: the uniqueness of solutions of linear equations is in Mathlib; the steps are written out here"}
*Bước 1. Đưa mọi thứ phụ thuộc vào $c$ về một vế.* Chừng nào $c$ còn lớn hơn không, ta có thể chia @eq:f5-03-decay cho nó. Lượng thay đổi theo thời gian, tính thành phần của lượng đang có, $(1/c)\,dc/dt$, luôn bằng $-g$.

*Bước 2. Nhận ra một đạo hàm ở vế trái.* Hãy so $c$ với giá trị ban đầu $c_0$. Tỉ số $c/c_0$ là một số thuần tuý, và theo quy tắc đạo hàm của hàm hợp, đạo hàm của logarit của nó theo thời gian bằng $1/c$ nhân với tốc độ thay đổi của $c$. Vậy
$$ \frac{d}{dt} \ln\frac{c}{c_0} = -g. $$

*Bước 3. Cộng dồn từ lúc đầu tới thời điểm $t$.* Logarit bắt đầu ở $\ln 1 = 0$ và giảm với tốc độ không đổi $g$, nên
$$ \ln\frac{c}{c_0} = -g\,t. $$

*Bước 4. Bỏ logarit đi.*
$$ c(t) = c_0\,e^{-g t}. $$ {#eq:f5-03-decay-solution}
:::

Hãy kiểm tra kết quả. Tại $t = 0$, hàm mũ bằng 1, và $c = c_0$. Còn đạo hàm của $c_0 e^{-gt}$ là $-g c$, đúng như định luật đòi hỏi.

Từ đây suy ra thời gian bán huỷ. Khi $c$ bằng một nửa $c_0$ thì $e^{-g t} = 1/2$, nên $g t = \ln 2$, và

$$ t_{1/2} = \frac{\ln 2}{g}. $$ {#eq:f5-03-half-life}

Giá trị ban đầu $c_0$ đã biến mất. Đi từ 4 xuống 2 lâu bằng đi từ 2 xuống 1, và bằng đi từ 0,2 xuống 0,1.

::: example ex:f5-03-coffee-at-seven (Cà phê lúc bảy giờ, đi ngủ lúc mười một giờ)
*Tốc độ.* Thời gian bán huỷ là $t_{1/2} = \qty{5.7}{h}$. Đảo @eq:f5-03-half-life lại: $g = \ln 2/t_{1/2} = \qty{0.122}{1/h}$.

*Còn lại bao nhiêu sau bốn giờ.* Giả sử lúc bảy giờ tối trong máu có $c_0 = \qty{4.0}{mg/L}$. Lúc mười một giờ thì $t = \qty{4.0}{h}$, và
$$ c = c_0\,e^{-g t} = \qty{2.46}{mg/L}. $$
Vậy vẫn còn khoảng 61 phần trăm. Lúc bảy giờ sáng, sau mười hai giờ, vẫn còn 23 phần trăm.

*Kiểm tra bằng cách chia đôi.* Mười hai giờ là 2,1 lần thời gian bán huỷ, và sau hai lần thì còn một phần tư.
:::

Có một con số thứ hai cho nhịp độ. Sau thời gian $1/g$, hàm mũ bằng $e^{-1}$, nên còn 37 phần trăm. Một bài tập ở cuối chương chỉ ra rằng $1/g$ cũng là thời gian trung bình mà một phân tử ở lại trong máu. Với caffeine, đó là 8,2 giờ. Thời gian lưu trung bình dài hơn thời gian bán huỷ, vì có một ít phân tử ở lại rất lâu.

## Người ta không ai giống ai

Tốc độ $g$ là một tham số, và nó khác nhau từ người này sang người khác. William Parsons và Allen Neims tìm thấy thời gian bán huỷ trung bình 3,5 giờ ở 13 người hút thuốc và 6,0 giờ ở 13 người không hút [@parsons1978]. Những phụ nữ uống thuốc tránh thai có oestrogen có trung bình 7,9 giờ, so với 5,4 giờ ở chín phụ nữ không uống [@abernethy1985]. Đây là trung bình của những nhóm nhỏ. Không ai đọc được thời gian bán huỷ của riêng mình từ đó.

Tốc độ $g$ còn giấu hai điều trong một con số: thể tích máu mà gan làm sạch trong mỗi giờ, chia cho thể tích mà caffeine lan ra khắp. Điều thứ nhất gọi là [[drug-clearance>|độ thanh thải]], một chủ đề của Tập H2.

Mô hình bỏ qua điều gì? Nó không nói gì về giờ đầu tiên, khi ruột vẫn còn đưa caffeine vào. Nó coi cơ thể như một cái hộp được khuấy đều. Và nó giả định rằng phần lớn enzyme còn rảnh. Mục sau chỉ cách thử điều này trên một tờ giấy.

::: check chk:f5-03-two-half-lives
Một chất có thời gian bán huỷ 6 giờ. Còn lại bao nhiêu sau 12 giờ, sau 18 giờ và sau 3 giờ? Đáp số cuối không phải là 75 phần trăm. Vì sao?
:::
