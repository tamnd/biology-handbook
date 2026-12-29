---
title: Vì sao những mẫu cuối cùng dừng quá sớm
source: content/E4-the-history-of-life/14-the-day-of-the-asteroid/06-why-the-last-finds-stop-too-early.md
source_hash: "f98cea12"
translator: agent:e4-ch14
reviewed_by: ""
---

Những ngọn đồi quanh Hell Creek ở Montana xám và trọc, bị mưa cắt thành khe. Cao trên sườn đồi có một đường mảnh sẫm màu. Dưới đường ấy là xương của *Triceratops* và *Tyrannosaurus*. Nhiều năm liền, người ta leo từ chỗ có xương lên tới đường sẫm và thấy cùng một điều: gần tới đỉnh thì hết xương. Hai ba mét đá dưới đường ấy không có gì.

William Clemens đã sưu tập ở đó nhiều mùa, và khoảng trống này là một lí lẽ tốt để chống lại tiểu hành tinh. Nếu khủng long đã hết trước khi đường sẫm hình thành, không tiểu hành tinh nào giết được chúng.

Luis Alvarez nhìn cũng những con số ấy bằng con mắt khác. Đi từ dưới lên, 17 bộ xương cao nhất cách nhau khoảng một mét. Vậy nên chờ bộ cuối cùng nằm gần đường ấy đến đâu? Không phải ngay trên đường, ông nói, mà thấp hơn chừng một mét. Bộ cao nhất của Clemens nằm dưới lớp iridium hai mét [@alvarez1987].

Ai đúng? Bạn tìm ra được, chỉ với một cái bát và mấy mẩu giấy.

## Khoảng trống nhất định phải có

Hãy nghĩ đến một vách đá 12 mét, và một loài vật sống suốt thời gian của vách cho tới tận mép trên. Các mẫu của nó nằm ở những mức ngẫu nhiên. Ta nhắm mắt ném chúng vào vách. Mẫu cao nhất cách mép trên bao xa?

Với một mẫu thì dễ: nó nằm ở bất cứ đâu, vậy trung bình là ở giữa, cách mép 6 mét. Với hai mẫu, vách chia thành ba đoạn: dưới mẫu thấp, giữa hai mẫu, và trên mẫu cao. Có đoạn nào có lí do để trung bình dài hơn các đoạn kia không? Không. Vậy mỗi đoạn được 4 mét.

| Số mẫu trong 12 mét | Số đoạn của vách | Chiều dài trung bình của đoạn trên cùng |
| --- | --- | --- |
| 1 | 2 | 6 m |
| 2 | 3 | 4 m |
| 3 | 4 | 3 m |
| 5 | 6 | câu trả lời của bạn |
| 11 | 12 | câu trả lời của bạn |

Hai dòng cuối là 2 mét và 1 mét. Bây giờ hãy viết $n$ cho số mẫu và $L$ cho chiều dài của vách.

::: proposition prop:e4-14-mean-gap (Khoảng trống trung bình trên mẫu cuối cùng)
Đặt $n$ điểm một cách ngẫu nhiên đều và độc lập trên một đoạn có chiều dài $L$. Khoảng cách trung bình từ điểm cuối cùng đến đầu mút là
$$ \frac{L}{n+1}. $$
Ở đây $n$ ít nhất bằng 1 và $L$ lớn hơn 0.
:::

::: proof
Hãy lấy một đường tròn có chu vi $L$. Đặt lên đó $n+1$ điểm, ngẫu nhiên đều và độc lập. Chúng cắt đường tròn thành $n+1$ cung. Không có gì phân biệt cung này với cung kia, nên mọi cung có cùng chiều dài trung bình. Cộng lại, chúng luôn là cả đường tròn, $L$. Vậy chiều dài trung bình của mỗi cung là $L/(n+1)$.

Bây giờ hãy cắt đường tròn ở điểm thứ nhất rồi duỗi nó ra. Bạn được một đoạn thẳng có chiều dài $L$. $n$ điểm còn lại nằm trên đó, ngẫu nhiên đều và độc lập, vì vị trí của điểm thứ nhất không nói gì về vị trí của chúng (@fig:e4-14-gap). Cung kết thúc ở chỗ cắt đã trở thành đoạn từ điểm cuối cùng đến đầu mút. Chiều dài trung bình của nó vẫn là $L/(n+1)$.
:::

::: figure fig:e4-14-gap {fig=e4-14-gap width=1 alt="Hai ô. Ô a: một đường tròn có sáu điểm, một điểm rỗng ghi cắt ở đây. Cung ngay trước nó được vẽ đậm. Ô b: một đường ngang có năm điểm đặc. Đoạn đậm bây giờ đi từ điểm cuối cùng đến đầu bên phải và ghi khoảng trống. Bên dưới ghi: năm mẫu, sáu đoạn."}
Bước chính của phép chứng minh với năm mẫu. Điểm rỗng trên đường tròn là chỗ ta cắt. Trên đường thẳng nó đã trở thành hai đầu mút. Cung đậm và đoạn đậm là một.
:::

Mệnh đề đúng cho những mẫu nằm ngẫu nhiên đều. Đá thì không dễ tính như thế: lòng sông giữ xương, còn một lớp đất có thể làm xương tan đi. Vì vậy hãy dùng con số này như một phỏng đoán ban đầu.

::: example ex:e4-14-hell-creek-gap (Mười bảy mẫu và một khoảng trống hai mét)
Giả sử 17 mẫu nằm ngẫu nhiên đều trong 18 mét ở dưới đường sẫm. Khoảng trống trung bình là $18 / (17+1) = 1$ mét. Vậy một khoảng trống 2 mét có lạ không? Mẫu cao nhất nằm dưới đường ít nhất 2 mét chỉ khi cả 17 mẫu đều ở trong 16 mét phía dưới. Xác suất là
$$ \left( \frac{16}{18} \right)^{17} = 0.135. $$
Tức là cứ khoảng bảy vách thì một vách như thế. Đó không phải là bằng chứng rằng khủng long đã hết.
:::

Vậy khoảng trống ở Montana không phải là lí lẽ chống tiểu hành tinh, cũng không phải lí lẽ cho nó. Đó là điều bạn gặp khi xương lớn thì hiếm.

## Nhiều loài, một đường

Bây giờ hãy lấy nhiều loài cùng lúc. Có loài phổ biến và để lại bốn mươi mẫu trong vách, có loài chỉ để lại một. Trong @fig:e4-14-last-finds, tất cả đều sống đến cùng một ngày.

::: figure fig:e4-14-last-finds {fig=e4-14-last-finds width=1 alt="Mười cột chấm, mỗi cột cho một loài bịa ra, trong một vách 20 mét. Một đường ở trên cùng là ngày tất cả kết thúc. Loài thứ nhất có 40 mẫu và mẫu cao nhất nằm dưới đường 0,2 mét. Ba loài cuối có 4, 3 và 1 mẫu, và mẫu cao nhất của chúng nằm dưới đường 6,2, 9,1 và 12,4 mét. Các chấm cao nhất nhìn chung giống một sườn dốc."}
Mười loài với những mẫu bịa ra. Máy tính ném các mẫu ngẫu nhiên đều vào 20 mét đá. Cả mười loài sống đến tận đường trên cùng. Chấm màu cam trong mỗi cột là mẫu cuối cùng.
:::

Hãy lấy tay che đường ở trên cùng. Bạn thấy gì? Các loài rơi rụng dần, loài này sau loài kia, qua hơn 12 mét đá. Trông như một sự suy tàn chậm. Thật ra tất cả kết thúc cùng nhau. Những loài hiếm chỉ có vẻ đi trước.

Năm 1982 Philip Signor và Jere Lipps nói điều này thành lời: nếu mẫu ít, một mất mát đột ngột trông như từ từ trong kho hoá thạch [@signor1982].

::: definition def:e4-14-signor-lipps-effect (Hiệu ứng Signor và Lipps) {concept=signor-lipps-effect lean="none: a name for a pattern in the finds"}
**Hiệu ứng Signor và Lipps** là như sau: mẫu cuối cùng của một loài thường nằm dưới chỗ kết thúc thật của nó, và mẫu càng hiếm thì càng nằm thấp. Vì vậy một nhóm mà mọi loài kết thúc cùng một lúc lại hiện ra trong đá như thể nó đã tàn dần.
:::

Ở đầu kia cũng vậy: mẫu già nhất tìm được cho đến nay của một nhóm trẻ hơn lúc bắt đầu thật của nó.

::: simulation sim:e4-14-last-fossil (Năm mươi loài kết thúc trong cùng một ngày) {sim=last-fossil}
Chương trình `last-fossil` cho 50 loài sống 10 triệu năm, rồi tất cả cùng kết thúc trong một ngày. Mỗi loài để lại 9 hoá thạch được tìm thấy, và mỗi hoá thạch có thể rơi vào bất cứ lúc nào trong thời gian loài ấy sống, với khả năng như nhau. Mọi con số đều tự đặt ra. Chương trình ghi các hoá thạch vào `sims/E4/last-fossil/out/`. Bây giờ hãy đọc chúng như một người làm việc ngoài thực địa, theo hoá thạch cuối cùng của mỗi loài. Hai triệu năm trước ngày kết thúc, 42 trong 50 loài còn có hoá thạch muộn hơn. Một triệu năm trước ngày ấy, con số là 30 loài, và 100 000 năm trước ngày ấy chỉ còn 2. Các loài có vẻ mất đi lần lượt, nhưng cả 50 loài đều còn sống cho đến ngày cuối. Khoảng trống trung bình giữa hoá thạch cuối cùng và lúc kết thúc thật là 1,01 triệu năm. Giá trị đúng là $L/(n + 1) = 10/10 = 1$ triệu năm. Khoảng trống ngắn nhất là 0,05 và dài nhất là 4,03 triệu năm.

*Điều nó bỏ qua.* Hoá thạch thật nằm trong những lớp đá giữ được hoá thạch, và một chỗ thiếu trong đá cắt đứt nhiều loài cùng lúc. Có loài để lại nhiều hoá thạch, có loài để lại ít. Chương trình không chứng tỏ rằng một lần mất mát thật chỉ kéo dài một ngày. Nó cho thấy những hoá thạch cuối cùng thưa dần không phải là bằng chứng chống lại điều đó.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./E4/last-fossil -finds 99`. Một triệu năm trước ngày kết thúc, cả 50 loài vẫn còn hoá thạch muộn hơn, và khoảng trống trung bình là 0,10 triệu năm. Sau đó hãy chạy với `-finds 2`, ứng với những loài hiếm khi thành hoá thạch. Trước hết hãy nói bao nhiêu trong 50 loài còn có hoá thạch trong một triệu năm cuối.
:::

::: lab lab:e4-14-slips-in-a-bowl (Mẩu giấy cuối cùng trong bát) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=10 people=none organisms="none" control="khoảng trống trung bình chính xác cho mỗi số lần rút, tính từ mệnh đề"}
*Câu hỏi.* Mẫu cuối cùng cách đầu mút bao xa, khi bạn biết đầu mút ở 100?

*Dự đoán của bạn.* Bạn rút 4 số từ 1 đến 100. Trung bình số lớn nhất kém 100 bao nhiêu? Còn với 9 số?

::: safety
Khi cắt, chĩa mũi kéo ra xa người. Ngoài ra ở đây không có gì làm bạn bị thương.
:::

*Bạn cần.* Một cái bát và 100 mẩu giấy cùng cỡ ghi các số từ 1 đến 100. Mỗi mẩu là một mức trong một vách 100 xentimét.

*Các bước.*

1. Rút một mẩu, ghi số của nó, bỏ lại vào bát và trộn. Làm 4 lần. Đó là một loài có 4 mẫu.
2. Lấy 100,5, mép trên của vách, trừ đi số lớn nhất.
3. Làm vậy cho 10 loài có 4 mẫu, rồi cho 10 loài có 9 mẫu.
4. Tính khoảng trống trung bình của mỗi nhóm mười loài.

*Từ số đếm đến câu trả lời.* Mệnh đề cho $100/5 = 20$ với 4 mẫu và $100/10 = 10$ với 9 mẫu. Hãy xem trung bình thứ hai của bạn có gần một nửa trung bình thứ nhất không.

*Điều gì có thể sai.* Những mẩu giấy dính vào nhau. Khi ấy các lần rút không độc lập.

*Tiếp theo.* Bỏ các mẩu từ 81 đến 100 ra rồi rút lại. Đây là một nhóm đã kết thúc sớm. Bạn cần bao nhiêu lần rút mới nhận ra?
:::

## Khủng long có đang tàn dần không?

Có phải khủng long đã ít dần từ lâu trước khi kết thúc?

::: evidence ev:e4-14-highest-horn (Một chiếc sừng ngay dưới đường)
*Câu hỏi.* Có một đới ba mét dưới ranh giới mà trong đó không con khủng long nào sống không?

*Phương pháp.* Tyler Lyson và cộng sự lục tìm trong lớp đá sát ranh giới, trên vùng đồi Hell Creek ở Montana. Họ xác định ranh giới qua sự thay đổi của hạt phấn, từng lớp một, ngay tại chỗ có mẫu [@lyson2011].

*Đối chứng.* Hạt phấn của cùng cái hào ấy. Không có nó, người ta chỉ biết khoảng cách đến một đường sẫm có thể không phải là ranh giới.

*Kết quả.* Chiếc sừng trên trán của một con khủng long có sừng nằm nguyên tại chỗ, cách ranh giới nhiều nhất 13 xentimét.

*Loại trừ.* Một đới trống dày ba mét ở nơi đó. Ít nhất đã có vài con khủng long sống ở đấy ngay trước lúc kết thúc.

*Còn bỏ ngỏ.* Bao nhiêu con. Một chiếc sừng nói rằng nhóm ấy có mặt, không nói nó phổ biến đến đâu.
:::

Christopher Dean và cộng sự hỏi câu ấy cho cả Bắc Mỹ. Trong phần cuối của kỉ Phấn trắng, tỉ lệ những nơi có khủng long gần như không đổi. Cái giảm là khả năng tìm ra chúng, vì đá thích hợp lộ ra cho ta ít hơn [@dean2025]. Ở New Mexico, Andrew Flynn và cộng sự xác định rằng một hệ khủng long phong phú sống trong vài trăm nghìn năm cuối cùng [@flynn2025].

Ý kiến bên kia cũng có dữ liệu. Manabu Sakamoto và cộng sự làm việc với cây phả hệ của khủng long. Theo kết quả của họ, trong hàng chục triệu năm trước khi kết thúc, loài mới ra đời chậm hơn loài cũ mất đi; chỉ khủng long mỏ vịt và khủng long có sừng là khá hơn [@sakamoto2016]. Những mẫu còn thiếu làm hại những cây như thế đến mức nào thì vẫn đang tranh luận. Phần lớn những gì ta biết đến từ miền tây Bắc Mỹ, và đá tốt từ các lục địa khác sẽ giải quyết được chuyện này.

Ở biển thì mẫu nhiều hơn hẳn, và phép thử ở đó sắc hơn. Trong đá đáy biển ở Tây Âu, Charles Marshall và Peter Ward tính xem cúc đá có thể đã sống lên cao đến đâu, dựa vào khoảng trống giữa các mẫu. Một số loại, nhiều nhất là chín, có thể đã kết thúc hoặc trở nên hiếm sớm hơn một chút, khi mực biển hạ. Dù vậy vẫn có một mất mát lớn ngay tại hay sát ranh giới [@marshall1996]. Trên đảo Seymour, cúc đá đi lên tới những mét cuối cùng dưới ranh giới [@witts2016].

Vậy trước khi hỏi vì sao các loài ra đi từng loài một, hãy hỏi bạn có bao nhiêu mẫu của mỗi loài.

::: check chk:e4-14-slope
Trong một vách đá, những loài phổ biến kết thúc gần ranh giới và những loài hiếm kết thúc thấp hơn. Trong vách thứ hai, vài loài phổ biến nhất, với hàng chục mẫu, cũng kết thúc thấp hơn. Vách nào có dấu hiệu của một mất mát sớm thật sự?
:::
