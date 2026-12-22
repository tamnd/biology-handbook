---
title: Bài tập
source: content/C1-cell-biology/06-in-and-out/exercises.md
source_hash: 26e35893
translator: agent:vi-c1-06
reviewed_by: ""
---

Một ngôi sao nghĩa là một bài ngắn, và ba ngôi sao nghĩa là một dự án nhỏ. Hãy viết mỗi con số kèm đơn vị của nó, ghi rõ dấu thập phân, và với mỗi kết quả hãy tự hỏi: điều này có thể đúng với một tế bào sống không? Lấy hằng số khí là $\const{R}$ và nhiệt độ cơ thể là \qty{310}{K} trừ khi bài toán nói khác.

::: exercise exr:slug-in-salt {level=1 kind=context}
Một người làm vườn rắc muối lên một con sên và nó teo lại. Trong ba câu hãy nói cái gì đi qua da con sên và theo chiều nào, cái gì ở lại, và vì sao con sên không thể ngăn điều đó.
:::

::: exercise exr:sort-the-crossers {level=1 kind=context}
Đây là sáu thứ ở ngoài một tế bào: oxygen, một ion sodium, nước, carbon dioxide, glucose, một ion potassium. Hãy xếp chúng thành hai danh sách: những thứ tự mình đi qua một màng thường, và những thứ cần một protein. Với một thứ trong mỗi danh sách, hãy nói vì sao nó thuộc vào đó.
:::

::: exercise exr:one-flow {level=1 kind=computation}
Một màng có độ thấm với nước là $P_\mathrm{m} = \qty{2e-4}{m/s}$. Nồng độ nước chênh lệch qua nó là $\Delta c = \qty{50}{mol/m^3}$.

1. Dùng @eq:flow để tìm dòng $J$ theo mol/(m² s).
2. Cùng màng đó có $P_\mathrm{m} = \qty{1e-12}{m/s}$ với một ion sodium. Với cùng $\Delta c$, dòng sodium nhỏ hơn bao nhiêu lần?
:::

::: exercise exr:saline-pressure {level=1 kind=computation}
Một chai dịch truyền muối sinh lý là \qty{0.154}{mol/L} sodium chloride, thứ tách ra thành hai ion.

1. Có bao nhiêu mol hạt hoà tan trong một lít? Cho đáp số theo mol/m³.
2. Dùng @law:vant-hoff để tìm áp suất thẩm thấu ở \qty{310}{K}.
3. So nó với áp suất của máu, khoảng \qty{0.73}{MPa}. Vì sao dịch truyền được pha theo cách này?
:::

::: exercise exr:three-waters {level=1 kind=context}
Bạn có ba cốc: nước tinh khiết, một dung dịch muối loãng như phần bên trong một tế bào, và nước muối đậm. Bạn thả một hồng cầu vào mỗi cốc.

1. Vẽ mỗi tế bào sau ít phút.
2. Cái nào phồng lên, cái nào giữ hình dạng, và cái nào co lại?
3. Trong cốc nào, nếu có, tế bào vỡ, và vì sao tế bào không có thành thì không có cách gì chống đỡ?
:::

::: exercise exr:name-the-protein {level=1 kind=context}
Với mỗi việc hãy nêu tên một kênh, một protein mang hay một bơm làm việc đó, và nói nó có tiêu ATP không: (1) để potassium rò ra nhanh xuôi theo gradient của nó; (2) đưa glucose vào xuôi theo gradient của nó; (3) đẩy sodium ra ngược gradient của nó; (4) cho nước đi qua theo hàng một.
:::

::: exercise exr:two-solutes {level=2 kind=computation}
Cốc A chứa \qty{0.20}{mol/L} glucose, thứ không tách ra. Cốc B chứa \qty{0.15}{mol/L} sodium chloride, thứ tách ra thành hai ion.

1. Tìm áp suất thẩm thấu của mỗi cốc ở \qty{298}{K}.
2. Một màng chỉ cho nước đi qua nằm giữa hai cốc. Lúc đầu nước di chuyển theo chiều nào?
3. Điều này cho thấy gì về việc tính chất nào của chất hoà tan định ra áp suất thẩm thấu?
:::

::: exercise exr:pump-count {level=2 kind=computation}
Một bơm sodium-potassium đơn lẻ quay vòng khoảng 22 lần một giây (@est:pump-rate). Mỗi vòng đưa 3 sodium ra và 2 potassium vào cho một ATP.

1. Một cái bơm đưa bao nhiêu ion sodium ra trong một phút?
2. Một tế bào nhỏ chứa khoảng một triệu cái bơm. Nó tiêu bao nhiêu ATP mỗi giây chỉ cho riêng cái bơm này?
3. Cái bơm đưa 3 điện tích dương ra và 2 vào mỗi vòng. Điện tích thực được đưa ra là bao nhiêu mỗi vòng, và mỗi giây cho cả tế bào?
:::

::: exercise exr:flux-thickness {level=2 kind=derivation}
Độ thấm của một màng với một phân tử nhỏ có thể viết là $P_\mathrm{m} = KD/L$, với $L$ là bề dày, $D$ là hệ số khuếch tán bên trong lớp dầu, và $K$ là phần của phân tử tan được vào lớp dầu.

1. Hai màng chỉ khác nhau ở bề dày: một màng dày gấp đôi. Màng nào cho phân tử đi qua nhanh hơn, và nhanh hơn bao nhiêu lần?
2. Vì sao một ion có $K$ rất nhỏ, và điều đó làm gì với $P_\mathrm{m}$ của nó?
3. Nối điều này với @chk:c1-06-thicker-membrane và với hàng rào của @mod:membrane-fence.
:::

::: exercise exr:plan-the-potato {level=2 kind=context}
"Lạnh có làm chậm thẩm thấu trong một quả khoai tây không?" Hãy lập kế hoạch cho thí nghiệm với các thanh khoai của @lab:potato. Nói bạn thay đổi gì, giữ nguyên gì, cần bao nhiêu thanh và cốc, và đối chứng của bạn là gì. Nói bạn sẽ thấy gì nếu đáp án là có, và gì nếu đáp án là không.
:::

::: exercise exr:read-the-plot {level=2 kind=data}
@fig:c1-06-exr-potato-line cho thấy độ đổi khối lượng của các thanh khoai tây theo nồng độ đường của cốc mà chúng nằm trong đó. Các con số được bịa ra cho bài này.

1. Đường vẽ cắt số không ở nồng độ nào? Một thanh ở nồng độ đó làm gì?
2. Biến nồng độ đó thành một áp suất thẩm thấu bằng @law:vant-hoff ở \qty{293}{K}. So nó với \qty{0.7}{MPa} của một quả khoai thật [@bland1985].
3. Một thanh trong nước tinh khiết nhận thêm 18 phần trăm và một thanh trong \qty{0.5}{mol/L} mất 22 phần trăm. Vì sao phần nhận nhỏ hơn phần mất, dù nước tinh khiết thì xa điểm cắt hơn so với \qty{0.5}{mol/L}? Hãy nghĩ tới cái thành.
:::

::: figure fig:c1-06-exr-potato-line {fig=c1-06-exr-potato-line width=0.65 alt="Một đồ thị với nồng độ đường của cốc từ 0 đến 0.5 mol mỗi lít theo chiều ngang, và phần trăm đổi khối lượng từ âm 25 đến dương 20 theo chiều dọc. Các điểm nằm dọc một đường bắt đầu gần dương 18 ở số không và tới khoảng âm 22 ở 0.5, cắt số không gần 0.29 mol mỗi lít."}
Độ đổi khối lượng của các thanh khoai tây theo đường của cốc chứa chúng, cho @exr:read-the-plot.
:::

::: exercise exr:ion-data {level=2 kind=data}
Mở tập dữ liệu `ion-gradients`.

1. Với mỗi ion trong bảng, tìm tỉ số giữa nồng độ bên ngoài và bên trong. Ion nào có tỉ số lớn nhất?
2. Sodium cao ở ngoài và potassium cao ở trong. Một protein nào dựng nên cả hai gradient này cùng lúc? Hãy nêu tên mục của chương.
3. Calcium khoảng \qty{1e-4}{mol/L} bên trong và \qty{1.2}{mol/L} bên ngoài. Bảng gọi đây là những con số ước chừng. Hãy nêu một lí do một tế bào đơn được đo có thể khác đi nhiều, và nói vì sao điều đó không làm hỏng bài học.
:::

::: exercise exr:why-not-at-rest {level=3 kind=context}
Một học sinh nói: "Nếu cái bơm ngừng, tế bào sẽ từ từ về cân bằng với bên ngoài, rồi sẽ không có gì xảy ra nữa, nên tế bào vẫn ổn." Hãy nói điều gì đúng và điều gì sai trong câu này. Dùng @prin:pump-gradients để nêu tên ba thứ tế bào mất đi khi nó trôi về cân bằng, và nói thứ nào làm vỡ một tế bào động vật.
:::

::: exercise exr:pump-energy {level=3 kind=estimation}
Một người lúc nghỉ dùng khoảng \qty{100}{W}. Sách giáo khoa nói bơm sodium-potassium chiếm từ một phần năm đến một phần ba năng lượng của một tế bào lúc nghỉ.

1. Ước lượng công suất mà cả cơ thể tiêu cho riêng cái bơm này, dưới dạng một khoảng.
2. Một ATP giải phóng khoảng \qty{50}{kJ/mol} trong tế bào. Ước lượng công suất đó mua được bao nhiêu mol ATP mỗi giây cho cái bơm.
3. Nêu hai lí do vì sao đáp số của bạn chỉ là một phỏng đoán thô. Nó dựa trên ý nào của chương này?
:::

::: exercise exr:single-file {level=3 kind=derivation}
Aquaporin cho nước đi qua nhưng chặn proton, dù một proton nhỏ hơn một phân tử nước (@ev:aquaporin).

1. Nước đi qua kênh theo hàng một. Vẽ hàng các phân tử nước và đánh dấu nơi một proton bình thường sẽ nhảy từ phân tử này sang phân tử kế tiếp.
2. Kênh xoay một phân tử nước ở giữa sao cho hàng đó không thể chuyền một điện tích dọc theo. Hãy giải thích bằng lời của bạn vì sao điều này cho nước đi qua nhưng không cho proton.
3. Vì sao tế bào không thể chỉ dùng một lỗ rộng hơn để cho nước đi qua nhanh hơn? Nối đáp án của bạn với muối của món rau trộn ở đầu chương.
:::
