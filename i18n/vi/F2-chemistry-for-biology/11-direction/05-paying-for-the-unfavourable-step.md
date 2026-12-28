---
title: Trả giá cho bước không thuận lợi
source: content/F2-chemistry-for-biology/11-direction/05-paying-for-the-unfavourable-step.md
source_hash: 80f11eaa
translator: agent:f2-ch11
reviewed_by: ""
---

Một tế bào đầy những phản ứng không tự chạy. Để lớn lên, nó phải dựng các phân tử lớn từ các phân tử nhỏ, gom các ion ngược với sự loang của chúng, và giữ mình trong một trạng thái gọn gàng, entropy thấp trong khi thế giới quanh nó chạy xuống. Mỗi việc này có một [[gibbs-free-energy|biến thiên năng lượng tự do]] dương, nên tự nó thì đi sai chiều. Tế bào không phá định luật hai để làm chúng chạy. Nó trả giá cho chúng. Nó ghép mỗi phản ứng lên dốc với một phản ứng xuống dốc toả ra nhiều năng lượng tự do hơn cái mà phản ứng lên dốc thu vào, sao cho cặp đôi, tính chung với nhau, chạy xuống dốc. Sự ghép đôi này có một cái tên.

::: definition def:f2-11-energy-coupling (Sự ghép cặp năng lượng) {lean="none: a term of chemistry, not a statement of mathematics"}
**Sự ghép cặp năng lượng** ghép một phản ứng có biến thiên năng lượng tự do dương với một phản ứng thứ hai có biến thiên năng lượng tự do âm lớn hơn. Khi đó hai phản ứng cùng nhau có một tổng âm. Hai phản ứng phải chung một phân tử, sao cho phản ứng thứ nhất không thể xảy ra mà không có phản ứng thứ hai. Các biến thiên năng lượng tự do cộng lại:
$$ \Delta G_\mathrm{total} = \Delta G_\mathrm{uphill} + \Delta G_\mathrm{downhill}. $$
Cặp đôi tự chạy khi cái tổng này âm, dù phản ứng lên dốc tự nó sẽ không chạy.
:::

Phản ứng xuống dốc mà tế bào dùng đi dùng lại là sự phân huỷ ATP. ATP là đồng tiền năng lượng của tế bào, một phân tử mang ba nhóm phosphate nối tiếp nhau. Khi phosphate đầu cùng tách ra, ATP trở thành ADP và một phosphate tự do, và phản ứng toả ra năng lượng tự do. $\Delta G$ của nó vào khoảng \qty{-30}{kJ/mol} ở điều kiện chuẩn, và gần \qty{-50}{kJ/mol} trong một tế bào đang làm việc [@milo2015]. Tế bào làm ra ATP bằng cách đốt thức ăn của nó, như Chương 10 đã mô tả, và tiêu nó để thúc các phản ứng lên dốc của sự sống.

## Năng lượng ở đâu, và không ở đâu

Thật dễ bị cám dỗ mà nói rằng năng lượng được chứa trong liên kết bị phá, và được giải phóng khi nó phá. Đây là sai lầm của Chương 3 và Chương 10, gặp lại một lần nữa, và đáng để diệt lại. Phá bất kỳ liên kết nào cũng tốn năng lượng, như [[bond-energy]] đã trình bày. Liên kết phosphate của ATP không khác: kéo phosphate ra tốn năng lượng, nó không toả ra. @fig:f2-11-atp-ledger vẽ bảng sổ đầy đủ, với nước được tính vào và mọi liên kết được đếm.

::: figure fig:f2-11-atp-ledger {fig=f2-11-atp-ledger width=0.9 alt="Một bảng sổ hai cột với một sơ đồ năng lượng bên cạnh. Bên trái, các chất phản ứng: ATP vẽ như một chuỗi ba vòng tròn phosphate nối nhau, cộng một phân tử nước H O H. Bên phải, các sản phẩm: ADP vẽ như hai vòng tròn phosphate nối nhau, cộng một nhóm phosphate tự do có một O H, và nguyên tử hydrogen bị tách ra khỏi nước nối vào. Giữa chúng, một ghi chú liệt kê các liên kết bị phá, nối phosphate với phosphate và một O H của nước, và các liên kết được tạo, O H của nước nối vào phosphate và H của nó nối vào ADP. Bên cạnh, một sơ đồ năng lượng cho thấy các chất phản ứng cao và các sản phẩm thấp hơn khoảng 30 kilojoule trên mol, ghi delta G âm, với chú thích rằng các sản phẩm bền hơn, không phải rằng liên kết bị phá giải phóng năng lượng."}
Bảng sổ của sự phân huỷ ATP, với nước được tính vào. Phá nối phosphate và một liên kết của nước tốn năng lượng. Tạo các liên kết mới của sản phẩm trả lại nhiều hơn. Các sản phẩm, ADP và phosphate tự do, bền hơn ATP và nước cộng lại: chúng mang ít căng điện hơn và nằm thoải mái hơn giữa nước xung quanh. Năng lượng tự do giảm khoảng \qty{30}{kJ/mol}. Độ giảm đến từ việc sản phẩm bền hơn, không phải từ một liên kết toả năng lượng khi nó phá.
:::

Vậy năng lượng tự do của ATP không ẩn trong một liên kết, chờ bật ra. Nó là khoảng cách năng lượng tự do giữa các chất phản ứng, ATP và nước, với các sản phẩm bền hơn, ADP và phosphate. Tế bào rút từ khoảng cách đó. Nó không bao giờ lấy năng lượng bằng cách tự phá một liên kết; nó lấy bằng cách để cả phản ứng chạy đến các sản phẩm bền hơn của nó, kể cả nước.

## Ghép một bước thật

Hãy xem tế bào ghép ATP vào bước đầu tiên mà nó thực hiện với đường từ thức ăn của bạn. Để bẫy glucose bên trong tế bào, tế bào gắn một phosphate vào nó, tạo ra glucose 6-phosphate. Gắn một phosphate vào glucose từ phosphate tự do là lên dốc và sẽ không tự chạy. Tế bào ghép nó vào sự phân huỷ ATP, vốn chạy xuống dốc, và cặp đôi chạy được.

::: example ex:f2-11-coupling (Bẫy glucose bằng một phosphate từ ATP)
Gắn một phosphate vào glucose, tự nó, là lên dốc [@alberts2023]:
$$ \text{glucose} + \text{phosphate} \rightarrow \text{glucose 6-phosphate} + \text{water}, \qquad \Delta G = \qty{+13.8}{kJ/mol}. $$
Phá ATP là xuống dốc:
$$ \text{ATP} + \text{water} \rightarrow \text{ADP} + \text{phosphate}, \qquad \Delta G = \qty{-30.5}{kJ/mol}. $$
Tế bào chạy cả hai như một phản ứng, trong đó ATP trao thẳng phosphate của nó cho glucose, nên chúng chung phosphate và nước:
$$ \text{glucose} + \text{ATP} \rightarrow \text{glucose 6-phosphate} + \text{ADP}. $$
Cộng hai biến thiên năng lượng tự do:
$$ \Delta G_\mathrm{total} = \qty{+13.8}{kJ/mol} + (\qty{-30.5}{kJ/mol}) = \qty{-16.7}{kJ/mol}. $$
Cái tổng âm, nên phản ứng ghép tự chạy. Bước lên dốc đã được trả giá, còn dư ra. @fig:f2-11-coupling vẽ mũi tên lên dốc và mũi tên xuống dốc dài hơn cộng lại thành một độ rơi ròng.
:::

::: figure fig:f2-11-coupling {fig=f2-11-coupling width=0.85 alt="Một sơ đồ năng lượng cho thấy năng lượng tự do dọc cạnh bên. Bên trái, một mũi tên đi lên ngắn ghi gắn phosphate vào glucose, delta G cộng 13,8 kilojoule trên mol, lên dốc. Ở giữa, một mũi tên đi xuống dài hơn ghi phá ATP, delta G trừ 30,5 kilojoule trên mol, xuống dốc. Bên phải, một mũi tên duy nhất từ mức đầu xuống một mức thấp hơn, ghi phản ứng ghép, delta G ròng trừ 16,7 kilojoule trên mol, tự chạy. Một dấu ngoặc cho thấy mũi tên xuống dốc dài hơn mũi tên lên dốc đúng bằng lượng ròng."}
Ghép một bước lên dốc vào một bước xuống dốc. Gắn một phosphate vào glucose leo \qty{13.8}{kJ/mol} và sẽ không tự chạy. Phá ATP rơi \qty{30.5}{kJ/mol}. Chạy như một phản ứng chung phosphate, cặp đôi rơi ròng \qty{16.7}{kJ/mol}, nên nó tự chạy. Phản ứng xuống dốc trả giá cho phản ứng lên dốc, còn dư ra năng lượng tự do.
:::

::: evidence ev:f2-11-coupling (Một trung gian chung là cái làm cho sự ghép cặp hoạt động)
*Câu hỏi.* Vì sao ATP có thể thúc một phản ứng lên dốc, trong khi chạy hai phản ứng trong cùng một cốc thì không được?

*Phương pháp.* Các nhà hoá sinh so sánh một phản ứng lên dốc tự nó, sự phân huỷ ATP tự nó, và hai phản ứng ghép qua một trung gian chung nhờ một enzyme, đo xem mỗi cái chạy được bao xa [@alberts2023].

*Đối chứng.* Glucose và ATP trộn trong nước không có enzyme: cả sự chuyển phosphate lẫn sự phân huỷ ATP đều không chạy với tốc độ có ích nào.

*Kết quả.* Chỉ khi một enzyme trao phosphate thẳng từ ATP sang glucose, qua một bước chung, thì glucose mới nhận được phosphate của nó. Khi đó năng lượng tự do của sự phân huỷ ATP được tiêu vào bước lên dốc.

*Loại trừ.* Nó loại trừ ý tưởng rằng nhiệt từ sự phân huỷ ATP hâm phản ứng lên dốc cho chạy. Mối nối là một phân tử chung, không phải nhiệt chung.

*Còn bỏ ngỏ.* Các con số ở đây là cho điều kiện chuẩn; năng lượng tự do thật trong một tế bào phụ thuộc vào lượng ATP, ADP và phosphate có mặt, điều mà Chương 13 bàn tới.
:::

Đây là câu trả lời của tế bào cho định luật hai. Nó không thể làm một phản ứng lên dốc chạy bằng cách ước. Nó trả giá, bằng năng lượng tự do của ATP, và nó làm ra ATP bằng cách chạy sự oxi hoá xuống dốc của thức ăn. Một cơ thể sống giữ trật tự gọn gàng, entropy thấp của nó bằng cách trút ra một sự hỗn độn lớn hơn cho môi trường quanh nó, dưới dạng nhiệt và chất thải. @sec:direction-across-scales theo dõi khoản trả giá đó từ một phân tử lên đến cả cơ thể.

::: check chk:f2-11-coupling-total
Một phản ứng lên dốc có $\Delta G = \qty{+20}{kJ/mol}$. Nó được ghép vào sự phân huỷ ATP ở $\qty{-30}{kJ/mol}$. Tổng biến thiên năng lượng tự do là bao nhiêu, và phản ứng ghép có tự chạy không?
:::

::: check chk:f2-11-not-in-bond
Một học sinh nói "năng lượng của ATP được chứa trong liên kết phosphate cuối của nó và được giải phóng khi liên kết phá." Hãy nêu hai điều sai với câu này, dùng bảng sổ của @fig:f2-11-atp-ledger.
:::

::: check chk:f2-11-shared
Vì sao hai phản ứng trong một sự ghép cặp phải chung một phân tử, thay vì xảy ra cạnh nhau trong cùng một cốc? Trả lời trong một câu.
:::
