---
title: Diệt theo từng phần mười
source: content/B1-microbiology/08-kill-stop-or-keep-out/01-killing-goes-by-tenths.md
source_hash: "8b993822"
translator: agent:b1-ch08
reviewed_by: ""
---

Nước mật dâu tây có màu hồng, vừa ngọt vừa chua. Một nhóm nghiên cứu ở miền bắc nước Ý muốn biết cần bao nhiêu nhiệt để cất giữ nó an toàn. Vì thế họ cố ý cho vào đó một chủng *Escherichia coli* vô hại, khoảng 30 triệu tế bào sống trong mỗi mililít, rồi vừa khuấy vừa làm nóng đến \qty{65}{°C}. Sau đó họ lấy mẫu và đếm khuẩn lạc [@pavonvargas2025; @pavonvargasdata2024].

Sau một phút, trong một mililít còn khoảng 103 000 tế bào sống. Sau hai phút còn khoảng 2 600.

Trong phút đầu, gần 30 triệu tế bào chết. Trong phút thứ hai chỉ có 100 000 tế bào chết. Nhiệt vẫn như cũ. Có phải những tế bào cuối cùng dai hơn những tế bào đầu tiên?

## Cùng một tỉ lệ, không phải cùng một số lượng

Không cần đến điều đó để giải thích các con số. Hãy nghĩ về một tế bào. Ở mỗi thời điểm, một số phân tử nước va vào các protein của nó mạnh đến mức một protein mất hình dạng. Nếu đó là protein mà tế bào không thể thiếu, tế bào chết. Khi nào chuyện đó xảy ra là do ngẫu nhiên. Vậy trong mỗi giây, mỗi tế bào sống có một xác suất chết nhất định.

Bây giờ hãy lấy nhiều tế bào. Nếu xác suất là một phần mười thì trong 1 000 tế bào có khoảng 100 tế bào chết ở giây này. Trong 900 tế bào còn lại, khoảng 90 tế bào chết ở giây sau. Số tế bào chết giảm đi vì còn ít tế bào hơn để chết. *Tỉ lệ* tế bào chết thì không đổi.

Bạn đã biết điều này từ Tập F2, ở đó thời gian bán huỷ là thời gian để một nửa của thứ gì đó mất đi. Nó cũng dùng được ở đây, nhưng mỗi lần một nửa là bước quá nhỏ trên con đường từ hàng triệu về không. Vì thế người ta đếm theo phần mười.

::: definition def:b1-08-decimal-reduction-time (Thời gian giảm mười lần) {lean="none: a term for a measured time"}
**Thời gian giảm mười lần** $D$ của một loại tế bào là thời gian mà sau đó còn lại một phần mười số tế bào sống, trong những điều kiện được nêu rõ. Các điều kiện ấy là chất lỏng, độ acid của nó và độ mạnh của tác nhân diệt, chẳng hạn nhiệt độ.
:::

Một lần thời gian giảm mười lần để lại một phần mười. Lần tiếp theo để lại một phần mười của phần mười ấy. @fig:b1-08-tenths-strip cho thấy điều này với 1 000 tế bào.

::: figure fig:b1-08-tenths-strip {fig=b1-08-tenths-strip width=1 alt="Bốn ô vuông xếp thành hàng, trong đó mỗi chấm là một tế bào sống. (a) lúc đầu 1 000 chấm, dày đặc; (b) sau một D còn 100 chấm; (c) sau hai D còn 10 chấm; (d) sau ba D còn một chấm."}
Mỗi thời gian giảm mười lần $D$ để lại một phần mười. (a) 1 000 tế bào sống. (b) 100. (c) 10. (d) 1. Các tế bào chết không được vẽ. Vị trí các chấm là ngẫu nhiên. Đây là hình vẽ của quy tắc chứ không phải một phép đo.
:::

Sau ô cuối cùng là gì? Thêm một $D$ nữa thì còn một phần mười tế bào. Không có thứ gì như thế. Nhưng giả sử bạn có mười bình giống bình này. Khi đó khoảng một trong mười bình có một tế bào sống. Vậy dưới một tế bào, con số trở thành một *xác suất*, và toàn bộ sự an toàn của đồ hộp dựa vào nó.

::: proposition prop:b1-08-tenths-survive (Sau n lần thời gian giảm mười lần)
Giả sử mỗi tế bào sống có cùng xác suất chết trong mỗi đơn vị thời gian, bất kể điều gì đã xảy ra trước đó. Gọi $D > 0$ là thời gian mà sau đó tỉ lệ sống kì vọng là $1/10$. Khi đó tỉ lệ sống kì vọng sau thời gian $nD$ là $10^{-n}$, với mỗi số nguyên $n \ge 0$.
:::

::: proof
Ở thời điểm 0 mọi tế bào đều sống, nên tỉ lệ là $1 = 10^{0}$. Giả sử tỉ lệ sau $nD$ là $10^{-n}$. Một tế bào còn sống ở thời điểm này có tương lai giống như một tế bào lúc đầu, vì xác suất của nó không phụ thuộc vào những gì đã xảy ra. Vậy sau thêm một $D$, tỉ lệ sống kì vọng là một phần mười của số tế bào đang sống. Khi đó tỉ lệ là $10^{-n} \times 1/10 = 10^{-(n+1)}$. Từng bước một, điều này cho mọi số nguyên $n$.
:::

Chứng minh này nói về mô hình. Tế bào thật có đi theo mô hình hay không là câu hỏi dành cho cái đĩa có khuẩn lạc.

Trong một $D$, số tế bào giảm một nửa hơn ba lần một chút, vì $2^{3.32} = 10$. Vậy $D$ bằng 3,32 lần thời gian bán huỷ.

## Đường thẳng trên thang logarit

Nếu mỗi bước thời gian lấy đi cùng một tỉ lệ, thì mỗi bước trừ đi cùng một lượng từ *logarit*. Một phần mười là một bậc đi xuống. Vậy trên một thang có 1, 10, 100, 1 000 cách đều nhau, các điểm phải nằm trên một đường thẳng. Đó là đường sinh trưởng ở Chương 6, Vi sinh vật sinh trưởng thế nào, bị lật ngược.

@fig:b1-08-survival cho thấy nước mật dâu tây ở ba nhiệt độ. Mỗi điểm là trung bình của logarit của hai mẫu.

::: figure fig:b1-08-survival {fig=b1-08-survival width=1 alt="Đồ thị số tế bào sống trong một mililít trên thang logarit theo thời gian từ 0 đến 2 phút. Cả ba đường bắt đầu gần 30 triệu. Các điểm tròn của 60 độ giảm xuống 3,1 triệu sau một phút và 200 000 sau hai phút. Các hình vuông của 65 độ giảm xuống 103 000 và 2 600. Các tam giác của 70 độ giảm xuống 1 800 sau nửa phút và 10 sau một phút."}
*E. coli* sống trong nước mật dâu tây ở ba nhiệt độ. Các điểm: trung bình của hai mẫu, từ dữ liệu mở [@pavonvargasdata2024]. Các đường: đường thẳng khớp nhất. Ở \qty{70}{°C}, sau hai phút không tìm thấy khuẩn lạc nào, tức là ít hơn khoảng 10 tế bào trong một mililít.
:::

::: evidence ev:b1-08-nectar (Một số cố định, một tỉ lệ cố định, hay một thời điểm cho tất cả?)
*Câu hỏi.* Ở một nhiệt độ không đổi, số tế bào sống giảm theo thời gian như thế nào?

*Phương pháp.* Các tế bào được cho vào một bình khuấy chứa nước mật ấm. Khi nước mật đạt đúng nhiệt độ thì bắt đầu bấm giờ, và mẫu được lấy sau 0; 0,5; 1 và 2 phút. Mỗi mẫu được pha loãng, trải lên đĩa, rồi người ta đếm khuẩn lạc [@pavonvargas2025].

*Dự đoán.* Nếu nhiệt diệt một *số lượng* cố định trong mỗi phút, thì sau phút đầu với 30 triệu tế bào chết, không còn gì cho phút thứ hai. Nếu mọi tế bào giống hệt nhau và chết ở cùng một *thời điểm*, số đếm giữ nguyên 30 triệu rồi rơi xuống không. Nếu nhiệt diệt một *tỉ lệ* cố định, logarit giảm theo một đường thẳng.

*Đối chứng.* Số đếm ở thời điểm 0 lấy từ cùng một bình. Toàn bộ thử nghiệm được làm lại trong một dung dịch muối có cùng độ acid.

*Kết quả.* Ở 60 °C, các điểm nằm cách một đường thẳng không quá khoảng 0,1 trên thang logarit. Đường ấy giảm 1,12 trong mỗi phút. Ở 65 °C nó giảm 1,98.

*Loại trừ.* Một số lượng cố định, và một thời điểm cho tất cả. Trong phút thứ hai ở 65 °C, các tế bào vẫn đang chết, và một số vẫn còn sống.

*Còn bỏ ngỏ.* Bốn thời điểm và hai mẫu là ít. Ở 65 °C, các điểm ở giữa võng xuống dưới đường thẳng 0,2, nên lúc đầu tế bào chết nhanh hơn về sau. Việc làm nóng cũng mất một lúc, và những gì chết trong lúc đó không có trong hình.
:::

::: example ex:b1-08-read-d (Đọc D từ đường thẳng)
Ở \qty{65}{°C}, đường thẳng giảm 1,98 bước mười lần trong một phút. Một bước mất $1/1.98 = 0.51$ phút, nên $D$ trong nước mật này là khoảng nửa phút. Ở \qty{60}{°C} nó là $1/1.12 = 0.89$ phút, và ở \qty{70}{°C} là $1/6.48 = 0.15$ phút, tức 9 giây.

*Áp dụng.* Bạn bắt đầu với $3 \times 10^{7}$ tế bào sống trong một mililít. Ở \qty{65}{°C} cần bao lâu để còn một tế bào trong một lít? Một lít có 1 000 mililít, nên lúc đầu có $3 \times 10^{10}$ tế bào. Logarit của số này là 10,5. Vậy bạn cần 10,5 bước, tức $10.5 \times 0.51 = 5.4$ phút, nếu đường ấy vẫn thẳng lâu đến thế.
:::

Tăng thêm mười độ, từ 60 lên 70, làm $D$ ngắn đi sáu lần. @sec:why-boiling-is-not-enough sẽ dùng đến điều này.

::: pitfall pit:b1-08-two-logarithms (Hai loại logarit)
Một số sách viết quy luật diệt khuẩn bằng luỹ thừa của $e$, là $N = N_0 e^{-kt}$. Khi đó $D = 2.303/k$, vì $\ln 10 = 2.303$. Nếu bạn đọc độ dốc từ đồ thị của logarit *cơ số mười*, hệ số 2,303 đã nằm sẵn trong đó, và $D$ là một chia cho độ dốc. Nếu lẫn hai loại, $D$ của bạn dài gấp 2,3 lần. Chuyện này xảy ra cả trong sách báo: bài báo về nước mật ghi $D$ bằng 1,17 phút ở \qty{65}{°C}, còn chính số đếm của nó cho khoảng nửa phút.
:::

## Mười hai phần mười cho một hộp

Năm 1922, J. R. Esty và K. F. Meyer ở San Francisco công bố bào tử của vi khuẩn gây bệnh ngộ độc thịt (botulism) chịu nhiệt ra sao [@esty1922]. Đã có người chết vì đồ hộp. Từ những công trình như thế nảy ra một thoả thuận cho đồ hộp không chua: đun nóng chúng ít nhất mười hai lần thời gian giảm mười lần của các bào tử ấy. Người ta gọi nó là quy tắc *12-D*.

Vì sao nhiều đến thế? Hãy đi theo các con số.

::: example ex:b1-08-twelve-tenths (Mười hai lần giảm mười lần, với số đặt ra)
Một bào tử tưởng tượng có $D$ bằng \qty{1}{min} trong một món ăn nào đó ở một nhiệt độ nào đó. Mỗi hộp của một nhà máy chứa 1 000 bào tử như thế, nhiều hơn bình thường rất nhiều.

*Sau 3 phút*, còn lại tỉ lệ $10^{-3}$. Với 1 000 bào tử lúc đầu, mỗi hộp còn khoảng một bào tử sống. Mọi hộp đều có nguy cơ.

*Sau 6 phút*, tỉ lệ là $10^{-6}$. Cứ một nghìn hộp có một hộp chứa bào tử sống.

*Sau 12 phút*, tỉ lệ là $10^{-12}$. Như vậy mỗi hộp có $1000 \times 10^{-12} = 10^{-9}$ bào tử: một hộp trong một nghìn triệu hộp.

Ba phút đầu và ba phút cuối diệt cùng một tỉ lệ. Trong ba phút cuối, không cái đĩa nào trên đời cho bạn thấy sự khác biệt. Bạn chỉ biết điều đó nhờ đường thẳng.
:::

Con số mười hai là khoảng an toàn do con người chọn, không phải một định luật của tự nhiên. Để thấy đủ mười hai bước trong một bình, bạn cần hơn $10^{12}$ bào tử. Vậy quy tắc này kéo dài một đường thẳng vượt xa điểm cuối cùng của nó. Với nhiệt, điều đó đã đứng vững qua một thế kỉ đồ hộp.

## Chỗ đường thẳng bị cong

Năm 1907 Thorvald Madsen và Max Nyman, và năm 1908 Harriette Chick, độc lập với nhau, thấy rằng logarit của số bào tử sống giảm theo đường thẳng khi một hoá chất tác động lên chúng [@madsen1907; @chick1908; @scharff1912]. Chick cũng thử với các tế bào đang sinh trưởng. Ở đó đường thẳng thường bị cong. Lúc đầu tế bào chết nhanh, về sau chậm hơn.

Vì sao? Mệnh đề cho bạn biết phải nhìn vào đâu. Nó giả sử mỗi tế bào có *cùng một* xác suất. Nếu có vài tế bào dai hơn, chúng là những tế bào còn lại sau cùng, và đường thẳng thoải dần thành một cái đuôi. Tế bào cũng có thể dính thành cụm, nấp sau một mẩu vụn, hay nằm trong một lớp màng trên thành bình ([[biofilm|màng sinh học]], Chương 6). Vậy một cái đuôi cho bạn biết rằng các tế bào không giống nhau hết, hoặc không ở cùng một chỗ.

## Thực hành: một trăm tế bào bằng giấy

::: lab lab:b1-08-paper-cells (Diệt một cách ngẫu nhiên) {kind=home kit=kitchen hazard=0 minutes=40 replicates=5 people=none control="các lần ném như thế nhưng không lấy đi mảnh giấy nào: lần nào cũng có khoảng một nửa trong số một trăm mảnh ngửa dấu chéo"}
*Câu hỏi.* Những thứ chết một cách ngẫu nhiên có giảm cùng một tỉ lệ ở mỗi bước không? Và một nhóm nhỏ những kẻ dai sức làm gì với đường thẳng?

*Dự đoán của bạn.* Bạn ném 100 mảnh giấy vuông, mỗi mảnh có dấu chéo ở một mặt. Sau mỗi lần ném, bạn lấy đi mọi mảnh ngửa dấu chéo. Sau bao nhiêu lần ném thì còn mười mảnh? Sau bao nhiêu lần thì không còn mảnh nào?

::: safety
Ở đây ngoài cái kéo ra không có gì làm bạn đau được. Hãy để các mảnh giấy nhỏ xa tầm tay trẻ nhỏ.
:::

*Bạn cần.* Giấy cứng, kéo, bút, một cái cốc và giấy kẻ ô.

*Các bước.*

1. Cắt 100 mảnh vuông, rộng khoảng \qty{1}{cm}. Vẽ một dấu chéo lên một mặt của mỗi mảnh. Đó là các tế bào sống.
2. *Đối chứng.* Lắc chúng trong cốc và ném ra bàn. Đếm các dấu chéo. Cho tất cả trở lại và làm năm lần. Trung bình phải gần 50.
3. Bây giờ đến việc diệt. Ném, lấy đi mỗi mảnh ngửa dấu chéo, và đếm số còn lại. Ném tiếp số còn lại. Cứ thế cho đến khi không còn mảnh nào.
4. Làm bước 3 năm lần, mỗi lần với đủ 100 mảnh.
5. *Những kẻ dai sức.* Đánh dấu mười mảnh bằng một vạch màu. Ở lượt này, một mảnh có vạch chỉ chết khi nó ngửa dấu chéo trong *hai* lần ném liền nhau. Làm năm lần.

*Từ số đếm đến câu trả lời.* Với mỗi lần ném, hãy lấy trung bình của năm lượt. Vẽ nó lên một thang có 1, 10 và 100 cách đều nhau. Kẻ đường thẳng. Cần bao nhiêu lần ném để đi từ 100 xuống 10? Mô hình nói 3,3. Đó là $D$ của các tế bào giấy của bạn, tính bằng số lần ném.

*Điều gì có thể sai.* Mực dày có thể làm mảnh giấy rơi về một mặt nhiều hơn; đối chứng của bạn cho thấy điều đó. Khi còn dưới mười mảnh, các lượt khác nhau nhiều. Đó là ngẫu nhiên chứ không phải sai sót, và đó là lí do của năm lượt. Sau đó hãy so sánh những lần ném cuối của bước 3 và bước 5. Trên đồ thị nào bạn thấy cái đuôi?
:::

::: simulation sim:b1-08-heatkill (Một nghìn bình, từng tế bào một) {sim=heatkill}
Chương trình `heatkill` theo dõi 1 000 bình, mỗi bình có 1 000 bào tử sống. Các bào tử thuộc về một vi khuẩn sinh bào tử vô hại, tự đặt ra. Mỗi bào tử chết vì một cú đánh trúng, và ở mỗi thời điểm, mỗi bào tử còn sống có cùng một khả năng bị đánh trúng. Bạn tự gõ thời gian giảm mười lần $D$. Giá trị mặc định, 2 phút, là một con số tự đặt ra và không thuộc về thực phẩm hay dụng cụ thật nào. Trong một triệu bào tử, 99 776 còn sống sau một $D$, 9 916 sau hai $D$ và 938 sau ba $D$. Quy luật cho 100 000, rồi 10 000, rồi 1 000. Sau ba $D$, bình đầu tiên không còn bào tử sống nào, nhưng 608 trong 1 000 bình vẫn còn ít nhất một. Sau năm $D$ còn 11 bình như thế. Kết quả nằm trong `sims/B1/heatkill/out/`.

*Điều nó bỏ qua.* Nhiệt có ngay lập tức và như nhau ở mọi góc. Không bào tử nào cần hai cú đánh, không bào tử nào hồi phục, và không bào tử nào nấp trong một đám. Vậy chương trình cho thấy một quy luật của ngẫu nhiên, và nó không phải là lời khuyên cho nhà bếp.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./B1/heatkill -tough 0.01`. Bây giờ cứ 100 bào tử thì một bào tử bền có $D$ dài gấp năm lần. Sau năm $D$, 1 000 bào tử còn sống chứ không phải 11. Hãy vẽ cả hai lần chạy trên thang logarit và tìm phần đuôi. Sau đó hãy chạy với `-cells 10`, một khởi đầu sạch hơn, và so sánh số bình còn bào tử sống sau ba $D$.
:::

::: check chk:b1-08-second-minute
Hãy trở lại tiên đoán đầu tiên của bạn. Quy tắc diệt nào sẽ không để lại tế bào nào sau phút thứ hai, và quy tắc nào sẽ để lại khoảng 300?
:::

::: check chk:b1-08-how-many-d
Một chất lỏng có một triệu tế bào sống trong một mililít. Sau một thời gian nó còn 100. Đã trôi qua bao nhiêu lần thời gian giảm mười lần? Bao nhiêu lần thời gian bán huỷ?
:::
