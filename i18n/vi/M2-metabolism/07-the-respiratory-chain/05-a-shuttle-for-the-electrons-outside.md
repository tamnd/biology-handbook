---
title: Con thoi cho các electron ở bên ngoài
source: content/M2-metabolism/07-the-respiratory-chain/05-a-shuttle-for-the-electrons-outside.md
source_hash: "c2a78f1a"
translator: agent:m2-ch07
reviewed_by: ""
---

Một người chạy đuổi theo xe buýt, và đường phân trong cơ chân nạp đầy hàng tỉ NADH. Tất cả nằm trong bào tương. Chuỗi có thể làm rỗng chúng ở cách đó không xa, phía sau màng trong. Và tấm màng ấy không có cửa cho NADH.

Vậy bạn gửi electron đi mà không gửi chất mang. Hãy đặt chúng lên một phân tử có cửa để qua, lấy chúng xuống ở bên kia, rồi gửi phân tử đã rỗng trở về.

**Con thoi electron** là một bộ gồm các enzyme và chất mang đưa electron của NADH qua màng trong, hoặc vào trong màng ấy, còn bản thân NADH thì ở nguyên chỗ. Động vật có hai con thoi như thế (@fig:m2-07-shuttles).

::: figure fig:m2-07-shuttles {fig=m2-07-shuttles width=1 alt="Hai khung với màng trong là một dải, chất nền ở trên và bên ngoài ở dưới. Bên trái, malate cùng aspartate: ở bên ngoài, oxaloacetate nhận electron của NADH và thành malate; malate đi lên qua màng; trong chất nền nó thành oxaloacetate và một NADH mới; một mũi tên đứt nét, aspartate, đi trở xuống. Bên phải, glycerol 3-phosphate: ở bên ngoài, NADH biến dihydroxyacetone phosphate thành glycerol 3-phosphate, và một enzyme trong màng chuyền hai electron cho ubiquinone."}
Chất nền ở trên và bào tương ở dưới, mũi tên đỏ là electron. Trái: malate mang chúng qua màng, và một NADH mới xuất hiện trong chất nền. Phải: glycerol 3-phosphate trao chúng cho một enzyme ở mặt ngoài của màng, và chúng tới ubiquinone.
:::

## Malate đi vào, aspartate đi ra

Hãy theo khung bên trái. Trong bào tương, NADH trao hai electron cho oxaloacetate, và oxaloacetate thành malate. Đây là bước cuối của chu trình Krebs chạy theo chiều ngược lại. Malate có một cánh cửa trên màng. Trong chất nền, malate lại thành oxaloacetate, và một NAD của chất nền thành NADH. Các electron vào chuỗi ở phức hệ I.

Còn một vấn đề. Phần carbon phải trở ra, nếu không bào tương sẽ sớm cạn oxaloacetate. Nhưng oxaloacetate không có cửa. Vì thế nó nhận một nhóm amino từ glutamate và thành [[amino-acid|aspartate]], chất có cửa. Ra tới bên ngoài, nhóm amino lại được lấy đi. Đó là lý do cả bộ này được gọi là con thoi malate-aspartate [@broeks2021].

## Glycerol 3-phosphate dừng ở cửa

Khung bên phải có ít bộ phận hơn. Trong bào tương, NADH trao electron cho dihydroxyacetone phosphate, một trong hai nửa sinh ra từ nhát cắt ở Chương 4. Từ đó sinh ra glycerol 3-phosphate. Nó không đi vào. Một enzyme thứ hai nằm ở mặt ngoài của màng trong và giữ một FAD. Nó nhận các electron và chuyền chúng cho ubiquinone trong màng [@broeks2021].

Các electron đã bỏ lỡ phức hệ I, và cùng với nó là bốn proton. Cái giá là thế: $4/4 = 1$ ATP cho mỗi NADH, và hai cho mỗi glucose. Đó là chỗ khác nhau giữa 32 và 30.

## Vì sao cách rẻ tiền lại tốn hơn?

Vì sao có tế bào dùng con đường làm mất một ATP? Hãy xem con đường malate phải làm gì. Trong bào tương phần lớn NAD là rỗng, còn trong chất nền số NAD đầy nhiều hơn hẳn. Vậy con thoi phải đẩy electron từ nơi có ít tới nơi có nhiều.

::: example ex:m2-07-uphill-shuttle (Con dốc cao bao nhiêu?)
Một bài tổng quan cho thế của cặp NAD⁺/NADH trong tế bào là −229 milivôn ở bào tương và −320 milivôn ở chất nền [@glancy2021].

*Con dốc.* Chênh lệch là $320 - 229 = 91$ milivôn, hay 0,091 vôn. Electron tự chạy về phía có thế cao hơn, tức là đi ra khỏi chất nền. Vì vậy con thoi phải trả giá. Với hai electron, giá ấy là $2 \times 96.485 \times 0.091 \approx 17.6$ kilôjun trên một mol NADH.

*Khoản trả.* Khi aspartate đi ra và glutamate đi vào, một proton theo vào chất nền, và tính gộp là một điện tích dương. Điện áp qua màng khoảng 180 milivôn [@glancy2021]. Một mol điện tích đi qua 0,180 vôn cho $96.485 \times 0.180 \approx 17.4$ kilôjun.

*So sánh.* Hai con số gần như bằng nhau. Điện áp của màng trả cho việc leo dốc.
:::

Vậy con đường này cũng không miễn phí. Nó tốn khoảng một proton cho mỗi NADH, bằng một phần tư ATP. Khi ấy con đường malate cho ít hơn 32 một chút.

Con đường glycerol 3-phosphate thì xuống dốc chứ không lên dốc. Từ −229 milivôn tới ubiquinone ở khoảng +45, electron đi xuống hơn một phần tư vôn. Vì vậy con đường này vẫn chạy cả khi NADH trong bào tương thấp. Bạn trả một ATP, và được tốc độ cùng một chiều đi cố định.

## Mô nào dùng con thoi nào?

::: compare cmp:m2-07-two-shuttles (Hai con thoi)
| | Malate cùng aspartate | Glycerol 3-phosphate |
| --- | --- | --- |
| Cái gì đi qua màng | malate vào, aspartate ra | không có gì |
| Electron tới đâu | NADH trong chất nền | ubiquinone |
| Proton được chuyển cho hai electron | 10 | 6 |
| ATP cho một glucose | khoảng 32 | 30 |
| Nơi nó quan trọng nhất ở động vật có vú | gan, tim, não | mỡ nâu, cơ, não |
:::

Hàng cuối tóm lại nhiều bài báo [@broeks2021; @call2026]. Phần lớn các mô có cả hai, và ở người thì ít tỉ lệ nào được đo trong mô sống. Vì vậy một câu như "cơ cho 30 còn gan cho 32" là quy tắc để đi thi chứ không phải định luật của cơ thể.

Ở côn trùng, cơ bay chạy bằng con đường glycerol 3-phosphate [@mesquita2021]. Ở đó tốc độ quan trọng hơn một ATP trong mười sáu.

::: check chk:m2-07-red-cell-shuttle
Hồng cầu không có ti thể. Nó có cần con thoi không? Nó làm rỗng NADH của mình bằng cách nào? (Chương 5, Khi thiếu oxygen.)
:::

Giờ mọi electron đã vào hàng. Chuyện gì xảy ra nếu hàng dừng lại?
