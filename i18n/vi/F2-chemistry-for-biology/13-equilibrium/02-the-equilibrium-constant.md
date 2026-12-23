---
title: Hằng số cân bằng
source: content/F2-chemistry-for-biology/13-equilibrium/02-the-equilibrium-constant.md
source_hash: f572d65c
translator: agent:f2-ch13
reviewed_by: ""
---

Một phản ứng đạt cùng một hỗn hợp cân bằng từ cả hai phía, như @sec:nothing-seems-to-change đã chỉ ra. Vậy sự cân bằng là một tính chất cố định của phản ứng, ở một nhiệt độ cho trước, và ta có thể đặt một con số cho nó. Con số trả lời một câu hỏi mộc mạc: khi phản ứng đã an định, có bao nhiêu sản phẩm so với chất phản ứng? Một phản ứng an định với nhiều sản phẩm đã đi được một quãng dài. Một phản ứng an định với ít sản phẩm thì hầu như chưa đi. Hằng số cân bằng đo quãng đó.

Hai nhà hoá học Na Uy, Cato Guldberg và Peter Waage, tìm ra quy tắc ấy vào năm 1864 [@atkins2016]. Với một phản ứng ở cân bằng, một tổ hợp nhất định của các nồng độ luôn cho ra cùng một giá trị, dù bạn bắt đầu với bao nhiêu mỗi chất. Lấy phản ứng tổng quát, với các chữ cái nhỏ thay cho các số trong phương trình đã cân bằng của Chương 8:
$$ a\,\mathrm{A} + b\,\mathrm{B} \rightleftharpoons c\,\mathrm{C} + d\,\mathrm{D}. $$
Tổ hợp giữ cố định là các nồng độ sản phẩm trên các nồng độ chất phản ứng, mỗi cái nâng lên luỹ thừa bằng số của nó trong phương trình.

::: definition def:f2-13-equilibrium-constant (Hằng số cân bằng) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
Với phản ứng đã cân bằng $a\,\mathrm{A} + b\,\mathrm{B} \rightleftharpoons c\,\mathrm{C} + d\,\mathrm{D}$ ở một nhiệt độ cố định, **hằng số cân bằng** là
$$ K = \frac{[\mathrm{C}]^c\,[\mathrm{D}]^d}{[\mathrm{A}]^a\,[\mathrm{B}]^b}, $$
trong đó mỗi $[\mathrm{X}]$ là nồng độ của chất ấy ở cân bằng. Các sản phẩm lên trên, các chất phản ứng xuống dưới, và mỗi số từ phương trình đã cân bằng trở thành một luỹ thừa. $K$ chỉ tuỳ vào phản ứng và nhiệt độ, không tuỳ vào các lượng bạn bắt đầu.
:::

Một vài quy tắc đi kèm định nghĩa. Mỗi nồng độ được lấy so với chuẩn một [[concentration|mol trên lít]], nên $K$ là một số thuần không có đơn vị. Một chất rắn nguyên chất hay một chất lỏng nguyên chất, như nước mà phản ứng chạy trong đó, được bỏ ra khỏi biểu thức, vì lượng của nó không thay đổi khi phản ứng chạy. Với một phản ứng giữa các chất khí, bạn có thể dùng [[partial-pressure|các áp suất riêng phần]] của Chương 9 thay cho các nồng độ, cho ra một hằng số viết là $K_p$. Ý tưởng là như nhau trong mọi trường hợp: một tỉ số cố định của các sản phẩm trên các chất phản ứng ở cân bằng.

## Giá trị cho bạn biết điều gì

Độ lớn của $K$ cho bạn biết ngay phản ứng đi xa đến đâu.

- Một $K$ lớn, cao hơn hẳn 1, nghĩa là tử của phân số lớn: ở cân bằng có nhiều sản phẩm và ít chất phản ứng. Phản ứng đi gần hết.
- Một $K$ nhỏ, thấp hơn hẳn 1, nghĩa là mẫu lớn: ở cân bằng có nhiều chất phản ứng và ít sản phẩm. Phản ứng hầu như không đi.
- Một $K$ gần 1 nghĩa là chất phản ứng và sản phẩm có mặt với lượng ngang nhau ở cân bằng.

Vậy một con số sắp các phản ứng vào những phản ứng chạy gần hết, những phản ứng hầu như không nhúc nhích, và những phản ứng an định ở lưng chừng. @sec:equilibrium-across-scales đặt một hàng những hằng số này cạnh nhau, từ sự tách nước, với một $K$ bé xíu, tới những phản ứng chạy suốt chặng.

## Tìm K từ một hỗn hợp đo được

Bạn tìm $K$ bằng cách để một phản ứng an định rồi đo cái có ở đó. Hãy làm thấu một trường hợp.

::: example ex:f2-13-hi (Hằng số cân bằng cho hydrogen iodide)
Hydrogen và iodine, đều là khí, kết hợp thành hydrogen iodide: $\mathrm{H_2} + \mathrm{I_2} \rightleftharpoons 2\,\mathrm{HI}$. Một bình kín được để cho tới khi nó an định. Các nồng độ ở cân bằng đo được là $[\mathrm{H_2}] = \qty{0.020}{mol/L}$, $[\mathrm{I_2}] = \qty{0.020}{mol/L}$ và $[\mathrm{HI}] = \qty{0.14}{mol/L}$ [@atkins2016]. Phương trình đã cân bằng có số 2 đứng trước HI, nên nồng độ của HI được bình phương, và H2 và I2 mỗi cái mang luỹ thừa 1:
$$ K = \frac{[\mathrm{HI}]^2}{[\mathrm{H_2}]\,[\mathrm{I_2}]} = \frac{(0.14)^2}{0.020 \times 0.020} = \frac{0.0196}{0.00040} \approx 49. $$
Vậy $K \approx 49$ cho phản ứng này ở nhiệt độ của bình. Giá trị cao hơn hẳn 1, nên ở cân bằng có nhiều hydrogen iodide hơn hẳn hydrogen hay iodine. Phản ứng đi gần hết chặng, nhưng không hết cả chặng: luôn còn lại một ít hydrogen và iodine.
:::

Cũng bình ấy, nếu bắt đầu bằng hydrogen iodide nguyên chất, sẽ an định ở cùng giá trị $K$. Đó là điểm cốt yếu của một hằng số: nó là một tính chất cố định của phản ứng. Bạn có thể bắt đầu với bất kì lượng nào bạn thích, nhưng khi hỗn hợp an định, cái tổ hợp này của các nồng độ luôn cho ra khoảng 49.

::: check chk:f2-13-write-k
Viết hằng số cân bằng cho phản ứng $\mathrm{N_2} + 3\,\mathrm{H_2} \rightleftharpoons 2\,\mathrm{NH_3}$, với mỗi nồng độ nâng lên đúng luỹ thừa.
:::

::: check chk:f2-13-large-small
Phản ứng P có $K = 1 \times 10^{6}$ và phản ứng Q có $K = 1 \times 10^{-6}$. Với mỗi phản ứng, hãy nói hỗn hợp cân bằng chứa phần lớn là chất phản ứng hay phần lớn là sản phẩm.
:::

::: check chk:f2-13-compute-k
Một phản ứng $\mathrm{A} \rightleftharpoons \mathrm{B}$ an định với $[\mathrm{A}] = \qty{0.10}{mol/L}$ và $[\mathrm{B}] = \qty{0.40}{mol/L}$. Tìm $K$, và nói sự cân bằng thiên về bên nào.
:::
