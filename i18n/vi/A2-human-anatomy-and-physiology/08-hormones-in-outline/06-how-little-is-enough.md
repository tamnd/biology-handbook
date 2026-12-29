---
title: Ít đến đâu thì đủ
source: content/A2-human-anatomy-and-physiology/08-hormones-in-outline/06-how-little-is-enough.md
source_hash: "7cd16b29"
translator: agent:a2-ch08
reviewed_by: ""
---

Hãy đổ nước cao 2 mét vào một bể bơi dài 50 mét và rộng 25 mét. Bây giờ hoà insulin vào đó cho đến khi mỗi lít nước chứa nhiều như máu bạn trước bữa sáng. Bạn cần bao nhiêu? Phép tính cho \qty{0.73}{g}. Đó là chưa đến một phần năm viên đường, trong cả một bể bơi.

::: example ex:a2-08-pool (Insulin trong bể bơi)
Bể chứa $V = \qty{2.5e6}{L}$. Trong một nghiên cứu trên người lớn ở Rio de Janeiro, insulin lúc đói nằm giữa 15 và \qty{79}{pmol/L} ở phần lớn người khoẻ mạnh [@schrank2024]. Hãy lấy $c = \qty{50}{pmol/L}$. Một mol insulin nặng $M = \qty{5808}{g/mol}$. Vậy khối lượng là
$$ m = c\,V\,M = \qty{0.73}{g}. $$
:::

Những con số có chữ pico, một phần triệu của một phần triệu, không nói gì nhiều với con mắt. Vì vậy hãy đếm theo cách khác.

## Bao nhiêu cho mỗi tế bào?

Hãy chia insulin cho các tế bào. Dịch bên ngoài tế bào, khoảng \qty{18}{L} ở người nam tham chiếu, chứa hormone. Một phép đếm tế bào người từ hơn 1 500 nguồn cho 36 nghìn tỉ ở một người nam và 28 nghìn tỉ ở một người nữ [@hatton2023]. Nói bằng lời: lấy số mol trong một lít, đổi thành số phân tử, nhân với số lít, rồi chia cho số tế bào. Nói bằng kí hiệu

$$ n = \frac{c\,N_{\text{A}}\,V}{N}. $$

::: estimate est:a2-08-per-cell (Insulin cho mỗi tế bào trước bữa sáng)
Với người nam tham chiếu, hãy lấy $c = \qty{50}{pmol/L}$, hằng số $N_{\text{A}} = \const{N_A}$, $V = \qty{18.4}{L}$ và $N = \qty{3.6e13}{}$. Khi ấy
$$ n = \frac{c\,N_{\text{A}}\,V}{N} = 15. $$
Với người nữ tham chiếu, có \qty{13.4}{L} và 28 nghìn tỉ tế bào, cùng phép tính cho khoảng 14.
:::

Mười lăm phân tử cho mỗi tế bào! Đây là một số đoán ở phía cao, vì dịch trong các mô chứa ít insulin hơn huyết tương một chút. Toàn bộ insulin tự do của người nam nặng khoảng 5 phần triệu gam. Sau bữa ăn có nhiều gấp vài lần, và vẫn chỉ là khoảng vài trăm phân tử cho mỗi tế bào.

Cứ mỗi phân tử insulin, máu chứa khoảng 100 triệu phân tử glucose. @fig:a2-08-ladder đặt thêm nhiều thứ trong máu lên cùng một cái thang.

::: figure fig:a2-08-ladder {fig=a2-08-ladder width=1 alt="Một thang nồng độ nằm ngang, mỗi bước mười lần, từ 10 picomol mỗi lít ở bên trái đến 10 milimol mỗi lít ở bên phải. Các dấu từ trái sang phải: insulin trước bữa sáng ở 50 picomol, adrenaline lúc nghỉ ở 270 picomol, cortisol lúc nửa đêm ở 55 nanomol, cortisol buổi sáng ở 430 nanomol, glucose ở 4,8 milimol. Một đường bên dưới chạy từ insulin đến glucose với dòng chữ 100 triệu lần."}
Một số chất trong máu trên một thang mà mỗi bước gấp mười lần bước trước. Giữa insulin và glucose có tám bước, tức 100 triệu lần. Các giá trị là những giá trị trong bài.
:::

## Vì sao ít như vậy mà làm được nhiều như vậy

Bốn sự kiện trong cuốn sách này gộp lại thành câu trả lời.

1. *Thụ thể giữ rất chặt.* Một nửa số thụ thể insulin của một tế bào gan chuột cống được lấp ở khoảng \qty{7}{nmol/L} [@frank1981]. Với hầu hết các chất trong máu, chừng ấy chẳng là gì. Thụ thể nhặt insulin ra từ một đám đông mà trong đó mỗi phân tử insulin đứng giữa 100 triệu phân tử glucose.
2. *Tế bào làm tín hiệu lớn lên.* Một thụ thể được lấp bật nhiều phân tử ở bên trong, và mỗi phân tử ấy lại bật thêm nhiều phân tử nữa. Đó là [[signal-amplification|khuếch đại tín hiệu]], và Tập C1 có phép đếm cho adrenaline.
3. *Một phần số thụ thể là đủ.* Bạn sẽ thấy bằng chứng ở bên dưới.
4. *Hormone không tự làm việc gì.* Insulin không chở đường. Nó bật những chất mang đã có sẵn. Bàn tay mở cửa đập không cần nặng bằng khối nước.

Sự kiện thứ ba đến từ các tế bào gan chuột cống trong đĩa nuôi. Câu trả lời đầy đủ của chúng với insulin đã có khi khoảng 35 phần trăm số thụ thể được lấp. Một nửa câu trả lời cần \qty{0.52}{nmol/L}, còn một nửa sự gắn cần \qty{6.9}{nmol/L} [@frank1981]. @ex:a2-08-spare tính xem có bao nhiêu thụ thể được lấp ở một nửa câu trả lời.

::: example ex:a2-08-spare (Bảy trong một trăm)
Khi một chất gắn vào một loại vị trí, phần được lấp là $s = c/(c + K_\mathrm{d})$, trong đó $K_\mathrm{d}$ là nồng độ mà ở đó một nửa được lấp. Tập F5 rút ra quy tắc này. Với $c = \qty{0.52}{nmol/L}$ và $K_\mathrm{d} = \qty{6.9}{nmol/L}$
$$ s = \frac{c}{c + K_\mathrm{d}} = 0.070. $$
:::

Bảy thụ thể trong một trăm, và tế bào đã cho một nửa câu trả lời. Những thụ thể còn lại được gọi là *thụ thể dự trữ*. Cái tên dễ gây hiểu lầm, vì chúng không nằm trong kho. Khi có nhiều thụ thể hơn trên tế bào, một số lượng cho trước sẽ được lấp ở nồng độ thấp hơn. Vì thế số đông làm cho tế bào nhạy với một lượng ít.

## Một lời nhắn cũng phải kết thúc

Hormone được loại bỏ càng nhanh thì máu càng sớm sẵn sàng cho lời nhắn tiếp theo. Gan, thận và những tế bào gắn insulin lấy nó đi. Thời gian bán huỷ của nó ở người khoẻ mạnh là khoảng 8 phút, và của glucagon là khoảng 5 phút [@dreyer1986; @alford1976].

::: example ex:a2-08-half-hour (Insulin sau nửa giờ)
Hãy cho một tế bào beta dừng lại. Với thời gian bán huỷ $t_{1/2} = \qty{8.2}{min}$, sau $t = \qty{30}{min}$ phần còn lại là
$$ s = 2^{-t/t_{1/2}} = 0.079. $$
:::

Sau nửa giờ còn lại tám phần trong một trăm. @cmp:a2-08-half-lives cho biết các hormone khác của chương này. Thứ tự của các thời gian bán huỷ cũng là thứ tự của các công việc: vài phút cho một cú giật mình và một bữa ăn, vài giờ cho một ngày, một tuần cho nhịp của cả cơ thể.

::: compare cmp:a2-08-half-lives (Thời gian bán huỷ trong máu người)
| | Thời gian bán huỷ | Còn lại sau một giờ |
| --- | --- | --- |
| adrenaline | dưới 5 phút | hầu như không còn gì |
| glucagon | khoảng 5 phút | hầu như không còn gì |
| insulin | khoảng 8 phút | dưới 1 phần trong 100 |
| TSH | khoảng 1 giờ | một nửa |
| cortisol | 90 đến 130 phút | khoảng hai phần ba |
| T3 | khoảng 1 ngày | gần như tất cả |
| T4 | khoảng 1 tuần | gần như tất cả |
:::

Nếu việc loại bỏ bị hỏng thì sao? Thụ thể của insulin cũng là một phần của lối ra, vì tế bào đưa hormone vào trong cùng với nó. Ở ba anh chị em có thụ thể bị thay đổi, insulin có thời gian bán huỷ 33,5 phút [@dreyer1986].

## Làm sao đếm được thứ không nhìn thấy?

Trong nhiều thập niên, người ta nói về insulin trong máu mà hầu như không đo được nó. Một nhà hoá học cân đường không thể cân thêm một phần trăm triệu nằm bên cạnh. Lối ra đến từ các kháng thể, những protein mà cơ thể dùng để giữ chặt các chất lạ.

::: evidence ev:a2-08-antibody-count (Người bị đái tháo đường có luôn thiếu insulin không?)
*Câu hỏi.* Khoảng năm 1950, nhiều người nghĩ rằng ai bị đái tháo đường cũng có quá ít insulin. Điều đó có đúng ở những người mắc bệnh khi đã lớn không?

*Phương pháp.* Rosalyn Yalow và Solomon Berson lấy kháng thể chống insulin từ chuột lang. Họ trộn một ít kháng thể với insulin phóng xạ, rồi thêm huyết tương của một người. Insulin của người ấy chiếm chỗ của insulin phóng xạ trên kháng thể. Nó càng nhiều thì càng nhiều phóng xạ ở dạng tự do [@yalow1960].

*Đối chứng.* Những lượng insulin đã biết cho một đường cong để so sánh. Những người không bị đái tháo đường uống cùng lượng đường ấy.

*Kết quả.* Trước khi uống đường, hai nhóm có insulin gần như nhau: trung bình 21 đơn vị ở người không bị đái tháo đường và 27 ở người bị. Nửa giờ sau \qty{100}{g} glucose, con số là 143 ở người không bị và 97 ở người bị. Sau hai giờ bức tranh đã đảo ngược: 106 ở người không bị, và 243 ở người bị.

*Loại trừ.* Rằng không có insulin trong dạng đái tháo đường này. Có nhiều insulin, dù muộn, mà đường vẫn cao. Điều này gợi ý rằng các tế bào trả lời yếu.

*Còn bỏ ngỏ.* Kháng thể nhận ra hình dạng của insulin chứ không nhận ra tác dụng của nó. Và một giá trị ở một thời điểm duy nhất đã kể sai câu chuyện.
:::

Đơn vị trong kết quả này là một phần triệu của một đơn vị insulin trong một mililít, như các tác giả đã viết. Phương pháp ấy gọi là *xét nghiệm miễn dịch phóng xạ*, và nhờ nó hết hormone này đến hormone khác trở nên đếm được. Yalow nhận giải Nobel cho phương pháp này năm 1977. Berson đã mất năm 1972.

Bây giờ bạn có thể trả lời câu hỏi in đậm của trang đầu. Máu đưa vài giọt ấy đến từng tế bào. Các thụ thể ở đó gắn được dù chỉ có một vết nhỏ, và mỗi thụ thể khởi động một chuỗi lớn dần lên. Và những bộ máy chuyển đường đã có sẵn trong các tế bào. Các tế bào của Leonard Thompson đã sẵn sàng. Chỉ thiếu lời nhắn.

::: check chk:a2-08-after-the-meal
Sau bữa ăn, insulin tăng từ 50 lên \qty{400}{pmol/L}. Có bao nhiêu phân tử cho mỗi tế bào của người nam tham chiếu? Đừng bắt đầu phép tính lại từ đầu.
:::

::: check chk:a2-08-half-the-receptors
Một tế bào gan mất một nửa số thụ thể insulin. Câu trả lời cao nhất có thể của nó gần như không đổi. Vậy điều gì thay đổi? Hãy dùng từ *dự trữ*.
:::

::: check chk:a2-08-shape-or-action
Một insulin bị thay đổi khớp với kháng thể của Yalow và Berson và không khớp với thụ thể. Xét nghiệm cho thấy gì, và người ấy cảm thấy gì?
:::
