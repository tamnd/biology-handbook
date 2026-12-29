---
title: Một cán cân nhỏ
source: content/M1-proteins-and-enzymes/06-the-sequence-holds-the-fold/04-a-small-balance.md
source_hash: "73a6b163"
translator: agent:m1-ch06
reviewed_by: ""
---

Hãy nhỏ một giọt dung dịch ribonuclease lên lam kính ở \qty{25}{°C}. Mọi phép thử hoạt tính và hình dạng đều nói protein của nó đã gấp. Vậy mà ngay lúc này nhiều triệu chuỗi trong giọt đang nằm mở toang. Chẳng mấy chốc chúng sẽ gấp lại, và những chuỗi khác sẽ mở ra.

Giọt ấy ở [[chemical-equilibrium|cân bằng]] giữa hai trạng thái, gấp và mở. Tập F2 đã cho bạn một con số cho trường hợp như thế, [[equilibrium-constant|hằng số cân bằng]]:

$$ K = \frac{\text{open chains}}{\text{folded chains}}. $$

Ở đây tử số là số chuỗi mở, mẫu số là số chuỗi đã gấp. Với ribonuclease ở \qty{25}{°C}, con số này nhỏ quá, không đọc thẳng ra được. Nhưng năng lượng tự do của việc mở ra thì đo được. Hãy đun nóng protein, hoặc thêm urea, cho tới khi một nửa đã mở, rồi tính ngược về những điều kiện êm dịu. Cây cầu nối hai con số là công thức mà bạn đã biết:

$$ \Delta G = -RT \ln K. $$

Nói bằng lời: năng lượng tự do của việc mở ra lớn khi chuỗi mở hiếm. Ở đây $\Delta G$ luôn chỉ bước từ gấp sang mở. $\Delta G$ dương nghĩa là trạng thái gấp thắng.

::: example ex:m1-06-open-share (Có bao nhiêu chuỗi ribonuclease đang mở?) {}
Ở \qty{25}{°C} và pH 6, cần \qty{42}{kJ/mol} để mở ribonuclease A. Bao nhiêu phần số chuỗi đang mở?

*Đã biết.* $\Delta G = \qty{42}{kJ/mol}$, $T = \qty{298}{K}$, $R = \const{R}$.

*Bước 1.* $0.008314 \times 298 = 2.478$, vậy $RT = \qty{2.478}{kJ/mol}$.

*Bước 2.* $\ln K = -42/2.478 = -16.95$.

*Bước 3.* $K = e^{-16.95} = 4.4 \times 10^{-8}$.

*Trả lời.* Trong khoảng 23 triệu chuỗi có một chuỗi mở.

*Có hợp lí không?* Một giọt 50 microlit, mỗi mililit chứa một miligam, có khoảng $2.2 \times 10^{15}$ phân tử. Một phần 23 triệu của số đó là khoảng $10^{8}$. Vậy có một trăm triệu chuỗi nằm mở trong một giọt trông như đã gấp hoàn toàn.
:::

Một quy tắc để tính nhanh: ở \qty{25}{°C}, cứ \qty{5.7}{kJ/mol} là một thừa số mười của $K$.

## Bốn mươi hai là nhỏ

\qty{42}{kJ/mol} có nhiều không? Một liên kết hydrogen trong nước đáng khoảng 20 (Tập F2, Chương 5). Vậy cả phân tử, với 124 mắt xích, bốn cây cầu và hàng trăm chỗ tiếp xúc yếu, được giữ bằng khoảng dư chừng hai liên kết hydrogen. Mà ribonuclease A còn thuộc loại bền. Với sáu ribonuclease nhỏ, năm từ vi sinh vật và cái này từ gia súc, Pace và cộng sự tìm thấy các giá trị từ 12 tới \qty{38}{kJ/mol} ở pH 7 và \qty{25}{°C} [@pace1998b].

Sức của tất cả những chỗ tiếp xúc ấy đi đâu mất? Nó đã bị tiêu hết. @fig:m1-06-small-balance cho thấy sổ sách.

::: figure fig:m1-06-small-balance {fig=m1-06-small-balance width=1 alt="Hai cặp thanh. Ở 25 độ C thanh trên, nhiệt của việc mở ra, dài 297 kilôjun trên mol và thanh dưới, nhiệt độ nhân entropy, dài 255. Một mẩu ngắn màu xanh lục 42 lấp khoảng trống giữa hai đầu của chúng. Ở 62 độ cả hai thanh dài 476 kilôjun trên mol và không còn khoảng trống nào."}
Việc mở ribonuclease A ở pH 6, tính bằng kJ/mol. Thanh xanh lam là nhiệt mà việc mở ra tốn, và thanh cam là giá trị của phần tự do được thêm. Mẩu xanh lục là hiệu của chúng, năng lượng tự do của việc mở ra. Tính từ một đường cong tan chảy [@klink2000] và từ một nhiệt dung đã đo [@pace1999].
:::

Hai lượng lớn đứng đối nhau, như trong mọi thay đổi của [[gibbs-free-energy|năng lượng tự do]]: $\Delta G = \Delta H - T\,\Delta S$.

- *Nhiệt.* Kéo rời các chỗ tiếp xúc của chuỗi thì tốn [[enthalpy]]. Điều này nói giúp cho trạng thái gấp.
- *Tự do.* Một chuỗi đã gấp có một hình dạng, còn một chuỗi mở có vô số. Vậy [[entropy]] tăng khi chuỗi mở ra. Điều này nói giúp cho trạng thái mở.

::: example ex:m1-06-left-over (Còn lại bao nhiêu?) {}
Với việc mở ribonuclease A ở \qty{25}{°C}, $\Delta H = \qty{297}{kJ/mol}$ và $\Delta S = \qty{0.855}{kJ/(mol K)}$. $\Delta G$ là bao nhiêu, và là bao nhiêu nếu $\Delta H$ nhỏ đi một phần mười?

*Đã biết.* $T = \qty{298}{K}$.

*Bước 1.* $298 \times 0.855 = 255$, vậy $T\,\Delta S = \qty{255}{kJ/mol}$.

*Bước 2.* $297 - 255 = 42$, vậy $\Delta G = \qty{42}{kJ/mol}$.

*Bước 3.* Bớt một phần mười nhiệt là $297 \times 0.9 = 267$. Bây giờ còn lại $267 - 255 = 12$.

*Trả lời.* \qty{42}{kJ/mol}, và nếu bớt một phần mười nhiệt thì chỉ còn \qty{12}{kJ/mol}.

*Có hợp lí không?* Một hiệu nhỏ giữa hai số lớn phản ứng mạnh với một thay đổi nhỏ của bất cứ số nào.
:::

Điều này giải thích cái lỗ trong lõi ở mục trước. Một mạch bên nhỏ hơn làm lysozyme của T4 mất từ 11 tới \qty{21}{kJ/mol}. So với sức của tất cả các chỗ tiếp xúc thì chừng ấy là ít. So với khoảng dư thì đó là rất nhiều. Vì thế chỉ một [[mutation>|thay đổi trong gene]] có thể làm hỏng một protein.

Hai thanh ấy là tổng tính trên cả chuỗi *và* nước. Các mạch bên kị nước lộ ra nước cũng làm đổi sự tự do của nước, và mỗi nhiệt độ một khác. Đó là lí do cả hai thanh dài ra nhiều như vậy giữa 25 và \qty{62}{°C}.

## Các cây cầu có ích gì

Thí nghiệm của Anfinsen nói rằng bốn cây cầu không chọn nếp gấp. Vậy chúng có làm gì không? Tony Klink, Ronald Raines và cộng sự bỏ chúng đi, mỗi lần một cái. Ở mỗi protein họ đổi hai cysteine của một cây cầu thành alanine, thứ không làm cầu được, rồi đo xem ở nhiệt độ nào một nửa số chuỗi đã mở [@klink2000].

| Protein | Một nửa số chuỗi mở ở |
| --- | --- |
| đủ bốn cây cầu | \qty{62.1}{°C} |
| không có 65 với 72 | \qty{42.7}{°C} |
| không có 40 với 95 | \qty{39.3}{°C} |
| không có 26 với 84 | \qty{26.8}{°C} |
| không có 58 với 110 | \qty{26.1}{°C} |

Trong một ống mát, ở \qty{10}{°C}, cả bốn protein thiếu cầu đều đã gấp, và cả bốn đều cắt RNA. Vậy không một cây cầu riêng lẻ nào là cần cho hình dạng. Nhưng cây cầu nào cũng làm nó bền hơn, và hai cây giữ nhiều tới mức thiếu một trong hai thì một nửa protein đã mở trong một căn phòng ấm.

Một cây cầu làm việc này chủ yếu từ phía bên kia của cán cân. Nó buộc hai chỗ của chuỗi *mở* vào nhau, nên khi mở ra chuỗi được thêm ít tự do hơn, và thanh cam ngắn lại.

Các protein làm việc bên ngoài tế bào thường mang cầu. Trong chất lỏng của phần lớn tế bào chúng hiếm, vì ở đó có những thiol cắt chúng.

## Vì sao chỉ ít như thế?

Khoảng dư vài liên kết hydrogen nghe như xây dựng cẩu thả, nhưng chẳng ai xây nó. Các thay đổi trong gene đến một cách ngẫu nhiên. Một thay đổi làm protein mở ra trong cơ thể ấm gây hại cho chủ của nó, và nó dễ bị mất. Một thay đổi làm một protein bền trở nên bền hơn mười lần không đem lại gì cho chủ của nó, và chẳng có gì giữ nó lại. Vậy các trình tự trôi dạt gần mép dưới của mức đủ bền. Đây là một lí do có khả năng đúng, chưa phải là lí do đã được chứng minh.

::: check chk:m1-06-factor-ten
Một thay đổi trong một protein hạ $\Delta G$ từ 30 xuống \qty{18.6}{kJ/mol} ở \qty{25}{°C}. Tỉ lệ chuỗi mở tăng mấy lần?
:::

::: check chk:m1-06-which-bridge
Trong bốn protein thiếu một cây cầu, cái nào vẫn dùng được ở \qty{37}{°C}, và vì sao "nó gấp được" chưa đủ làm câu trả lời?
:::
