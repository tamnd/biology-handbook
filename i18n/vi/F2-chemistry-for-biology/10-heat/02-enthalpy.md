---
title: Enthalpy
source: content/F2-chemistry-for-biology/10-heat/02-enthalpy.md
source_hash: fd521f71
translator: agent:f2-ch10
reviewed_by: ""
---

Phần lớn các phản ứng trong một phòng thí nghiệm, trong một căn bếp và trong một cơ thể sống đều xảy ra ngoài trời, dưới sức đẩy ổn định của không khí: ở áp suất không đổi. Dưới điều kiện duy nhất ấy, lượng nhiệt mà một phản ứng toả ra hay thu vào có một cái tên đặc biệt. Đó là biến thiên enthalpy của phản ứng, và nó là đại lượng trung tâm của chương này.

Hãy bắt đầu từ kho năng lượng của hệ. Một hệ ở áp suất không đổi giữ một lượng năng lượng nhất định, tính cả năng lượng của các hạt của nó lẫn công cần để dọn chỗ cho nó chống lại không khí. Các nhà hoá học gọi kho này là enthalpy.

::: definition def:f2-10-enthalpy (Enthalpy) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
**Enthalpy** của một hệ là năng lượng của nó ở áp suất không đổi, viết là $H$. Giá trị tuyệt đối của nó không đo được, và ta không bao giờ cần tới. Cái ta đo là sự thay đổi enthalpy từ đầu một phản ứng tới cuối nó. Enthalpy là một năng lượng, nên nó được đo bằng jun; với một mol phản ứng, bằng kilôjun trên mol, kJ/mol.
:::

Một phản ứng biến chất phản ứng thành sản phẩm. Mỗi bên có enthalpy riêng của mình. Hiệu giữa hai bên là biến thiên enthalpy của phản ứng.

::: definition def:f2-10-enthalpy-change (Biến thiên enthalpy của một phản ứng) {lean="none: một thuật ngữ hoá học, không phải một phát biểu toán học"}
**Biến thiên enthalpy của phản ứng** $\Delta H$ là enthalpy của các sản phẩm trừ enthalpy của các chất phản ứng:
$$ \Delta H = H_\mathrm{products} - H_\mathrm{reactants}. $$
Ở áp suất không đổi nó bằng lượng nhiệt mà phản ứng toả ra hay thu vào. Nó âm khi các sản phẩm giữ ít năng lượng hơn các chất phản ứng, nên phản ứng toả nhiệt ra và là toả nhiệt. Nó dương khi các sản phẩm giữ nhiều hơn, nên phản ứng thu nhiệt vào và là thu nhiệt.
:::

Dấu theo quy ước của @sec:heat-that-flows. Một phản ứng toả nhiệt, vốn trao nhiệt ra, có $\Delta H$ âm: kho của hệ đã giảm. Một phản ứng thu nhiệt có $\Delta H$ dương. Bạn có thể hình dung điều này trên một giản đồ enthalpy, với năng lượng chạy lên theo trang giấy và chất phản ứng cùng sản phẩm được vẽ thành hai mức. @fig:f2-10-enthalpy-diagram cho thấy trường hợp toả nhiệt.

::: figure fig:f2-10-enthalpy-diagram {fig=f2-10-enthalpy-diagram width=0.8 alt="Một giản đồ enthalpy với năng lượng chạy lên theo trang giấy. Một mức cao ở bên trái được đánh dấu chất phản ứng. Một mức thấp ở bên phải được đánh dấu sản phẩm. Một mũi tên hướng xuống nối hai mức và được ghi nhãn biến thiên enthalpy delta H, âm, nhiệt toả ra. Một ghi chú nói vì các sản phẩm nằm thấp hơn, phản ứng là toả nhiệt. Một mức gạch đứt mờ còn cao hơn nữa được đánh dấu chất phản ứng cho một phản ứng thu nhiệt, với một mũi tên nhỏ hướng lên, để cho thấy trường hợp kia."}
Một giản đồ enthalpy cho một phản ứng toả nhiệt. Các chất phản ứng nằm cao và các sản phẩm nằm thấp. Khoảng tụt từ bên này sang bên kia là biến thiên enthalpy $\Delta H$, đếm là âm vì các sản phẩm giữ ít năng lượng hơn. Phần năng lượng mất đi ấy rời hệ dưới dạng nhiệt. Với một phản ứng thu nhiệt thì các sản phẩm sẽ nằm cao hơn các chất phản ứng, và $\Delta H$ sẽ dương.
:::

## Đọc enthalpy từ các liên kết

Khoảng tụt ấy từ đâu tới? Từ các liên kết, như @sec:the-cost-of-breaking đã nêu ở Chương 3. Một phản ứng phá vỡ các liên kết của chất phản ứng, việc này tốn năng lượng, và tạo các liên kết của sản phẩm, việc này trả lại năng lượng. Dựa trên [[bond-energy]], biến thiên enthalpy xấp xỉ năng lượng để phá các liên kết cũ trừ năng lượng trả lại khi tạo các liên kết mới. Đây là quy tắc của @sec:the-cost-of-breaking, giờ đã được đặt tên. Nó là một ước lượng tốt, không phải một giá trị chính xác, vì các năng lượng liên kết trong một bảng là các giá trị trung bình lấy qua nhiều phân tử. Hãy làm một trường hợp: sự cháy của methane, khí chính của một ngọn lửa bếp.

::: example ex:f2-10-methane (Biến thiên enthalpy của sự cháy methane)
Methane cháy trong oxygen thành carbon dioxide và nước: $\mathrm{CH_4} + 2\,\mathrm{O_2} \rightarrow \mathrm{CO_2} + 2\,\mathrm{H_2O}$, với nước ở dạng hơi. Dùng các năng lượng liên kết trung bình sau [@flowers2019]: C-H \qty{413}{kJ/mol}, O=O \qty{498}{kJ/mol}, C=O \qty{799}{kJ/mol}, O-H \qty{463}{kJ/mol}.

Trước hết phá các liên kết của chất phản ứng: bốn liên kết C-H trong methane và hai liên kết O=O trong oxygen.
$$ 4 \times \qty{413}{kJ/mol} + 2 \times \qty{498}{kJ/mol} = \qty{2648}{kJ/mol}. $$
Rồi tạo các liên kết của sản phẩm: hai liên kết C=O trong carbon dioxide và bốn liên kết O-H trong hai phân tử nước.
$$ 2 \times \qty{799}{kJ/mol} + 4 \times \qty{463}{kJ/mol} = \qty{3450}{kJ/mol}. $$
Biến thiên enthalpy là số thứ nhất trừ số thứ hai.
$$ \Delta H \approx \qty{2648}{kJ/mol} - \qty{3450}{kJ/mol} = \qty{-802}{kJ/mol}. $$
Đáp số là âm, nên cháy methane là toả nhiệt, như một ngọn lửa bếp rõ ràng là vậy. Năng lượng trả lại từ việc tạo các liên kết mạnh của carbon dioxide và nước nhiều hơn năng lượng đã tốn để phá các liên kết của methane và oxygen. Năng lượng không tới từ việc phá các liên kết của methane. Nó tới từ việc tạo các liên kết mới, mạnh hơn. @fig:f2-10-bond-to-enthalpy vẽ hai bước thành một đoạn leo lên và một đoạn rơi dài hơn.
:::

::: figure fig:f2-10-bond-to-enthalpy {fig=f2-10-bond-to-enthalpy width=0.9 alt="Một giản đồ năng lượng với ba mức cho sự cháy methane. Mức thấp nhất bên trái là các chất phản ứng, methane và oxygen. Một mũi tên hướng lên leo tới một mức giữa cao, các nguyên tử tự do, ghi nhãn phá hết mọi liên kết, tốn 2648 kilôjun trên mol. Một mũi tên hướng xuống dài hơn rơi từ mức cao tới một mức thấp bên phải, các sản phẩm carbon dioxide và nước, ghi nhãn tạo hết mọi liên kết, trả lại 3450 kilôjun trên mol. Các sản phẩm kết thúc thấp hơn các chất phản ứng 802 kilôjun trên mol, được đánh dấu là biến thiên enthalpy delta H."}
Cháy methane như một đoạn leo lên và một đoạn rơi. Trước hết mọi liên kết của chất phản ứng bị phá, việc này nâng các nguyên tử lên một mức cao và tốn \qty{2648}{kJ/mol}. Rồi các liên kết của sản phẩm hình thành, một đoạn rơi dài hơn trả lại \qty{3450}{kJ/mol}. Đoạn rơi thắng đoạn leo, nên các sản phẩm kết thúc thấp hơn điểm xuất phát \qty{802}{kJ/mol}. Khoảng tụt ấy là biến thiên enthalpy.
:::

::: check chk:f2-10-sign-from-diagram
Trên một giản đồ enthalpy, các sản phẩm của một phản ứng nằm trên các chất phản ứng. $\Delta H$ là dương hay âm, và phản ứng là toả nhiệt hay thu nhiệt?
:::

::: check chk:f2-10-bonds-estimate
Trong một phản ứng, các liên kết bị phá thu vào \qty{1500}{kJ/mol} và các liên kết được tạo trả lại \qty{1700}{kJ/mol}. Hãy ước lượng $\Delta H$, và nói phản ứng toả nhiệt ra hay thu nhiệt vào.
:::

::: check chk:f2-10-why-approx
Vì sao biến thiên enthalpy tìm từ một bảng năng lượng liên kết chỉ là một ước lượng, không phải một giá trị chính xác? Trả lời trong một câu.
:::
