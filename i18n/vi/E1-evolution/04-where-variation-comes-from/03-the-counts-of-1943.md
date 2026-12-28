---
title: Các số đếm năm 1943
source: content/E1-evolution/04-where-variation-comes-from/03-the-counts-of-1943.md
source_hash: 64491095
translator: agent:e1-ch04
reviewed_by: ""
---

Năm 1943 Luria làm việc ở Đại học Indiana và Delbrück ở Đại học Vanderbilt, bang Tennessee. Luria làm các thí nghiệm, còn Delbrück, vốn được đào tạo về vật lí, xây dựng lí thuyết. Bài báo của họ in số đếm của từng đĩa, nên bạn có thể làm việc với đúng những con số họ đã có. Hãy đọc thí nghiệm này chậm rãi. Nó là một khuôn mẫu cho cách một câu hỏi về nguyên nhân trở thành một câu hỏi về số đếm.

::: evidence ev:e1-04-fluctuation (Phage có gây ra tính đề kháng không?)
*Câu hỏi.* Vi khuẩn trở nên đề kháng với một phage vì chúng gặp nó, hay các tế bào đề kháng đã có mặt trước khi chúng gặp nó?

*Phương pháp.* Luria và Delbrück khởi đầu nhiều mẻ cấy riêng của một chủng *Escherichia coli*, mỗi mẻ từ vài tế bào, ít đến mức khó có một tế bào đề kháng trong số đó. Các mẻ cấy lớn lên đến mật độ đầy, không có phage. Sau đó tế bào của mỗi mẻ cấy được trải lên một đĩa phủ phage, và các khuẩn lạc đề kháng được đếm [@luria1943].

*Đối chứng.* Song song, họ lấy mười mẫu từ *một* mẻ cấy và trải mỗi mẫu lên một đĩa riêng theo cùng cách ấy. Các đĩa này có chung một lịch sử. Độ phân tán của chúng cho thấy riêng việc đếm và việc trải thêm vào bao nhiêu.

*Kết quả.* Mười mẫu của một mẻ cấy cho 14, 15, 13, 21, 15, 14, 26, 16, 20 và 13, với trung bình 16,7 và tỉ số phương sai trên trung bình 1,1. Hai mươi mẻ cấy riêng cho các số đếm của @fig:e1-04-opening-plate: mười một số không, sáu số đếm từ 1 đến 6, và 35, 64 và 107. Trung bình của chúng là 11,35 và tỉ số là 66. Trong cả mười thí nghiệm của họ với các mẻ cấy riêng, tỉ số đều trên 3, và trong phần lớn các thí nghiệm nó trên 20.

*Loại trừ.* Kết quả loại trừ khả năng tính đề kháng chỉ nảy sinh khi tiếp xúc, với cùng một xác suất nhỏ ở mỗi tế bào. Thuyết ấy tiên đoán một tỉ số gần 1 cho cả các mẻ cấy riêng. Các gia đình lớn khớp với những tế bào đã đột biến trong khi sinh trưởng và đã truyền thay đổi đi trước khi có phage nào ở gần.

*Còn bỏ ngỏ.* Thí nghiệm cho thấy điều này với một chủng và một loại đề kháng, và các tác giả viết rằng còn phải xem kết quả ấy tổng quát đến đâu. Các số đếm cũng còn để ngỏ khả năng có một hỗn hợp, với phần lớn đột biến xảy ra khi sinh trưởng và một ít khi tiếp xúc [@holmes2017].
:::

@fig:e1-04-real-counts đặt đối chứng và các mẻ cấy lên cùng một thang đo. Hãy lấy tay che biểu đồ bên phải, và biểu đồ bên trái trông như mọi bộ số đếm lặp lại. Bỏ tay ra, và bạn thấy một lịch sử làm gì với một đám đông tế bào.

::: figure fig:e1-04-real-counts {fig=e1-04-real-counts width=1 alt="Hai biểu đồ cột cạnh nhau có cùng thang đứng, từ 0 đến 120 khuẩn lạc đề kháng. Biểu đồ bên trái, các mẫu của một mẻ cấy, có mười cột cao gần bằng nhau, từ 13 đến 26, với một đường đứt nét ở trung bình 16,7. Biểu đồ bên phải, các mẻ cấy riêng, có hai mươi chỗ. Mười một chỗ trống, sáu chỗ có cột từ 1 đến 6, và ba cột bằng màu nhấn đứng ở 35, 64 và 107, với một đường đứt nét ở trung bình 11,35."}
Các số đếm thật của năm 1943. Bên trái, mười mẫu của một mẻ cấy. Bên phải, hai mươi mẻ cấy riêng. Hai giá trị trung bình, vẽ bằng đường đứt nét, không cách xa nhau, nhưng độ phân tán thì có. Ba cột cao nhất ở bên phải là các mẻ cấy trúng lớn. Các số đếm lấy từ hai thí nghiệm của cùng một bài báo [@luria1943].
:::

::: example ex:e1-04-ratio-sixteen (Tỉ số cho hai mươi mẻ cấy)
Hai mươi số đếm cộng lại được 227, nên trung bình là $227 / 20 = 11.35$. Bình phương khoảng cách đến trung bình cộng lại được 14 290,55. Chia cho 19, rồi chia cho trung bình:
$$ s^2 = \frac{14290.55}{19} = 752.1, \qquad \frac{s^2}{\bar{x}} = \frac{752.1}{11.35} = 66.3. $$
Bây giờ hãy hỏi bao nhiêu trong số này đến từ các cú trúng lớn. Ba số đếm lớn nhất cộng lại được $35 + 64 + 107 = 206$, tức 91 phần trăm của mọi khuẩn lạc. Mười bảy mẻ cấy còn lại cộng chung có 21. Trung bình 11,35 không mô tả mẻ cấy nào trong bộ: không một mẻ nào trong hai mươi mẻ có số đếm từ 7 đến 34.
:::

Một giá trị trung bình không mô tả ai cả là một lời cảnh báo mà bạn sẽ gặp lại. Khi một vài đơn vị gánh phần lớn tổng số, hãy nhìn mọi số đếm trước khi tin vào trung bình. Trung bình của các mẻ cấy này sẽ là 6,3 nếu bỏ mẻ lớn nhất, và 3,1 nếu bỏ hai mẻ lớn nhất. Ngược lại, hãy bỏ bất kì đĩa nào trong mười mẫu, và trung bình hầu như không nhúc nhích.

Có một điểm yếu mà một người đọc cẩn thận nên xoáy vào. Hai mươi mẻ cấy có khác nhau theo một cách nào đó không liên quan tới đột biến không? Một ống có thể ấm hơn, hoặc đầy hơn một chút. Khi ấy mỗi tế bào của ống đó có thể có xác suất lớn hơn trở nên đề kháng khi tiếp xúc, và các số đếm sẽ phân tán nhiều hơn mức tỉ số 1. Luria và Delbrück đã đo số vi khuẩn trong mỗi mẻ cấy và thấy nó ít thay đổi. Một ống đầy hơn một phần mười không thể biến 0 thành 107. Để giải thích các cú trúng lớn theo thuyết tiếp xúc, một ống phải có những tế bào với xác suất lớn gấp hàng trăm lần các ống bên cạnh. Không điều gì đã được đo cho thấy dấu hiệu của một khác biệt như vậy.

Mối lo thứ hai là sự lây nhiễm: có thể vài tế bào đề kháng đã có sẵn trong giọt ban đầu. Các mẻ cấy khởi đầu từ ít tế bào đến mức điều này khó xảy ra với một mẻ, và nó không thể đã xảy ra với phần lớn các mẻ, vì mười một trong hai mươi mẻ không có tế bào đề kháng nào lúc cuối.

Bạn đã thấy đối chứng, kết quả và điều nó loại trừ. Các số đếm còn chứa nhiều hơn thế. Số mẻ cấy *không có* khuẩn lạc nào mang một phép đo của riêng nó, và mục sau sẽ đọc phép đo ấy.

::: check chk:e1-04-why-ten-samples
Bạn sẽ kết luận gì nếu mười mẫu của một mẻ cấy cũng cho một tỉ số phương sai trên trung bình là 66?
:::

::: check chk:e1-04-mean-of-nobody
Trung bình của hai mươi mẻ cấy là 11,35. Vì sao nó mô tả kém một mẻ cấy điển hình? Bạn sẽ đưa ra con số nào thay vào đó?
:::

::: check chk:e1-04-warm-tube
Một người phê bình nói rằng các ống khác nhau về độ ấm, nên các tế bào khác nhau về xác suất trở nên đề kháng khi tiếp xúc. Người ấy phải giả định điều gì về ống có 107 khuẩn lạc, so với các ống không có khuẩn lạc nào?
:::
