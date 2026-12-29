---
title: Một đường thẳng của những mẫu đã biết
source: content/F7-laboratory-methods/01-from-sample-to-number/06-a-line-of-known-samples.md
source_hash: "9a5c0205"
translator: agent:f7-ch01
reviewed_by: ""
---

Một cái cân nhà bếp đã mòn hết số thì vô dụng. Nhưng hãy đặt lên đó một gói đường 500 gam, vạch một dấu ở chỗ kim đứng, rồi làm như thế với một gói 1 000 gam. Bây giờ một túi táo chưa biết nặng bao nhiêu có thể được đọc ra ở giữa các dấu.

## Năm làn với lượng đã biết

Hãy làm y như thế với vạch xám. Vào năm làn ta cho protein X tinh khiết mà ta biết lượng. Đây là cái mà một tấm blot đặt ra cho thấy.

| Lượng đã biết (ng) | 10 | 20 | 40 | 60 | 80 |
| --- | --- | --- | --- | --- | --- |
| Vạch | 52 | 107 | 201 | 309 | 401 |

Hãy đặt các lượng lên trục ngang và các vạch lên trục đứng. Các điểm nằm gần một đường thẳng. Chương 14 của Tập F4 đã kể cách tìm đường tốt nhất bằng [[least-squares|bình phương tối thiểu]]. Ở đây nó là
$$ \text{vạch} = 4.26 + 4.99 \times \text{lượng}. $$

Độ dốc nói rằng mỗi nanôgam mang thêm khoảng 5 đơn vị vạch. Đường thẳng cắt trục đứng ở 4,26, gần với cái mà một làn trống cho ra.

::: definition def:f7-01-calibration-line (Đường chuẩn) {lean="none: the name of a tool of measurement"}
**Đường chuẩn** là đường thẳng, hay đường cong, nối tín hiệu của một phương pháp với lượng của một chất. Người ta tìm nó bằng những mẫu có lượng đã biết đi qua cùng các bước như các mẫu chưa biết.
:::

Sức nặng nằm ở phần cuối của câu: *cùng các bước*, trên cùng một bản gel, trong cùng một ngày. Protein tinh khiết trong nước sạch có thể cho một vạch đậm hơn cùng lượng ấy trong dịch chiết nấm men, nơi một đám đông protein khác nằm chung làn. Vì vậy người cẩn thận thêm các lượng đã biết vào một dịch chiết của nấm men không có gene *HSP104*.

## Đọc một mẫu chưa biết từ đường chuẩn

Bây giờ hãy dùng đường ấy theo chiều ngược lại. Đi từ vạch ở bên trái ngang sang đường thẳng, rồi đi xuống. @fig:f7-01-calibration-line (a) cho thấy điều này với mẻ cấy mát thứ nhất và mẻ cấy ấm thứ nhất.

::: figure fig:f7-01-calibration-line {fig=f7-01-calibration-line width=1 alt="Hình a: đơn vị vạch theo nanôgam protein X, với năm mẫu đã biết trên một đường thẳng đi lên. Các đường đứt đi từ vạch 100 đến đường thẳng rồi xuống 19 nanôgam, và từ 297 xuống 59 nanôgam. Một thanh dày ở mỗi chân cho thấy khoảng chừng 3 nanôgam về mỗi bên. Hình b: mười mẫu trắng giữa 1 và 7 đơn vị vạch, một đường đứt ở 7,0 là giới hạn của mẫu trắng, và một đường liền ở 10,0 là giới hạn phát hiện."}
(a) Năm mẫu đã biết, đường thẳng của chúng, và hai vạch chưa biết được đọc ngược từ đó. Các thanh dày trên trục dưới là các khoảng tin cậy 95 phần trăm. (b) Mười mẫu trắng, giới hạn của mẫu trắng (đứt) và giới hạn phát hiện (liền). Ví dụ với số đặt ra.
:::

::: example ex:f7-01-read-back (Hai vạch trở thành nanôgam)
*Ví dụ với số đặt ra.* Mẻ cấy mát thứ nhất có vạch 100. Hãy trừ đi cái mà làn trống cho ra, rồi chia cho độ dốc:
$$ (100 - 4.26)/4.99 = 19.2 $$
nanôgam. Mẻ cấy ấm thứ nhất có vạch 297:
$$ (297 - 4.26)/4.99 = 58.7. $$

*So sánh.* Tỉ số của các vạch là $297/100 = 2.97$. Tỉ số của các lượng là $58.7/19.2 = 3.06$. Phần xám của làn trống không còn nằm trong đó nữa. Với một vạch chỉ có 20, điều này sẽ đổi rất nhiều.
:::

## Con số có một khoảng

Năm điểm không nằm đúng trên đường thẳng. Chúng trượt khỏi nó từ 2 đến 5 đơn vị vạch, và độ lệch chuẩn của các khoảng trượt này là $s = 4.3$. Một vạch chưa biết cũng sẽ trượt khỏi đường. Vậy cái lượng mà bạn đọc ngược ra là một khoảng.

Khoảng ấy rộng bao nhiêu? Trượt 4,3 đơn vị vạch, với độ dốc 5 đơn vị cho một nanôgam, là $4.3/4.99 = 0.86$ nanôgam. Đó là khoảng một độ lệch chuẩn của một giá trị đọc ngược. Năm điểm là ít, và đường thẳng đã dùng hết hai điểm trong đó, nên thừa số cho một [[confidence-interval|khoảng tin cậy]] 95 phần trăm không phải là 2 mà là 3,18. Như vậy là $3.18 \times 0.86 = 2.7$ nanôgam về mỗi bên. Công thức đầy đủ còn tính đến việc bản thân đường thẳng cũng hơi bất định [@harvey2021]. Nó cho 3,2 và 3,1 nanôgam với hai vạch của chúng ta.

Vậy câu trả lời là: 19 nanôgam, từ 16 đến 22, và 59 nanôgam, từ 56 đến 62.

Đọc mẫu chưa biết nhiều lần hơn và thêm mẫu đã biết thì khoảng ngắn lại. Hãy chọn các mẫu đã biết sao cho mẫu chưa biết rơi vào giữa chúng, nơi một đường thẳng chắc chắn nhất.

## Bạn thấy được ít đến mức nào?

Hãy nạp một làn hoàn toàn không có protein X. Máy ảnh có nói số không chăng? Không. Nó đếm thớ sần của tấm màng và nhiễu của con chip trong máy. Mười mẫu trắng như thế, cũng là số đặt ra, cho 3, 6, 2, 5, 4, 7, 3, 5, 1 và 4. Trung bình là 4,0 và độ lệch chuẩn là 1,83.

Vậy một vạch 6 có thể là một chút protein, hoặc chẳng là gì cả. Bạn cần một giới hạn làm cho cả hai kiểu nhầm lẫn đều hiếm.

Thứ nhất, *cái không có phải hiếm khi trông như có.* Hãy đi từ trung bình của các mẫu trắng lên thêm 1,645 độ lệch chuẩn. Nếu các mẫu trắng tản ra theo đường cong hình chuông thì chỉ 5 trong 100 nằm trên mức này. Đó là giới hạn của mẫu trắng [@armbrusterpry2008].

Thứ hai, *cái có phải hiếm khi trông như không.* Hãy lấy một mẫu có tín hiệu thật nằm đúng ở giới hạn của mẫu trắng. Một nửa số lần đọc nó rơi xuống dưới, và bạn sẽ bỏ sót nó một nửa số lần. Vậy tín hiệu thật phải nằm cao hơn thêm 1,645 độ lệch chuẩn nữa. Khi ấy chỉ 5 trong 100 lần đọc nó rơi xuống dưới giới hạn thứ nhất.

::: definition def:f7-01-limit-of-detection (Giới hạn phát hiện) {lean="none: a rule of measurement with chosen chances of error"}
**Giới hạn phát hiện** của một phương pháp là lượng nhỏ nhất mà tín hiệu của nó phân biệt được với tín hiệu của một mẫu trắng, với một xác suất nhầm nhỏ và được nói rõ theo cả hai chiều.
:::

::: example ex:f7-01-limit-from-blanks (Giới hạn từ mười mẫu trắng)
*Ví dụ với số đặt ra.* Các mẫu trắng có trung bình 4,0 và độ lệch chuẩn 1,83. Hãy coi một mẫu yếu cũng tản như một mẫu trắng.

Giới hạn của mẫu trắng: $4.0 + 1.645 \times 1.83 = 7.0$ đơn vị vạch.

Giới hạn phát hiện: $7.0 + 1.645 \times 1.83 = 10.0$ đơn vị vạch.

Đường chuẩn đổi nó thành một lượng: $(10.0 - 4.26)/4.99 = 1.15$ nanôgam.

*Nên viết gì.* Với một làn có vạch 6 bạn không viết "0". Bạn viết "không phát hiện, giới hạn khoảng 1,2 ng". Khi ấy người đọc sau biết rằng có thể đã có 1 ng ở đó.
:::

Một quy tắc phổ biến khác là lấy trung bình của các mẫu trắng cộng ba độ lệch chuẩn, ở đây là $4.0 + 3 \times 1.83 = 9.5$. Vậy hãy hỏi quy tắc nào đã được dùng, và với bao nhiêu mẫu trắng. Mười là ít: một bản hướng dẫn cho các phòng xét nghiệm lâm sàng đòi khoảng 60 khi lập một giới hạn [@armbrusterpry2008].

## Ra ngoài các mẫu đã biết là bạn đang đoán

Một mẻ cấy thứ ba cho vạch 560. Đường thẳng nói $(560 - 4.26)/4.99 = 111$ nanôgam. Bạn có viết con số ấy xuống không?

Mẫu đã biết cao nhất có 80 nanôgam. Đến đó thì bạn đã thử đường thẳng rồi. Xa hơn nữa bạn cầm một cái thước không có vạch chia. Tập F4 gọi điều này là [[extrapolation|ngoại suy]]. @fig:f7-01-outside-the-line cho thấy điều gì có thể đang chờ. Một tín hiệu có thể cạn phẩm nhuộm, hoặc cạn độ sáng tối trong ảnh. Khi ấy protein gấp đôi chỉ cho thêm một chút xám.

::: figure fig:f7-01-outside-the-line {fig=f7-01-outside-the-line width=1 alt="Đơn vị vạch theo nanôgam protein X. Một vùng tô màu từ 10 đến 80 nanôgam chứa các mẫu đã biết trên một đường thẳng, và ngoài vùng ấy đường đi tiếp thành đứt nét đến 1 000 đơn vị. Tín hiệu thật cong xuống dưới: khoảng 520 ở 120 nanôgam, 560 ở 160 và 575 ở 200. Một vạch 560 được đọc thành 111 nanôgam theo đứt nét, còn thật ra ở đó có 160."}
Vì sao một giá trị nằm ngoài các mẫu đã biết chỉ là phỏng đoán. Trong vùng tô màu, đường thẳng đã được thử. Ra ngoài vùng ấy vạch no dần và tín hiệu bẹt đi. Nét đứt không biết điều đó, và nó đọc ra 111 nanôgam ở chỗ có 160. Ví dụ với số đặt ra.
:::

Chuyện rắc rối này có hiếm không? Trong một phép thử, độ xám chỉ đi theo lượng đến khoảng một micrôgam dịch chiết hoặc ít hơn. Và trong hơn một trăm bài báo từ 2005 đến 2017, chỉ một bài cho thấy đã làm phép thử như thế [@butler2019]. Chia cho một đối chứng nạp mẫu không cứu được tỉ số, vì đối chứng thường là vạch đậm nhất trên màng và no trước tiên.

Đầu thấp cũng không an toàn hơn.

::: evidence ev:f7-01-line-too-high (Chuyện gì xảy ra với các protein hiếm khi mọi mẫu đã biết đều dồi dào?)
*Câu hỏi.* Năm 2011 một nhóm đưa ra số phân tử trong một tế bào chuột cho hàng nghìn protein cùng lúc, bằng [[mass-spectrometry|khối phổ]] [@schwanhausser2011]. Thang đo có đúng không?

*Phương pháp.* Thang đo đến từ 20 protein đã được thêm vào với lượng biết trước. Một nhóm khác so các câu trả lời với 61 phép đo riêng lẻ đã công bố [@li2014abundance].

*Đối chứng.* 61 phép đo riêng lẻ không dùng chung đường thẳng của 20 protein kia.

*Kết quả.* Cả 20 protein đã biết đều dồi dào, với hơn 800 000 phân tử trong một tế bào. Đó là 11 phần trăm trên cùng. Với phần còn lại, đường thẳng đã được kéo dài ra. Tính trung bình, 61 phép đo riêng lẻ cao hơn các câu trả lời đầu tiên khoảng 16 lần, và chỗ chênh lớn nhất ở các protein hiếm nhất.

*Loại trừ.* Rằng một đường khớp tốt với 20 mẫu đã biết của nó thì cũng phải đúng với những lượng thấp hơn chúng rất nhiều.

*Còn bỏ ngỏ.* Các con số thật lớn bao nhiêu. Nhóm thứ nhất đã sửa thang đo của mình năm 2013, và protein nằm ở giữa tăng từ 16 000 lên 50 000 phân tử trong một tế bào [@schwanhausser2013]. Nhóm thứ hai ra 170 000 và gọi các con số của chính mình là tạm thời.
:::

Không ai trong câu chuyện này cẩu thả. Sự khớp chỉ nói thay cho quãng nằm giữa mẫu đã biết đầu tiên và mẫu cuối cùng.

Bạn làm gì với một vạch 560? Hãy lấy một phần năm của mẫu rồi chạy lại. Vạch rơi vào vùng tô màu, và bạn nhân với năm. Một phép [[dilution|pha loãng]] như thế đưa cái chưa biết đến với cái thước.

::: check chk:f7-01-read-two-more
Hãy dùng đường chuẩn của mục này. (a) Mẻ cấy mát thứ hai có vạch 84. Đó là bao nhiêu nanôgam? (b) Một làn cho vạch 8. Bạn viết gì? (c) Một làn cho vạch 640. Bạn làm gì?
:::
