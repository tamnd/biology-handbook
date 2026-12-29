---
title: Phần dư có khuôn mẫu
source: content/F5-mathematical-models-in-biology/15-criticism/02-residuals-with-a-pattern.md
source_hash: "82ebaf5c"
translator: agent:f5-ch15
reviewed_by: ""
---

Hãy trở lại tế bào đầu tiên và xem nó từng phút một (@fig:f5-15-one-rod). Chín trong số 33 tấm ảnh của nó cho dòng thứ hai của bảng bên dưới. Một đường thẳng bắt đầu ở 1,95 µm và leo 0,080 µm mỗi phút đi sát tất cả các số đó. Với cả 33 tấm ảnh, một đường như thế giải thích được 96 phần trăm sự biến thiên của chiều dài. Nhiều báo cáo sẽ dừng ở đó.

Hãy đi thêm một bước. Với mỗi tấm ảnh, viết ra chiều dài đo được trừ đi chiều dài trên đường thẳng. Hiệu này là phần dư. Tập F4 nói về nó trong chương Đường thẳng: trên số không thì chấm nằm phía trên đường, dưới số không thì nằm phía dưới.

| Phút | 0 | 4 | 8 | 12 | 16 | 20 | 24 | 28 | 32 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Đo được (µm) | 2,10 | 2,40 | 2,55 | 2,72 | 3,06 | 3,47 | 3,74 | 4,24 | 4,73 |
| Trên đường thẳng (µm) | 1,95 | 2,27 | 2,59 | 2,91 | 3,23 | 3,55 | 3,87 | 4,19 | 4,51 |
| Phần dư (µm) | $+0.15$ | $+0.13$ | $-0.04$ | $-0.19$ | $-0.17$ | $-0.08$ | $-0.13$ | $+0.05$ | $+0.22$ |

Hãy đọc các dấu của dòng cuối từ trái sang phải: hai dấu cộng, năm dấu trừ, hai dấu cộng. Sai số của phép đo sẽ nhảy lung tung. Còn những số này xếp thành hình cái bát. Một đường thẳng dài thêm cùng một đoạn mỗi phút, còn tế bào thì càng dài càng lớn nhanh.

::: figure fig:f5-15-one-rod {fig=f5-15-one-rod width=1 alt="Khung a: 33 chấm cho chiều dài của một tế bào từ 2,1 đến 4,7 micrômét trong 32 phút, với một đường thẳng đi qua. Khung b: phần dư của đường thẳng trên thang từ âm 0,3 đến 0,3. Chúng nằm trên số không đến phút 6, dưới số không từ phút 7 đến 26, và lại ở trên số không ở cuối: một cái bát."}
Một tế bào ở 37 °C, mỗi tấm ảnh một chấm. (a) Đường thẳng có vẻ khớp. (b) Cũng những chấm ấy khi bỏ đường thẳng đi và kéo giãn thang đo. Dữ liệu từ [@tanouchi2017].
:::

::: definition def:f5-15-residual-plot (Đồ thị phần dư) {lean="none: a way of drawing, with no statement to prove"}
**Đồ thị phần dư** cho thấy các phần dư của một mô hình, mỗi phép đo một chấm, theo một thứ có thể đọc được trước khi có kết quả. Thứ đó có thể là thời gian, liều lượng, kích thước lúc đầu hay thứ tự làm việc.
:::

Đồ thị này bỏ đi phần mà mô hình giải thích được và cho thấy phần còn lại. Nếu mô hình đã nắm được khuôn mẫu của dữ liệu, phần còn lại là một dải nằm ngang quanh số không, không có khuôn mẫu nào của riêng nó.

Một đường cong tăng 2,5 phần trăm mỗi phút từ 2,10 µm làm tốt hơn với tế bào này. Mức sai điển hình của nó là 0,09 µm thay vì 0,16 µm. Nhưng phần dư của nó vẫn còn một cái bát nông. Có thể tế bào không lớn theo một tỉ lệ phần trăm cố định. Từ các tế bào riêng lẻ, Kar và cộng sự thấy rằng ở phần sau của đời, tế bào lớn nhanh hơn thế [@kar2021]. Hoặc đường viền mà máy tính vẽ quanh tế bào cộng thêm một ít vào mỗi chiều dài. Một tế bào không cho biết được.

## Bốn hình dạng nên biết

@fig:f5-15-four-patterns có những hình dạng mà bạn hay gặp nhất.

::: figure fig:f5-15-four-patterns {fig=f5-15-four-patterns width=1 alt="Bốn đồ thị phần dư nhỏ có đường số không, mỗi đồ thị khoảng 25 chấm. Khung a: một dải chấm nằm ngang. Khung b: một dải đi xuống từ trên trái sang dưới phải. Khung c: các chấm cao ở hai đầu và thấp ở giữa. Khung d: các chấm toả ra rộng dần về bên phải."}
Bốn đồ thị phần dư với các con số bịa ra. (a) Dải nằm ngang: ở đây không còn gì để xem. (b) Dốc: mô hình bỏ sót một tác động của thứ nằm trên trục. (c) Cái bát: đường cong uốn sai kiểu. (d) Cái quạt: các giá trị lớn bị sai nhiều hơn, nên chúng phải được tính nhẹ hơn trong phép khớp.
:::

Còn một dấu hiệu thứ năm không có hình dạng. Theo thứ tự làm việc, các phép đo đứng cạnh nhau có thể giống nhau: mười dấu cộng liền nhau, rồi mười dấu trừ. Khi đó có thứ gì đang trôi, chẳng hạn hơi ấm của căn phòng, và các phép đo không độc lập với nhau.

## Xét xử chiếc đồng hồ

Ngoài hệ số $c$, chiều dài lúc phân chia có thể phụ thuộc vào điều gì? Thứ đầu tiên nên thử là chiều dài lúc mới sinh. Hãy xếp 11 040 tế bào theo nó rồi cắt thành mười nhóm, mỗi nhóm 1 104 tế bào. Đây là năm trong mười nhóm.

| Nhóm | Mới sinh (µm) | Phân chia (µm) | Đồng hồ: $2.155 \times$ mới sinh | Phần dư (µm) | Phút |
| --- | --- | --- | --- | --- | --- |
| 1, ngắn nhất | 1,68 | 4,23 | 3,62 | $+0.61$ | 37,7 |
| 3 | 1,89 | 4,36 | 4,07 | $+0.29$ | 34,9 |
| 5 | 2,02 | 4,44 | 4,35 | $+0.09$ | 33,1 |
| 8 | 2,23 | 4,61 | 4,81 | $-0.20$ | 30,8 |
| 10, dài nhất | 2,92 | 5,28 | 6,29 | $-1.01$ | 25,6 |

Các phần dư giảm từ $+0.61$ xuống $-1.01$ (khung (a) của @fig:f5-15-timer-and-sizer). Tế bào sinh ra ngắn dài thêm với hệ số lớn hơn 2,155, còn tế bào sinh ra dài thì nhỏ hơn. Cột cuối cho biết vì sao: tế bào ngắn mất 38 phút còn tế bào dài mất 26 phút. Đồng hồ không chạy cùng một thời gian trong mọi tế bào, và thời gian ấy phụ thuộc vào chiều dài. Đó là điều mà quy tắc đồng hồ nói không thể xảy ra.

::: figure fig:f5-15-timer-and-sizer {fig=f5-15-timer-and-sizer width=1 alt="Hai đồ thị phần dư theo chiều dài lúc mới sinh từ 1,2 đến 3,6 micrômét, có đường số không, một đám chấm nhỏ nhạt màu và mười chấm lớn hơn cho các nhóm. Khung a, đồng hồ: mười chấm đi xuống từ cộng 0,6 đến âm 1,0. Khung b, thước đo: chúng đi lên từ âm 0,3 đến cộng 0,7."}
Phần dư của hai mô hình ở 37 °C theo chiều dài lúc mới sinh. Chấm lớn là trung bình của mười nhóm, mỗi nhóm 1 104 tế bào. Chấm nhỏ là từng tế bào, cứ hai mươi tế bào lấy một. Vài tế bào nằm ngoài khung hình. Dữ liệu từ [@tanouchi2017].
:::

Ý tưởng ngược lại có khá hơn không? Hãy cho tế bào một cái thước thay vì một chiếc đồng hồ.

::: model mod:f5-15-sizer (Quy tắc thước đo) {lean="none: a set of assumptions about cells, with no statement to prove"}
*Giả định.* Mỗi tế bào lớn lên đến khi đạt một chiều dài cố định $S$ rồi phân chia, dù lúc mới sinh nó dài bao nhiêu. Những gì khác nhau giữa các tế bào là do ngẫu nhiên.

*Quy tắc.*
$$ L_d = S. $$ {#eq:f5-15-sizer}

*Nó hỏng ở đâu.* Một tế bào sinh ra dài hơn $S$ sẽ phải phân chia ngay lập tức.
:::

Trong tiếng Anh quy tắc này có tên là *sizer*. Giá trị $S$ tốt nhất là chiều dài trung bình lúc phân chia, 4,55 µm. Nó cho đúng ba số trung bình như quy tắc đồng hồ. Phần dư của năm nhóm là $-0.32$, $-0.19$, $-0.11$, $+0.06$ và $+0.73$, và lần này chúng đi lên (khung (b) của @fig:f5-15-timer-and-sizer). Tế bào dài phân chia ở chiều dài lớn hơn tế bào ngắn. Vậy quy tắc thước đo cũng sai, theo hướng ngược lại.

Bạn có thể gói cả hai vào một con số. Hãy vẽ đường bình phương tối thiểu cho chiều dài lúc phân chia theo chiều dài lúc mới sinh. Quy tắc đồng hồ cần độ dốc 2,155 và quy tắc thước đo cần độ dốc 0. 11 040 tế bào cho 0,93.

::: pitfall pit:f5-15-one-number (Một con số cho toàn bộ chỗ sai)
Mức sai điển hình, tức căn bậc hai của trung bình các bình phương phần dư, là 0,78 µm cho quy tắc đồng hồ và 0,72 µm cho quy tắc thước đo. Từ hai con số này bạn sẽ nói thước đo khá hơn một chút và không biết thêm gì. Hai đồ thị nói rằng cả hai đều sai và mỗi quy tắc sai theo hướng nào. Năm 1973 Francis Anscombe nêu cùng một ý bằng bốn bộ số có chung trung bình, độ dốc và tương quan, nhưng khi vẽ ra thì không hề giống nhau [@anscombe1973].
:::

::: check chk:f5-15-sizer-residuals
Nhóm 2 và 9 có trung bình lúc mới sinh là 1,82 và 2,36 µm, và trung bình lúc phân chia là 4,29 và 4,78 µm. Hãy tìm phần dư của quy tắc đồng hồ và của quy tắc thước đo cho cả hai nhóm. Chúng có hợp với hai khuôn mẫu không?
:::

::: check chk:f5-15-name-the-shape
Bạn thử một nhiệt kế trên năm chậu nước đã biết nhiệt độ. Theo thứ tự bạn đọc số, các phần dư là $-0.1$, $-0.1$, 0,0, $+0.1$ và $+0.2$ °C. Vẽ theo nhiệt độ của chậu thì chúng không có trật tự nào. Bạn nghi ngờ điều gì?
:::
