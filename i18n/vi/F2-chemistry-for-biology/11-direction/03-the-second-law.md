---
title: Định luật hai
source: content/F2-chemistry-for-biology/11-direction/03-the-second-law.md
source_hash: a775ad2f
translator: agent:f2-ch11
reviewed_by: ""
---

Một thay đổi chạy về phía trạng thái mà nó có thể đạt tới theo nhiều cách nhất. Nhưng một phản ứng không bao giờ đứng một mình. Nó nằm trong một cái bình, và cái bình nằm trong một căn phòng, và nhiệt mà nó toả ra hay thu vào cũng làm thay đổi căn phòng. Để xét chiều hướng, bạn phải đếm các cách sắp xếp của cả hai: hệ và môi trường quanh nó cùng với nhau. Quy tắc chi phối cái tổng ấy là định luật hai của nhiệt động lực học, do Rudolf Clausius phát biểu, người đã đặt tên entropy năm 1865 [@clausius1865].

::: definition def:f2-11-second-law (Định luật hai của nhiệt động lực học) {lean="none: a law of physics, stated here in words"}
**Định luật hai của nhiệt động lực học** nói rằng trong bất kỳ thay đổi tự diễn biến nào, tổng entropy của hệ và môi trường quanh nó đều tăng:
$$ \Delta S_\mathrm{total} = \Delta S_\mathrm{system} + \Delta S_\mathrm{surroundings} > 0. $$
Cái tổng không bao giờ tự giảm. Một thay đổi chỉ tự chạy theo chiều làm tăng tổng entropy. Cùng lắm, với một thay đổi ở thế cân bằng không đi về bên nào, cái tổng giữ nguyên. Clausius diễn đạt nó trong một dòng: entropy của thế giới hướng tới một cực đại.
:::

Định luật hai giải thích con đường một chiều cổ xưa nhất trong tất cả, nhiệt chảy từ nóng sang lạnh. Hãy chuyển một gói nhỏ năng lượng từ một vật nóng sang một vật lạnh. Vật nóng mất một ít entropy và vật lạnh được thêm một ít, nhưng hai lượng này không khớp nhau. Cùng một năng lượng mua được nhiều cách sắp xếp hơn ở vật lạnh so với cái nó tốn ở vật nóng, nên tổng entropy tăng. Nhiệt chảy từ nóng sang lạnh vì đó là chiều làm tăng tổng số cách đếm. Đẩy nhiệt theo chiều ngược lại, từ lạnh sang nóng, thì cái tổng sẽ giảm, điều mà định luật hai cấm nếu không có sự giúp đỡ từ bên ngoài. Một chiếc tủ lạnh có thể làm điều đó, nhưng chỉ bằng cách toả ra nhiều entropy hơn ở nơi khác, qua công mà động cơ của nó tiêu tốn.

## Môi trường giữ sổ sách

Một phản ứng làm thay đổi entropy của môi trường quanh nó theo một cách mộc mạc: bằng nhiệt mà nó truyền cho chúng. Ở áp suất không đổi, nhiệt đó là biến thiên enthalpy của @sec:enthalpy. Một phản ứng toả nhiệt, với $\Delta H$ âm, trút nhiệt vào môi trường và làm tăng entropy của chúng. Một phản ứng thu nhiệt rút nhiệt ra khỏi môi trường và làm giảm nó. Độ lớn phụ thuộc vào nhiệt độ, vì cùng một nhiệt lượng mua được nhiều cách sắp xếp hơn ở môi trường lạnh so với môi trường ấm. Biến thiên entropy của môi trường là

$$ \Delta S_\mathrm{surroundings} = -\frac{\Delta H}{T}, $$

trong đó $T$ là nhiệt độ theo kelvin [@atkins2016]. Dấu trừ mang theo cách giữ sổ của @sec:heat-that-flows. Khi phản ứng toả nhiệt ra, $\Delta H$ âm, nên $\Delta S_\mathrm{surroundings}$ dương: môi trường được thêm entropy. @fig:f2-11-second-law vẽ hai biến thiên entropy và tổng của chúng.

::: figure fig:f2-11-second-law {fig=f2-11-second-law width=0.9 alt="Một cái hộp lớn ghi môi trường chứa một cái hộp nhỏ hơn ghi hệ. Các mũi tên nhiệt gợn sóng băng từ hệ ra môi trường, ghi nhiệt, trừ delta H. Trên hộp hệ có một nhãn ghi biến thiên entropy của hệ, delta S hệ, có thể cộng hoặc trừ. Trên hộp môi trường có một nhãn ghi biến thiên entropy của môi trường bằng trừ delta H chia T. Ở dưới cùng, một mũi tên rộng đi lên được ghi cái tổng, delta S hệ cộng delta S môi trường, phải lớn hơn không đối với một thay đổi tự diễn biến."}
Một phản ứng và môi trường quanh nó. Nhiệt mà phản ứng toả ra, $-\Delta H$, làm tăng entropy của môi trường thêm $-\Delta H / T$. Hệ có biến thiên entropy riêng của nó, lên hoặc xuống. Định luật hai cân cả hai cùng nhau: thay đổi chỉ tự chạy nếu cái tổng, tức tổng biến thiên entropy, dương.
:::

Giờ thì cú suýt trúng của Berthelot trở nên có lý. Một phản ứng toả nhiệt trao nhiệt cho môi trường và làm tăng entropy của chúng, điều này đẩy cái tổng lên. Đó là lý do vì sao nhiều phản ứng tự diễn biến đến vậy đều toả nhiệt: nhiệt đang làm công việc thật, ở phía môi trường của bảng sổ. Nhưng đó chỉ là một phía. Hệ cũng có biến thiên entropy riêng của nó. Khi entropy của hệ tăng đủ nhiều, một phản ứng có thể chạy ngay cả khi nó thu nhiệt vào và làm giảm entropy của môi trường.

Gói lạnh là trường hợp điển hình. Muối của nó tan và thu nhiệt vào, nên $\Delta H$ dương và môi trường mất entropy. Thế nhưng muối rắn, xếp gọn trong một tinh thể ngăn nắp, vỡ ra thành các ion loang khắp nước, và sự loang đó làm tăng entropy của hệ nhiều hơn phần môi trường mất đi. Cái tổng tăng, nên muối tự tan. Giọt thuốc nhuộm loang ra cũng là câu chuyện ấy nhưng bỏ phần nhiệt ra: không có nhiệt nào dịch chuyển, môi trường không thay đổi, và chính sự tăng entropy của hệ gánh toàn bộ cái tổng. Nhiệt chưa bao giờ là động lực duy nhất. Nó chỉ là một mục trong một bảng sổ lớn hơn.

Giữ hai biến thiên entropy riêng biệt, một cho hệ và một cho môi trường, là chuyện vụng về. Mục tiếp theo gộp chúng vào một đại lượng duy nhất cho riêng hệ, sao cho một con số quyết định chiều hướng.

::: check chk:f2-11-hot-cold
Nhiệt chảy từ một vật nóng sang một vật lạnh, không bao giờ ngược lại. Hãy giải thích, dùng định luật hai và ý tưởng về các cách sắp xếp, vì sao chiều này làm tăng tổng entropy.
:::

::: check chk:f2-11-surroundings
Một phản ứng toả \qty{120}{kJ} nhiệt ra môi trường ở \qty{300}{K}. Hãy tìm biến thiên entropy của môi trường, dùng $\Delta S_\mathrm{surroundings} = -\Delta H / T$. Nó dương hay âm?
:::

::: check chk:f2-11-cold-pack-entropy
Một gói lạnh làm tan muối của nó trong khi thu nhiệt vào, nên môi trường mất entropy. Hãy giải thích vì sao thay đổi vẫn có thể tự diễn biến, theo tổng entropy.
:::
