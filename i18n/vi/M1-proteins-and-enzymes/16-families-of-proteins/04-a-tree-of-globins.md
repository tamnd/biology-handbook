---
title: Các globin tự vẽ cây của mình
source: content/M1-proteins-and-enzymes/16-families-of-proteins/04-a-tree-of-globins.md
source_hash: "0ad1801e"
translator: agent:m1-ch16
reviewed_by: ""
---

Đây là bốn chuỗi globin của người và sáu con số. Mỗi con số cho biết hai chuỗi khác nhau ở bao nhiêu trong 100 chỗ.

| | zeta | beta | delta |
| --- | --- | --- | --- |
| alpha | 40 | 55 | 54 |
| zeta | | 63 | 61 |
| beta | | | 7 |

Chỉ với một cây bút chì, bạn vẽ được một cây gia đình từ chúng. Quy tắc là: càng ít khác biệt thì tách nhau càng muộn.

::: example ex:m1-16-join-nearest (Từ sáu con số đến một cái cây)
Hãy lấy số nhỏ nhất. Beta và delta khác nhau ở 7 trong 100 chỗ, nên chúng tách nhau sau cùng. Hãy nối chúng bằng một chạc ngắn. Số nhỏ tiếp theo là 40, giữa alpha và zeta. Hãy nối hai chuỗi này bằng một chạc dài hơn. Bây giờ còn lại hai cặp. Giữa một thành viên của cặp này và một thành viên của cặp kia, bạn đọc được 55, 54, 63 và 61, trung bình là 58. Vậy chạc nối hai cặp nằm xa nhất trong quá khứ. Cái cây đã xong: ((alpha, zeta), (beta, delta)).
:::

Một chương trình cũng làm thế, nhưng cẩn thận hơn. Nó sửa mỗi con số để tính cả những chỗ đã thay đổi hai lần. Và nó cho mỗi nhánh một tốc độ riêng. Phương pháp dùng ở đây có tên là nối láng giềng [@saitou1987]. @fig:m1-16-globin-tree cho thấy kết quả với bảy chuỗi của bạn.

::: figure fig:m1-16-globin-tree {fig=m1-16-globin-tree width=1 alt="Một cái cây nằm ngang, gốc ở bên trái và bảy ngọn ở bên phải. Chạc đầu tiên tách myoglobin khỏi tất cả các chuỗi khác. Chạc tiếp theo tách alpha và zeta khỏi nhóm beta. Trong nhóm beta, một chạc nối gamma 1 với epsilon, một chạc khác nối beta với delta. Có các số ở các chạc: 91 ở alpha và zeta, 100 ở nhóm beta, 93 ở gamma 1 và epsilon, 98 ở beta và delta. Một thanh cho biết độ dài ứng với 0,2 thay đổi ở mỗi chỗ."}
Cây của bảy chuỗi globin người. Chiều dài của một đường từ trái sang phải là số thay đổi tính cho mỗi chỗ. Tính từ các trình tự của UniProt [@uniprotm1ch16].
:::

::: tree tree:m1-16-globins (Bảy globin của một người) {data=globins fig=fig:m1-16-globin-tree}
Nguồn: bảy trình tự người của UniProt [@uniprotm1ch16], ở 138 chỗ mà tất cả đều có. Phương pháp: nối láng giềng [@saitou1987], với gốc cây đặt ở myoglobin. Độ vững của mỗi nhánh ghi trên hình, tính bằng phần trăm của 1 000 lần lặp lại [@felsenstein1985bootstrap]. Chạc thứ nhất tách myoglobin khỏi các chuỗi của máu. Chạc thứ hai tách kiểu alpha khỏi kiểu beta.
:::

Một cái cây như thế chắc đến đâu? Joseph Felsenstein tìm ra một phép thử đơn giản năm 1985 [@felsenstein1985bootstrap]. Hãy rút ngẫu nhiên 138 chỗ từ 138 chỗ của bảng bắt cặp, và mỗi chỗ được phép ra nhiều lần. Dựng lại cây từ lần rút này. Làm như thế 1 000 lần, và đếm xem một chạc trở lại bao nhiêu lần. Beta và delta đứng cùng nhau trong 98 phần trăm số lần lặp lại. Chạc ấy không treo vào vài chỗ may mắn. Phép thử không tìm ra được một sai sót mà mọi chỗ cùng mắc, nên 98 phần trăm không phải là khả năng chạc ấy đúng.

## Hỏi một con cá chép

Cái cây nói rằng alpha và beta đã tách nhau từ lâu. Lâu bao nhiêu? Hãy hỏi một con vật mà dòng dõi của nó tách khỏi chúng ta từ sớm. Cá chép, *Cyprinus carpio*, cũng có chuỗi alpha và chuỗi beta. Tổ tiên chung cuối cùng của cá chép và người sống cách đây khoảng 435 triệu năm [@kumar2022].

Có thể gene được sao chép sau khi hai dòng tách nhau, mỗi bên một lần. Khi ấy alpha của bạn phải gần beta của chính bạn nhất. Hoặc lần sao chép đến trước. Khi ấy alpha của bạn phải gần alpha của cá chép hơn.

Hãy so sánh. Alpha của bạn trùng với alpha của cá chép ở 70 trong 141 chỗ, tức 50 phần trăm. Nó trùng với beta của chính bạn ở 62 trong 139 chỗ, tức 45 phần trăm. Ở phía bên kia cũng thế. Beta của bạn trùng với beta của cá chép 55 phần trăm. Còn hai chuỗi trong cùng con cá chép chỉ trùng nhau 37 phần trăm. Chuỗi alpha của bạn gần với một chuỗi dưới ao hơn là với bạn ghép của nó trong cùng một hồng cầu.

Vậy lần sao chép đến trước khi dòng của cá chép và dòng của người tách nhau. Có giới hạn nào xa hơn nữa không? Cá mút đá, một loài cá không hàm, không có cặp ấy. Haemoglobin của nó đến từ một nhánh khác của họ [@hoffmann2010].

## Một chiếc đồng hồ gõ không đều

Có thể ghi ngày tháng cho cái chạc ấy không? Hãy đếm các khác biệt giữa chuỗi alpha của người và của những con vật mà dòng dõi của chúng tách khỏi chúng ta vào những thời điểm đã biết. Ngựa: 17 trong 141. Gà: 42. Cá chép: 71. @fig:m1-16-clock cho thấy điều đó.

Nhưng khác biệt không phải là thay đổi. Khi một chỗ thay đổi hai lần, bạn chỉ thấy một khác biệt, hoặc chẳng thấy gì nếu chữ đầu tiên trở lại. Vì vậy số đếm được tụt lại càng lúc càng xa.

::: model mod:m1-16-clock (Những thay đổi đến theo ngẫu nhiên với tốc độ đều) {lean="none: a model of change in sequences, not a statement of mathematics"}
Mỗi chỗ của chuỗi thay đổi theo ngẫu nhiên, với cùng một tốc độ trung bình ở mọi chỗ và ở mọi dòng. Gọi $d$ là số thay đổi trung bình cho mỗi chỗ kể từ khi hai chuỗi tách nhau. Khi ấy tỉ lệ các chỗ chưa từng thay đổi là $e^{-d}$. Nếu $p$ là tỉ lệ các chỗ khác nhau, và một chỗ đã thay đổi được tính là khác, thì
$$ d = -\ln(1 - p). $$
Nếu tốc độ đều thì $d = k\,t$, trong đó $t$ là thời gian kể từ khi tách nhau. Mô hình sai khi có chỗ được tự do thay đổi còn chỗ khác hầu như không, và khi một dòng nhanh lên hoặc chậm lại. Ở globin cả hai điều đều đúng, nên kết quả chỉ là gần đúng.
:::

::: figure fig:m1-16-clock {fig=m1-16-clock width=1 alt="Một đồ thị. Trục ngang là thời gian kể từ tổ tiên chung cuối cùng, tính bằng triệu năm, từ 0 đến 600. Trục đứng là số thay đổi cho mỗi chỗ, từ 0 đến 1. Tám chấm là chuỗi alpha của chuột, bò, ngựa, chó, gà, ếch có vuốt, cá chép và cá nhám gai so với chuỗi của người. Chúng tăng từ 0,13 ở khoảng 90 triệu năm lên 0,7 ở 435 triệu năm. Một đường thẳng từ gốc toạ độ đi qua đám chấm. Một đường đứt nét ở 0,81, giá trị của alpha và beta người, gặp đường thẳng ở gần 540 triệu năm."}
Các thay đổi ở chuỗi alpha theo thời gian. Chấm: tám con vật so với người, với các thời điểm lấy từ TimeTree [@kumar2022]. Đường liền: đường thẳng khớp nhất đi từ gốc toạ độ. Đường đứt nét: giá trị của alpha người so với beta người, và thời điểm mà đường thẳng đạt tới nó.
:::

::: example ex:m1-16-date-of-copy (Gene globin được sao chép khi nào?)
Alpha và beta của người khác nhau ở 77 trong 139 chỗ, nên $p = 77/139 = 0.554$. Số thay đổi cho mỗi chỗ là
$$ d = -\ln(1 - p) = 0.807. $$
Đường thẳng trong hình có độ dốc $k = 0.0015$ thay đổi trong một triệu năm. Vậy thời gian kể từ lần sao chép là
$$ t = \frac{d}{k} = 538, $$
tính bằng triệu năm. Các điểm nằm rải quanh đường thẳng, có điểm lệch một phần ba chiều cao của nó. Vì vậy hãy đọc kết quả là "khoảng 500 triệu năm trước", chứ không phải 538.
:::

Những người dùng nhiều gene hơn và nhiều loài hơn đi đến khoảng 450 đến 500 triệu năm [@storz2013]. Điều đó khớp với cá chép, loài có cặp chuỗi ấy, và với cá mút đá, loài không có.

## Tự mình làm

::: lab lab:m1-16-globins (So sánh các globin từ UniProt) {kind=data data=globins minutes=40 alt="Một bảng năm hàng năm cột cho năm chuỗi globin, mới điền một nửa bằng các số phần trăm, và bên cạnh là một cây nhỏ vẽ bằng bút chì."}
Bạn cần một máy tính có kết nối mạng, bút chì và giấy. Nếu không có mạng, hãy dùng các tệp `sequences.csv` và `identities.csv` của bộ dữ liệu `globins`.

1. *Tiên đoán.* Bạn sẽ so sánh năm chuỗi của người: alpha, zeta, beta, epsilon và myoglobin. Hãy viết ra hai chuỗi nào bạn cho là gần nhau nhất, và chuỗi nào xa mọi chuỗi khác nhất.
2. *Lấy về.* Mở www.uniprot.org và chọn công cụ Align. Nhập các mã số P69905, P02008, P68871, P02100 và P02144, mỗi mã một dòng, rồi cho chạy.
3. *Đọc.* Trang web cho thấy năm chuỗi đặt cạnh nhau, và một bảng có độ đồng nhất của mỗi cặp. Hãy chép lại mười con số.
4. *Nhìn.* Hãy tìm một histidine, chữ H, đứng ở cả năm hàng và ngay trước nó là L hoặc S. Hãy dò theo các cột: bao nhiêu cột có cùng một chữ ở cả năm hàng?
5. *Vẽ.* Hãy nối cặp gần nhất, rồi cặp tiếp theo, như trong @ex:m1-16-join-nearest, cho tới khi còn một cây.
6. *Đối chứng của bạn.* Hãy viết chuỗi beta theo chiều ngược lại. So nó với alpha. Nó có cùng những chữ ấy, và thứ tự của nó không có nghĩa gì. Bây giờ bạn được độ đồng nhất bao nhiêu?
:::

::: check chk:m1-16-lab-results
Hãy viết ra mười con số của bạn, cây của bạn, và độ đồng nhất của chuỗi viết ngược. Tiên đoán nào của bạn đã đúng?
:::

::: check chk:m1-16-shark-pair
Cá nhám gai, *Squalus acanthias*, là một loài cá mập nhỏ. Chuỗi alpha của nó trùng với alpha của bạn 51 phần trăm và với beta của bạn 40 phần trăm. Gene được sao chép trước hay sau khi dòng của cá mập và dòng của người tách nhau?
:::
