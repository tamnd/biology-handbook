---
title: Ngẫu nhiên đối đầu với một lợi thế nhỏ
source: content/E1-evolution/07-chance/07-chance-against-a-small-advantage.md
source_hash: 0cbf9c94
translator: agent:e1-ch07
reviewed_by: ""
---

Một bảo tàng giữ xương của một con hải tượng đực bị giết năm 1884. Một thế kỉ sau, một nhóm nghiên cứu đọc DNA của nó và nhìn vào những vị trí mà ở đó một biến thể làm hỏng một gene, khiến protein bị ngắn đi hoặc không có. Ở gần như không vị trí nào trong số này nó có hai bản sao hỏng: khoảng 1 trên 1 000. Ở 287 trên 1 000 vị trí nó có một bản hỏng. Ở 180 con hải tượng đang sống, bức tranh khác hẳn. Ở 379 trên 1 000 vị trí này, cả hai bản sao đều hỏng [@hoelzel2024].

Một gene hỏng ít khi tốt cho cá thể mang nó. Nếu các biến thể ấy có hại, vì sao chúng trở nên phổ biến như vậy? Cho đến giờ mọi hạt đều như nhau. Đã đến lúc làm cho một hạt tốt hơn hoặc kém hơn một chút.

## Lần bốc thiên vị

Hãy trở lại với chiếc cốc, và cho màu đỏ một lợi thế nhỏ. Bây giờ mỗi hạt đỏ có trọng số trong lần bốc lớn hơn một hạt trắng một chút: gấp 1,01 lần. Ta viết phần thêm là $s = 0.01$ và gọi nó là lợi thế của màu đỏ trong một thế hệ. Theo cách nói của Chương 5, [[fitness|giá trị thích nghi]] tương đối của màu đỏ là $1 + s$.

Trong một quần thể khổng lồ, bạn biết điều gì xảy ra. Đỏ hơn trắng khoảng 1 phần trăm ở mỗi thế hệ, và sau vài trăm thế hệ nó đã thắng. Trong một cốc 20 hạt, phần hơn này nhiều nhất bằng một phần hai mươi hạt. Những chuyện tình cờ của việc bốc làm số đếm dịch đi một hoặc hai hạt ở mỗi thế hệ, lên cũng nhiều như xuống. Lợi thế có đó, nhưng tiếng ồn che lấp nó.

::: model mod:e1-07-advantage (Một lợi thế nhỏ trong một quần thể nhỏ) {lean="none: an approximation that is quoted from its source, not derived here"}
*Giả thiết.* Một quần thể có $N$ bản sao của một gene ở mỗi thế hệ. Một biến thể có tỉ lệ $p$ lúc đầu. Mỗi bản sao của thế hệ sau được bốc ngẫu nhiên có bỏ trở lại, nhưng một bản sao của biến thể có khả năng được bốc gấp $1 + s$ lần một bản sao khác. Lợi thế $s$ nhỏ, và nó giữ nguyên. Không có đột biến mới và không có di chuyển từ bên ngoài.

*Kết quả.* Xác suất để cuối cùng biến thể được cố định là khoảng
$$ \frac{1 - e^{-2Nsp}}{1 - e^{-2Ns}}, $$ {#eq:e1-07-advantage}
trong đó $e$ là cơ số của logarit tự nhiên, khoảng 2,718. Motoo Kimura tìm ra công thức tổng quát năm 1962 [@kimura1962].

*Khi nào mô hình sai.* Đây là một phép xấp xỉ cho $s$ nhỏ. Nó không đúng khi lợi thế thay đổi theo thời tiết hoặc theo tỉ lệ, hay khi kích thước quần thể thay đổi.
:::

Bạn không cần tự suy ra công thức này. Hãy nhìn xem trong đó có gì. Lợi thế $s$ và kích thước $N$ chỉ xuất hiện dưới dạng tích $Ns$. Vậy có một con số quyết định tiếng nói của chọn lọc to đến đâu so với ngẫu nhiên.

- Nếu $Ns$ nhỏ hơn 1 nhiều, xác suất cố định gần bằng $p$, như với một biến thể trung tính. Ngẫu nhiên quyết định.
- Nếu $Ns$ lớn hơn 1 nhiều, một biến thể tốt hơn có tỉ lệ đáng kể lúc đầu gần như chắc chắn thắng, và một biến thể kém hơn gần như chắc chắn mất. Chọn lọc quyết định.
- Quanh 1 thì cả hai đều có tiếng nói.

Với một biến thể có hại, $s$ nhỏ hơn không, và bạn xét độ lớn của $Ns$ mà bỏ dấu đi.

@fig:e1-07-advantage cho thấy điều này với tỉ lệ lúc đầu là 0,2. Đường cho 20 bản sao là một con dốc thoai thoải. Ngay cả một biến thể gây thiệt 1 phần trăm ở mỗi thế hệ cũng được cố định ở 17 trên 100 quần thể như vậy, còn một biến thể trung tính là 20. Đường cho 1 000 bản sao là một vách đứng. Thiệt 1 phần trăm nghĩa là chắc chắn mất, và lợi 1 phần trăm thì thắng ở 98 trên 100 quần thể.

::: figure fig:e1-07-advantage {fig=e1-07-advantage width=0.9 alt="Đồ thị xác suất cố định từ 0 đến 1 theo lợi thế của biến thể trong một thế hệ, từ trừ 5 đến cộng 5 phần trăm. Mọi đường đi qua 0,2 ở lợi thế không. Đường cho 20 bản sao tăng chậm từ 0,08 ở trừ 5 đến 0,38 ở cộng 5. Đường cho 100 bản sao tăng nhanh hơn, từ gần 0 đến 0,86. Đường cho 1 000 bản sao gần 0 ở phía trái, nhảy vọt lên ở gần không và gần 1 ở phía phải."}
Xác suất để một biến thể có tỉ lệ lúc đầu 0,2 được cố định, tính bằng @eq:e1-07-advantage. Trong một quần thể nhỏ, đường này thoải: một lợi thế hay thiệt hại nhỏ thay đổi rất ít. Trong một quần thể lớn, nó dốc, và một lợi thế nhỏ quyết định.
:::

::: example ex:e1-07-one-good-copy (Một bản sao mới tốt hơn)
Một đột biến tạo ra một bản sao của một biến thể có lợi thế 1 phần trăm, $s = 0.01$. Tỉ lệ lúc đầu là $p = 1/N$.

*Hai mươi bản sao.* $2Ns = 0.4$ và $2Nsp = 0.02$. Xác suất là $(1 - e^{-0.02})/(1 - e^{-0.4}) = 0.0198/0.330 = 0.060$. Một bản sao trung tính có 0,050. Lợi thế hầu như không hiện ra.

*Một nghìn bản sao.* $2Ns = 20$ và $2Nsp = 0.02$. Xác suất là $0.0198/1.00 = 0.020$. Một bản sao trung tính có 0,001. Lợi thế làm khả năng cố định tăng gấp 20 lần.

*Điều bất ngờ.* Ngay cả trong quần thể lớn, biến thể tốt cũng mất ở 98 trên 100 trường hợp. Khi nó còn hiếm, vài chuyện tình cờ là đủ để kết thúc nó.
:::

Vậy ngẫu nhiên làm chủ ở hai nơi: trong các quần thể nhỏ, và trong mọi quần thể khi biến thể còn hiếm. Biến thể tốt nhất trên đời có thể mất ngay ở thế hệ đầu, nếu con chuột duy nhất mang nó bị cú bắt. Với một biến thể mới có lợi thế nhỏ trong một quần thể lớn, xác suất thắng là khoảng $2s$ [@kimura1962]. Ở Tập E2 bạn sẽ tự suy ra điều này.

## Trở lại với các gene hỏng

Bây giờ chuyện hải tượng trở nên dễ hiểu. Hãy nghĩ đến một biến thể làm cá thể mang nó mất 1 phần trăm số con. Trong một quần thể 10 000 bản sao, $Ns$ có độ lớn 100, và chọn lọc giữ cho biến thể ấy hiếm. Rồi quần thể tụt xuống còn vài chục bản sao. $Ns$ bây giờ nhỏ hơn 1. Với biến thể này, khác biệt giữa tốt và xấu đã biến mất, và ngẫu nhiên làm nó dịch chuyển như một biến thể trung tính. Nhiều biến thể có hại mất đi vì chúng hiếm. Một số trở nên phổ biến.

::: evidence ev:e1-07-broken-genes (Biến thể có hại có trở nên phổ biến ở hải tượng không?)
*Câu hỏi.* Các biến thể làm hỏng gene có trở nên phổ biến hơn ở hải tượng phương bắc qua hiệu ứng thắt cổ chai không?

*Phương pháp.* Tìm những vị trí trong hệ gene mà ở đó một số con hải tượng mang một biến thể cắt ngắn protein hoặc làm nó không được tạo ra. Ở mỗi vị trí, ghi xem một con hải tượng có không, một hay hai bản sao hỏng. So một con đực của năm 1884 với 180 con trưởng thành ngày nay [@hoelzel2024].

*Đối chứng.* Con đực của năm 1884 thay mặt cho thời kì trước đó. Một phép so sánh tốt hơn cần nhiều con vật cũ, nhưng phần lớn DNA cũ đã hư hại quá nhiều cho việc này.

*Kết quả.* Con đực có hai bản sao hỏng ở 0,1 phần trăm số vị trí và một bản hỏng ở 28,7 phần trăm. Hải tượng ngày nay có hai bản hỏng ở 37,9 phần trăm và một bản hỏng ở 19,3 phần trăm. Nếu đếm theo bản sao, tỉ lệ bản hỏng đã đi từ khoảng 14 lên khoảng 48 trên 100.

*Loại trừ.* Nó loại trừ ý tưởng rằng một hiệu ứng thắt cổ chai chỉ để lại các biến thể mạnh và khoẻ. Những con sống sót không phải là những con tốt nhất được chọn ra.

*Còn bỏ ngỏ.* Một con vật cũ là một mẫu nhỏ. Phần lớn các vị trí được tìm ra ở hải tượng đang sống, và điều này làm cho những biến thể phổ biến hôm nay dễ được tìm thấy hơn. Các biến thể này gây hại bao nhiêu thì phần lớn chưa biết. Một nhóm khác kết luận từ các mô hình của họ rằng hiệu ứng thắt cổ chai cũng đã loại nhiều biến thể có hại khỏi loài [@hoffman2024]. Cả hai điều có thể cùng đúng, vì phần lớn biến thể hiếm bị mất và một số ít trở nên phổ biến.
:::

## Điều này có nghĩa gì với một loài hiếm

Một loài đã trở nên hiếm chịu hai mối nguy từ ngẫu nhiên. Nó mất những biến thể có thể giúp nó trong một hoàn cảnh mới. Nó cũng không còn loại bỏ được những biến thể gây hại chút ít. Cả hai nặng thêm với mỗi thế hệ trong cổ chai. Với những người bảo vệ động vật hiếm, điều này cho một quy tắc giản dị: hãy để số lượng tăng nhanh, và đừng để một quần thể nhỏ trong thời gian dài. Ở nơi có thể, họ cũng đưa vào vài con vật từ một quần thể khác, vì một vị khách có thể mang trở lại những gì ngẫu nhiên đã lấy đi.

::: check chk:e1-07-who-decides
Với mỗi trường hợp, hãy tính $Ns$ và nói ngẫu nhiên hay chọn lọc quyết định.

1. Lợi 0,1 phần trăm trong một quần thể 50 bản sao.
2. Lợi 0,1 phần trăm trong một quần thể 100 000 bản sao.
3. Thiệt 2 phần trăm trong một quần thể 500 bản sao.
:::

::: check chk:e1-07-lost-though-better
Một biến thể mới làm số con tăng 5 phần trăm, thế mà nó biến mất sau ba thế hệ trong một quần thể lớn. Điều này có cho thấy rằng biến thể ấy rốt cuộc không tốt hơn không? Hãy giải thích.
:::

::: check chk:e1-07-read-curve
Hãy dùng @fig:e1-07-advantage. Một biến thể có hại gây thiệt 5 phần trăm ở mỗi thế hệ. Trong quần thể nào trong ba quần thể nó vẫn có thể được cố định? Khoảng bao nhiêu lần trên 100?
:::
