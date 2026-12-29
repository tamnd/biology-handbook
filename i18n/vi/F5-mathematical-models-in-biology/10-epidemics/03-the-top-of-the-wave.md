---
title: Đỉnh của con sóng
source: content/F5-mathematical-models-in-biology/10-epidemics/03-the-top-of-the-wave.md
source_hash: "f4e20c25"
translator: agent:f5-ch10
reviewed_by: ""
---

Ngày 17 ở ngôi trường 1 000 người. Cứ sáu chiếc giường thì một chiếc có người bệnh, và ngày mai, lần đầu tiên, số người khỏi sẽ nhiều hơn số người mắc. Hiệu trưởng thở phào. Điều tệ nhất đã qua chưa?

## Vì sao nó quay đầu

Bạn đã biết lí do rồi. Số người bệnh tăng chừng nào $S$ còn trên $N/R_0$, mà $S$ thì chỉ có đi xuống. Vậy có một thời điểm $S$ đi qua ngưỡng, và đó là đỉnh dịch. Ở ngôi trường, $S$ đi qua 500 vào ngày 17,5, khi có 158 người bệnh cùng một lúc.

Hãy nhìn xem lí do này *không* nói tới những gì. Mầm bệnh không yếu đi. Người ta không trở nên cẩn thận hơn. Thậm chí cũng không cần thiếu người để lây: hôm ấy 500 người vẫn còn có thể mắc bệnh. Mỗi người bệnh vẫn ho như trước, nhưng cứ hai cơn ho thì một cơn gặp phải người an toàn. Một nửa của hai là một, nên mỗi người bệnh để lại một ca mới, và con số đứng yên. @fig:f5-10-outbreak-strip cho thấy toàn bộ diễn biến.

::: mechanism mech:f5-10-rise-and-fall (Một đợt dịch quay đầu và kết thúc như thế nào)
1. Gần như mọi người đều có thể mắc bệnh. Mỗi người bệnh tạo ra hơn một ca mới, nên dòng vào của $I$ rộng hơn dòng ra, và $I$ đầy lên.
2. Đợt dịch tiêu dần số người cảm nhiễm. Khi $S$ xuống tới $N/R_0$, dòng vào rộng bằng dòng ra. Đó là đỉnh dịch.
3. Bây giờ dòng vào hẹp hơn. Vẫn có ca mới, vì đang có nhiều người bệnh, nhưng số người vào ít hơn số người khỏi.
4. Những người bệnh cuối cùng khỏi trước khi kịp truyền bệnh. $I$ đã cạn, và một phần của $S$ còn lại.

::: figure fig:f5-10-outbreak-strip {fig=f5-10-outbreak-strip width=1 alt="Bốn khung, mỗi khung có ba ô S, I và R được tô tới độ cao ứng với số người, và hai mũi tên có bề rộng cho thấy dòng. Khung 1, ngày 5: S 943, I 32, R 24; mỗi ngày 15 người mắc và 8 người khỏi. Khung 2, ngày 17,5: S 500, I 158, R 342; 40 và 40. Khung 3, ngày 25: S 300, I 103, R 598; 15 và 26. Khung 4, ngày 60: S 200, I 1, R 799; cả hai dòng gần bằng 0."}
Đợt dịch ở ngôi trường 1 000 người qua bốn bước. Thứ tự của mỗi khung là số của bước. Độ cao của phần tô màu cho biết trong ô có bao nhiêu người, và bề rộng của mũi tên cho biết mỗi ngày có bao nhiêu người di chuyển.
:::
:::

## Sau đỉnh dịch

Bây giờ hãy đếm. Ở đỉnh dịch còn 500 người cảm nhiễm. Lúc kết thúc còn 200. Vậy 300 người mắc bệnh *sau* đỉnh, trong tổng số 800: hơn một phần ba. Hãy so với câu trả lời thứ hai của bạn ở phần Hãy dự đoán. Đợt dịch chạy quá ngưỡng của nó, như một chiếc xe nặng lăn qua đỉnh đồi. Thứ đẩy nó đi tiếp là đám đông trong ô $I$, đông nhất đúng vào lúc quay đầu.

Một loại hình vẽ khác cho thấy điều này trong một cái nhìn. Hãy tạm quên các ngày đi. Lấy số người cảm nhiễm làm một trục, số người bệnh làm trục kia, và để đợt dịch vẽ đường đi của nó giữa hai trục. Chương 5, Đường pha và mặt phẳng pha, gọi một bức tranh như thế là [[phase-plane|mặt phẳng pha]], và @fig:f5-10-phase-path (b) là bức tranh của ta.

::: figure fig:f5-10-phase-path {fig=f5-10-phase-path width=1 alt="Phần a: S, I và R theo ngày từ 0 đến 60. S giảm từ 990 xuống 200, I tăng tới 158 ở ngày 17,5 rồi giảm về 0, R tăng tới 799. Phần b: số người bệnh theo số người cảm nhiễm. Ba đường đi bắt đầu gần góc dưới bên phải, với 990, 800 và 650 người cảm nhiễm, và chạy sang trái. Mỗi đường đi lên cho tới khi S bằng 500, nơi có một đường thẳng đứng đứt nét, rồi đi xuống tới trục, đường thứ nhất ở 200, đường thứ hai ở 274 và đường thứ ba ở 349."}
Một đợt dịch, nhìn theo hai cách. (a) Ba con số theo thời gian. (b) Đường đi qua mặt phẳng của $S$ và $I$; dọc mỗi đường, thời gian chạy sang trái. Ba đợt dịch khởi đầu khác nhau đều quay đầu ở ngưỡng, và đều kết thúc trên trục phía dưới, bên trái ngưỡng và bên phải số không.
:::

Các điểm cuối có một quy luật: điểm khởi đầu càng cao hơn ngưỡng thì đợt dịch kết thúc càng thấp hơn ngưỡng.

Độ cao của đỉnh quan trọng vì một điều giản dị: giường bệnh, và những đôi tay chăm sóc người nằm trên đó. Một con sóng thấp và dài có thể dễ chịu đựng hơn một con sóng cao và ngắn, dù số người nó chạm tới là như nhau.

::: check chk:f5-10-after-the-peak
Với một căn bệnh có $R_0 = 4$ ở một thị trấn 10 000 người, có bao nhiêu người còn cảm nhiễm ở đỉnh dịch? Từ đó bạn có thể nói rằng khi ấy phần lớn các ca nhiễm đã xảy ra rồi không?
:::

::: check chk:f5-10-read-the-plane
Ở @fig:f5-10-phase-path (b), vì sao không đường nào có đỉnh ở chỗ khác ngoài đường đứt nét? Hãy dùng phương trình cho $\mathrm{d}I/\mathrm{d}t$.
:::
