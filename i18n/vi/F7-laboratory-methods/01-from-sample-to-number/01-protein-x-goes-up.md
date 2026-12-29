---
title: Protein X tăng lên
source: content/F7-laboratory-methods/01-from-sample-to-number/01-protein-x-goes-up.md
source_hash: "a8328ca0"
translator: agent:f7-ch01
reviewed_by: ""
---

Hai chấm, hai thanh, một câu. Trước khi hỏi câu ấy có đúng không, hãy tìm xem bức hình nói gì.

## Một chấm là gì

Hãy bắt đầu từ trục bên trái. Nó không viết "protein X". Nó viết "X chia cho Pgk1, trung bình ở 25 °C đặt bằng 1". Vậy độ cao không phải là một lượng. Nó là sự so sánh hai vạch với nhau, rồi lại so sánh với các tế bào mát.

Bây giờ đến dòng chữ nhỏ dưới đồ thị: "Các chấm là trung bình của ba mẻ cấy. Các thanh là độ lệch chuẩn." Một *mẻ cấy* là một bình nấm men đã lớn lên riêng một mình. Vậy mỗi chấm thay cho ba bình, và thanh của nó cho biết ba bình cách nhau bao xa. [[standard-deviation|Độ lệch chuẩn]] là chủ đề của Chương 7 Tập F4.

Không có dòng chữ nhỏ ấy thì bức hình nói được ít hơn nhiều. Một thanh có thể là độ lệch chuẩn, là [[standard-error|sai số chuẩn]] hay là [[confidence-interval|khoảng tin cậy]], và với cùng một dữ liệu thì ba thứ ấy có ba độ dài khác nhau.

## Mười hai con số sau hai chấm

Sau đồ thị là một cái bảng. Các con số trong bảng là số đặt ra, và chúng ta sẽ dùng chúng trong cả tập.

| Mẻ cấy | Vạch của X | Vạch của Pgk1 |
| --- | --- | --- |
| 25 °C, thứ nhất | 100 | 100 |
| 25 °C, thứ hai | 84 | 105 |
| 25 °C, thứ ba | 114 | 95 |
| 37 °C, thứ nhất | 297 | 110 |
| 37 °C, thứ hai | 289 | 85 |
| 37 °C, thứ ba | 319 | 110 |

Mỗi con số là độ đậm của một vạch xám, cộng lại trên cả diện tích của nó. Chúng ta nói "đơn vị vạch", nghĩa là: theo cách đếm của chương trình đọc ảnh.

Vì sao có thêm một protein thứ hai? Pgk1 là một [[loading-control>|đối chứng nạp mẫu]]. Nó là một enzyme mà nấm men có rất nhiều, ở 25 °C cũng như ở 37 °C. Nếu một làn nhận nhiều dịch hơn làn bên cạnh thì cả hai vạch của nó đều đậm lên. Khi ấy *tỉ số* của hai vạch vẫn như cũ. Pgk1 có xứng với vai này không là một câu hỏi riêng, và Chương 2, Đối chứng, sẽ hỏi câu ấy.

::: example ex:f7-01-dots-from-bands (Từ mười hai vạch đến hai chấm)
*Ví dụ với số đặt ra.* Hãy chia mỗi vạch của X cho vạch của Pgk1 trong cùng làn. Ở 25 °C bạn được
$$ 100/100 = 1.00, \quad 84/105 = 0.80, \quad 114/95 = 1.20. $$
Ở 37 °C bạn được
$$ 297/110 = 2.70, \quad 289/85 = 3.40, \quad 319/110 = 2.90. $$
Các trung bình là $(1.00 + 0.80 + 1.20)/3 = 1.00$ và $(2.70 + 3.40 + 2.90)/3 = 3.00$. Đó là hai chấm. Các độ lệch chuẩn là 0,20 và 0,36, và đó là hai thanh.

*Điều đồ thị đã giấu.* Mẻ cấy thứ hai ở 37 °C có vạch X yếu nhất trong nhóm của nó, 289, vậy mà lại có tỉ số cao nhất. Làn của nó có vạch Pgk1 yếu nhất. Bạn chỉ thấy điều này trong bảng, hoặc khi cả sáu giá trị được vẽ thành điểm.
:::

## Protein X là ai?

Protein X có tên thật: Hsp104 của nấm men bánh mì, *Saccharomyces cerevisiae*. Nó là một chuỗi 908 gốc với khối lượng 102 000 [@uniprothsp104yeast]. Gene được viết là *HSP104*, và "Hsp" viết tắt cho heat shock protein, protein sốc nhiệt. Khi nhiệt làm các protein khác vón lại, Hsp104 kéo từng chuỗi ra khỏi cục vón để chúng gấp lại được. Tế bào làm ra nhiều Hsp104 hơn khi trời ấm lên [@uniprothsp104yeast].

Tế bào được lợi gì từ nó? Yolanda Sanchez và Susan Lindquist đã thử điều này vào năm 1990.

::: evidence ev:f7-01-hsp104-tolerance (Hsp104 có giúp nấm men chịu nóng không?)
*Câu hỏi.* Nấm men đã ở chỗ ấm một thời gian thì sau đó chịu được một cái nóng mà bình thường sẽ giết chết nó. Để làm được thế nó có cần Hsp104 không?

*Phương pháp.* Gene *HSP104* được lấy ra khỏi nấm men. Tế bào đột biến và tế bào thường được đặt vào chỗ rất nóng, một lần đặt vào ngay và một lần sau một thời gian ấm vừa [@sanchezlindquist1990].

*Đối chứng.* Tế bào thường cũng đi qua cái nóng ấy. Trong một phép thử nữa, gene bình thường được đưa trở lại vào thể đột biến.

*Kết quả.* Hai loại lớn nhanh như nhau. Khi nóng đột ngột chúng cũng chết nhanh như nhau. Sau thời gian ấm vừa thì tế bào thường đã có được sức chịu nóng, còn thể đột biến thì không. Khi gene được đưa trở lại, nó lại có được sức chịu ấy.

*Loại trừ.* Rằng thể đột biến vốn yếu ớt nói chung, hay rằng một hư hại nào khác trong DNA của nó mới là nguyên nhân.

*Còn bỏ ngỏ.* Phép thử nói rằng Hsp104 là cần thiết, chứ không nói một tế bào làm ra bao nhiêu. Muốn biết điều đó, ai đó phải đo một lượng.
:::

Vậy đồ thị hỏi đúng cái điều mà phép thử này bỏ ngỏ: protein ấy nhiều lên bao nhiêu?

## Lời khẳng định và phép đo

Tiêu đề của đồ thị nói "protein X tăng". Phép đo nói "một vạch xám đậm lên". Giữa hai câu ấy là một chuỗi bước dài, và mỗi bước là một câu phải đúng. Vậy hãy viết hai bên cạnh nhau.

::: compare cmp:f7-01-claim-and-measurement (Cái được khẳng định và cái đã đo)
| | Lời khẳng định | Phép đo |
| --- | --- | --- |
| Của cái gì | tế bào nấm men sống | các vạch xám trên một tấm màng |
| Cái gì | lượng Hsp104 trong một tế bào | độ đậm của một vạch, chia cho độ đậm của một vạch khác |
| Bao nhiêu | nấm men loại này, nói chung | ba mẻ cấy ở mỗi nhiệt độ |
:::

Một phép đo khác với lời khẳng định thì không có gì sai. Gần như phép đo nào cũng vậy. Nhưng phải có người đã thử cái bước đi từ bên này sang bên kia.

Vậy với mỗi đồ thị trong sách này hãy hỏi bốn câu. *Cái gì đã được đo? Điều gì phải đúng để lời khẳng định theo sau được? Nó có thể sai ở đâu? Tôi sẽ đòi xem cái gì?*

::: check chk:f7-01-read-the-bar
Cùng ba tỉ số ở 25 °C có thể được vẽ với một thanh 0,20 hoặc với một thanh 0,12. Cả hai đều đúng. Hai thanh ấy là gì, và dòng chữ nhỏ phải nói gì?
:::
