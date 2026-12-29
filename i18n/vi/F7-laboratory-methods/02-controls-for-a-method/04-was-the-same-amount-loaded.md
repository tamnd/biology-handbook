---
title: Có nạp cùng một lượng không?
source: content/F7-laboratory-methods/02-controls-for-a-method/04-was-the-same-amount-loaded.md
source_hash: "ca524c61"
translator: agent:f7-ch02
reviewed_by: ""
---

Bạn cân hai túi táo, và một túi nặng gấp ba. Có phải cây này sai quả gấp ba? Chỉ đúng khi mỗi túi chứa táo hái từ đúng một cây. Một bản gel cũng gặp câu hỏi ấy. Vạch của X lớn lên khi tế bào làm nhiều X hơn. Nó cũng lớn lên khi bạn cho nhiều tế bào hơn vào làn.

Cho nhiều hơn là chuyện dễ xảy ra. Một giọt còn treo ở đầu tip, hay một ít tế bào chưa mở.

## Một vạch thứ hai làm chứng

::: definition def:f7-02-loading-control (Đối chứng nạp mẫu) {lean="none: a term of laboratory practice"}
Một **đối chứng nạp mẫu** là một tín hiệu từ cùng làn ấy, phụ thuộc vào lượng mẫu trong làn chứ không phụ thuộc vào cách xử lí. Người ta chia vạch đang quan tâm cho nó.
:::

Lời nói dối mà nó bắt được: *ở đây có nhiều X hơn*, trong khi mọi thứ đều nhiều hơn. Trong ví dụ của chúng ta, nhân chứng là Pgk1, một enzyme phân giải đường. Mỗi tế bào nấm men có rất nhiều Pgk1. Với 44,7 kDa, nó chạy cách xa X.

::: example ex:f7-02-loading (Vạch yếu nhất có nhiều nhất)
Ví dụ với số liệu tự đặt, ba mẻ cấy ở mỗi nhiệt độ:

| Mẻ cấy | X | Pgk1 | X chia cho Pgk1 |
| --- | --- | --- | --- |
| 25 °C, 1 | 100 | 100 | 1,00 |
| 25 °C, 2 | 84 | 105 | 0,80 |
| 25 °C, 3 | 114 | 95 | 1,20 |
| 37 °C, 1 | 297 | 110 | 2,70 |
| 37 °C, 2 | 289 | 85 | 3,40 |
| 37 °C, 3 | 319 | 110 | 2,90 |

Hãy nhìn 37 °C. Mẻ 2 có vạch X yếu nhất, 289. Nhưng làn của nó cũng có ít Pgk1 nhất, 85, tức là ít mẫu đi vào làn hơn. Phép chia cho
$$ 297/110 = 2.70, \quad 289/85 = 3.40, \quad 319/110 = 2.90 $$
và mẻ 2 hoá ra có nhiều X nhất cho mỗi đơn vị Pgk1.

Các trung bình là
$$ (1.00 + 0.80 + 1.20)/3 = 1.0, \quad (2.70 + 3.40 + 2.90)/3 = 3.0 $$
Vậy X tăng gấp ba, từ 1,0 lên 3,0.
:::

@fig:f7-02-loading vẽ sáu làn trước và sau phép chia. Đây là câu trả lời cho câu thứ hai của phần Dự đoán. Có, vạch yếu nhất có thể thuộc về mẻ cấy có nhiều nhất.

::: figure fig:f7-02-loading {fig=f7-02-loading width=1 alt="Hai dải của một bản thấm với ba làn mát và ba làn ấm: X yếu rồi mạnh, Pgk1 đều trừ vạch thứ năm yếu hơn. Bên dưới là hai biểu đồ. Trái, X như đo được, mẻ ấm 2 là điểm ấm thấp nhất, 289. Phải, X chia cho Pgk1, mẻ ấm 2 cao nhất, 3,40."}
Cùng sáu làn trước và sau phép chia, ví dụ với số liệu tự đặt. Mẻ ấm 2 có màu cam. Nó đi từ thấp nhất trong nhóm lên cao nhất.
:::

## Phép chia có giá của nó

Các vạch thô của X ở 37 °C nằm sát nhau, còn các số đã chia thì nằm xa nhau hơn. Phép chia có làm mọi thứ tệ đi không?

Có thể lắm. Mỗi vạch Pgk1 cũng là một phép đo, với sai số của riêng nó. Khi bạn chia, sai số ấy đi theo. Nếu các làn đã được nạp đều, phép chia thêm nhiễu mà chẳng bớt đi gì. Nếu các làn nạp không đều, nó bớt nhiều hơn thêm. Bạn không được chờ đến cuối rồi chọn cách cho bức hình đẹp hơn. Hãy quyết định trước khi chạy gel, và trình bày cả hai.

Còn một cái bẫy thứ hai. Một vạch có thể mạnh đến mức màng hay máy ảnh không cho thấy thêm được nữa. Trong một nghiên cứu về các bản thấm như vậy, tín hiệu của một nhân chứng hay dùng không còn lớn lên theo lượng mẫu, ngay cả dưới mười micrôgam protein trong một làn [@eaton2013]. Một nhân chứng sáng hết cỡ ở mọi làn trông thật đều. Nạp gấp đôi thì nó cũng vẫn trông như thế. Vậy người đọc hỏi: vạch của nhân chứng có nằm trong khoảng mà nhiều mẫu hơn thì cho nhiều ánh sáng hơn không?

## Khi nhân chứng xê dịch

Cả ý này đứng trên một câu: nhân chứng không đáp lại cách xử lí. Ai đã kiểm tra điều đó?

::: example ex:f7-02-moving-witness (Một nhân chứng tăng gấp đôi)
Giả sử hơi ấm làm tế bào chứa nhiều Pgk1 gấp đôi. Trường hợp này là tự đặt. X vẫn tăng gấp ba như trước. Theo đơn vị tuỳ ý, X đi từ 100 lên 300 và Pgk1 từ 100 lên 200, với cùng số tế bào trong mỗi làn. Phép chia cho
$$ (300/200)/(100/100) = 1.5 $$
Mức tăng thật là 3 đã co lại còn 1,5, và bản gel trông vẫn gọn gàng như thường.

Chiều ngược lại cũng thế. Nếu Pgk1 giảm còn 50, một lượng X không đổi bằng 100 sẽ cho $100/50 = 2$, một sự tăng chưa từng có.
:::

Đây không chỉ là trò chơi với con số. Peter Piper và cộng sự chuyển nấm men từ 25 °C sang 38 °C và theo dõi loại RNA mà tế bào dựa vào để làm enzyme này. Trong một thời gian, nó tăng sáu đến bảy lần, và tế bào vẫn tiếp tục làm enzyme ấy [@piper1986]. Nhiều RNA hơn chưa chắc đã là nhiều protein hơn hẳn, vì tế bào vốn đã có một kho Pgk1 lớn. Nhưng phải có người xem nhân chứng có xê dịch không. Với những nhân chứng khác, điều này đã được đo.

::: evidence ev:f7-02-total-protein (Các nhân chứng quen thuộc có đứng yên không?)
*Câu hỏi.* Hai đối chứng nạp mẫu hay dùng có giữ nguyên giữa mô khoẻ và mô bệnh không?

*Phương pháp.* Samantha Eaton và cộng sự lấy tuỷ sống của chuột khoẻ và của chuột mắc một bệnh thần kinh di truyền. Họ nạp những lượng bằng nhau và đo actin cùng tubulin, hai protein của bộ khung tế bào. Họ cũng nhuộm toàn bộ protein trong mỗi làn bằng một chất màu [@eaton2013].

*Đối chứng.* Vết nhuộm của toàn bộ protein là nhân chứng cho các nhân chứng. Nó không phụ thuộc vào một gene nào.

*Kết quả.* Ở chuột bệnh, actin thấp hơn 19,3 phần trăm và tubulin thấp hơn 7,3 phần trăm. Tổng của mọi protein chỉ khác 1,8 phần trăm.

*Loại trừ.* Rằng actin là một cái thước cố định trong phép so sánh này. Một protein bằng nhau ở hai bên sẽ trông cao hơn ở chuột bệnh sau khi chia cho actin, theo hệ số $1/0.807 = 1.24$.

*Còn bỏ ngỏ.* Nhân chứng nào đứng vững trong tế bào của bạn và với cách xử lí của bạn. Một nghiên cứu trên một loại mô không thể nói được.
:::

Vậy bạn làm gì khi không tin được một nhân chứng lẻ loi? Bạn hỏi tất cả. Cả làn được nhuộm, và tổng ánh sáng của nó là số đo của lượng đã nạp. @fig:f7-02-moving-control cho thấy vì sao cách này có ích. Khi vài protein trong hàng nghìn protein xê dịch, tổng vẫn gần như không đổi.

::: figure fig:f7-02-moving-control {fig=f7-02-moving-control width=1 alt="Hai làn, mát và ấm, với nhiều vạch xám. Ở làn ấm, X mạnh gấp ba và Pgk1 mạnh gấp đôi, phần còn lại như nhau. Một biểu đồ cho mức tăng của X: cho mỗi tế bào 3,0, chia cho Pgk1 1,5, chia cho mọi vạch 2,9."}
Một làn như một đám đông nhân chứng. Ở đây Pgk1 tăng gấp đôi, như một trường hợp tự đặt, và làm hỏng phép chia cho Pgk1. Tổng của mọi vạch chỉ tăng bốn phần trăm.
:::

Trong làn tự đặt của hình, mọi vạch cộng lại có 10 000 đơn vị ánh sáng ở 25 °C. Ở 37 °C, X tăng thêm 200 đơn vị, từ 100, và Pgk1 cũng tăng thêm 200. Vậy tổng tăng theo hệ số $10400/10000 = 1.04$, và X chia cho tổng tăng $3/1.04 = 2.9$ lần.

Tổng cũng có giả định của riêng nó: phần lớn protein đứng yên. Giữa loại tế bào này và loại tế bào khác, điều đó cũng có thể sai. Khi ấy thước đo tốt nhất nằm ngoài bản gel. Hãy đếm số tế bào cho vào mỗi ống, hoặc thêm một lượng đã biết của một protein lạ vào mỗi ống, như cách thêm chuẩn ở @sec:a-sample-that-must-say-yes.

::: check chk:f7-02-divide-it
Thêm hai làn nữa, với số liệu tự đặt: làn P có X = 240 và Pgk1 = 80, làn Q có X = 270 và Pgk1 = 108. Làn nào có nhiều X hơn cho mỗi đơn vị Pgk1, và gấp bao nhiêu lần?
:::

::: check chk:f7-02-even-witness
Trong một hình, sáu vạch của đối chứng nạp mẫu đều rộng, đen và giống nhau. Hãy nêu một lí do tốt và một lí do xấu cho vẻ ngoài ấy. Bạn sẽ yêu cầu các tác giả cho xem gì?
:::
