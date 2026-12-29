---
title: Lactate là nhiên liệu
source: content/M2-metabolism/05-when-oxygen-is-short/04-lactate-is-a-fuel.md
source_hash: "2bd3ff0c"
translator: agent:m2-ch05
reviewed_by: ""
---

Mười lăm người đàn ông Cameroon lần lượt ngồi lên một chiếc xe đạp trong phòng thí nghiệm và đạp thật mạnh trong hai phút. Trước khi đạp, máu của họ chứa 1,35 milimol lactate trong một lít. Khoảng sáu phút sau khi đạp xong, nó lên tới đỉnh, trung bình là 11,07. Rồi nó giảm, và sau 80 phút ngồi yên nó gần như trở về mức ban đầu [@messonnier2021]. Nó đã đi đâu?

## Biến mất trong một giờ

Cứ mỗi phút, cùng một phần của lượng còn dư lại mất đi. Với đoạn giảm chậm, các tác giả tìm ra phần ấy là 0,0528 trong mỗi phút [@messonnier2021]. Bên trái của @fig:m2-05-soreness là đường cong ấy.

::: example ex:m2-05-lactate-half-time (Lactate được dùng hết nhanh tới mức nào?)
*Một nửa.* Với một phần cố định $k$, thời gian bán huỷ là $\ln 2/k = 0.693/0.0528 \approx 13$ phút.

*Lúc bắt đầu.* Đỉnh là 11,07 và giá trị lúc nghỉ là 1,35, nên có 9,72 milimol trên lít là dư.

*Sau nửa giờ.* Ba mươi phút chứa $30/13.1 \approx 2.3$ lần thời gian bán huỷ. Phần còn lại là $9.72 \times 0.5^{2.3} \approx 2.0$, và cộng với giá trị lúc nghỉ thì được 3,3 milimol trên lít.

*Muộn hơn.* Sau một giờ, đường cong cho khoảng 1,8, và sau 80 phút là 1,5. Lactate của chuyến đạp đã hết.
:::

::: figure fig:m2-05-soreness {fig=m2-05-soreness width=1 alt="(a) Một đồ thị với trục ngang là số phút sau hai phút đạp xe thật mạnh, từ 0 đến 80, và trục đứng là lactate trong máu, từ 0 đến 12 milimol trên lít. Đường cong bắt đầu ở đỉnh 11 và giảm xuống 3,3 ở phút 30, 1,8 ở phút 60 và 1,5 ở phút 80; một đường đứt nét đánh dấu giá trị lúc nghỉ, 1,35. (b) Một trục ngày từ 0 đến 7. Lactate là một vệt mảnh ở đầu bên trái. Một ngọn đồi cho cơn đau cơ bắt đầu trong ngày thứ nhất, cao nhất giữa ngày 1 và ngày 3, và hết vào ngày 7."}
Hai chiếc đồng hồ. (a) Lactate trong máu sau hai phút đạp xe thật mạnh, vẽ từ các giá trị trung bình và tốc độ đo được ở mười lăm người đàn ông [@messonnier2021]. (b) Khoảng thời gian cơ bị đau sau một việc nặng không quen, vẽ theo một bài tổng quan [@mizumura2024]. Chiều cao của ngọn đồi không có thang đo.
:::

## Có kẻ đốt nó

Lactate giữ gần như toàn bộ năng lượng mà glucose từng có. Nó cần một tế bào có oxygen và có NAD rỗng. Ở đó lactate dehydrogenase chạy theo chiều ngược: lactate thành pyruvate, pyruvate đi vào ti thể, và các carbon của nó rời đi thành carbon dioxide.

Tim của bạn làm thế suốt ngày. Khi làm việc nặng, lactate có thể chiếm tới khoảng 60 phần trăm nhiên liệu mà tim dùng [@gladden2004]. Những sợi cơ có nhiều ti thể nhận lactate từ các sợi bên cạnh có ít ti thể. Trong thập niên 1980, George Brooks đặt tên cho dòng vận chuyển này là con thoi lactate [@brooks1985; @brooks2018]. Gan cũng nhận lactate và tạo glucose từ nó: đó là [[cori-cycle>|chu trình Cori]] của Chương 9, Tạo và dự trữ glucose.

Dòng vận chuyển ấy lớn chừng nào? Một nhóm đã đo nó ở những con vật đang nghỉ, và @fig:m2-05-lactate-traffic cho thấy kết quả.

::: evidence ev:m2-05-lactate-tracer (Bao nhiêu carbon đi lại dưới dạng lactate?)
*Câu hỏi.* Trong một con vật đang nghỉ, phân tử nào đi qua máu nhanh nhất, và các mô đốt cái gì?

*Phương pháp.* Sheng Hui và các cộng sự cho một dung dịch chứa carbon nặng, carbon 13, chảy chậm vào máu chuột trong hai giờ rưỡi. Dấu nằm trong glucose, trong lactate, hoặc trong một nhiên liệu khác. Nó bị pha loãng trong máu nhiều hay ít cho biết con vật tự đưa phân tử ấy vào máu nhanh chừng nào. Sau đó họ đo dấu trong các phân tử của [[citric-acid-cycle>|chu trình Krebs]] ở từng mô [@hui2017].

*Đối chứng.* Cùng phép đo ấy với từng nhiên liệu một, và những con chuột đã ăn đặt cạnh những con chuột sau tám giờ không có thức ăn.

*Kết quả.* Sau tám giờ không có thức ăn, 374 nanomol lactate đi qua máu cho mỗi gam chuột trong một phút, với độ lệch chuẩn 112. Với glucose là 151, độ lệch chuẩn 47. Lactate đánh dấu chu trình Krebs ở mọi mô được thử. Glucose của máu nuôi chu trình này phần lớn qua trung gian là lactate ấy; chỉ ở não nó mới trực tiếp nuôi một phần lớn chu trình [@hui2017].

*Loại trừ.* Khả năng lactate trong một con vật đang nghỉ chỉ là chút đồ thừa. Tính theo số phân tử, không nhiên liệu nào khác trong máu của những con chuột này được dùng nhanh hơn.

*Còn bỏ ngỏ.* Ở người thì thế nào. So với kích thước của nó, chuột có chuyển hoá nhanh hơn bạn nhiều, và lúc vận động thì chưa được nghiên cứu ở đây.
:::

::: figure fig:m2-05-lactate-traffic {fig=m2-05-lactate-traffic width=1 alt="(a) Một biểu đồ cột về lượng đi qua máu của chuột nhịn ăn, tính bằng nanomol cho mỗi gam chuột trong một phút. Glucose 151 với thanh sai số từ 104 đến 198; lactate 374 với thanh sai số từ 262 đến 487. (b) Một sơ đồ có một dải máu ở giữa. Glucose từ máu đi vào một tế bào bên trái, tế bào này tạo lactate và gửi nó vào máu. Một tế bào bên phải nhận lactate và biến nó thành carbon dioxide trong chu trình Krebs."}
Lactate trên đường đi. (a) Bao nhiêu glucose và lactate đi qua máu chuột sau tám giờ không có thức ăn; trung bình và độ lệch chuẩn [@hui2017]. (b) Một tế bào tạo ra lactate và gửi nó ra ngoài, một tế bào khác nhận nó và đốt nó. Các mũi tên chỉ lối đi thuần của carbon.
:::

Hãy đọc hai cột cho cẩn thận. Một lactate có ba carbon còn một glucose có sáu. Muốn so theo carbon, bạn phải so $374 \times 3 = 1122$ với $151 \times 6 = 906$. Lactate vẫn dẫn trước, hơn một phần tư chứ không phải gấp hai lần rưỡi.

Vậy glucose được cắt đôi trong một tế bào, và hai nửa của nó bị đốt trong một tế bào khác. Giữa hai nơi, carbon đi dưới dạng lactate, và không ai phải thiếu oxygen thì chuyện ấy mới xảy ra. Lactate hình thành trong cơ có đủ oxygen mỗi khi đường phân chạy nhanh hơn mức mà ti thể nhận pyruvate của nó [@gladden2004].

## Còn cơn đau thì sao?

Acid lactic có làm cơ bị đau không? Hãy đặt hai chiếc đồng hồ của @fig:m2-05-soreness cạnh nhau. Lactate hết sau hơn một giờ một chút. Cơn đau cơ bắt đầu 12 đến 24 giờ sau khi vận động, nặng nhất sau một đến ba ngày, và hết trong vòng một tuần [@mizumura2024]. Nhưng đồng hồ chỉ là một gợi ý, vì có thể một thứ bắt đầu sớm mà gây đau muộn. Tốt hơn là một thí nghiệm tách hai điều ấy ra.

::: evidence ev:m2-05-downhill (Cơ có thể đau mà không có lactate không?)
*Câu hỏi.* Cơ bị đau sau một lần chạy làm tăng lactate, hay sau một lần chạy kéo giãn cơ trong lúc cơ chịu tải?

*Phương pháp.* James Schwane và các cộng sự cho người ta chạy 45 phút trên máy chạy bộ, một số chạy trên mặt bằng và một số chạy xuống một con dốc 10 phần trăm. Họ đo lactate trong và sau khi chạy, và hỏi về cơn đau cơ trong 72 giờ tiếp theo [@schwane1983].

*Đối chứng.* Lần chạy trên mặt bằng, trong cùng thời gian.

*Kết quả.* Trên mặt bằng, lactate tăng, và người chạy không đau cơ sau đó. Xuống dốc, lactate không hề tăng, và người chạy bị đau cơ trong những ngày sau.

*Loại trừ.* Khả năng lactate là cần cho cơn đau này, hoặc là đủ để gây ra nó.

*Còn bỏ ngỏ.* Cái gì gây ra nó. Người ta đang nghiên cứu những tổn thương nhỏ, sự sưng và các tín hiệu tới dây thần kinh [@mizumura2024].
:::

Thế còn cảm giác nóng rát ở những giây cuối của chính vòng đua? Đó là một cảm giác khác, vào một lúc khác. Ở mười người tình nguyện, một lượng rất nhỏ acid, lactate hoặc ATP đưa vào cơ ngón cái thì không gây ra gì khi chỉ có một chất. Cả ba cùng lúc gây ra cảm giác mỏi và đau nhức [@pollak2014]. Vậy lactate có thể là một giọng trong dàn hợp xướng ấy.

::: check chk:m2-05-swap-the-runs
Giả sử những người chạy trên mặt bằng bị đau cơ còn những người chạy xuống dốc thì không. Điều đó sẽ ủng hộ ý tưởng nào, và bạn vẫn còn phải loại trừ điều gì?
:::
