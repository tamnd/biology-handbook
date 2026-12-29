---
title: Sức trương nước giữ cho lá đứng
source: content/P1-plant-biology/02-walls-plastids-and-a-large-vacuole/04-turgor-holds-the-leaf.md
source_hash: "f0157459"
translator: agent:p1-ch02
reviewed_by: ""
---

Hãy cầm một đầu của một cọng cần tây tươi. Nó chìa thẳng ra như cái thước. Hãy cầm một cọng đã nằm trên bàn hai ngày, và nó oằn xuống. Nó vẫn có những tế bào ấy, những sợi dai ấy và những cái thành ấy, chỉ ít nước hơn.

Lốp xe đạp xẹp thì lún dưới ngón tay cái của bạn, còn lốp căng thì không. Cao su của nó không chắc hơn. Nó bị *kéo giãn*. Tế bào thực vật cũng bị kéo giãn như thế, bằng nước.

## Áp suất ấy và nơi nó sinh ra

::: definition def:p1-02-turgor-pressure (Áp suất trương nước) {lean="none: names a quantity that is measured in cells, there is nothing to prove"}
**Áp suất trương nước** của một tế bào, $P$, là áp suất của chất lỏng bên trong tế bào trừ đi áp suất của chất lỏng hoặc không khí bên ngoài. Phần bên trong ép vào thành bằng áp suất ấy, và thành ép ngược lại.
:::

Áp suất bắt đầu từ [[osmosis|thẩm thấu]]. Tế bào chứa nhiều hạt hoà tan hơn nước trong các thành quanh nó. Vì thế nước đi vào. Một tế bào động vật sẽ phồng lên cho đến khi vỡ. Tế bào thực vật phồng lên cho đến khi thành của nó căng. Lúc đó thành siết phần bên trong, và áp suất này đẩy nước ra. Tế bào nhận nước ngày càng ít, cho đến khi nước đi ra bằng nước đi vào.

C1 đã đặt tên cho độ lớn của sức kéo nước: áp suất thẩm thấu $\Pi$. Khi cân bằng, áp suất trương nước bù đúng phần chênh giữa áp suất thẩm thấu bên trong và bên ngoài:
$$ P = \Pi_{\mathrm{in}} - \Pi_{\mathrm{out}}. $$ {#eq:p1-02-turgor}

Nói bằng lời: muối kéo mạnh bao nhiêu thì thành phải đẩy mạnh bấy nhiêu. Trong nước tinh khiết, nơi $\Pi_{\mathrm{out}} = 0$, áp suất trương nước lớn đến mức tối đa.

::: example ex:p1-02-cell-in-three-glasses (Một tế bào trong ba cốc)
Một tế bào có áp suất thẩm thấu bên trong \qty{0.6}{MPa}, một giá trị tròn được chọn cho ví dụ này. Hãy coi như nó hầu như không đổi khi có ít nước đi vào hoặc đi ra.

Trong nước tinh khiết, $P = \qty{0.6}{MPa} - 0 = \qty{0.6}{MPa}$.

Trong một dung dịch đường loãng có \qty{0.2}{MPa}, $P = \qty{0.6}{MPa} - \qty{0.2}{MPa} = \qty{0.4}{MPa}$. Tế bào mềm hơn.

Trong một dung dịch có \qty{0.6}{MPa}, $P = 0$. Thành chùng. Trong dung dịch đậm hơn nữa, tế bào co lại và rời khỏi thành.
:::

Một megapascal là áp suất gấp mười lần áp suất không khí ở mực nước biển. Chiếc lá so với cái lốp thì thế nào? Lốp ô tô được bơm đến khoảng \qty{0.22}{MPa} trên áp suất không khí; hãy xem nhãn ở mặt trong cửa xe để biết giá trị đúng. Léna Beauzamy và cộng sự đã gom các số đo ở thực vật, và @fig:p1-02-probe cho thấy những phép đo tốt nhất được làm ra sao. Các số ấy lên đến \qty{2}{MPa} [@beauzamy2014].

| Tế bào | Áp suất trương nước, tính bằng MPa |
| --- | --- |
| lá *Arabidopsis thaliana* | 0,18 |
| ống phấn của loa kèn | khoảng 0,21 |
| lớp da rễ *Arabidopsis thaliana* | 0,3 đến 0,6 |
| thân cây mầm đậu tương | 0,4 đến 0,46 |
| hành tây | 0,8 đến 0,9 |

Vậy một chiếc lá mềm có thể có áp suất gần bằng cái lốp, và củ hành có áp suất gấp khoảng bốn lần. Đó là câu trả lời cho tiên đoán thứ nhất của bạn. Mỗi giá trị thuộc về một cây ở một trạng thái. Lá lúc giữa trưa có ít hơn chính chiếc lá ấy lúc rạng đông.

## Thành phải chịu được nó

Nếu áp suất cao như thế, vì sao tế bào không vỡ? Một lớp vỏ mỏng chịu được áp suất cao khi thứ nó bọc thì nhỏ. Hãy coi một tế bào dài là một cái ống có bán kính $r$, chứa đầy chất lỏng ở áp suất $P$, với thành dày $t$.

::: derivation der:p1-02-hoops (Thành bị kéo mạnh bao nhiêu) {lean="none: a balance of two forces on a cut, with the shape taken as an assumption"}
Hãy cắt ống làm hai theo chiều dài, trong đầu. Chất lỏng đẩy hai nửa rời nhau. Nó đẩy lên một dải rộng bằng ống, $2r$. Với một đoạn dài $L$, lực bằng áp suất nhân diện tích, $P \times 2rL$.

Hai mép cắt của thành giữ hai nửa lại với nhau. Mỗi mép có diện tích $tL$. Gọi lực kéo trên mỗi mét vuông thành bị cắt là $\sigma$. Khi đó thành giữ lại bằng $\sigma \times 2tL$. Hai lực bằng nhau, nên
$$ \sigma_{\mathrm{round}} = \frac{P r}{t}. $$ {#eq:p1-02-round}

Bây giờ hãy cắt ngang ống. Chất lỏng đẩy lên một hình tròn có diện tích $\pi r^2$. Thành giữ lại bằng một vành dài $2 \pi r$ và dày $t$. Vậy $P \pi r^2 = \sigma \times 2 \pi r t$, và
$$ \sigma_{\mathrm{along}} = \frac{P r}{2t}. $$ {#eq:p1-02-along}

Thành bị kéo theo chiều vòng quanh tế bào mạnh gấp đôi so với theo chiều dọc. Trong hai công thức, *round* là vòng quanh và *along* là dọc theo.
:::

Bạn đã thấy kết quả ấy trên đĩa. Cây xúc xích luộc quá nóng nứt dọc chứ không nứt ngang. Lớp vỏ rách ở nơi nó bị kéo mạnh nhất.

::: example ex:p1-02-pull-in-the-wall (Lực kéo trong thành của một tế bào)
Hãy lấy $P = \qty{0.5}{MPa}$, $r = \qty{20}{\micro m}$ và $t = \qty{0.2}{\micro m}$. Theo chiều vòng quanh tế bào, thành bị kéo với
$$ \sigma_{\mathrm{round}} = \frac{P r}{t} = \qty{50}{MPa}, $$
và theo chiều dọc với 25. 50 megapascal là gì? Đó là 50 niutơn trên mỗi milimét vuông: một túi \qty{5}{kg} treo ở một sợi dây có tiết diện một milimét vuông. Cellulose chịu được. Lớp màng mỏng như bong bóng xà phòng thì không.

Một tế bào có bán kính bằng nửa, cùng thành và cùng áp suất, sẽ bị kéo bằng nửa. Vì thế tế bào nhỏ sống được với thành mỏng.
:::

Hãy nhớ con số hai lần ấy. Nó đặt ra một câu hỏi khó chịu: nếu thành bị kéo mạnh nhất theo chiều vòng quanh, vì sao thân cây dài ra mà không béo ra? @sec:growing-by-taking-up-water trả lời câu ấy.

## Điều gì xảy ra khi lá héo

Chiếc lá rủ xuống, và một cốc nước đưa nó trở lại. @fig:p1-02-wilting-strip cho thấy bốn bước.

::: mechanism mech:p1-02-wilting (Lá héo và đứng dậy như thế nào)
1. Các tế bào đầy. Mỗi tế bào đều căng và ép vào các tế bào bên cạnh. Chiếc lá chống lại được sức kéo của chính trọng lượng nó.
2. Lá mất nước vào không khí khô nhanh hơn nhận nước qua cuống. Mỗi tế bào co lại một chút. Các thành bớt căng, và áp suất giảm mạnh.
3. Áp suất gần bằng không. Các thành không còn đẩy vào nhau. Từng hàng tế bào oằn đi, và chiếc lá rủ xuống.
4. Nước lại đến qua cuống. Các tế bào vẫn giữ muối của chúng, nên nước đi vào bằng thẩm thấu. Các thành căng lên, và chiếc lá đứng thẳng.

::: figure fig:p1-02-wilting-strip {fig=p1-02-wilting-strip width=1 alt="Bốn hình, mỗi hình có một chiếc lá nhỏ ở bên trái và ba tế bào của nó ở bên phải. Hình a: lá đứng, và những mũi tên ngắn trong các tế bào căng tròn đẩy vào thành. Hình b: lá cong xuống, và những mũi tên xanh lam mảnh rời các tế bào. Hình c: lá rủ, và thành của các tế bào nhăn. Hình d: lá lại đứng, và những mũi tên xanh lam mảnh đi vào các tế bào căng tròn."}
Một chiếc lá mất thế đứng rồi lấy lại được. Bên trái là chiếc lá. Bên phải là ba tế bào của nó. Mũi tên xanh lam là nước, và mũi tên đen là áp suất lên thành. Đây là hình vẽ, và độ co của các tế bào được vẽ quá lớn.
:::
:::

Bước 4 có một điều kiện. Các màng phải còn nguyên. Nếu chiếc lá khô quá mức hoặc bị đông đá, màng rách và muối chảy ra ngoài. Khi đó nước không trở lại bằng thẩm thấu được nữa. Vậy một chiếc lá rủ có thể còn sống hoặc đã chết, và một cốc nước cho biết điều nào đúng.

## Mất ít, sụt nhiều

Chiếc lá ở mục đầu của chúng ta mất một phần mười nước và mất hết thế đứng. Một mô hình cho thấy vì sao ít như thế là đủ, và @fig:p1-02-pressure-curve vẽ nó ra.

::: model mod:p1-02-slack (Nước đã mất và áp suất còn lại) {lean="none: a straight line taken as an assumption"}
*Giả thiết.* Lúc đầu tế bào đầy, với áp suất trương nước $P_0$. Thành của nó xử sự như một cái lò xo, nên áp suất giảm theo một đường thẳng khi nước mất đi. Áp suất về không khi tế bào đã mất phần $w_0$ của lượng nước. Không có chất hoà tan nào vào hoặc ra.

*Kết quả.* Khi tế bào đã mất phần $w$ của lượng nước, áp suất là
$$ P(w) = P_0 \left( 1 - \frac{w}{w_0} \right) \qquad \text{for } w \le w_0. $$ {#eq:p1-02-slack}
Lúc này muối nằm trong ít nước hơn, nên áp suất thẩm thấu bên trong tăng lên
$$ \Pi_{\mathrm{in}}(w) = \frac{\Pi_0}{1 - w}. $$ {#eq:p1-02-crowded}

*Khi nào mô hình sai.* Một cái thành thật càng căng thì càng cứng, nên đường thật bị cong. Phần $w_0$ khác nhau giữa các loài cây và giữa các lá của một cây. Các tế bào của một chiếc lá không mất nước nhanh như nhau.
:::

::: figure fig:p1-02-pressure-curve {fig=p1-02-pressure-curve width=0.9 alt="Một đồ thị của áp suất tính bằng megapascal theo phần nước đã mất, từ 0 đến 10 phần trăm. Một đường ghi áp suất trương nước đi thẳng xuống từ 0,6 đến 0. Một đường đứt ghi áp suất thẩm thấu bên trong đi lên chậm từ 0,6 đến 0,67."}
Mô hình của @mod:p1-02-slack với những giá trị được chọn: áp suất trương nước \qty{0.6}{MPa} khi đầy, và thành chùng sau khi mất 10 phần trăm. Áp suất trương nước giảm đến không trong khi áp suất thẩm thấu hầu như không đổi.
:::

Hãy lấy áp suất trương nước và áp suất thẩm thấu đều bằng \qty{0.6}{MPa} trong tế bào đầy, và $w_0 = 0.10$, như trong hình. Sau khi mất 5 phần trăm, dấu ngoặc trong @eq:p1-02-slack là $1 - 0.05/0.10 = 0.5$. Vậy một nửa áp suất đã mất cùng với một phần hai mươi lượng nước, và còn lại \qty{0.30}{MPa}. Ở 10 phần trăm thì không còn gì, trong khi áp suất thẩm thấu chỉ tăng đến $0.60/0.90 = 0.67$ megapascal. Thế đứng của chiếc lá dựa vào độ căng của các thành và hầu như không dựa vào độ đậm của dịch bên trong.

## Làm sao ta biết? Một cái kim trong tế bào

::: evidence ev:p1-02-probe (Áp suất ấy có thật, hay chỉ được tính ra?)
*Câu hỏi.* @eq:p1-02-turgor cho ra một áp suất từ muối. Một tế bào sống có áp suất ấy không?

*Phương pháp.* Dieter Hüsken, Ernst Steudle và Ulrich Zimmermann kéo một ống thuỷ tinh thành một đầu nhọn mảnh có lỗ mở, đổ đầy dầu vào và nối nó với một áp kế. Họ đẩy đầu nhọn vào một tế bào của quả ớt ngọt. Dịch của tế bào đẩy dầu lùi lại. Rồi họ tăng áp suất trong dầu cho đến khi ranh giới giữa dầu và dịch trở về đầu nhọn, và họ đọc áp kế [@husken1978].

*Đối chứng.* Khi ranh giới được giữ ở đầu nhọn, tế bào không mất dịch vào ống, nên cái kim không làm áp suất hạ xuống. Về sau có một phép kiểm tra độc lập. Hiroshi Nonami và Ernst-Detlef Schulze đo áp suất và muối trong từng tế bào của *Tradescantia virginiana*. Tổng của chúng khớp với một phương pháp không cần kim [@nonami1989].

*Kết quả.* Áp suất ấy có thật. Áp kế đọc nó với sai số nhỏ hơn \qty{0.005}{MPa}, và nó thay đổi theo khi nước đi vào hoặc đi ra.

*Loại trừ.* Khả năng chiếc lá cứng chỉ vì các thành của nó cứng, như ở một cọng sậy khô.

*Còn bỏ ngỏ.* Đầu kim rộng vài micrômét, nên không đo được những tế bào nhỏ nhất theo cách này. Và kim nào cũng làm tế bào bị thương. Với ống phấn của loa kèn, hai phương pháp cho 0,21 và \qty{0.79}{MPa} [@beauzamy2014]. Phần bài tập hỏi vì sao.
:::

::: figure fig:p1-02-probe {fig=p1-02-probe width=1 alt="Hai hình. Trong mỗi hình, đầu của một ống thuỷ tinh mảnh nằm trong một tế bào thực vật. Hình a: ranh giới giữa dầu màu vàng và dịch màu xanh lam nằm lùi sâu trong ống. Hình b: một pít tông đã đẩy ranh giới về đầu ống, và một áp kế chỉ áp suất."}
Kim đo áp suất. (a) Dịch của tế bào đẩy dầu lùi vào trong ống. (b) Pít tông đưa ranh giới về đầu ống. Lúc này áp suất trong dầu bằng áp suất trong tế bào, và áp kế chỉ áp suất ấy. Đây là hình vẽ, không theo tỉ lệ.
:::

Cây còn có những cách khác để đứng: gỗ, sợi dai và ống rỗng, sẽ đến ở Chương 3 và Chương 6. Khi không có chúng, sức trương nước giữ cho xà lách, cây mầm, cánh hoa và những đỉnh chồi mềm đứng được. Tập P2 đặt muối và áp suất vào một đại lượng, [[water-potential>|thế nước]].

## Làm thử: độ rủ của một thanh cần tây

::: lab lab:p1-02-droop-of-a-strip (Độ rủ của một thanh cần tây) {kind=home kit=kitchen hazard=1 minutes=120 days=1 replicates=5 people=none organisms="apium-graveolens" control="năm thanh từ cùng những cọng ấy, ngâm trong nước thường cùng thời gian"}
*Câu hỏi.* Cọng cần tây có mất độ cứng khi nước muối rút nước ra khỏi nó không, và nó có lấy lại được không?

*Dự đoán của bạn.* Hãy ghi ra đầu thanh sẽ rủ xuống bao nhiêu xentimét sau một giờ trong nước muối, và sau một giờ trong nước thường.

::: safety
Hãy cắt trên thớt, lưỡi dao hướng ra xa ngón tay, và đừng để ai chạy trong bếp. Trẻ em cắt khi có người lớn ở bên cạnh. Lau ngay nước đổ ra sàn. Không ăn thứ gì trong thí nghiệm này.
:::

*Bạn cần.* Ba cọng cần tây tươi, một con dao và một cái thớt, một cái thước, hai đĩa phẳng, muối ăn, một thìa cà phê, một quyển sách nặng, băng dính và một cái đồng hồ.

*Các bước.*

1. Cắt mười thanh dọc theo cọng, mỗi thanh dài \qty{12}{cm}, rộng \qty{1}{cm} và dày bằng cọng. Hãy làm chúng giống nhau nhất có thể.
2. Kẻ một vạch ở \qty{4}{cm} trên mỗi thanh. Đánh số các thanh từ 1 đến 10 bằng mẩu băng dính.
3. Đặt thanh 1 lên bàn, vạch nằm đúng mép bàn, để \qty{8}{cm} chìa ra ngoài. Đặt quyển sách lên đầu ngắn. Đo xem đầu kia rủ xuống dưới mặt bàn bao xa. Làm như thế với cả mười thanh.
4. Bốc thăm: năm thanh vào đĩa A và năm thanh vào đĩa B.
5. Đổ vào đĩa A nửa lít nước máy đã hoà \qty{15}{g} muối, tức hai thìa cà phê rưỡi gạt ngang.
6. *Đối chứng.* Đổ vào đĩa B nửa lít cùng loại nước máy, không có muối.
7. Đợi một giờ. Thấm khô các thanh bằng khăn và đo lại độ rủ của cả mười. Hãy nhờ một người bạn không biết thanh nào ở đĩa nào đo giúp.
8. Đặt năm thanh đã ngâm muối vào nước thường mới thêm một giờ nữa và đo một lần nữa.

*Từ độ rủ đến câu trả lời.* Với mỗi thanh, lấy độ rủ sau trừ độ rủ trước. Viết năm mức thay đổi của A và năm của B thành hai cột, rồi đánh dấu chúng trên cùng một trục số. Hai nhóm có chồng lên nhau không? Sau đó xem bao nhiêu phần độ rủ đã biến mất ở bước 8.

*Điều gì có thể sai.* Thanh có nhiều sợi dai cứng hơn thanh có ít, và việc bốc thăm trải điều này ra cả hai đĩa. Hãy đặt mọi thanh cùng một mặt lên trên. Muối cũng có thể đã làm hại các màng. Khi ấy các thanh vẫn mềm ở bước 8.

*Dọn dẹp.* Các thanh cần tây cho vào đống ủ phân hoặc thùng rác nhà bếp, không để lên đĩa ăn. Đổ nước muối xuống bồn rửa, không đổ vào bồn hoa.
:::

::: check chk:p1-02-half-and-half
Một tế bào có $\Pi_{\mathrm{in}} = \qty{0.9}{MPa}$ nằm trong một dung dịch có \qty{0.35}{MPa} và đã đạt cân bằng. Áp suất trương nước của nó lớn bao nhiêu?
:::

::: check chk:p1-02-frozen-lettuce
Một lá xà lách bị đông đá rồi tan ra. Nó rủ xuống, và không đứng dậy trong nước. Nó đã mất gì: các thành, muối hay nước?
:::
