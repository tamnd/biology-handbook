---
title: Lời giải
source: content/F4-experiments-and-statistics/11-two-groups/solutions.md
source_hash: 6c424832
translator: agent:f4-ch11
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f4-11-ready
1. Trung bình là tổng các số chia cho số lượng của chúng.
2. Độ lệch chuẩn đo các giá trị của một nhóm thường nằm xa trung bình của chúng bao nhiêu, bề rộng của sự tản mát.
3. Độ lệch chuẩn đo độ trải của các giá trị đơn và không co lại khi bạn đo thêm. Sai số chuẩn đo độ trải của chính trung bình và co lại khi mẫu lớn lên, bởi trung bình của nhiều giá trị vững hơn.
4. Một lần xáo trộn đứng cho một cách các nhãn nhóm có thể đã rơi nếu phép điều trị không tạo khác biệt gì, nên nhiều lần xáo trộn cùng nhau cho thấy một khoảng cách do may rủi lớn đến đâu.
5. Một giá trị p bằng 0,02 nói rằng nếu không có hiệu ứng thật nào, dữ liệu xa cái không hiệu ứng như cái đã thấy sẽ hiện ra khoảng 2 lần trong 100.
:::

## Tự kiểm tra

::: answer chk:f4-11-which-stronger
Nghiên cứu thứ nhất, với các nhóm chặt. Khoảng cách là như nhau ở cả hai, nên tín hiệu là như nhau, nhưng cái thứ nhất có độ trải nhỏ hơn và nên nhiễu nhỏ hơn, điều đó làm thống kê t của nó lớn hơn và khoảng cách của nó nổi rõ trên sự tản mát. Cái đổi giữa hai nghiên cứu là nhiễu, không phải tín hiệu.
:::

::: answer chk:f4-11-variances-add
Bởi với hai đại lượng độc lập thì các phương sai cộng, không phải các độ lệch chuẩn. Khoảng cách là một hiệu của hai trung bình mà mỗi cái rung một mình, nên phương sai của khoảng cách là tổng của hai phương sai, và sai số chuẩn là căn của tổng đó. Cộng hai sai số chuẩn lại sẽ thổi phồng nhiễu, bởi nó bỏ qua việc hai rung độc lập một phần triệt tiêu nhau.
:::

::: answer chk:f4-11-why-fatter
Bởi nhiễu ở dưới của t không được biết mà ước lượng từ chính mẫu nhỏ ấy. Một mẫu nhỏ đôi khi rơi chặt, nên độ trải của nó ra quá nhỏ, nhiễu ra quá nhỏ, và t ra lớn mà không có hiệu ứng thật nào đứng sau. Đường cong t phải chừa chỗ cho rủi ro này, và nó hiện ra thành đuôi dày hơn. Chuông chuẩn giả định cái dưới là một số cố định, đã biết, nên nó không có chỗ cho rủi ro.
:::

::: answer chk:f4-11-read-interval
Khoảng cho kích thước của hiệu ứng, không chỉ rằng nó khác không. Nó nói khoảng cách thật khó mà nhỏ hơn khoảng 0,8 milimét hay lớn hơn khoảng 4,0 milimét, nên người đọc biết hiệu ứng lớn đến đâu và nó được ghim chắc đến đâu, nơi lời phán trơ trụi chỉ cho một tiếng có.
:::

::: answer chk:f4-11-when-pair
Thiết kế ghép cặp sắc hơn khi các đơn vị khớp cùng chia một thứ gây nhiễu thật, như các con cùng lứa chia những khác biệt giữa các lứa, bởi việc ghép cặp triệt tiêu thứ gây nhiễu ấy và để lại một bộ hiệu chặt. Nó phí công khi các cặp không giống nhau hơn các đơn vị rút ngẫu nhiên: khi ấy không có thứ gây nhiễu chung nào để triệt, và bạn đã tiêu một bậc tự do mà không được gì, nên phép kiểm định hai nhóm trơn đã hơn.
:::

::: answer chk:f4-11-recall
1. Hai nhóm rút từ cùng một nguồn luôn khác nhau một chút do may rủi, nên một khoảng cách một mình không thể phân một hiệu ứng thật với may rủi. Bạn cân nó với độ trải trong các nhóm.
2. Thống kê t là khoảng cách giữa hai trung bình, tín hiệu, trên sai số chuẩn của khoảng cách ấy, nhiễu. Nó không có đơn vị vì tín hiệu và nhiễu đều đo trong đơn vị của dữ liệu, và các đơn vị triệt tiêu.
3. Độ trải ở dưới của t được ước lượng từ chính mẫu nhỏ ấy và có thể ra quá nhỏ, thổi phồng t; đường cong t mang rủi ro ấy thành đuôi dày hơn.
4. Bậc tự do đếm lượng dữ liệu đứng sau ước lượng độ trải. Khi chúng lớn lên ước lượng vững và đường cong t dâng lên gặp chuông chuẩn.
5. Phép kiểm định ghép cặp lấy hiệu trong mỗi cặp, biến hai nhóm thành một mẫu các hiệu, và kiểm xem trung bình của chúng có xa không hay không. Việc ghép cặp triệt tiêu thứ gây nhiễu mà cặp cùng chia, nên một hiệu ứng nhỏ mà phép kiểm định hai nhóm chôn trong nhiễu có thể hiện ra.
6. Hãy với tới phép kiểm định hoán vị khi các nhóm nhỏ, lệch hay giữ một giá trị xa, bởi nó không đòi hỏi gì về hình dạng của dữ liệu.
:::

## Bài tập

::: answer exr:f4-11-read-two-columns
1. Nghiên cứu thứ nhất, với các cột chặt, có t lớn hơn. 2. Nhiễu đã đổi, không phải tín hiệu. 3. Nghiên cứu thứ nhất cho bằng chứng mạnh hơn.
:::

::: solution exr:f4-11-read-two-columns
Cả hai nghiên cứu có cùng khoảng cách giữa các trung bình, nên tín hiệu là như nhau. Ở cái thứ nhất sự tản mát trong mỗi nhóm nhỏ, nên nhiễu nhỏ và thống kê t, khoảng cách trên nhiễu, lớn. Ở cái thứ hai sự tản mát rộng, các cột chồng lên nhau, nhiễu lớn và t nhỏ. Thứ duy nhất đã đổi là nhiễu, và bởi nghiên cứu thứ nhất có nhiễu nhỏ hơn nó cho bằng chứng mạnh hơn rằng khoảng cách là hơn may rủi.
:::

::: answer exr:f4-11-compute-t
1. Khoảng cách là 48 trừ 42, bằng 6 xentimét. 2. Sai số chuẩn của khoảng cách là căn của 36 trên 12 cộng 25 trên 12, bằng căn của 3 cộng khoảng 2,08, căn của khoảng 5,08, khoảng 2,25 xentimét. 3. Thống kê t là 6 trên 2,25, khoảng 2,7. Một khoảng cách khoảng hai lần rưỡi nhiễu của chính nó là bằng chứng khá mạnh về một khác biệt thật.
:::

::: solution exr:f4-11-compute-t
Tín hiệu là khoảng cách giữa các trung bình, 48 trừ 42, bằng 6 xentimét. Với nhiễu, tính phương sai của mỗi trung bình: với nhóm điều trị 6 bình phương trên 12, bằng 36 trên 12, hay 3,0; với nhóm đối chứng 5 bình phương trên 12, bằng 25 trên 12, hay khoảng 2,08. Cộng chúng cho phương sai của khoảng cách, 3,0 cộng 2,08, khoảng 5,08, và lấy căn cho sai số chuẩn của khoảng cách, khoảng 2,25 xentimét. Thống kê t là khoảng cách trên nhiễu này, 6 trên 2,25, khoảng 2,7. Đọc với đường cong t cho 22 bậc tự do ở đây, một giá trị 2,7 nằm hẳn ngoài đuôi, nên khoảng cách là bằng chứng khá mạnh về một khác biệt thật.
:::

::: answer exr:f4-11-which-form
1. Dạng gộp giả định hai nhóm có cùng độ trải. 2. Một phép điều trị thường đổi sự tản mát cũng như trung bình, nên nhóm điều trị trải nhiều hơn hoặc ít hơn nhóm đối chứng. 3. Dùng dạng của Welch, giữ hai độ trải tách riêng, trừ khi bạn có lý do chắc để tin chúng khớp.
:::

::: solution exr:f4-11-which-form
Gộp hợp hai độ trải mẫu thành một trước khi chia, điều chỉ có nghĩa nếu hai nhóm thật sự chia một độ trải. Trong sinh học một phép điều trị dịch trung bình thường dịch cả sự tản mát: nó có thể giúp vài đơn vị nhiều hơn các đơn vị khác, hay đẩy vài cái tới một trần. Khi ấy hai độ trải khác nhau và dạng gộp cho nhiễu sai. Dạng của Welch mang độ trải và cỡ riêng của mỗi nhóm, nên nó đúng dù các độ trải khớp hay không, và nó tốn ít khi chúng khớp. Nên dùng dạng của Welch làm quy tắc và chỉ gộp với một lý do chắc.
:::

::: answer exr:f4-11-df-and-tails
1. Phép kiểm định trên 4 bậc tự do cho giá trị p lớn hơn. 2. Bậc tự do đo bao nhiêu dữ liệu đứng sau ước lượng độ trải. 3. Đường cong cho 40 bậc tự do gần như là chuông chuẩn.
:::

::: solution exr:f4-11-df-and-tails
Với ít bậc tự do hơn đường cong t có đuôi dày hơn, nên một t cho trước có nhiều đường cong hơn ở ngoài nó, tức là một giá trị p lớn hơn. Phép kiểm định trên 4 bậc tự do do đó cho p lớn hơn, và cùng một t bằng 2,5 là bằng chứng yếu hơn ở đó so với trên 40 bậc tự do. Bậc tự do đếm dữ liệu đứng sau ước lượng độ trải, ở đây gắn với có bao nhiêu đơn vị được đo; càng nhiều thì ước lượng càng vững và đuôi càng mỏng. Đến 40 bậc tự do đường cong t đã kéo gần chuông chuẩn đến mức hai cái cho gần như cùng một p.
:::

::: answer exr:f4-11-paired-or-not
1. Một phép kiểm định hai nhóm: các con chuột chia ngẫu nhiên thành hai nhóm riêng, không khớp. 2. Một phép kiểm định ghép cặp: cùng mười chiếc lá được đo hai lần, nên mỗi lá là cặp của chính nó. 3. Một phép kiểm định ghép cặp: các cặp cùng lứa được khớp, một con điều trị ngẫu nhiên trong mỗi cặp.
:::

::: solution exr:f4-11-paired-or-not
Một phép kiểm định ghép cặp hợp khi mỗi đơn vị điều trị có một đối chứng khớp và hai cái cùng chia một thứ gây nhiễu. Ở nghiên cứu thứ nhất hai mươi con chuột chia ngẫu nhiên thành hai đống không khớp, nên phép kiểm định hai nhóm hợp. Ở cái thứ hai cùng mười chiếc lá cho một trước và một sau, nên mỗi lá được khớp với chính nó và các hiệu trong một lá là dữ liệu cho một phép kiểm định ghép cặp, cái triệt tiêu những khác biệt giữa lá với lá. Ở cái thứ ba các cặp lợn cùng lứa được khớp theo sinh và chia trong mỗi cặp, nên một phép kiểm định ghép cặp hợp và triệt tiêu những khác biệt giữa các lứa.
:::

::: answer exr:f4-11-compute-paired
1. Trung bình của các hiệu là 0,5 đơn vị và độ lệch chuẩn của chúng khoảng 0,14 đơn vị. 2. Sai số chuẩn khoảng 0,14 trên căn của 6, khoảng 0,058, nên t ghép cặp là 0,5 trên 0,058, khoảng 8,7. 3. Có 5 bậc tự do, và một t lớn như thế nói thay đổi là thật quá mọi nghi ngờ hợp lý.
:::

::: solution exr:f4-11-compute-paired
Sáu hiệu là 0,4, 0,6, 0,5, 0,3, 0,7 và 0,5, cộng thành 3,0, nên trung bình của chúng là 0,5 đơn vị. Độ lệch của chúng khỏi 0,5 là trừ 0,1, 0,1, 0, trừ 0,2, 0,2 và 0, mà bình phương cộng thành 0,10; chia cho một ít hơn sáu, tức cho 5, được 0,02, và lấy căn cho một độ lệch chuẩn khoảng 0,14 đơn vị. Sai số chuẩn của hiệu trung bình là 0,14 trên căn của 6, khoảng 0,058 đơn vị, và thống kê t ghép cặp là hiệu trung bình trên sai số chuẩn của nó, 0,5 trên 0,058, khoảng 8,7, trên 5 bậc tự do. Một giá trị xa thế này không để lại nghi ngờ hợp lý nào rằng dấu ấn đã đổi.
:::

::: answer exr:f4-11-interval
1. Khoảng là 6 cộng trừ 2,07 nhân 2,25, tức 6 cộng trừ khoảng 4,7, từ khoảng 1,3 tới khoảng 10,7 xentimét. 2. Nó không chứa không, nên phép kiểm định có ý nghĩa ở mức 5 phần trăm. 3. Nó cho kích thước của hiệu ứng và nó được ghim chắc đến đâu, không chỉ rằng nó khác không.
:::

::: solution exr:f4-11-interval
Một khoảng tin cậy 95 phần trăm vươn ra từ khoảng cách bằng hệ số nhân nhân sai số chuẩn: 2,07 nhân 2,25 xentimét là khoảng 4,7 xentimét. Nên khoảng chạy từ 6 trừ 4,7 tới 6 cộng 4,7, từ khoảng 1,3 tới khoảng 10,7 xentimét. Vì không nằm ngoài tầm này, dữ liệu loại trừ cái không khác biệt ở mức 5 phần trăm, cùng thông điệp mà một giá trị p dưới 0,05 sẽ cho. Khoảng mang nhiều hơn giá trị p: nó nói khoảng cách thật khả năng nằm giữa khoảng 1,3 và 10,7 xentimét, nên người đọc thấy hiệu ứng lớn đến đâu và sự bất định rộng đến đâu, không chỉ rằng nó khác không.
:::

::: answer exr:f4-11-pairing-gain
1. Năm thay đổi là 6, 8, 7, 4 và 6 nhịp một phút, với một trung bình 6,2. 2. Độ lệch chuẩn của chúng khoảng 1,5, sai số chuẩn khoảng 0,66, và t ghép cặp là 6,2 trên 0,66, khoảng 9,3, nên các thay đổi chặt và xa không. 3. Người ta khác nhau xa hơn nhiều so với thay đổi khác nhau trong một người, nên một phép kiểm định hai nhóm nhấn chìm thay đổi trong độ trải từ người sang người, còn việc ghép cặp triệt tiêu nó.
:::

::: solution exr:f4-11-pairing-gain
Các thay đổi trong người là sau trừ trước: 146 trừ 140 là 6, 170 trừ 162 là 8, 158 trừ 151 là 7, 142 trừ 138 là 4, và 161 trừ 155 là 6, nên các thay đổi là 6, 8, 7, 4 và 6, với một trung bình 6,2 nhịp một phút. Độ lệch chuẩn của chúng khoảng 1,5, nên sai số chuẩn là 1,5 trên căn của 5, khoảng 0,66, và t ghép cặp là 6,2 trên 0,66, khoảng 9,3 trên 4 bậc tự do: một thay đổi rõ. Giờ nhìn các cột thô. Các giá trị trước chạy từ 138 tới 162 và sau từ 142 tới 170, nên mỗi cột trải hơn 20 nhịp một phút từ người sang người. Một phép kiểm định hai nhóm sẽ đặt thay đổi 6,2 với độ trải từ người sang người ấy, một nhiễu khoảng 7 nhịp một phút, và thấy một t gần 1, không gì cả. Việc ghép cặp làm việc trong một người, nên độ trải từ người sang người triệt tiêu và chỉ còn lại các thay đổi chặt, đó là vì sao phép kiểm định ghép cặp thấy cái mà phép kiểm định hai nhóm không thể.
:::

::: hint exr:f4-11-design
Hãy nghĩ độ ấm của các thửa như một thứ gây nhiễu, như lứa mà một con chuột từ đó ra trong chương. Một thiết kế hai nhóm để độ ấm tản vào cả hai nhóm và làm phình nhiễu. Làm sao bạn có thể lấy độ ấm làm thứ bạn khớp, để nó triệt tiêu?
:::

::: answer exr:f4-11-design
Một thiết kế hai nhóm gán hai mươi thửa ngẫu nhiên, mười bón phân và mười không; các thửa ấm và mát khi ấy rơi vào cả hai nhóm do may, nên độ ấm cộng vào độ trải và làm phình nhiễu. Một thiết kế ghép cặp lập mười cặp thửa ấm bằng nhau, có lẽ hai thửa cạnh nhau, và trong mỗi cặp tung đồng xu xem cái nào được bón phân; độ ấm khi ấy khớp trong một cặp và triệt tiêu trong hiệu trong cặp. Thiết kế ghép cặp bắt một hiệu ứng nhỏ chắc chắn hơn, và nó là việc chia khối của Chương 3 với các khối cỡ hai: bạn khớp theo thứ gây nhiễu đã biết và ngẫu nhiên hóa trong mỗi khối.
:::

::: hint exr:f4-11-permutation-link
Hãy hỏi phần nào của thống kê t một giá trị xa làm hại, khoảng cách ở trên hay nhiễu ở dưới, và đường cong t giả định hình dạng nào. Rồi nhớ lại phép kiểm định hoán vị đếm gì thay vì đọc một đường cong.
:::

::: answer exr:f4-11-permutation-link
Một giá trị xa làm hại cả hai phần của t: nó kéo trung bình, cái là tín hiệu, và nó làm phình độ trải, cái là nhiễu, và nó phá hình chuông mà đường cong t giả định, nên giá trị p đọc khỏi đường cong không đáng tin. Phép kiểm định hoán vị xáo trộn mười bốn nhãn giữa hai nhóm nhiều lần, tính khoảng cách cho mỗi lần xáo, và đếm xem khoảng cách đã xáo đạt tới cái quan sát bao lần; phần đó là một giá trị p tìm bằng đếm thẳng, tựa trên không đường cong và không giả định về hình dạng. Với dữ liệu này, hãy tin phép kiểm định hoán vị, bởi một giá trị xa đơn lẻ hất đổ đường cong t nhưng không hất phép đếm.
:::
