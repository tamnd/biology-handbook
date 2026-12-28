---
title: Giới nào khan hiếm?
source: content/E1-evolution/09-sexual-selection/03-who-is-in-short-supply.md
source_hash: "ede25361"
translator: agent:e1-ch09
reviewed_by: ""
---

Một con ruồi giấm cái dự trữ tinh trùng của một bạn tình, và nó có thể đẻ trứng nhiều ngày mà không cần bạn tình thứ hai. Mỗi quả trứng là một tế bào lớn đầy noãn hoàng. Con đực tạo ra những tế bào chỉ hơn một cái nhân với một cái đuôi, và nó bỏ đi sau khi giao phối. Từ đó có suy ra được rằng con đực được lợi từ nhiều bạn tình hơn con cái không? Trong một thời gian dài, người ta kể điều này như một sự thật đơn giản. Đường đi đến nó qua một dòng số học, một thí nghiệm nổi tiếng có lỗi, và một loài côn trùng đã lật ngược câu hỏi.

## Mỗi con có một mẹ và một bố

::: proposition prop:e1-09-same-total (Hai giới có cùng một tổng) {lean="none: a count of parents, one line of arithmetic"}
Giả sử mỗi con non của một quần thể có đúng một mẹ và một bố trong quần thể. Khi đó tất cả con đực cộng lại có số con bằng tất cả con cái cộng lại. Nếu số con đực bằng số con cái, thì số con trung bình của mỗi con đực bằng số con trung bình của mỗi con cái.
:::

::: proof
Đếm các con non một lần theo mẹ và một lần theo bố. Cả hai lần đếm đều gặp mỗi con non đúng một lần, nên cả hai đều cho tổng số con non. Chia mỗi số đếm cho cùng một số con trưởng thành, và hai số trung bình bằng nhau.
:::

Vì vậy "con đực có nhiều con hơn con cái" không thể đúng trong một quần thể có số đực và cái bằng nhau. Cái có thể khác nhau là *độ phân tán* quanh số trung bình.

::: example ex:e1-09-seal-spread (Ít bố, nhiều mẹ)
Lấy 100 con hải tượng đực và 100 con cái, và cho mỗi con cái có một con non. Số trung bình là $100/100 = 1$ con non cho một con đực và 1 con non cho một con cái.

Bây giờ cho 4 con đực làm bố của 85 con non, như trong @fig:e1-09-few-males. Mỗi con trong bốn con có trung bình $85/4 = 21.25$ con non. 96 con đực còn lại chia nhau 15 con non, tức là $15/96 = 0.156$ cho mỗi con.

Con cái nào cũng có 1. Ở con đực các con số chạy từ 0 đến hơn 20. Một tính trạng đưa một con đực từ nhóm thứ hai sang nhóm thứ nhất nhân số con của nó lên hơn một trăm lần: $21.25/0.156 = 136$. Ở đây không tính trạng nào làm được điều đó cho một con cái.
:::

Một độ phân tán lớn tự nó chưa cho thấy chọn lọc giới tính, vì may rủi cũng tạo ra độ phân tán. Nhưng không có độ phân tán thì không có gì để chọn lọc. Độ phân tán là giới hạn trên cho sức tác động của chọn lọc.

## Những con ruồi của Bateman

Năm 1948 Angus Bateman ở London hỏi độ phân tán có lớn hơn ở con đực của ruồi giấm *Drosophila melanogaster* không. Ông không thể theo dõi ruồi suốt ngày đêm. Vì vậy ông để các con của chúng cho ông biết bố mẹ là ai.

::: evidence ev:e1-09-bateman (Ruồi đực có được lợi nhiều hơn từ bạn tình thứ hai không?)
*Câu hỏi.* Số con có khác nhau giữa các con đực nhiều hơn giữa các con cái không, và nó có tăng nhanh hơn theo số bạn tình không?

*Phương pháp.* Bateman cho ba con đực với ba con cái, hoặc năm với năm, vào một cái chai trong vài ngày. Mỗi con ruồi mang một đột biến trội khác nhau, như cánh cong hay mắt lạ. Một con ruồi non có dấu của hai con ruồi trưởng thành thì phải là con của chúng. Tổng cộng ông đếm con của 215 con đực và 215 con cái [@bateman1948].

*Đối chứng.* Hai giới sống trong cùng những cái chai, với số lượng bằng nhau. Một cái chai xấu sẽ gây hại cho cả hai giới như nhau.

*Kết quả.* Trong số con đực, cứ 100 con thì 21 con không có con nào, và trong số con cái là 4 trên 100. Trong hai loạt cuối của sáu loạt thí nghiệm, con đực có nhiều bạn tình hơn thì có nhiều con hơn, còn con cái hầu như không được thêm gì sau bạn tình đầu tiên.

*Loại trừ.* Độ phân tán giữa các con đực quá lớn để có thể đến từ những cái chai kém, vì con cái trong cùng những cái chai ấy khác nhau ít hơn.

*Còn bỏ ngỏ.* Các con ruồi non chỉ được đếm nếu mang hai dấu, và bốn loạt kia cho một bức tranh khác. Cả hai điểm này về sau đều hoá ra quan trọng.
:::

@fig:e1-09-bateman-lines cho thấy đồ thị nổi tiếng ở bên trái. Đây là khung mà sách giáo khoa đã in trong nhiều thập niên. Khung (b) cho thấy điều xảy ra khi dùng cả sáu loạt, như Brian Snyder và Patricia Gowaty đã làm năm 2007 [@snyder2007].

::: figure fig:e1-09-bateman-lines {fig=e1-09-bateman-lines width=1 alt="Hai đồ thị của số con theo số bạn tình, từ 0 đến 3. Khung a, hai loạt cuối: các điểm của con đực đi lên từ 0 đến 45, 77 và 125 dọc theo một đường dốc, và các điểm của con cái là 0, 71, 65 và 78 dọc theo một đường gần nằm ngang. Khung b, cả sáu loạt: hai đường không có điểm, đều đi lên, đường của con đực dốc hơn đường của con cái một chút; các dải sai số quanh hai đường không được vẽ."}
Số con theo số bạn tình ở ruồi của Bateman. (a) Các số trung bình và các đường của hai loạt cuối, theo bảng số in về sau [@jones2000]. (b) Các đường từ cả sáu loạt gộp lại [@snyder2007]. Đường liền và chấm đặc là con đực, đường đứt và chấm rỗng là con cái.
:::

Hãy đọc độ dốc của một đường là "thêm bao nhiêu con khi có thêm một bạn tình". Trong khung (a) nó là 39,5 cho con đực và 2,4 cho con cái. Trong khung (b) nó là 28,5 cho con đực và 20,8 cho con cái. Khoảng sai số của hai số sau chồng lên nhau, từ khoảng 21 đến 36 và từ khoảng 13 đến 29. Vậy ruồi cái cũng được lợi từ bạn tình thứ hai, và nhận định rằng nó không được gì là đến từ hai trong sáu loạt.

::: remark rem:e1-09-bateman-means
Những con ruồi của khung (a) cũng tuân theo @prop:e1-09-same-total. Số trung bình của tất cả 72 con đực là 67,7 con non, và của tất cả 72 con cái là 67,4. @exr:e1-09-bateman-means yêu cầu bạn tìm ra cả hai con số.
:::

## Những người phê bình đã tìm thấy gì

Lỗi tiếp theo nằm ngay trong phương pháp. Một con ruồi non có hai đột biến thường yếu. Một số con chết trước khi được đếm, và cùng với chúng là bằng chứng rằng hai bố mẹ đã giao phối.

Năm 2012 Gowaty, Yong-Kyu Kim và Wyatt Anderson lặp lại thí nghiệm với cùng loại đột biến. Số ruồi non có hai dấu quá ít, nên một số lần giao phối đã bị bỏ sót, và số đếm bạn tình bị lệch [@gowaty2012]. Năm 2020 các sổ ghi chép của Bateman được đọc lại. Chỉ 38 trong 65 cái chai khớp với các tỉ lệ mà quy luật Mendel dự đoán [@hoquet2020]. Một phương pháp làm mất con non theo cách này không thể đo được điều Bateman muốn biết.

Ý tưởng có sụp đổ cùng với thí nghiệm không? Không nhất thiết. Một ý tưởng cần những phép kiểm tra tốt hơn. Năm 2023 một nhóm khác dùng ruồi không mang các dấu có hại và *quan sát* các lần giao phối. Số bạn tình khác nhau nhiều hơn ở con đực, và độ dốc của con đực lớn hơn [@davies2023]. Con cái trong nghiên cứu đó hiếm khi giao phối hai lần, nên nó cho biết rất ít về cái mà con cái được lợi. Và một tổng quan 72 nghiên cứu trên 66 loài động vật, không tính nghiên cứu của chính Bateman, thấy rằng trung bình chọn lọc giới tính tác động lên con đực mạnh hơn. Có nhiều ngoại lệ, và mức độ khác biệt đi cùng với việc chăm sóc con [@janicke2016].

Vậy một bản tóm tắt công bằng có ba phần. Đồ thị nổi tiếng không thể gánh sức nặng mà người ta đặt lên nó. Khuôn mẫu trung bình ở động vật vẫn còn đó. Và khuôn mẫu ấy không phải là quy luật: nó có một nguyên nhân, và ở nơi không có nguyên nhân thì khuôn mẫu cũng phải vắng mặt.

## Nguyên nhân: mỗi giới cho đi cái gì

Năm 1972 Robert Trivers đề xuất nguyên nhân đó có thể là gì [@trivers1972].

::: definition def:e1-09-parental-investment (Đầu tư của cha mẹ) {lean="none: a term of biology, not a statement of mathematics"}
**Đầu tư của cha mẹ** là mọi thứ mà bố hoặc mẹ dành cho một con non, giúp con non này sống, và vì thế không thể dành cho những con non khác. Noãn hoàng, sữa, thời gian nằm ấp và rủi ro khi bảo vệ tổ đều được tính.
:::

Một con cái ấp trứng trong một tháng thì không sẵn sàng giao phối trong tháng đó. Nếu con đực không ấp, thì nhiều con đực sẵn sàng gặp ít con cái sẵn sàng. Khi đó con cái khan hiếm, con đực cạnh tranh, và con cái có thể lựa chọn. Nếu con đực là giới ấp trứng, cùng lập luận đó chạy theo chiều ngược lại. Điều quan trọng không phải là bản thân kích thước của tinh trùng mà là *thời gian* mỗi giới ở ngoài việc giao phối.

::: definition def:e1-09-operational-sex-ratio (Tỉ lệ giới tính hữu dụng) {lean="none: a ratio of two counts, defined in words"}
**Tỉ lệ giới tính hữu dụng** là số con đực sẵn sàng giao phối trên mỗi con cái sẵn sàng giao phối, tại một nơi và một thời điểm. Nó có thể khác xa 1 khi quần thể có số con đực bằng số con cái.
:::

::: example ex:e1-09-who-is-ready (Sẵn sàng giao phối, với các số bịa ra)
Một quần thể có 100 con đực và 100 con cái. Sau khi giao phối, con cái chăm trứng và con non, và vào một ngày bất kì chỉ 10 trong 100 con cái sẵn sàng. Con đực hồi phục nhanh, và 80 trong 100 con sẵn sàng.

Có $80/10 = 8$ con đực sẵn sàng cho mỗi con cái sẵn sàng. Các con đực cạnh tranh.

Bây giờ cho con đực đảm nhận một nửa việc chăm sóc. Giả sử 30 con cái và 45 con đực sẵn sàng. Tỉ lệ giảm xuống $45/30 = 1.5$. Không con nào được thêm vào hay bớt khỏi quần thể. Chỉ có thời gian chăm sóc chuyển từ giới này sang giới kia.
:::

Stephen Emlen và Lewis Oring làm cho tỉ lệ này được biết đến rộng rãi vào năm 1977 [@emlen1977]. Nó cho một dự đoán mà một phép kiểm tra có thể bác bỏ: nếu thay đổi thời gian hoặc thức ăn mà mỗi giới cần, thì *cùng một loài* phải đổi vai trò.

## Một loài côn trùng đổi vai trò

Ở miền tây nước Úc có một loài muỗm nhỏ, *Kawanaphila nartee*, ăn phấn hoa. Con đực trao cho con cái một gói gồm tinh trùng và một phần thức ăn dính, giàu chất, mà con cái ăn. Gói này bằng khoảng 20 phần trăm khối lượng cơ thể của nó, và nó cần năm ngày trở lên để làm gói tiếp theo [@hare2022]. Khi hoa nghèo phấn, con đực cần nhiều thời gian hơn, và con cái đói lại càng cần bữa ăn. Khi đó con đực khan hiếm.

Darryl Gwynne và Leigh Simmons đã chuyển những con côn trùng này từ thiếu ăn sang dư dả trong lồng vào năm 1990, và các vai trò đảo ngược [@gwynne1990]. Robin Hare và Simmons làm lại, và @fig:e1-09-bush-crickets vẽ các số liệu của họ.

::: evidence ev:e1-09-bush-crickets (Thức ăn có quyết định ai cạnh tranh không?)
*Câu hỏi.* Cùng một loài có cho thấy những vai trò khác nhau khi chỉ thức ăn thay đổi không?

*Phương pháp.* Sáu cái lồng, mỗi lồng một mét khối, nhận 20 con đực và 20 con cái. Việc bốc thăm quyết định lồng nào được nhiều phấn hoa và lồng nào được ít. Trong 21 đêm, nhóm nghiên cứu đếm số con đực cất tiếng gọi và số lần giao phối, và mỗi đêm ở một lồng còn đếm cả những lần từ chối [@hare2022].

*Đối chứng.* Mọi lồng có cùng số con của mỗi giới, cùng kích thước và cùng những đêm ấy. Chỉ có phấn hoa khác nhau, nên khác biệt giữa các lồng là khác biệt do thức ăn.

*Kết quả.* Khi có nhiều phấn hoa, mỗi đêm khoảng 9,7 con đực cất tiếng gọi, và ở lồng được theo dõi các con đực từ chối trung bình 0,19 con cái sẵn sàng. Khi có ít phấn hoa, khoảng 7,4 con cất tiếng gọi, và 0,51 con cái bị từ chối. Có 6,8 con đực sẵn sàng cho mỗi con cái sẵn sàng khi nhiều phấn hoa, và 4,3 khi ít phấn hoa. Các tác giả cho rằng cả hai tỉ lệ đều quá cao, vì họ đã đếm là sẵn sàng một số con đực không sẵn sàng.

*Loại trừ.* Nó loại trừ khả năng các vai trò là một đặc tính cố định của con đực và con cái ở loài này.

*Còn bỏ ngỏ.* Độ dốc của số trứng theo số lần giao phối chỉ lớn hơn không ở con đực. Ở con cái nó quá thoải và quá không chắc chắn để phân biệt với không, ở cả hai loại lồng. Vì vậy phép kiểm tra không cho thấy con cái được lợi từ bạn tình thứ hai.
:::

::: figure fig:e1-09-bush-crickets {fig=e1-09-bush-crickets width=1 alt="Hai biểu đồ cột, mỗi biểu đồ có hai cột. Khung a, số con đực cất tiếng gọi mỗi đêm: 9,65 khi nhiều phấn hoa và 7,41 khi ít phấn hoa. Khung b, số con cái sẵn sàng bị từ chối mỗi đêm: 0,19 khi nhiều phấn hoa và 0,51 khi ít phấn hoa. Mỗi cột có một thanh sai số ngắn bằng một sai số chuẩn."}
Một loài với hai chế độ ăn. (a) Số con đực cất tiếng gọi mỗi đêm, trong 20 con của một lồng. (b) Số con cái sẵn sàng bị từ chối mỗi đêm ở lồng được theo dõi. Thanh sai số là một sai số chuẩn, 0,05 ở (a) và 0,01 ở (b) [@hare2022].
:::

Hãy so sánh hai khung. Khi ít thức ăn, ít con đực chào mời hơn, và những con chào mời thì có thể cho phép mình từ chối. Các vai trò không đảo ngược hoàn toàn trong những cái lồng này. Chúng dịch chuyển theo chiều mà ý tưởng dự đoán.

::: check chk:e1-09-slope
Trong một quần thể bọ cánh cứng, đường của con đực là "4 cộng 12 con non cho mỗi bạn tình", và của con cái là "20 cộng 3 con non cho mỗi bạn tình". Mỗi đường dự đoán bao nhiêu con non khi có một bạn tình và khi có ba? Giới nào được lợi nhiều hơn từ một bạn tình?
:::

::: check chk:e1-09-time-out
Ở một loài cá, con đực canh trứng trong hai tuần và có thể giao phối với nhiều con cái trong thời gian đó. Sự chăm sóc của nó có làm con đực khan hiếm không? Hãy so với một con đực chỉ chăm được một lứa trứng.
:::
