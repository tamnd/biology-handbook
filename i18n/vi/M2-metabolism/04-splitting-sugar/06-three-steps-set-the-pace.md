---
title: Ba bước quyết định nhịp
source: content/M2-metabolism/04-splitting-sugar/06-three-steps-set-the-pace.md
source_hash: "a73645fe"
translator: agent:m2-ch04
reviewed_by: ""
---

Hãy lấy một ít máu tươi, dừng mọi enzyme của nó lại cùng một lúc, và đo xem có bao nhiêu phân tử mỗi loại trên con đường. Shigeki Minakami và Haruhisa Yoshikawa làm điều đó năm 1966 [@minakami1966]. Trong một lít hồng cầu họ thấy 5 milimol glucose, nhưng chỉ có 38,5 micromol glucose 6-phosphate và 7 micromol fructose 1,6-bisphosphate. Đường chảy qua con đường này suốt ngày, vậy mà ở giữa đường hầu như chẳng có gì nằm lại.

Một năng lượng tự do chuẩn thuộc về một ống nghiệm mà không ai có: mỗi chất một mol trong một lít. Trong *tế bào* thì nó là bao nhiêu?

## Cách cân bằng bao xa?

Bạn đã biết hai con số từ Tập F2. [[equilibrium-constant|Hằng số cân bằng]] $K$ là tỉ số giữa sản phẩm và cơ chất khi đã yên. [[reaction-quotient|Thương số phản ứng]] $Q$ cũng là tỉ số ấy, nhưng ở lúc này. Khi $Q$ nhỏ hơn $K$, bước chạy tới, và năng lượng tự do cho mỗi mol là

$$\Delta G = RT \ln \frac{Q}{K}$$

Nói bằng lời: điều quan trọng là tế bào ở cách cân bằng bao xa, và về phía nào.

::: example ex:m2-04-hexokinase-in-the-cell (Bước 1 trong một hồng cầu)
*Lúc này.* $Q = \frac{[\text{glucose 6-phosphate}][\mathrm{ADP}]}{[\text{glucose}][\mathrm{ATP}]}$. Tính bằng micromol mỗi lít, đó là $38.5 \times 180/(5000 \times 1830) = 0.00076$.

*Khi đã yên.* Các tác giả lấy $K = 4000$. Vậy khi ấy, so với cơ chất, sản phẩm sẽ nhiều hơn hiện có năm triệu lần.

*Năng lượng tự do.* Ở 37 °C, $RT$ là 2,58 kilôjun mỗi mol. Logarit là $\ln(0.00076/4000) = -15.5$. Và $2.58 \times (-15.5) = -40$ kilôjun mỗi mol.

*Con số này chắc đến đâu?* $K$ rất khó đo khi còn lại ít cơ chất đến thế. Với giá trị chuẩn của Tập F2, bạn được khoảng \qty{-35}{kJ/mol}. Đằng nào thì bước này cũng dốc.
:::

Làm như thế cho từng bước, và bạn có bảng này. Bước 4 và 5 đứng chung, bước 6 và 7 cũng vậy, như trong bài báo. Từ bước 6 trở đi, mỗi giá trị tính cả hai nửa của glucose.

| Bước | $Q/K$ | $\Delta G$ trong hồng cầu, kJ cho mỗi mol glucose |
| --- | --- | --- |
| 1, hexokinase | 0,00000019 | −39,9 |
| 2, isomerase | 0,91 | −0,2 |
| 3, phosphofructokinase | 0,000044 | −25,9 |
| 4 và 5, aldolase và isomerase | 0,72 | −0,9 |
| 6 và 7, oxi hoá và ATP đầu tiên | 0,62 | −2,5 |
| 8, mutase | 0,81 | −1,1 |
| 9, enolase | 0,61 | −2,6 |
| 10, pyruvate kinase | 0,0026 | −30,8 |

Ba con số trong cột giữa rất nhỏ. Các số khác nằm giữa một nửa và một.

::: evidence ev:m2-04-staircase (Có phải bước nào cũng rơi một ít?)
*Câu hỏi.* Trong một tế bào sống, độ rơi từ glucose tới pyruvate được chia đều, hay vài bước chiếm phần lớn?

*Phương pháp.* Minakami và Yoshikawa đo các lượng trong hồng cầu của năm mẫu máu và so từng $Q$ với $K$ đã biết [@minakami1966].

*Đối chứng.* Một bước nhanh theo cả hai chiều phải khớp với $K$ của nó. Bước 2 khớp: lúc này là 0,41, còn khi đã yên là 0,45.

*Kết quả.* Hexokinase, phosphofructokinase và pyruvate kinase ở xa cân bằng. Chúng chiếm 96,6 trong 103,8 kilôjun, tức 93 phần trăm. Bảy bước còn lại chia nhau phần dư.

*Loại trừ.* Một cầu thang đều. Và bước 4 cùng bước 5, vốn đứng *lên dốc* 31 kilôjun trên giấy, lại chạy xuống trong tế bào.

*Còn bỏ ngỏ.* Hai giá trị, 1,3-bisphosphoglycerate và tỉ số giữa NAD và NADH, là do tính ra chứ không đo. Và hồng cầu không phải là cơ hay gan.
:::

Trong @fig:m2-04-staircase, cầu thang đứt nét có một ngọn đồi ở giữa. Cầu thang nét liền, của tế bào, đi xuống suốt dọc đường.

::: figure fig:m2-04-staircase {fig=m2-04-staircase width=1 alt="Hai cầu thang đi từ trái sang phải trên một trục năng lượng tự do từ 0 tới âm 110 kilôjun cho mỗi mol glucose. Đường liền, trong hồng cầu, rơi 40 ở bước 1, 26 ở bước 3 và 31 ở bước 10, và gần như phẳng ở giữa. Đường đứt, ở điều kiện chuẩn, rơi tới âm 37 sau bước 3, leo lên âm 6 sau bước 4 và 5, và kết thúc ở âm 81."}
Hai cầu thang năng lượng tự do cho một glucose. Nét đứt: ở điều kiện chuẩn, mọi chất ở 1 mol mỗi lít và pH 7. Nét liền: với các lượng có trong hồng cầu người. Cả hai được tính cho 37 °C từ các con số của Minakami và Yoshikawa [@minakami1966]. Bước 6 đến 10 được tính hai lần.
:::

## Một bậc phẳng nghĩa là gì

Một bước ở gần cân bằng không phải là một bước chậm. Đó là một bước chạy lui nhanh gần bằng chạy tới. Với một phản ứng một chặng, dòng chạy lui chia cho dòng chạy tới chính là $Q/K$. Với isomerase của bước 2, đó là 0,91. Vậy cứ 100 phân tử đi tới thì 91 phân tử quay lại, và con đường được chín.

Một bước như thế ít nắm được nhịp. Cho tế bào nhiều isomerase gấp đôi, và cả hai dòng đều tăng gấp đôi. Hiệu của chúng hầu như không đổi.

Ở một bước dốc, gần như không có gì quay lại, và chỉ có enzyme giữ dòng chảy. Khi nó nhanh lên hay chậm đi, cả con đường có thể đi theo. Vậy một bước dốc là một cái vòi *có thể có*. Nó nắm bao nhiêu phần của nhịp thì phải đo trong từng loại tế bào, và thường thì vài enzyme cùng chia nhau.

Khi con đường đã chạy ổn định, mọi bước chạy cùng một tốc độ, và những bước sau nhát cắt chạy nhanh gấp đôi tốc độ ấy. Không bước nào có một đám đông đứng chờ trước mặt.

## Bước cam kết

Glucose 6-phosphate đứng ở một ngã tư. Nó có thể đi tiếp con đường này. Trong nhiều tế bào nó còn có thể vào kho đường, tức glycogen (Chương 9), hoặc vào con đường làm ra các đường năm carbon (Chương 10). Fructose 1,6-bisphosphate thì đứng trên một con đường gần như không còn ngã rẽ.

::: definition def:m2-04-committed-step (Bước cam kết) {lean="none: a term of biochemistry"}
**Bước cam kết** của một con đường chuyển hoá là bước đầu tiên ở xa cân bằng mà sau nó phân tử không còn con đường nào khác đáng kể để đi.
:::

Với đường phân, đó là bước 3, với phosphofructokinase. Enzyme này lắng nghe tình trạng của tế bào. Các phân tử nhỏ ngồi ở một chỗ thứ hai trên nó và thay đổi hình dạng của nó, như bạn đã biết từ [[allosteric-regulation|điều hoà dị lập thể]] ở Tập M1. @fig:m2-04-pfk cho thấy bốn tín hiệu.

- *ATP làm nó chậm lại.* ATP vừa là cơ chất của enzyme vừa là tín hiệu. Một ít ATP làm phản ứng nhanh lên. Khi có nhiều, ATP ngồi cả vào chỗ thứ hai, và enzyme giữ đường kém chặt hơn.
- *AMP làm nó nhanh lên.* Khi AMP tăng thì ATP đang giảm.
- *Citrate làm một số dạng chậm lại.* Citrate là một phân tử của chu trình Krebs. Khi nó ứ lại, phía sau pyruvate đã có đủ nguyên liệu.
- *Fructose 2,6-bisphosphate làm nó nhanh lên.* Nó trông giống sản phẩm của bước 3, với một phosphate ở carbon 2 thay cho carbon 1. Nhưng nó không phải là một trạm của con đường. Một enzyme riêng làm ra nó, để làm tín hiệu, và ở gan các hormone thay đổi lượng của nó (Chương 9).

::: figure fig:m2-04-pfk {fig=m2-04-pfk width=1 alt="Bên trái, mỗi tín hiệu trong bốn tín hiệu nhân tốc độ của ba dạng phosphofructokinase của người lên bao nhiêu lần khi ít đường. AMP: cơ 0,75, gan 8,7, tiểu cầu 2,6. Fructose 2,6-bisphosphate: 1,8, 2,5 và 2,1. Citrate: 0,64, 1,0 và 0,22. ATP nhiều gấp đôi: 0,78, 0,69 và 0,50. Bên phải, tốc độ theo fructose 6-phosphate: dạng cơ tăng ngay, dạng gan và dạng tiểu cầu uốn thành chữ S và đạt nửa tốc độ muộn hơn khoảng chín lần."}
Ba dạng phosphofructokinase của người, đo cạnh nhau ở pH 7,4 và 25 °C. (a) Mỗi tín hiệu nhân tốc độ lên bao nhiêu lần khi có ít fructose 6-phosphate. Bên trái số 1 là làm chậm enzyme, bên phải số 1 là làm nó nhanh lên. (b) Tốc độ khi có ngày càng nhiều fructose 6-phosphate, vẽ từ các hằng số đo được [@fernandes2020].
:::

Người có ba dạng của enzyme này, đặt tên theo cơ, gan và tiểu cầu, và nhiều tế bào trộn chúng với nhau. AMP làm dạng gan nhanh lên gần chín lần khi ít đường, và ít thay đổi dạng cơ trong phép thử này. Citrate hãm dạng tiểu cầu và để dạng gan như cũ. Vậy "AMP bật phosphofructokinase" là một quy tắc tốt chứ không phải một định luật. Ở gan chuột cống, fructose 2,6-bisphosphate có tác dụng khi mới có vài micromol mỗi lít, và gỡ đi phần lớn cái phanh của ATP [@vanschaftingen1981].

## Một mất mát nhỏ thành một tín hiệu to như thế nào

Bản thân ATP giảm khi tế bào làm việc, nhưng nó chỉ giảm ít. Một enzyme giữ ba phân tử trong thế cân bằng: hai ADP thành một ATP và một AMP. Nhờ thế AMP thành một cái loa.

::: example ex:m2-04-loudspeaker (ATP bớt đi mười phần trăm)
Một ví dụ với những con số tự đặt, gần với số liệu của hồng cầu. ATP là 1,83 và ADP là 0,18 milimol mỗi lít. Khi cân bằng, AMP nhân ATP, chia cho bình phương của ADP, là một số cố định. Hãy lấy nó bằng 1.

*Trước.* AMP là $0.18 \times 0.18/1.83 = 0.018$. Cả ba cộng lại là 2,03.

*Sau.* Cho ATP giảm xuống 1,65, và giữ nguyên tổng. Khi ấy ADP là 0,317 và AMP là 0,061. ATP đã mất một phần mười, còn AMP đã lớn gấp $0.061/0.018 = 3.4$ lần.
:::

## Tắt một cái bơm, và xem đường chậm lại

Hồng cầu tiêu một phần đáng kể ATP của nó cho cái bơm đẩy sodium ra và kéo potassium vào. Giả sử bạn dừng cái bơm này. Nếu việc *dùng* ATP quyết định nhịp, con đường sẽ chậm lại.

::: evidence ev:m2-04-pump-off (Việc dùng ATP có quyết định nhịp không?)
*Câu hỏi.* Một hồng cầu có cắt ít đường hơn khi nó dùng ít ATP hơn không?

*Phương pháp.* Minakami và Yoshikawa giữ hồng cầu người đã rửa ở 37 °C với nhiều glucose trong một giờ. Một phần được thêm ouabain, một phân tử lấy từ thực vật có tác dụng chặn cái bơm [@minakami1966b].

*Đối chứng.* Cùng những tế bào ấy, không có ouabain.

*Kết quả.* Lactate giảm từ 1,97 xuống 1,13 micromol trong một giờ cho mỗi mililit tế bào, tức là ít hơn 43 phần trăm. Tỉ số giữa ATP và ADP tăng từ 4,6 lên 6,3. Các phân tử *trước* bước 3 ứ lại, và những phân tử gần cuối thì ít đi.

*Loại trừ.* Rằng glucose ở bên ngoài quyết định nhịp.

*Còn bỏ ngỏ.* Chỗ ứ trước bước 3 và chỗ thiếu sau nó chỉ về phosphofructokinase. Nhưng hexokinase cũng chậm lại.
:::

Vậy đây là một vòng khép kín mà không ai cầm lái. Cái bơm dùng ATP. ATP giảm một ít, AMP và phosphate tăng. Phosphofructokinase giữ đường chặt hơn, và ATP được làm ra nhanh hơn, cho đến khi dùng và cấp lại bằng nhau.

## Hai cửa bên

Đường sữa cho glucose và galactose, còn đường ăn cho glucose và fructose. Tất cả đều kết thúc trong cùng một con đường [@chandel2021].

*Galactose* thành glucose 6-phosphate sau vài bước. Nó nhập vào trước bước 3.

*Fructose* đi lối khác. Ở gan, một enzyme khác gắn phosphate vào carbon 1. Tiếp theo là một nhát cắt, và các mảnh nhập vào ở bước 5. Vậy ở gan, fructose vào *sau* bước 3, và cái vòi của phosphofructokinase không giữ nó lại.

::: check chk:m2-04-double-isomerase
Bạn tăng gấp đôi lượng enzyme của bước 2 trong một tế bào. Điều gì xảy ra với nhịp của con đường, và vì sao?
:::

::: check chk:m2-04-lactate-stops
Một bước có $Q/K = 0.5$. Cứ 100 phân tử đi tới thì bao nhiêu phân tử quay lại? Và khi $Q/K = 0.0026$ thì sao?
:::
