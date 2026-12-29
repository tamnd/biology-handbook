---
title: Một kết quả xét nghiệm nói lên điều gì
source: content/B1-microbiology/15-antibiotics-and-vaccines/06-what-a-test-result-means.md
source_hash: "97f3c4c6"
translator: agent:b1-ch15
reviewed_by: ""
---

Một que giấy nằm trên bàn và có hai vạch. Xét nghiệm nói "dương tính". Vậy bạn có bệnh không? Phần lớn mọi người sẽ trả lời có, và nói thêm: "Xét nghiệm đúng trong 95 trên 100 trường hợp, nên tôi chắc 95 phần trăm." Câu ấy có hai chỗ sai. Với những hạt đậu và một cái bàn, bạn tìm ra được cả hai.

## Hai cách đúng, hai cách sai

Một xét nghiệm có thể sai theo hai cách. Nó có thể bỏ sót một người có bệnh, và nó có thể báo động cho một người khoẻ. Vì vậy có hai con số nói lên nó tốt đến đâu.

::: definition def:b1-15-sensitivity (Độ nhạy và độ đặc hiệu) {lean="none: names for two shares that are measured"}
*Độ nhạy* $s$ của một xét nghiệm là tỉ lệ người bệnh có kết quả dương tính. *Độ đặc hiệu* $c$ là tỉ lệ người khoẻ có kết quả âm tính.
:::

Cả hai được đo trên những người mà ta đã biết tình trạng nhờ một xét nghiệm tốt hơn và chậm hơn. Và cả hai đều xuất phát từ con người: *biết rằng* ai đó có bệnh, xét nghiệm sẽ nói gì? Nhưng bạn ngồi trước que thử và hỏi theo chiều ngược lại: *biết rằng* xét nghiệm dương tính, tôi có bệnh không? Đó là hai câu hỏi khác nhau, và hai câu trả lời có thể cách nhau rất xa. Mọi con chó đều có bốn chân. Không phải con gì có bốn chân cũng là chó.

## Một nghìn người

Hãy lấy một xét nghiệm bịa ra với $s = 0.90$ và $c = 0.95$, và một thị trấn mà 2 trong mỗi 100 người có bệnh. Xét nghiệm được làm cho 1 000 người, dù họ thấy mệt hay không.

- 20 người có bệnh. Xét nghiệm tìm ra 18 người và bỏ sót 2 người.
- 980 người khoẻ. Nó âm tính với 931 người và dương tính với 49 người, vì $980 \times 0.05 = 49$.

Vậy 67 người cầm một que dương tính, và 18 người trong số họ có bệnh. Đó là 27 trên 100. Gần ba trong bốn báo động là giả, với một xét nghiệm tốt.

Bây giờ hãy mang chính xét nghiệm ấy vào phòng chờ của một bác sĩ. Người ở đó bị sốt và ho, và 30 trong mỗi 100 người có bệnh. Trong 1 000 người như thế, 300 người có bệnh, và xét nghiệm tìm ra 270 người. Trong 700 người khoẻ, 35 người nhận báo động giả. Lúc này 270 trong 305 báo động là đúng, tức 89 trên 100. Que thử vẫn thế, và các vạch trên đó vẫn thế. Những con người thì khác (@fig:b1-15-thousand-people).

::: figure fig:b1-15-thousand-people {fig=b1-15-thousand-people width=1 alt="Hai khung, mỗi khung có 1 000 dấu nhỏ. Bên trái là thị trấn: 2 vòng rỗng là người bệnh bị bỏ sót, 18 chấm đặc là người bệnh được tìm ra, 49 dấu chéo là báo động giả, còn lại là chấm nhạt. Bên dưới: 67 báo động, 18 đúng. Bên phải là phòng chờ: 30 vòng rỗng, 270 chấm đặc, 35 dấu chéo. Bên dưới: 305 báo động, 270 đúng."}
Cùng một xét nghiệm trên 1 000 người của một thị trấn và trên 1 000 người trong một phòng chờ. Mỗi chấm là một người. Hãy so các chấm sẫm (có bệnh, báo động) với các dấu chéo (khoẻ, báo động). Các con số là bịa ra.
:::

Khác biệt từ đâu mà có? Báo động giả sinh ra từ những người *khoẻ*. Trong thị trấn có nhiều người khoẻ, nên dù chỉ một phần nhỏ của họ cũng là một đám đông. Đám đông ấy che khuất số ít người có bệnh.

## Mệnh đề

Cũng điều ấy, cho bất cứ xét nghiệm nào và bất cứ nhóm người nào.

::: proposition prop:b1-15-true-among-positive (Bao nhiêu kết quả dương tính là đúng)
Trong một nhóm, tỉ lệ người có bệnh là $p$. Một xét nghiệm có độ nhạy $s$ và độ đặc hiệu $c$, như nhau với mọi người. Giả sử ít nhất một trong hai tích $s p$ và $(1 - c)(1 - p)$ lớn hơn 0. Khi đó tỉ lệ kết quả dương tính đúng là
$$
\frac{s p}{s p + (1 - c)(1 - p)} .
$$
:::

::: proof prop:b1-15-true-among-positive
Cho nhóm có $N$ người. Khi đó $N p$ người có bệnh và $N(1 - p)$ người khoẻ.

Trong số người bệnh, phần $s$ có kết quả dương tính. Đó là những báo động đúng, có $N s p$ cái.

Trong số người khoẻ, phần $c$ có kết quả âm tính, nên phần $1 - c$ có kết quả dương tính. Đó là những báo động giả, có $N (1 - c)(1 - p)$ cái.

Không còn ai khác dương tính. Vậy có $N s p + N(1 - c)(1 - p)$ kết quả dương tính. Theo giả thiết, số này lớn hơn 0, và ta được phép chia cho nó. Tỉ lệ báo động đúng là
$$
\frac{N s p}{N s p + N(1 - c)(1 - p)} = \frac{s p}{s p + (1 - c)(1 - p)} ,
$$
vì $N$ triệt tiêu.
:::

Con số này còn được gọi là [[predictive-value>|giá trị tiên đoán]] của một kết quả dương tính. Ai biết xác suất (Tập F4) sẽ nhận ra quy tắc Bayes trong đó.

*Nó không còn đúng khi nào.* Hãy bỏ mấy chữ "như nhau với mọi người", và công thức không còn đúng nữa. Một xét nghiệm dễ tìm ra bệnh hơn khi có nhiều vi sinh vật, nên $s$ ở người bệnh nặng lớn hơn ở người mới mắc. Khi đó một độ nhạy đo trong bệnh viện là quá đẹp đối với một thị trấn. Không chứng minh nào nói cho bạn biết $s$, $c$ và $p$ nào thuộc về người ngồi bên bàn. Điều đó phải đo.

Có ba điều đọc ra được từ công thức. Khi $p$ nhỏ, báo động giả thắng, dù xét nghiệm trông tốt đến đâu. Khi $c = 1$, không có báo động giả, và mọi kết quả dương tính đều đúng với bất cứ $p$ nào lớn hơn 0. Và với một bệnh hiếm, độ đặc hiệu tốt hơn giúp được nhiều hơn hẳn độ nhạy tốt hơn.

## Một cơn đau họng

Bây giờ đến những con số thật. Phần lớn các cơn đau họng là do virus, và ở đó không kháng sinh nào giúp được. Một số là do *Streptococcus pyogenes*. Một xét nghiệm nhanh tìm một mảnh thành của vi khuẩn này trên que lấy mẫu do bác sĩ hoặc y tá lấy.

::: example ex:b1-15-throat (Ai có vi khuẩn?)
Nhiều nghiên cứu gộp lại cho xét nghiệm này ở trẻ em $s = 0.856$ và $c = 0.954$ [@cohen2016]. Trong số trẻ đến bác sĩ vì đau họng, khoảng 37 trong mỗi 100 em mang vi khuẩn ấy [@shaikh2010].

*Kết quả dương tính.* Với $p = 0.37$:
$$
\frac{0.856 \times 0.37}{0.856 \times 0.37 + 0.046 \times 0.63} = \frac{0.3167}{0.3167 + 0.0290} = 0.92 .
$$
Trong 100 kết quả dương tính có khoảng 92 kết quả đúng.

*Kết quả âm tính.* Trong 1 000 trẻ, $1{,}000 \times 0.63 \times 0.954 = 601$ em không có vi khuẩn và có kết quả âm tính, và $370 \times 0.144 = 53$ em có vi khuẩn mà bị bỏ sót. Vậy 601 trong 654 kết quả âm tính là đúng, lại là 92 trên 100.

*Cũng xét nghiệm ấy với trẻ khoẻ.* Khoảng 12 trong mỗi 100 trẻ khoẻ mang vi khuẩn này mà không có bệnh gì. Với $p = 0.12$, tỉ lệ kết quả đúng là 0,72. Và ngay cả những kết quả đúng cũng chỉ nói "nó có ở đó". Chúng không nói "nó làm bạn bệnh".
:::

Mệnh đề đếm xem *thứ mà xét nghiệm tìm* có ở đó không. Một đứa trẻ có thể có một virus trong họng làm em đau, và những liên cầu khuẩn nằm yên ở đó. Khi ấy xét nghiệm dương tính và đúng, thế mà kháng sinh vẫn không làm hết đau họng. Vì vậy bác sĩ không xét nghiệm cho tất cả mọi người. Các câu hỏi và việc khám họng đi trước, và chúng nâng $p$ lên. Ở tiên đoán thứ ba, bạn đã có chính thị trấn của mục này. Câu trả lời là 27 trên 100.

Một xét nghiệm như thế cũng canh giữ các loại thuốc. Mỗi cơn đau họng hoá ra do virus là một đợt kháng sinh không ai phải uống, và bớt được một lần chọn lọc. Nếu một ngày nào đó bạn cầm trong tay một kết quả dương tính, hoặc một kết quả âm tính mà vẫn thấy mệt, thì bước tiếp theo vẫn như nhau: hãy hỏi bác sĩ.

::: check chk:b1-15-second-test
Trong thị trấn 1 000 người, 67 người có báo động được xét nghiệm lại bằng một xét nghiệm khác có cùng $s$ và $c$, với những sai sót độc lập với lần đầu. Tỉ lệ báo động đúng ở lần thứ hai là bao nhiêu? Hãy lấy $p$ từ vòng thứ nhất.
:::

::: check chk:b1-15-all-negative
Một chiếc hộp trong cửa hàng có một "xét nghiệm" lúc nào cũng âm tính. Người bán nói nó đúng với 98 trong 100 người của thị trấn. Có đúng không? Hãy cho biết $s$ và $c$ của nó.
:::
