---
title: Một cánh tay mang hai carbon
source: content/M2-metabolism/06-the-citric-acid-cycle/02-from-pyruvate-to-acetyl.md
source_hash: "e6173224"
translator: agent:m2-ch06
reviewed_by: ""
---

Hãy làm đông ti thể của tim lợn trong một màng băng mỏng, rồi nhìn bằng kính hiển vi điện tử. Những hình tròn lớn nổi lên, mỗi hình là một quả cầu với một lớp chấm bao quanh. Chúng rộng từ 40 đến 60 nanômét [@wang2025]. Ribosome, cỗ máy lắp ghép protein của bạn, chỉ rộng khoảng một nửa [@milo2015].

Mỗi quả cầu có một việc. Nó lấy nhóm acid khỏi pyruvate, giữ lại hai electron, và trao hai carbon còn lại cho coenzyme A. Carbon của mỗi lát bánh mì mà bạn đốt đều đi qua một quả cầu như thế.

## Một phản ứng, ba enzyme

[[glycolysis|Đường phân]] kết thúc trong bào tương với pyruvate. Một protein vận chuyển cho pyruvate đi qua màng trong vào chất nền. Ở đó điều này xảy ra:

$$ \text{pyruvate} + \text{CoA} + \text{NAD}^+ \longrightarrow \text{acetyl-CoA} + \text{CO}_2 + \text{NADH} $$

Phương trình đã cân bằng như đang viết, không có proton tự do ở bên nào [@bansal2022]. Nhóm acid của pyruvate từng là carbon 3 hoặc carbon 4 của glucose, và đây là nơi chúng rời đi. Các carbon 1, 2, 5 và 6 đi tiếp dưới dạng nhóm acetyl.

Ba enzyme chia nhau công việc. Chúng được gọi là E1, E2 và E3, và được lắp chung thành một quả cầu.

::: definition def:m2-06-pdh (Phức hợp pyruvate dehydrogenase) {lean="none: a name of a machine of proteins"}
**Phức hợp pyruvate dehydrogenase** là một khối lớn gồm ba loại enzyme. Cùng nhau chúng biến pyruvate, coenzyme A và NAD⁺ thành acetyl-CoA, carbon dioxide và NADH, và chúng chuyền các mảnh cho nhau mà không buông ra.
:::

Làm sao chuyền một thứ đi mà không buông nó ra? Bạn giữ nó trên một cánh tay. Cánh tay ấy tên là lipoate. Nó là một chuỗi nhỏ gắn vào E2, gần đầu mút có hai nguyên tử lưu huỳnh. Khi hai nguyên tử lưu huỳnh nối với nhau, cánh tay sẵn sàng nhận hàng. @fig:m2-06-swinging-arm cho thấy một vòng làm việc.

::: mechanism mech:m2-06-swinging-arm (Một vòng làm việc của cánh tay)
1. *Nhận.* Trên E1, thiamine diphosphate giữ pyruvate ở carbon giữa. Carbon dioxide rời đi, và thiamine giữ cặp electron. Cánh tay từ E2 đung đưa sang. Hai carbon còn lại chuyển sang một nguyên tử lưu huỳnh của nó dưới dạng nhóm acetyl. Liên kết giữa hai lưu huỳnh đứt, và nhờ thế cánh tay đã nhận hai electron.
2. *Trao.* Cánh tay quay về E2. Coenzyme A nhận nhóm acetyl và rời đi dưới dạng acetyl-CoA. Lúc này cánh tay có hai nhóm SH, nghĩa là nó vẫn giữ hai electron, cùng với hai hydrogen.
3. *Nạp lại.* Cánh tay đung đưa sang E3. FAD trong E3 nhận hai electron, và hai lưu huỳnh lại nối với nhau. FAD chuyền electron cho NAD⁺, và NADH rời đi.

::: figure fig:m2-06-swinging-arm {fig=m2-06-swinging-arm width=1 alt="Ba tấm thẻ với cùng ba enzyme: E1 ở phía trên bên trái, E2 ở dưới chính giữa, E3 ở phía trên bên phải. Một cánh tay gắn chặt trên E2 và có hai nguyên tử lưu huỳnh ở đầu. Thẻ 1: cánh tay với tới E1. Pyruvate với một đĩa rỗng và hai đĩa đặc đi vào, carbon dioxide với đĩa rỗng đi ra, và hai đĩa đặc treo trên một lưu huỳnh. Thẻ 2: cánh tay gập lại về E2, và hai đĩa đặc chuyển sang một hình lục giác, coenzyme A. Thẻ 3: cánh tay với tới E3, trong E3 có một hình thoi thay cho FAD, và một hình vuông rỗng thay cho NAD trở thành một hình vuông đặc thay cho NADH."}
Một vòng làm việc của phức hợp pyruvate dehydrogenase. Các đĩa là nguyên tử carbon: rỗng là nhóm acid của pyruvate; đặc là hai carbon đi tiếp. Hình lục giác là coenzyme A, hình thoi là FAD, hình vuông là NAD. Hình phác, không đúng tỉ lệ.
:::
:::

Tập M1 theo cặp electron qua bước đầu (@sec:thiamine-takes-the-pair). Ở đây hãy nhìn cánh tay: sản phẩm dở dang không bao giờ trôi đi, và không enzyme nào khác lấy được nó.

## Năm kẻ trợ giúp và các vitamin của chúng

Năm [[coenzyme|coenzyme]] cùng làm việc trong một quả cầu này. Bốn trong số đó bạn không thể tự làm ra từ đầu. Bạn ăn một phần của mỗi chất dưới dạng vitamin.

::: compare cmp:m2-06-five-helpers (Năm kẻ trợ giúp của phức hợp)
| | Nó làm gì ở đây | Đứng sau nó |
| --- | --- | --- |
| Thiamine diphosphate, trong E1 | giữ cặp electron khi carbon dioxide rời đi | thiamine, vitamin B1 |
| Lipoate, trên E2 | cánh tay mang hai carbon và hai electron | không có vitamin: cơ thể tự làm ra |
| Coenzyme A | mang nhóm acetyl đi | pantothenate, vitamin B5 |
| FAD, trong E3 | nhận hai electron từ cánh tay | riboflavin, vitamin B2 |
| NAD⁺ | mang electron đi | niacin, vitamin B3 |
:::

Vậy thiếu một vitamin có thể động tới việc đốt mọi loại đường, và Tập M1 kể người ta tìm ra điều này nhờ đàn gà mái như thế nào (@sec:the-hens-of-batavia). Ai lo lắng về vitamin của chính mình thì nên hỏi bác sĩ hoặc điều dưỡng.

## Cánh tay ngồi trên một mảnh biết di chuyển

Lõi của phức hợp ở người có 60 chuỗi, gồm 48 chuỗi E2 và 12 chuỗi của một họ hàng gần. Quanh lõi có chỗ cho tối đa 48 bản E1 và 12 bản E3. Một phức hợp đầy đủ sẽ nặng 12 triệu dalton [@zdanowicz2024], gần gấp ba một ribosome của người với 4,3 triệu [@gilles2020]. Ở tim lợn nhiều chỗ để trống. Trung bình một quả cầu ở đó có 21 bản E1 và 4 bản E3, và khối lượng trung bình khoảng 7,5 triệu [@wang2025].

Một trung tâm hoạt động của E1 nằm cách một trung tâm của E2 chừng \qty{95}{Å}. Cánh tay lipoate quá ngắn so với khoảng ấy. Vì vậy cánh tay được gắn trên một [[protein-domain|miền protein]] nhỏ riêng của nó, và miền này treo trên một đoạn chuỗi protein lỏng lẻo [@zhou2001]. Hãy nghĩ tới một bàn tay trên một cánh tay, và cánh tay ấy lại buộc vào một sợi dây. Cả hai cùng đung đưa [@perham2000].

::: example ex:m2-06-room-between (Quả cầu có đặc không?)
*Thể tích của quả cầu.* Hãy lấy một quả cầu rộng \qty{50}{nm}. Thể tích của nó là $\tfrac{4}{3}\pi \times 25^3 \approx 65000$ nanômét khối.

*Thể tích của protein.* Một triệu dalton protein chiếm khoảng 1 200 nanômét khối, nên 7,5 triệu chiếm khoảng 9 100.

*Tỉ phần.* $9100/65000 \approx 0.14$.

*Ý nghĩa.* Chỉ một phần bảy là protein, còn lại là nước. Quả cầu giống một bụi cây hơn là một hòn đá, có chỗ cho các cánh tay đung đưa.
:::

## Cánh cửa một chiều có khoá

Ở động vật phản ứng này không chạy ngược. Một khi pyruvate đã mất nhóm acid, không có gì trong tế bào bạn làm lại được pyruvate từ acetyl-CoA. Carbon đã đi qua thì có thể bị đốt hoặc được xây thành chất béo, nhưng nó không thêm gì cho glucose của cơ thể. Chương 11 giải thích hệ quả.

Cửa một chiều thì cần khoá. Các sản phẩm của phản ứng, NADH và acetyl-CoA, làm nó chậm lại. Chúng còn bật một kinase gắn một phosphate lên E1, và E1 mang phosphate này thì không làm việc. Một phosphatase lại gỡ phosphate ra [@nelson2021]. Vậy một tế bào có nhiều acetyl-CoA từ chất béo thì đóng cửa với đường. Bạn đã biết cả hai loại công tắc từ Tập M1, [[feedback-inhibition|ức chế ngược]] và [[protein-phosphorylation|phosphoryl hoá]].

::: check chk:m2-06-carbon-three-again
Một glucose chỉ được đánh dấu ở carbon 1. Dấu ấy có rời đi thành carbon dioxide ở phức hợp pyruvate dehydrogenase không? Còn một dấu ở carbon 4 thì sao?
:::

::: check chk:m2-06-arm-without-e3
Một phức hợp có E1 và E2 nhưng không có E3. Bạn cho nó pyruvate, coenzyme A và NAD⁺. Nó làm ra được bao nhiêu acetyl-CoA, và vì sao nó dừng lại?
:::

Hai nguyên tử carbon giờ đang treo trên coenzyme A. Chúng đã tới một cái vòng, và cái vòng ấy mở đầu bằng một bước lạ: nó gắn chúng vào một thứ lớn hơn.
