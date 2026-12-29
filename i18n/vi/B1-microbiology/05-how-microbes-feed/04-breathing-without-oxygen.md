---
title: Thở mà không có oxygen
source: content/B1-microbiology/05-how-microbes-feed/04-breathing-without-oxygen.md
source_hash: "78d20aa4"
translator: agent:b1-ch05
reviewed_by: ""
---

*Escherichia coli* sống trong ruột của bạn, nơi gần như không có oxygen. Ở đó nó thường gặp nitrate, thứ đến cùng rau và nước. Khi hết oxygen, nó chuyển sang nitrate và để lại nitrite [@openstaxmicro83]. Thức ăn vẫn thế, và con đường đến ATP cũng vậy. Chỉ bến cuối là đã đổi.

Trong ngôn ngữ của tế bào, thở không phải là đưa không khí vào ra. Một tế bào hô hấp khi nó gửi electron từ thức ăn đi dọc các chất mang trong màng đến một chất nhận từ bên ngoài. Trong tế bào của bạn, chất nhận là oxygen. Không nhất thiết phải như vậy.

::: definition def:b1-05-anaerobic-respiration (Hô hấp kị khí) {lean="none: a term of physiology"}
Trong **hô hấp kị khí**, tế bào chuyển electron dọc các chất mang của màng đến một chất nhận từ bên ngoài không phải là oxygen, ví dụ nitrate, sulfate, oxide sắt hay carbon dioxide. Nhờ đó nó thu được ATP.
:::

## Cùng một chuỗi, một đầu cuối khác

@fig:b1-05-electron-ends đặt hai đầu cuối cái trên cái dưới.

::: mechanism mech:b1-05-other-end (Tế bào thở bằng nitrate như thế nào)
1. Có oxygen: thức ăn đưa electron cho màng. Các electron đi từ chất mang này sang chất mang khác, và trên đường đi proton được chuyển ra ngoài. Cỗ máy cuối cùng đặt electron lên oxygen, và nước được tạo ra.
2. Không có oxygen: tế bào làm ra một cỗ máy cuối cùng khác, đặt electron lên nitrate. Các electron rơi một đoạn ngắn hơn. Vì thế ít proton ra ngoài hơn cho mỗi electron, và ít ATP được tạo ra hơn.

::: figure fig:b1-05-electron-ends {fig=b1-05-electron-ends width=1 alt="Hai dải màng. Ở hình a, thức ăn đưa electron cho một hàng gồm ba chất mang hình tròn. Đường đi của electron kết thúc ở oxygen, chất này thành nước, và bốn mũi tên cho thấy proton rời tế bào. Ở hình b, đường đi kết thúc ở một cỗ máy khác, vẽ hình vuông, nơi nitrate thành nitrite, và hai mũi tên cho thấy proton."}
Một chuỗi có hai đầu cuối. Số mũi tên cho biết nhiều hay ít proton, chứ không phải là số đếm.
:::
:::

Phần lớn các tế bào làm được cả hai thì dùng oxygen trước. Oxygen tác động lên những protein bật tắt các gene của những cỗ máy cuối cùng. Tập G2 kể điều đó diễn ra thế nào.

## Các chất nhận, từ tốt nhất đến nghèo nhất

Đây là những chất nhận quan trọng nhất trong bùn, mỗi chất có một vi sinh vật có thật. Phương trình nào cũng lấy hydrogen làm chất cho, để bạn so sánh được.

| Chất nhận | Vi sinh vật | Phương trình | Còn lại gì |
| --- | --- | --- | --- |
| nitrate | *Paracoccus denitrificans* | $\mathrm{2NO_3^- + 5H_2 + 2H^+ \rightarrow N_2 + 6H_2O}$ | khí nitrogen |
| sulfate | *Nitratidesulfovibrio vulgaris* | $\mathrm{SO_4^{2-} + 4H_2 + H^+ \rightarrow HS^- + 4H_2O}$ | sulfide |
| carbon dioxide | *Methanobacterium bryantii* | $\mathrm{CO_2 + 4H_2 \rightarrow CH_4 + 2H_2O}$ | methane |

*Paracoccus denitrificans* sống trong đất. Nó đưa nitrate xuống đến khí nitrogen qua bốn bước, và bước áp chót để lại nitrous oxide. Trong đất chua, bước cuối chạy kém, và nitrous oxide thoát ra. Đó là một khí nhà kính [@olaya2021].

*Nitratidesulfovibrio vulgaris*, mà sách cũ gọi là *Desulfovibrio vulgaris*, còn ăn mòn ống sắt, và việc đó làm ngành công nghiệp tốn nhiều tiền [@heidelberg2004].

Vi sinh vật thứ ba không phải là vi khuẩn mà là một vi khuẩn cổ. Cách sống của nó gọi là [[methanogenesis>|sự sinh methane]], và Tập B8 có một chương về nó.

## Một biểu đồ

Một tế bào thu được bao nhiêu? @fig:b1-05-energy-bars lần nào cũng lấy một mol hydrogen và cho thấy năng lượng tự do toả ra với từng chất trong bốn chất nhận.

::: figure fig:b1-05-energy-bars {fig=b1-05-energy-bars width=0.95 alt="Một biểu đồ có bốn cột nằm ngang. Trục là năng lượng tự do toả ra, tính bằng kilôjun cho mỗi mol hydrogen, từ 0 đến 250. Oxygen: 237. Nitrate thành khí nitrogen: 225. Sulfate thành sulfide: 38. Carbon dioxide thành methane: 33."}
Một mol hydrogen đáng giá bao nhiêu với bốn chất nhận. Các giá trị là năng lượng tự do chuẩn ở \qty{25}{°C} và pH 7, tính từ năng lượng tự do tạo thành trong bảng của một sách giáo khoa [@openstaxchemistryg].
:::

::: example ex:b1-05-read-the-bars (Đọc các cột)
*Hai nhóm.* Oxygen cho \qty{237}{kJ} và nitrate cho \qty{225}{kJ}. Tỉ số là $225/237 = 0.95$. Vậy nitrate gần tốt bằng oxygen. Sulfate cho \qty{38}{kJ}, và $38/237 = 0.16$. Carbon dioxide cho \qty{33}{kJ}, và $33/237 = 0.14$. Giữa cột thứ hai và cột thứ ba có một vách đá.

*Biểu đồ không nói gì?* Các cột đúng khi mỗi chất tan có một mol trong một lít. Trong bùn có ít hơn nhiều, và các cột ngắn thay đổi nhiều nhất vì điều đó. Chúng cũng không nói gì về tốc độ. Và không tế bào nào biến toàn bộ năng lượng ấy thành ATP.
:::

Trong bùn, các chất nhận được dùng hết theo thứ tự này: oxygen, rồi nitrate, rồi sulfate, và carbon dioxide sau cùng. Tế bào có chất nhận tốt hơn thu được nhiều ATP hơn từ cùng một thức ăn. Vì thế nó sinh ra nhiều tế bào hơn, và nó còn sống được bằng thứ thức ăn quá loãng đối với những tế bào khác. Hãy xét hydrogen.

::: example ex:b1-05-last-hydrogen (Ai lấy được chỗ hydrogen cuối cùng?)
Một tế bào thở bằng sulfate và một tế bào tạo methane cùng sống bằng hydrogen. Khi hydrogen trở nên khan hiếm, mỗi mol của nó đáng giá ít hơn. Ở \qty{25}{°C}, phần mất đi là \qty{5.708}{kJ/mol} cho mỗi bậc mười lần.

*Phần hơn.* Ở cùng lượng hydrogen, tế bào thở bằng sulfate nhận thêm $37.8 - 32.6 = 5.2$ kilôjun cho mỗi mol hydrogen.

*Phần hơn ấy đáng giá bao nhiêu?* Mức giảm hydrogen làm mất \qty{5.2}{kJ/mol} là
$$ 5.2/5.708 = 0.911 $$
bậc mười lần, tức là giảm $10^{0.911} = 8.1$ lần.

Vậy nơi có nhiều sulfate, những tế bào dùng sulfate có thể kéo hydrogen xuống còn một phần tám mức mà các tế bào tạo methane cần để có cùng phần lợi. Khi sulfate đã hết, đến lượt các tế bào tạo methane.
:::

Biển giàu sulfate, và bùn ở bờ biển có mùi sulfide. Một cái ao hay một ruộng lúa ngập nước có ít sulfate, và methane sủi lên từ bùn của nó.

Trong lọ của bạn, cùng thứ tự ấy xếp chồng từ trên xuống. Oxygen xuống được ít nhất. Bên dưới nó nitrate được dùng, rồi sulfate, và methane được tạo ra ở đáy. Rundell và các cộng sự tìm thấy gene của nhóm vi khuẩn cổ có loài tạo methane ở khá sâu dưới mặt bùn, ở \qty{8}{cm} [@rundell2014].

## Thở bằng gỉ sắt

Một chất nhận đã bị bỏ ra ngoài, vì nó không tan. Một tế bào có thể thở bằng chất rắn không?

::: evidence ev:b1-05-breathing-iron (Một tế bào có thở bằng gỉ sắt được không?)
*Câu hỏi.* Trong bùn không có oxygen, gỉ sắt biến thành sắt tan. Có tế bào nào kiếm sống bằng việc này, hay nó xảy ra kèm theo, do sulfide và các chất khác?

*Phương pháp.* Derek Lovley và Elizabeth Phillips lấy bùn từ sông Potomac ở Hoa Kỳ. Từ đó họ nuôi một vi khuẩn, GS-15, trong nước không có oxygen. Thức ăn duy nhất của nó là acetate, và chất nhận duy nhất là oxide sắt [@lovley1988].

*Đối chứng.* Họ đổi chất nhận và giữ nguyên phần còn lại. Oxide manganese và nitrate lần lượt thay chỗ của sắt. Rồi đến oxygen.

*Kết quả.* Với oxide sắt, các tế bào lớn lên, và acetate thành carbon dioxide. Oxide manganese và nitrate cũng dùng được. Với oxygen, các tế bào không lớn lên.

*Loại trừ.* Sắt không bị biến đổi bởi sulfide của vi khuẩn khác, vì mẻ cấy chỉ có một loại tế bào và không sống bằng gì khác. Phần lợi đến từ cặp acetate và oxide sắt.

*Còn bỏ ngỏ.* Các phép thử này không cho thấy electron đi từ bên trong tế bào đến một hạt gỉ bên ngoài bằng cách nào. Công trình về sau tìm thấy các chất mang ở mặt ngoài tế bào.
:::

GS-15 nay được gọi là *Geobacter metallireducens*. Khi toàn bộ sắt ra ở dạng tan, cách sống của nó là

$$ \mathrm{CH_3COO^- + 8Fe(OH)_3 + 15H^+ \rightarrow 2HCO_3^- + 8Fe^{2+} + 20H_2O} $$

Hãy đặt nó cạnh *Sideroxydans lithotrophicus* của mục trước. Loài này biến sắt tan thành gỉ, ở ranh giới của oxygen. Loài kia biến gỉ thành sắt tan, trong bóng tối bên dưới. Mỗi loài làm ra thức ăn cho loài kia. Gỉ cho bao nhiêu năng lượng còn tuỳ loại gỉ và tuỳ lượng sắt đã tan sẵn, nên nó không có trong biểu đồ.

## Lên men là chuyện khác

Nấm men trong bột nhào, khi hết oxygen, sống mà không có chất nhận nào từ bên ngoài:

$$ \mathrm{C_6H_{12}O_6 \rightarrow 2C_2H_5OH + 2CO_2} $$

Ở đây đường vừa là chất cho vừa là chất nhận. Một phần của nó mất electron và thành carbon dioxide, phần kia nhận electron và thành ethanol. Không có electron nào đi qua màng đến một chất nhận bên ngoài. Đây là [[fermentation>|lên men]].

::: compare cmp:b1-05-three-ways (Ba cách dùng đường)
| | Hô hấp với oxygen | Hô hấp kị khí | Lên men |
| --- | --- | --- | --- |
| Chất nhận cuối cùng | oxygen | nitrate, sulfate, oxide sắt, carbon dioxide | một phần của chính thức ăn |
| Chất mang trong màng | có | có | không cần cho việc tạo ATP |
| Thức ăn còn lại gì | carbon dioxide và nước | carbon dioxide, và thường có acetate | ethanol, các acid, hydrogen |
| Ví dụ | *Escherichia coli* trong bình lắc | *Paracoccus denitrificans* trong đất ướt | *Saccharomyces cerevisiae* trong bột nhào |
:::

Sinh vật lên men để lại phần lớn năng lượng trong chất thải, vì ethanol vẫn cháy được. Trong bùn, chất thải của loài này là thức ăn của loài kế tiếp.

::: check chk:b1-05-respire-or-ferment
Đây là gì: hô hấp với oxygen, hô hấp kị khí hay lên men? (a) Một vi khuẩn biến lactate thành acetate, và sulfate thành sulfide. (b) Một vi khuẩn trong sữa biến đường thành lactic acid. (c) Một vi khuẩn biến acetate thành carbon dioxide, và nitrate thành khí nitrogen.
:::
