---
title: Độ lệch chuẩn
source: content/F4-experiments-and-statistics/07-variation-is-the-news/03-the-standard-deviation.md
source_hash: d6a52307
translator: agent:f4-ch07
reviewed_by: ""
---

Phương sai ở sai đơn vị. Lấy căn bậc hai của nó và bạn quay về đơn vị của dữ liệu. Căn ấy là **độ lệch chuẩn**, viết $s$. Với năm lá,

$$ s = \sqrt{s^2} = \sqrt{\qty{2.5}{cm^2}} = \qty{1.58}{cm}. $$

Giờ con số nói cùng ngôn ngữ với các lá. Nó nói một lá điển hình nằm cách trung bình \qty{10}{cm} khoảng \qty{1.6}{cm}, nên hầu hết lá rơi vào khoảng giữa \qty{8.4}{cm} và \qty{11.6}{cm}. Bạn có thể hình dung điều đó ngay, điều bạn không làm được với phương sai \qty{2.5}{cm^2}. Độ lệch chuẩn là thước đo độ trải bạn báo cáo, vì nó tính bằng đơn vị của thứ bạn đo và vì, như hai bước vừa rồi cho thấy, nó lắng nghe mọi số đo chứ không chỉ hai số ở hai đầu.

::: definition def:f4-07-standard-deviation (Độ lệch chuẩn)
**Độ lệch chuẩn** của một mẫu là căn bậc hai của phương sai:
$$ s = \sqrt{\frac{1}{n - 1} \sum (x - \bar{x})^2}. $$
Nó cùng đơn vị với các số đo và nói, bằng một con số duy nhất, một số đo điển hình nằm xa trung bình bao nhiêu.
:::

Độ lệch chuẩn có một bức tranh rõ ràng trên một biểu đồ tần suất. Vẽ biểu đồ tần suất của một tập số đo, đánh dấu trung bình, và bước ra một độ lệch chuẩn về mỗi phía. Với nhiều dạng độ trải dồn lại thành một đống duy nhất quanh giữa, dạng thường gặp của rất nhiều dữ liệu sinh học, khoảng hai phần ba số đo rơi vào trong một độ lệch chuẩn quanh trung bình, và gần như tất cả trong hai. @fig:f4-07-histogram-sd cho thấy điều này. Độ lệch chuẩn khi đó là cái thước tự nhiên của biểu đồ tần suất: một bước $s$ từ trung bình với tới nơi phần lớn dữ liệu kết thúc và cái đuôi bắt đầu.

::: figure fig:f4-07-histogram-sd {fig=f4-07-histogram-sd width=0.85 alt="Một biểu đồ tần suất của các số đo có hình một đống duy nhất, cao hơn ở giữa và thấp hơn ở hai đầu. Một đường thẳng đứng liền nét đánh dấu trung bình ở tâm. Hai đường thẳng đứng đứt nét đứng một độ lệch chuẩn về bên trái và một về bên phải trung bình, và vùng giữa chúng được tô nhạt và ghi nhãn khoảng hai phần ba số đo. Hai đường đứt nét nữa đứng hai độ lệch chuẩn ra mỗi phía, ghi nhãn gần như tất cả trong hai độ lệch chuẩn. Một mũi tên hai đầu ngắn từ trung bình tới đường đứt nét thứ nhất bên phải được ghi nhãn một độ lệch chuẩn, s."}
Độ lệch chuẩn như cái thước của biểu đồ tần suất. Một bước $s$ từ trung bình với tới mép của phần lớn trung tâm, và với một đống dữ liệu duy nhất khoảng hai phần ba số đo rơi vào trong bước ấy ở mỗi phía.
:::

Một ca làm mẫu ghim chặt ý này. Giả sử bạn đo nhịp tim nghỉ của một lớp và được trung bình 72 nhịp một phút với một độ lệch chuẩn 8 nhịp một phút. Khi đó một học sinh có nhịp 80 nhịp một phút nằm một độ lệch chuẩn trên trung bình, điều thường gặp, và một nhịp 88 nằm hai độ lệch chuẩn trên, điều hiếm nhưng không lạ. Một nhịp 112 nhịp một phút nằm năm độ lệch chuẩn ra, xa hẳn độ trải thông thường, và bạn sẽ tìm một lí do: học sinh ấy vừa chạy lên cầu thang, hay số đo sai. Độ lệch chuẩn biến một con số thô thành một phán xét nó bất thường đến đâu, bằng cách cho bạn thang của tán xạ thông thường.

::: check chk:f4-07-read-histogram
Một mẫu chim có chiều dài cánh trung bình \qty{60}{mm} và một độ lệch chuẩn \qty{4}{mm}, và các chiều dài dồn lại thành một đống duy nhất. Giữa hai chiều dài nào bạn mong khoảng hai phần ba số chim rơi vào, và một cánh \qty{72}{mm} là thông thường hay bất thường?
:::

Một lời cảnh báo thuộc về đây, vì nó là một trượt chân thường gặp. Độ lệch chuẩn là một tính chất của độ trải của các số đo cá thể. Nó không phải sai số của trung bình, và nó không nói bạn chắc đến đâu về trung bình. Đó là việc của sai số chuẩn [[standard-error>]], thứ bạn gặp ở chương sau và là một con số khác tính ra từ con số này. Một báo cáo nói chiều dài lá trung bình là \qty{10}{cm} với một độ lệch chuẩn \qty{1.6}{cm} đang nói bạn các lá tán xạ thế nào, không phải trung bình được ghim chặt đến đâu. Giữ hai thứ tách nhau, và khi bạn đọc một hình có thanh sai số, luôn hỏi thanh cho thấy thứ nào trong hai, vì hình có nghĩa khác nhau trong hai trường hợp.

::: misconception mis:f4-07-sd-is-error
Một người đọc thường hiểu độ lệch chuẩn nghĩa là trung bình báo cáo có thể cách sự thật bao xa. Không phải vậy. Độ lệch chuẩn mô tả các số đo cá thể tán xạ quanh trung bình bao xa, và tán xạ ấy là một sự thật về chính các vật sống. Trung bình có thể cách sự thật bao xa là sai số chuẩn, một con số nhỏ hơn co lại khi mẫu lớn lên (@sec:spread-does-not-shrink). Hai thứ dễ nhầm vì một được tính ra từ cái kia, nhưng chúng trả lời những câu hỏi khác nhau, và một hình ghi nhãn thanh sai số của nó không bằng tên nào thì không đọc được.
:::
