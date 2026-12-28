---
title: Lời giải
source: content/F4-experiments-and-statistics/08-how-sure-are-you/solutions.md
source_hash: 31748d3d
translator: agent:f4-ch08
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f4-08-ready
1. Độ lệch chuẩn là một khoảng cách điển hình của một lần đo đơn lẻ tới trung bình, nên nó nói, tính chung, các cá thể tản ra bao xa.
2. Trung bình cho tâm của các chiều dài lá, một con số đại diện cho mẫu. Nó bỏ sót độ tản, nên hai mẫu cùng trung bình có thể tản ra rất khác nhau.
3. Căn bậc hai của 100 là 10, và căn bậc hai của 4 là 2.
4. Một mẫu lớn hơn san bằng các giá trị cao và thấp, nên trung bình của nó nằm gần trung bình thật hơn và cá thể dị thường tính ít hơn.
5. Một đơn vị. Mười lần đọc của một lá là mười lần đo của một đơn vị, không phải mười đơn vị.
:::

## Tự kiểm

::: answer chk:f4-08-which-shrinks
(a) Xấp xỉ như nhau ở cả hai mẫu. Độ lệch chuẩn là độ tản của các cây con, và một mẫu lớn hơn không làm các cây con biến thiên ít hơn. (b) Nhỏ hơn ở mẫu lớn hơn. Độ tản của trung bình giảm khi mẫu lớn lên, nên trung bình của 500 nằm gần trung bình thật hơn trung bình của 20.
:::

::: answer chk:f4-08-compute-se
Căn của 100 là 10, nên sai số chuẩn là $\qty{1.5}{mm} / 10 = \qty{0.15}{mm}$. Để giảm một nửa, bạn cần gấp bốn lần mẫu, nên 400 con bọ cánh cứng.
:::

::: answer chk:f4-08-build-it
Căn của 36 là 6, nên sai số chuẩn là $\qty{3.0}{mm} / 6 = \qty{0.5}{mm}$. Khoảng vươn $2.0 \times \qty{0.5}{mm} = \qty{1.0}{mm}$ mỗi bên, nên khoảng tin cậy 95 phần trăm cho trung bình chạy từ \qty{11.0}{mm} đến \qty{13.0}{mm}. Báo cáo nó thành một trung bình \qty{12.0}{mm}, khoảng tin cậy 95 phần trăm \qty{11.0}{mm} đến \qty{13.0}{mm}.
:::

::: answer chk:f4-08-right-reading
Trung bình thật là một con số cố định, nên nó không có 95 phần trăm khả năng của bất cứ gì: nó hoặc trong khoảng hoặc không. Cách đọc đúng là khoảng được dựng bằng một phương pháp bắt được trung bình thật 95 lần trong 100, và đây là dải nó cho với mẫu này.
:::

::: answer chk:f4-08-which-bar
Thanh có thể là độ lệch chuẩn của dữ liệu, sai số chuẩn của trung bình, hay một khoảng tin cậy. Bạn không đọc được hình vì ba cái có bề dài khác nhau với cùng dữ liệu, nên một thanh \qty{5}{g} có thể nghĩa một độ tản rộng với một trung bình chặt hoặc một độ tản hẹp, tùy nó là cái nào.
:::

::: answer chk:f4-08-recall
1. Độ tản của dữ liệu là độ lệch chuẩn, một sự thật về các cá thể mà một mẫu lớn hơn không làm nhỏ lại. Độ tản của trung bình là sai số chuẩn, mà có nhỏ lại khi mẫu lớn lên.
2. Độ lệch chuẩn chia cho căn bậc hai của cỡ mẫu.
3. Vì căn bậc hai nằm dưới mẫu số của công thức, nên để giảm một nửa sai số chuẩn bạn phải tăng mẫu gấp bốn.
4. Dải dựng từ trung bình và sai số chuẩn mà chứa trung bình thật một phần đã nêu của thời gian qua nhiều mẫu.
5. Con số 95 phần trăm là phần các khoảng như vậy bắt được trung bình thật qua nhiều mẫu, không phải một khả năng cho một khoảng bạn đang cầm.
6. Nói trong chú thích thanh là gì: độ lệch chuẩn, sai số chuẩn, hay một khoảng tin cậy với mức của nó.
7. Số đơn vị độc lập, các lần lặp sinh học, không phải số lần đọc.
:::

## Bài tập

::: answer exr:f4-08-spread-or-mean
1. Độ lệch chuẩn. 2. Sai số chuẩn. 3. Sai số chuẩn.
:::

::: solution exr:f4-08-spread-or-mean
Sự biến thiên giữa các con bọ cánh cứng riêng lẻ là độ lệch chuẩn, và nó không đổi theo cỡ mẫu. Trung bình nằm cách sự thật bao xa là sai số chuẩn, và nó giảm khi mẫu lớn lên, nên đo thêm bọ cánh cứng làm nó nhỏ lại.
:::

::: answer exr:f4-08-compute-se
1. \qty{1}{mg}. 2. 256 hạt. 3. \qty{23}{mg} đến \qty{27}{mg}.
:::

::: solution exr:f4-08-compute-se
Căn của 64 là 8, nên sai số chuẩn là $\qty{8}{mg} / 8 = \qty{1}{mg}$. Để giảm một nửa, bạn cần gấp bốn lần mẫu, nên $4 \times 64 = 256$ hạt. Khoảng vươn $2.0 \times \qty{1}{mg} = \qty{2}{mg}$ mỗi bên của \qty{25}{mg}, nên nó chạy từ \qty{23}{mg} đến \qty{27}{mg}.
:::

::: answer exr:f4-08-root-n
1. \qty{20}{g}. 2. \qty{2}{g}. 3. 16 lần.
:::

::: solution exr:f4-08-root-n
1. Sai số chuẩn là $s / \sqrt{n}$, nên $s = \mathrm{SE} \times \sqrt{n} = \qty{4}{g} \times 5 = \qty{20}{g}$. 2. Từ 100, căn là 10, nên sai số chuẩn là $\qty{20}{g} / 10 = \qty{2}{g}$. 3. Cắt sai số chuẩn còn một phần tư nghĩa là nhân căn với bốn, nên mẫu lớn lên $4^2 = 16$ lần.
:::

::: answer exr:f4-08-read-interval
1. Khoảng được dựng bằng một phương pháp bắt được trung bình thật 95 lần trong 100. 2. Trung bình thật là cố định, nên nó không có khả năng nằm trong một khoảng. 3. Khoảng nói về trung bình thật, không phải về nơi một trung bình mẫu tương lai sẽ rơi.
:::

::: solution exr:f4-08-read-interval
1. Một khoảng tin cậy 95 phần trăm \qty{28}{cm^2} đến \qty{32}{cm^2} nghĩa là công thức làm ra nó bắt được trung bình thật ở 95 trong mỗi 100 mẫu, và đây là dải nó cho ở đây. 2. Trung bình thật là một con số cố định, hoặc trong dải hoặc không, nên không có khả năng nào gắn với một khoảng đơn lẻ. 3. Khoảng chặn trung bình thật, không phải trung bình mẫu kế tiếp, mà sẽ tản ra rộng hơn vì một trung bình tương lai đơn lẻ có sai số chuẩn riêng của nó quanh sự thật.
:::

::: answer exr:f4-08-widen-narrow
1. Một độ tản lớn hơn trong dữ liệu, qua $s$; một mẫu nhỏ hơn, qua $\sqrt{n}$; một mức tin cậy cao hơn, qua hệ số nhân. 2. Không cái nào trong ba đổi được sau khi dữ liệu đã vào mà không gian lận; cỡ mẫu và mức được đặt từ trước, còn độ tản là một sự thật của dữ liệu. 3. Hạ xuống một khoảng 90 phần trăm chỉ trung thực nếu mức được nêu và chọn vì một lý do, không phải chọn sau đó để làm kết quả trông chặt hơn.
:::

::: solution exr:f4-08-widen-narrow
1. Bề rộng tăng theo độ lệch chuẩn, nhỏ lại theo căn của cỡ mẫu, và tăng theo mức tin cậy, vì một cái lưới chắc hơn là một cái lưới rộng hơn. 2. Độ tản được cố định bởi dữ liệu, và cỡ mẫu cùng mức nên được cố định trước khi dữ liệu vào, nên không cái nào chỉnh được sau đó một cách ngay thẳng. 3. Chọn một mức thấp hơn sau khi thấy dữ liệu, để làm hẹp khoảng, che giấu sự bất định và là một dạng của cùng mánh khóe chọn thước đo tốt nhất sau sự việc. Nêu một mức chọn từ trước, vì một lý do đã nêu, là ổn.
:::

::: answer exr:f4-08-name-the-bar
1. Độ lệch chuẩn, sai số chuẩn, hay một khoảng tin cậy. 2. Thanh dài \qty{4}{}; bạn không phán xét được kết quả vì bề dài đó nghĩa những thứ khác nhau cho mỗi kiểu. 3. Trung bình của n cây, râu cho thấy khoảng tin cậy 95 phần trăm.
:::

::: solution exr:f4-08-name-the-bar
1. Ba kiểu là độ tản của dữ liệu, sự lung lay của trung bình, và dải cho trung bình thật. 2. Thanh vươn từ 50 đến 54, nên nó dài \qty{4}{}, nhưng một độ lệch chuẩn \qty{4}{}, một sai số chuẩn \qty{4}{} và một khoảng tin cậy \qty{4}{} nói những điều rất khác nhau về kết quả chắc đến đâu. 3. Một chú thích như các thanh cho thấy trung bình của tám cây, với râu ở khoảng tin cậy 95 phần trăm đặt tên cho chấm, thanh và mức của nó, nên hình đọc được.
:::

::: answer exr:f4-08-pseudo-se
1. Ba đơn vị, các con chuột; họ dùng 300, các lần đọc. 2. Chia cho căn của 300 thay vì căn của 3 làm nó nhỏ hơn thực tế rất nhiều. 3. Lấy trung bình của 100 lần đọc cho mỗi con chuột, rồi sai số chuẩn của ba trung bình chuột ấy.
:::

::: solution exr:f4-08-pseudo-se
1. Các đơn vị độc lập là 3 con chuột, không phải 300 lần đọc, vốn là các lần đo lặp của cùng những đơn vị. 2. Dùng 300 đặt một căn khoảng 17 dưới mẫu số thay vì một căn khoảng 1,7, nên sai số chuẩn ra nhỏ hơn thực tế khoảng mười lần, và trung bình trông chắc hơn nhiều so với thực. Đây là sự giả lặp của Chương 4. 3. Tóm tắt mỗi con chuột bằng trung bình của 100 lần đọc của nó, cho ba con số, rồi tính độ lệch chuẩn của ba con số ấy và chia cho căn của 3.
:::

::: hint exr:f4-08-two-studies
Hãy tính mỗi sai số chuẩn trước, là độ lệch chuẩn trên căn của cỡ mẫu, rồi vươn hai sai số chuẩn mỗi bên cho khoảng. Để phán xét hai nghiên cứu có bất đồng không, hãy xem mỗi khoảng có chứa trung bình của nghiên cứu kia không, hay hai khoảng có chồng nhau không.
:::

::: answer exr:f4-08-two-studies
Nghiên cứu A: sai số chuẩn 0,2 phần trăm, khoảng 1,6 phần trăm đến 2,4 phần trăm. Nghiên cứu B: sai số chuẩn 0,04 phần trăm, khoảng 2,02 phần trăm đến 2,18 phần trăm. Các khoảng chồng nhau và mỗi cái chứa một giá trị gần trung bình kia, nên các nghiên cứu không bất đồng về trung bình thật. Các độ lệch chuẩn bằng nhau nói lá biến thiên như nhau ở cả hai; sai số chuẩn nhỏ hơn của Nghiên cứu B nói nó biết trung bình của nó tốt hơn nhiều.
:::

::: solution exr:f4-08-two-studies
1. Với Nghiên cứu A căn của 16 là 4, nên sai số chuẩn là $0.8 / 4 = 0.2$ phần trăm và khoảng là $2.0 \pm 0.4$, từ 1,6 phần trăm đến 2,4 phần trăm. Với Nghiên cứu B căn của 400 là 20, nên sai số chuẩn là $0.8 / 20 = 0.04$ phần trăm và khoảng là $2.1 \pm 0.08$, từ 2,02 phần trăm đến 2,18 phần trăm. 2. Khoảng rộng của Nghiên cứu A dễ dàng chứa 2,1 phần trăm, và hai dải chồng nhau, nên khoảng cách 0,1 phần trăm nằm gọn trong mức mà may rủi ở mẫu nhỏ có thể tạo ra: các nghiên cứu không bất đồng. 3. Người đọc sai khi đọc các độ lệch chuẩn bằng nhau thành khác nhau. Cả hai độ lệch chuẩn là 0,8 phần trăm, nên lá biến thiên cùng một mức ở cả hai; cái khác là sai số chuẩn, nhỏ hơn với Nghiên cứu B vì nó đo nhiều lá hơn hẳn.
:::

::: hint exr:f4-08-design-interval
Hãy biến khoảng bạn muốn thành sai số chuẩn bạn cần: nửa bề rộng là hệ số nhân nhân sai số chuẩn. Rồi biến sai số chuẩn bạn cần thành một cỡ mẫu qua công thức, dùng độ lệch chuẩn mồi làm ước đoán tốt nhất của bạn về độ tản thật.
:::

::: answer exr:f4-08-design-interval
1. Sai số chuẩn cần là \qty{0.5}{cm}, đòi một mẫu 100 cây. 2. Bạn giả định độ lệch chuẩn mồi \qty{5}{cm} gần với độ tản thật; một độ tản thật lớn hơn sẽ cần một mẫu lớn hơn. 3. Nếu thời gian hoặc điều kiện ngăn bạn đạt 100, hãy báo cáo khoảng bạn thực sự được, với bề rộng thật của nó, thay vì tuyên bố bề rộng bạn nhắm tới.
:::

::: solution exr:f4-08-design-interval
1. Một nửa bề rộng \qty{1}{cm} ở hệ số nhân 2,0 nghĩa là một sai số chuẩn \qty{0.5}{cm}. Đặt $\qty{5}{cm} / \sqrt{n} = \qty{0.5}{cm}$ cho $\sqrt{n} = 10$, nên $n = 100$ cây. 2. Kế hoạch dựa trên độ tản mồi \qty{5}{cm} đại diện cho độ tản thật; nếu cỏ biến thiên nhiều hơn mồi cho thấy, sai số chuẩn sẽ lớn hơn và khoảng rộng hơn kế hoạch, nên bạn sẽ cần thêm cây. 3. Một cánh đồng có thể không chứa 100 cây của loài ấy, hoặc thời gian có thể cạn; khi đó bạn báo cáo trung bình với khoảng bạn thực sự đạt và nêu bề rộng của nó rõ ràng, thay vì giả vờ đạt bề rộng bạn muốn.
:::
