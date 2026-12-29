---
title: Cắt một liên kết thì tốn năng lượng
source: content/M2-metabolism/02-atp-pays-for-work/01-a-bond-costs-energy-to-break.md
source_hash: "7a5180fb"
translator: agent:m2-ch02
reviewed_by: ""
---

Đưa một que diêm lại gần quả bóng chứa hydrogen trong không khí thì có tiếng nổ. Nước được tạo thành. Trong phản ứng này, mọi liên kết của hydrogen đều đứt, và mọi liên kết của phần oxygen tham gia cũng thế. Vậy có phải việc cắt các liên kết cho ra năng lượng của tiếng nổ?

Hãy đếm xem. Tập F2 đã định nghĩa [[bond-energy|năng lượng liên kết]] là năng lượng bạn phải *bỏ vào* để tách rời một mol liên kết trong chất khí. Một giáo trình hoá học cho các giá trị trung bình sau [@flowers2019]:

| Liên kết | Năng lượng để cắt nó, kJ/mol |
| --- | --- |
| O−O | 140 |
| C−N | 290 |
| C−C | 345 |
| P−O | 350 |
| H−H | 436 |
| O−H | 464 |
| O=O | 498 |

Mọi con số đều dương. Không liên kết nào trả tiền cho bạn khi bạn cắt nó, dù trong bảng này hay ngoài bảng.

## Cái gì làm nên tiếng nổ

::: example ex:m2-02-bang (Hai hydrogen và một oxygen)
Hai mol hydrogen cháy với một mol oxygen, $2\,\mathrm{H_2} + \mathrm{O_2} \rightarrow 2\,\mathrm{H_2O}$.

*Bước 1. Trả cho các liên kết cũ.* Hai liên kết H−H và một liên kết O=O tốn $2 \times 436 + 498 = 1370$ kilôjun.

*Bước 2. Thu về từ các liên kết mới.* Hai phân tử nước có bốn liên kết O−H. Chúng cho $4 \times 464 = 1856$ kilôjun.

*Bước 3. Lấy hiệu.* $1370 - 1856 = -486$ kilôjun. Hỗn hợp toả ra ngần ấy nhiệt.
:::

Tiếng nổ đến từ nước vừa được tạo thành. Việc cắt các liên kết cũ là vé vào cửa, và vì thế quả bóng cần một que diêm. @fig:m2-02-up-and-down vẽ hai lượng ấy thành một lần leo lên và một lần rơi xuống.

::: figure fig:m2-02-up-and-down {fig=m2-02-up-and-down width=1 alt="Hai sơ đồ năng lượng, vẽ cùng một thang. Bên trái, hydrogen và oxygen: một mũi tên leo 1 370 kilôjun tới các nguyên tử tự do, và một mũi tên dài hơn rơi 1 856 xuống nước, nằm thấp hơn chỗ bắt đầu 486. Bên phải, ATP và nước: một mũi tên leo khoảng 800 kilôjun, và một mũi tên khác rơi gần đúng ngần ấy xuống ADP và phosphate, nằm thấp hơn chỗ bắt đầu 20, một bậc nhỏ."}
Phần phải trả và phần nhận lại, vẽ cùng một thang. Trái: cho hai mol nước tạo từ hydrogen và oxygen. Phải: cho một mol ATP được nước tách ra, nơi leo lên và rơi xuống gần bằng nhau. Các độ cao bên phải là ước lượng từ năng lượng liên kết trung bình và từ nhiệt đo được của phản ứng [@flowers2019; @bettendorff2026].
:::

## Cũng phép đếm ấy cho ATP

::: definition def:m2-02-adenosine-triphosphate (Adenosine triphosphate) {lean="none: the name of a substance"}
**ATP**, tên đầy đủ là adenosine triphosphate, là một phân tử gồm adenine và ribose với một cái đuôi ba nhóm phosphate nối thành hàng. Thiếu phosphate cuối, nó là adenosine diphosphate, ADP, và thiếu hai phosphate cuối, nó là adenosine monophosphate, AMP.
:::

Bạn đã biết nó từ Tập C1 như là đồng xu của tế bào. Khi nước lấy phosphate cuối đi, phản ứng ấy là một [[hydrolysis|phản ứng thuỷ phân]]:

$$ \mathrm{ATP} + \mathrm{H_2O} \rightarrow \mathrm{ADP} + \mathrm{P_i}. $$ {#eq:m2-02-hydrolysis}

Ở đây $\mathrm{P_i}$ là tên ngắn của phosphate tự do, tức hỗn hợp $\mathrm{HPO_4^{2-}}$ và $\mathrm{H_2PO_4^{-}}$ mà tế bào có ở pH 7. Chữ i là chữ đầu của inorganic, vô cơ. Đây là cách viết phản ứng của hoá sinh: các proton được bỏ đi, còn pH được ghi bên cạnh. Cơ sở dữ liệu Rhea thì viết cả chúng: ATP với bốn điện tích âm và nước cho ra ADP với ba điện tích âm, $\mathrm{HPO_4^{2-}}$ và $\mathrm{H^{+}}$ (RHEA:13065) [@bansal2022].

Những liên kết nào đứt trong phản ứng này? Một liên kết giữa phosphorus và oxygen ở cái đuôi, và một liên kết giữa oxygen và hydrogen của nước. Những liên kết nào được tạo thành? Một liên kết giữa phosphorus và oxygen, nơi nhóm OH của nước ngồi vào phosphate, và một liên kết giữa oxygen và hydrogen.

Hai danh sách giống hệt nhau. Với một bảng năng lượng liên kết trung bình, tổng bằng không. Thật ra liên kết ở cái đuôi yếu hơn mức trung bình một chút, khoảng \qty{334}{kJ/mol} [@bettendorff2026]. Đó vẫn là cái giá phải trả, và hơn mười lần con số 30 kilôjun mà ta định giải thích.

Còn phép đo thì sao? Một nhiệt lượng kế cho thấy ATP và nước toả khoảng \qty{20}{kJ/mol} nhiệt khi phản ứng với nhau [@bettendorff2026]. Đó là phần dư nhỏ của hai lượng lớn, chừng 800 lên và 820 xuống. Năng lượng tự do, vốn tính cả trật tự lẫn nhiệt, giảm nhiều hơn một chút: \qty{30.5}{kJ/mol} ở điều kiện chuẩn.

Vậy bảng các liên kết không phải là dụng cụ đúng. Phần lợi phải nằm ở chỗ mà bảng không thấy: những gì ở *quanh* các liên kết ấy trong cả phân tử, và trong nước. Đó là mục tiếp theo.

## Một lời về chữ tự do

Vì sao quả bóng phải đợi que diêm, và vì sao ATP cũng đợi? Năng lượng tự do giảm cho bạn biết phản ứng có thể đi theo chiều nào, chứ không cho biết khi nào. ATP giữ được lâu trong nước ở pH trung tính, vì bước đầu của phản ứng là một đoạn leo. Trong tế bào, một enzyme hạ đoạn leo ấy xuống, và chỉ ở nơi công được làm (Tập M1, Chương 10). Một đồng xu tan chảy trong túi thì chẳng mua được gì.

::: check chk:m2-02-bond-table
Một người bạn nói: "Liên kết O=O chứa 498 kJ/mol, nên oxygen đầy năng lượng." Hãy sửa câu ấy.
:::

::: check chk:m2-02-same-bonds
Liên kết nào đứt và liên kết nào được tạo thành khi nước tách ADP thành AMP và phosphate? Bảng các liên kết sẽ nói gì về nhiệt?
:::
