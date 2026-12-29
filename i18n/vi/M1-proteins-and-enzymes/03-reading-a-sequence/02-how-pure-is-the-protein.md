---
title: Protein sạch đến đâu?
source: content/M1-proteins-and-enzymes/03-reading-a-sequence/02-how-pure-is-the-protein.md
source_hash: "b594a3f6"
translator: agent:m1-ch03
reviewed_by: ""
---

Hai cái cốc đứng trên bàn, và cả hai chứa một chất lỏng trong. Hãy nhỏ một giọt của cốc thứ nhất vào thứ nước đục gồm vi khuẩn chết, và nước trong lại sau một phút. Làm như thế với cốc thứ hai, và không có gì xảy ra. Vậy lysozyme ở trong cốc thứ nhất. Đó là một phép thử *hoạt độ*: nó không cho thấy protein, nó cho thấy việc mà protein làm.

## Hai phép thử, một con số

Ta đo hoạt độ bằng đơn vị. Mỗi phòng thí nghiệm tự chọn đơn vị của mình và ghi lại đã chọn thế nào. Ở đây, một đơn vị là lượng lysozyme làm trong một thể tích nước đục cố định trong một phút, ở nhiệt độ và pH cố định. Lượng lysozyme gấp đôi cho số đơn vị gấp đôi.

Phép thử thứ hai tìm mọi protein. Một chất màu đổi màu khi gắn vào protein là đủ dùng. Bây giờ hãy chia kết quả này cho kết quả kia.

::: definition def:m1-03-specific-activity (Hoạt độ riêng) {lean="none: a quotient of two measured amounts"}
**Hoạt độ riêng** của một mẫu là hoạt độ của nó chia cho khối lượng của toàn bộ protein trong đó:
$$ \text{hoạt độ riêng} = \frac{\text{số đơn vị hoạt độ}}{\text{khối lượng toàn bộ protein}}. $$
:::

Hãy nghĩ đến một túi hạt trộn mà bạn chỉ muốn lấy hạt phỉ. Nếu bạn bỏ quả óc chó đi, số hạt phỉ vẫn thế còn cái túi nhẹ hơn. Vậy số hạt phỉ trong mỗi kilôgam tăng lên, cho đến khi chỉ còn hạt phỉ. Với một enzyme cũng vậy. Mỗi bước tốt bỏ đi các protein khác, và hoạt độ riêng tăng. Khi nó giữ nguyên qua thêm một bước thuộc kiểu mới, có thể protein đã tinh sạch.

::: example ex:m1-03-purification-table (Một bảng tinh sạch, với số đặt ra)
Ai đó tinh sạch lysozyme từ lòng trắng của một quả trứng. Người ấy đo hai cột số đầu, và bạn tính phần còn lại.

| Bước | Toàn bộ protein (mg) | Hoạt độ (đơn vị) | Hoạt độ riêng (đơn vị trong một mg) | Hiệu suất (%) | Mức tăng |
| --- | --- | --- | --- | --- | --- |
| dịch chiết | 3 000 | 105 000 | 35 | 100 | 1 |
| cột điện tích | 105 | 94 500 | 900 | 90 | 25,7 |
| cột kích thước | 84 | 84 000 | 1 000 | 80 | 28,6 |

*Hoạt độ riêng* sau cột điện tích: $94500/105 = 900$ đơn vị trong mỗi miligam.

*Hiệu suất* là phần hoạt độ vẫn còn: $94500/105000 = 0.90$, tức 90 phần trăm. Một phần mười còn lại đã bám trên hạt hoặc bị bỏ đi trong các phân đoạn yếu.

*Mức tăng* là hoạt độ riêng mới chia cho hoạt độ riêng ban đầu: $900/35 = 25.7$. Protein sạch gấp khoảng 26 lần so với trong dịch chiết.

*Nó có thể đi xa đến đâu?* Nếu lysozyme chiếm 3,5 phần trăm toàn bộ protein, lysozyme tinh sạch sẽ sạch gấp $1/0.035 = 28.6$ lần so với dịch chiết. Bảng đạt đến 28,6 ở bước cuối. Vậy không còn protein nào khác với lượng đáng kể.
:::

Mỗi bước cũng có cái giá của nó. Bước cuối làm hoạt độ riêng tăng một phần chín, và làm mất một phần chín lysozyme. Nếu mười bước, mỗi bước giữ lại 80 phần trăm, thì hiệu suất cuối cùng là $0.8^{10} = 0.107$, khoảng một phần mười. Vì thế bạn muốn ít bước, và mỗi bước phải hỏi một câu mới.

::: check chk:m1-03-yield-or-purity
Bước A cho hiệu suất 95 phần trăm và mức tăng 2. Bước B cho hiệu suất 50 phần trăm và mức tăng 40. Bạn sẽ dùng bước nào cho một protein chỉ chiếm một phần mười nghìn của dịch chiết, và vì sao?
:::

## Một bức ảnh của hỗn hợp

Bảng số nói trong mỗi miligam có bao nhiêu lysozyme. Nó không cho thấy phần còn lại. Để thấy, bạn dùng [[gel-electrophoresis>|một bản gel trong điện trường]]. Tập F7 kể cách làm. Đây là những gì bạn cần để đọc một bản gel.

Mẫu được đun nóng với một chất tẩy rửa, sodium dodecyl sulfate, gọi là SDS. Những cái đuôi dài của nó bám vào protein, và phân tử đang gấp mở ra thành một chuỗi lỏng lẻo. Nhiều protein khác nhau gắn một khối lượng SDS gần như nhau cho mỗi gam [@reynoldstanford1970]. Mỗi SDS mang một điện tích âm, và chúng nhiều đến mức điện tích của chính protein hầu như không còn đáng kể. Vì thế mọi chuỗi đều chạy về đầu dương. Gel là một tấm lưới với những khe hẹp, và chuỗi dài lách qua chậm hơn chuỗi ngắn. Sau một giờ, các chuỗi đứng theo thứ tự kích thước. Một thuốc nhuộm xanh làm chúng hiện ra thành các vạch.

@fig:m1-03-gel cho thấy ba mẫu của chúng ta. Mẫu thứ nhất có nhiều vạch, và mẫu thứ ba có một.

::: figure fig:m1-03-gel {fig=m1-03-gel width=1 alt="Phần a: hình vẽ một bản gel có bốn làn. Làn chuẩn có các vạch ở 100, 75, 50, 25 và 10 nghìn. Dịch chiết có những vạch đậm gần 77, 45 và 28 nghìn và một vạch yếu hơn gần 14 nghìn. Sau cột điện tích có một vạch đậm gần 14 nghìn và hai vạch mờ phía trên. Sau cột kích thước chỉ còn vạch gần 14 nghìn. Phần b: một đồ thị của khối lượng, trên thang có bước bằng nhau cho những hệ số bằng nhau, theo quãng đường tính bằng milimét. Năm chất chuẩn nằm trên một đường thẳng đi xuống. Một đường đứt nét dẫn từ 53 milimét đến đường thẳng và đến khối lượng 14,7 nghìn."}
(a) Hình vẽ một bản gel với các vạch là số đặt ra, khớp với bảng. (b) Các chất chuẩn của chính bản gel ấy. Quãng đường và logarit của khối lượng nằm trên một đường thẳng, nên quãng đường của một vạch chưa biết cho ta khối lượng của nó.
:::

::: example ex:m1-03-read-the-gel (Đọc khối lượng từ một bản gel, với số đặt ra)
Trong @fig:m1-03-gel, chất chuẩn 100 000 chạy được \qty{8}{mm} và chất chuẩn 10 000 chạy được \qty{62}{mm}. Vậy khối lượng nhỏ đi mười lần thì chạy xa thêm $62 - 8 = 54$ milimét. Vạch lysozyme nằm ở \qty{53}{mm}. Chuỗi ấy nặng bao nhiêu?

Nó nằm cao hơn chất chuẩn 10 000 một quãng $62 - 53 = 9$ milimét, và đó là $9/54 = 0.167$ của một bước mười lần. Vậy khối lượng là
$$ 10000 \times 10^{0.167} = 14700. $$
Khối lượng tính từ trình tự là 14 300. Bản gel cho số cao hơn khoảng 3 phần trăm, thế là tốt đối với gel.
:::

::: evidence ev:m1-03-gel-and-mass (Quãng đường trên gel có đi theo khối lượng không?)
*Câu hỏi.* Có thể tin khối lượng mà một bản gel có SDS cho ra, với mọi loại protein không?

*Phương pháp.* Klaus Weber và Mary Osborn cho khoảng 40 protein chạy qua những bản gel như thế và đo xem mỗi protein đi được bao xa [@weberosborn1969].

*Đối chứng.* Khối lượng của mỗi chuỗi đã được biết từ trước nhờ những phương pháp khác.

*Kết quả.* Quãng đường nằm trên một đường trơn theo logarit của khối lượng. Khối lượng từ gel khớp với khối lượng đã biết trong khoảng 10 phần trăm.

*Loại trừ.* Khả năng điện tích riêng hay hình dạng gấp của các protein này quyết định chúng chạy bao xa. 40 protein khác nhau ở cả hai điều ấy, mà một đường dùng được cho tất cả.

*Còn bỏ ngỏ.* Một số chuỗi không tuân theo. Những protein mang chuỗi đường dài, hoặc gắn ít SDS hơn, đứng sai chỗ.
:::

::: pitfall pit:m1-03-one-band (Một vạch chưa phải là một protein)
Hai chuỗi cùng kích thước tạo ra một vạch. Một protein có lượng nhỏ tạo ra một vạch quá mờ để thấy. Và một protein tinh sạch gồm hai chuỗi khác kích thước tạo ra *hai* vạch, vì SDS để chúng rời nhau. Vậy trước khi nói "tinh sạch", hãy hỏi theo nhiều cách: một bản gel, một cột mới, một hoạt độ riêng không tăng nữa. Sanger còn có thêm một câu để hỏi: có bao nhiêu loại mắt xích đầu tiên? Đó là mục tiếp theo.
:::

::: check chk:m1-03-two-lanes
Một mẫu cho một vạch duy nhất ở 30 000. Một cột kích thước giữ protein nguyên vẹn cho 60 000 với cùng mẫu ấy. Hãy nêu hai cách giải thích khớp với cả hai kết quả.
:::
