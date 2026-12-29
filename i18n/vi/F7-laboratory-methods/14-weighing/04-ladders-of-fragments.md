---
title: Những cái thang của các phần vỡ
source: content/F7-laboratory-methods/14-weighing/04-ladders-of-fragments.md
source_hash: "50119f61"
translator: agent:f7-ch14
reviewed_by: ""
---

Một chuỗi hạt nằm trong hộp kín, và bạn chỉ được cân cái hộp. Bạn biết thêm chẳng bao nhiêu. Bây giờ ai đó làm đứt chuỗi ở một chỗ, và bạn cân cả hai phần. Một chuỗi khác cùng loại đứt ở chỗ kế bên, và bạn lại cân. Sau nhiều chuỗi, bạn nói được hạt nào nằm ở đâu.

Cái máy cũng làm như vậy. Nó cân *hai lần*, và giữa hai lần cân nó làm vỡ peptide, như trong @fig:f7-14-two-weighings.

## Hai lần cân và một cú va

::: mechanism mech:f7-14-two-weighings (Cân, chọn, làm vỡ, cân)
1. *Cân tất cả.* Nhiều peptide bay vào, và máy ghi một biểu đồ của chúng.
2. *Chọn một.* Máy chọn một đỉnh. Các điện trường cho những ion có tỉ số này đi qua, còn những ion khác đâm vào tường.
3. *Làm vỡ.* Các peptide được chọn bay vào một chút khí. Chúng va vào các phân tử khí, bị lắc mạnh, và phần lớn vỡ một lần, ở một trong những liên kết giữa hai amino acid.
4. *Cân các phần.* Máy ghi biểu đồ thứ hai, và biểu đồ này chỉ chứa các phần của peptide được chọn.

::: figure fig:f7-14-two-weighings {fig=f7-14-two-weighings width=1 alt="Bốn khung. 1: những chuỗi hạt ngắn bay vào. 2: một loại đi qua khe trên bức tường. 3: các chấm khí làm nó vỡ thành nhiều phần. 4: biểu đồ của các phần. Bên dưới, GTDVQAWIR là chín hạt, gãy giữa V và Q, với tên b4 cho phần đầu và y5 cho phần cuối."}
Phía trên, hai lần cân. Phía dưới, một peptide bị vỡ và tên của hai phần. Biểu đồ trong khung 4 là biểu đồ đo được của chính peptide này.
:::
:::

::: definition def:f7-14-tandem (Phổ khối hai lần) {lean="none: a term of laboratory work"}
Một **phổ khối hai lần** là biểu đồ của các phần vỡ sinh ra từ những ion đã được chọn theo tỉ số khối lượng trên điện tích rồi bị làm vỡ. Nó thuộc về một tỉ số được chọn, và thông thường thuộc về một peptide.
:::

*Đầu* của peptide là phía có nhóm amino tự do, và ta viết nó bên trái. Phần giữ được đầu gọi là b, và phần giữ được cuối gọi là y. Một con số đếm các amino acid trong phần ấy. Vậy b$_4$ là bốn chữ đầu, và y$_5$ là năm chữ cuối. Các tên này bắt nguồn từ một đề nghị năm 1984 [@roepstorff1984].

Chỉ phần nào có điện tích mới được nhìn thấy. Khi peptide có hai proton, thường mỗi phần mang theo một, và cả hai đều thấy được.

Khối lượng của chúng suy ra từ bảng ở @sec:peptides-from-one-cut. Một phần y là một peptide nhỏ có hai đầu nguyên vẹn, nên hãy cộng các gốc, một phân tử nước và một proton. Một phần b đã mất nước ở đầu gãy, nên hãy cộng các gốc và một proton.

::: example ex:f7-14-b-and-y (Hai phần của GTDVQAWIR)
*Phần y$_5$ là QAWIR.* Các gốc: $128.06 + 71.04 + 186.08 + 113.08 + 156.10 = 654.36$. Thêm nước và một proton: $654.36 + 18.01 + 1.01 = 673.38$. Tệp mở có đỉnh cao nhất ở 673,378.

*Phần b$_4$ là GTDV.* Các gốc: $57.02 + 101.05 + 115.03 + 99.07 = 372.17$. Thêm một proton: $372.17 + 1.01 = 373.18$. Tệp có một đỉnh ở 373,172. Chữ số cuối lệch vì ta đã làm tròn các gốc.

*Điều cần nhớ.* Phần y có nước, còn phần b thì không.
:::

::: check chk:f7-14-y-one
Hãy tính y$_1$ của một peptide kết thúc bằng R, và của một peptide kết thúc bằng K. Vì sao hai đỉnh này có ích trong mọi phổ của peptide từ trypsin?
:::

## Đọc bốn chữ cái

@fig:f7-14-spectrum là một phổ khối hai lần có thật từ tệp mở, của các ion được chọn ở 877,42 vào phút 23,4 [@pridepxd037983]. Phổ có 271 đỉnh, và mười bốn đỉnh trong số đó tạo thành một cái thang.

::: figure fig:f7-14-spectrum {fig=f7-14-spectrum width=1 alt="Chiều cao từ 0 đến 100 theo m/z từ 100 đến 1600. Mười bốn đỉnh lam mang tên y1 đến y14, từ 175 đến 1539, và y8 ở 900,5 cao nhất. Các đỉnh đỏ nhỏ là phần b. Các đỉnh xám không có tên. Phía trên, mỗi bậc nối một đỉnh y với đỉnh kế tiếp, với các chữ S, N, I, Q, L, I, G, bốn dấu hỏi, G và D."}
Phổ đo được của một peptide từ lysozyme gà mái, lần quét 10226 của tệp mở. Chiều cao tính bằng phần trăm của đỉnh cao nhất. Lam: các phần giữ phía cuối của peptide. Đỏ: các phần giữ phía đầu. Bốn bậc có dấu hỏi là dành cho bạn.
:::

Từ y$_1$ đến y$_2$ có thêm một amino acid. Vậy *bậc* giữa chúng là khối lượng của một gốc, và bảng cho biết chữ của nó. Nước và proton có mặt trong cả hai phần nên triệt tiêu nhau.

Lấy bậc đầu: $262.15 - 175.12 = 87.03$, là S. Bậc kế tiếp là $376.19 - 262.15 = 114.04$, là N. Còn y$_1$ ở 175,12 là một chữ R, như bạn đã tính trong câu tự kiểm. Vậy peptide kết thúc bằng N, S, R. Ta đọc *từ cuối lên đầu*.

Giờ đến lượt bạn. Đây là năm đỉnh quanh các dấu hỏi.

| Đỉnh | y$_8$ | y$_9$ | y$_{10}$ | y$_{11}$ | y$_{12}$ |
| --- | --- | --- | --- | --- | --- |
| $m/z$ | 900,53 | 1063,59 | 1178,62 | 1279,67 | 1366,70 |

::: check chk:f7-14-four-letters
Hãy tính bốn bậc và tìm từng chữ trong bảng ở @sec:peptides-from-one-cut. Rồi viết bốn chữ theo thứ tự chúng đứng trong peptide, phía đầu trước.
:::

Bạn vừa đọc một đoạn của một protein. Cả cái thang có 13 bậc. Cỗ máy năm 1967 cho [[edman-degradation>|phép phân cắt Edman]] đọc chừng ấy chữ trong một ngày (Tập M1).

## Nơi cái thang bị khuyết

Hãy nhìn lại hình. Đỉnh y$_{15}$ không có. Vậy hai chữ đầu, N và T, chỉ hiện ra như một cặp: phần b$_2$ màu đỏ ở 216,10 là tổng của chúng cùng một proton. Chữ nào đứng trước thì phổ này không nói.

Các bậc 113,08 được in là I, L và I. Máy không thể biết điều đó. Leucine và isoleucine nặng như nhau, và các chữ trong hình lấy từ trình tự của lysozyme. Một lần đọc trung thực phải ghi "I hoặc L" ở đó.

Chiều cao của một đỉnh cho biết chuỗi dễ vỡ đến đâu ở chỗ ấy và phần nào giữ lấy proton. Nó không nói gì về chữ cái.

::: pitfall pit:f7-14-letters-from-noise (Một cái thang trong đám cỏ)
Một phổ có 271 đỉnh chứa nhiều cặp tình cờ cách nhau 87,03. Nếu được chọn bất cứ đỉnh nhỏ nào, bạn đọc ra được gần như mọi từ ngắn. Một cái thang tốt có những đỉnh cao và không khuyết bậc, và các phần b kể cùng một chuyện từ phía bên kia.
:::

## Đến lượt bạn với tệp mở

::: lab lab:f7-14-peptides-of-one-protein (Đây là mảnh nào của lysozyme?) {kind=data data=tryptic-peptides minutes=45 alt="Một tờ giấy với trình tự lysozyme đã cắt thành mảnh, một danh sách bảy đỉnh đo được bên cạnh một danh sách tám đỉnh tính ra, và những nét chì nối các đỉnh trùng nhau."}
Bạn cần giấy, máy tính cầm tay và trình tự đã cắt của @fig:f7-14-cut. Các đỉnh là thật, lấy từ tệp của @fig:f7-14-spectrum.

*Câu hỏi.* Một ion có hai proton được chọn ở $m/z$ 523,2750. Đó là mảnh nào của lysozyme?

*Dự đoán của bạn.* Trong 18 mảnh, bao nhiêu mảnh sẽ hợp với khối lượng ấy trong khoảng 0,05? Hãy viết ra một con số.

| Các đỉnh cao của lần cân thứ hai | 175,12 | 288,20 | 474,28 | 545,32 | 673,38 | 772,45 | 887,47 |
| --- | --- | --- | --- | --- | --- | --- | --- |

1. Tính khối lượng $M$ từ $m/z$ và điện tích.
2. Một mảnh có khoảng một chữ cho mỗi 110 đơn vị. Hãy tính khối lượng của hai hay ba mảnh có độ dài phù hợp.
3. Lấy mảnh phù hợp và tính các phần y$_1$ đến y$_8$ của nó từ bảng khối lượng. Bao nhiêu phần có trong danh sách?
4. Đọc các chữ từ các bậc. Chữ nào còn lưỡng lự giữa hai khả năng?
5. *Một đối chứng.* Đảo ngược mảnh ấy, nhưng để chữ cuối ở nguyên chỗ: IWAQVDTGR. Nó có cùng khối lượng. Tính các phần y$_1$ đến y$_8$ của nó. Bây giờ bao nhiêu phần có trong danh sách?

Danh sách đầy đủ nằm trong `spectra.csv` và `peptides.csv` của bộ dữ liệu.
:::

::: check chk:f7-14-lab-numbers
Trong tám phần y, mảnh ấy có bao nhiêu phần trong danh sách, và mảnh mà bạn đảo ngược có bao nhiêu? Đỉnh nào thuộc về cả hai, và vì sao?
:::

Bước 5 là hạt giống của phép thử ở @sec:the-book-read-backwards.
