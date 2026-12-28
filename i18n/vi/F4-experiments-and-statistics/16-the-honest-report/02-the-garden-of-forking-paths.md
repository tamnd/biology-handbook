---
title: Khu vườn những lối rẽ nhánh
source: content/F4-experiments-and-statistics/16-the-honest-report/02-the-garden-of-forking-paths.md
source_hash: 4378a700
translator: agent:f4-ch16
reviewed_by: ""
---

Hãy hình dung khoảnh khắc sau khi đã có dữ liệu mà kế hoạch thì chưa hề được viết. Bạn có một câu hỏi, một bảng số, và một mong muốn tìm thấy hiệu ứng. Ở mỗi khúc quanh có một lựa chọn. Bạn dùng trung bình hay trung vị? Bạn giữ hai số đọc lạ hay bỏ chúng? Bạn thử mọi con vật cùng nhau hay chia chúng theo giới? Bạn so sánh các giá trị thô hay thay đổi so với lúc đầu? Mỗi lựa chọn tách lối đi làm đôi, và các lối đi lại rẽ nhánh, hết lần này đến lần khác. Dữ liệu nằm ở cửa vào một khu vườn những lối rẽ nhánh, và bạn bước vào để tìm một lối ra có ghi chữ có ý nghĩa [@gelman2014].

Đây là lí do khu vườn đó nguy hiểm. Vạch ý nghĩa được dựng để chỉ cho nhiễu lọt qua 1 lần trên 20, với một phép thử, được chọn trước. Nhưng khu vườn có nhiều lối, và nếu bạn đi hết lối này đến lối khác cho tới khi một lối cho kết quả có ý nghĩa, bạn không còn chạy một phép thử nữa. Bạn đang chạy nhiều phép và giữ lại phép đầu tiên đạt. Chương 13 đã cho thấy điều này với các nhóm: thử đủ nhiều cặp thì một báo động giả gần như chắc chắn đến ngay cả khi không có gì khác nhau. Những lối rẽ nhánh là cùng cái bẫy đó trong một lớp áo khác. Hai mươi phép thử mà không có hiệu ứng nào phía sau cho, tính trung bình, một phép vượt vạch 1 trên 20 do ngẫu nhiên, và phép đó chính là phép bạn sẽ báo cáo. @fig:f4-16-forking-paths vẽ một khu vườn nhỏ với bốn chỗ rẽ.

::: figure fig:f4-16-forking-paths {fig=f4-16-forking-paths width=0.9 alt="Một cái cây rẽ nhánh từ một gốc duy nhất ở bên trái, có đầu đề dữ liệu của bạn, thành nhiều lối. Ở chỗ rẽ thứ nhất các nhánh ghi trung bình hay trung vị. Ở chỗ rẽ tiếp theo, giữ hay bỏ giá trị ngoại lai. Ở chỗ tiếp theo, mọi con vật hay chia theo giới. Ở chỗ tiếp theo, giá trị thô hay thay đổi từ đầu. Các nhánh nhân lên thành mười sáu điểm cuối ở bên phải, mỗi điểm là một vòng tròn nhỏ. Mười lăm vòng tròn để trống và ghi không có ý nghĩa, còn một vòng, tới được bằng một bộ lựa chọn riêng vẽ bằng màu nhấn, được tô đặc, khoanh viền và ghi có ý nghĩa. Một nhãn bên cạnh viết lối bạn sẽ báo cáo. Một ghi chú viết đi đủ nhiều lối thì một lối vượt vạch do ngẫu nhiên."}
Khu vườn những lối rẽ nhánh. Bốn lựa chọn vô hại, mỗi lựa chọn là một chỗ rẽ, cho mười sáu cách phân tích một bảng dữ liệu. Khi cách xử lí không làm gì cả, ngẫu nhiên vẫn đưa chừng một trong mười sáu lối xuống dưới vạch. Một người đi các lối cho tới khi một lối đạt, rồi chỉ báo cáo lối đó, đã chạy nhiều phép thử và giữ lại đúng cái báo động giả.
:::

Cách đạt tới một kết quả có ý nghĩa như thế có một cái tên, dù nó được làm có chủ ý hay do trôi theo hi vọng. **P-hacking** là thử nhiều phân tích trên một tập dữ liệu rồi báo cáo phân tích cho giá trị p dưới vạch, trong khi để những phân tích kia không ai thấy. Nó có thể là nhiều phép đo, nhiều nhóm con, nhiều cách xử trí một giá trị lạ, hay lối ngó rồi dừng, tức thu dữ liệu cho tới khi giá trị p tụt xuống. Ở dạng nào cái hại cũng như nhau: giá trị p được báo cáo đếm một lối và giấu đi rằng nhiều lối đã được đi, nên nó nói giảm mức dễ dàng mà ngẫu nhiên tự nó đã có thể tạo ra kết quả.

Phần tệ nhất là mỗi bước đều cho cảm giác vô tội. Ít ai ngồi xuống viết ra hai mươi phép thử rồi khoanh phép may mắn. Người ta thử phân tích thứ nhất, không thấy gì, nghĩ ra một lí do hợp lẽ để thử phân tích khác, và dừng lại lần đầu tiên có gì đó hiện ra, tin rằng cái hiện ra là hiệu ứng. Các quyết định được đưa ra từng cái một, mỗi cái vì một lí do nghe đúng, mỗi cái bị lái bởi một thoáng nhìn vào dữ liệu. Sự lái đó là toàn bộ tổn hại, và nó vô hình trong bài báo cuối cùng, bài chỉ cho thấy một phép thử gọn gàng và không để lại dấu vết nào của khu vườn phía sau.

::: example ex:f4-16-how-common (Khu vườn phổ biến đến đâu)
Head và cộng sự dùng một chương trình để thu thập các giá trị p từ một kho lớn các bài báo mở và xem chúng dồn lại ở đâu [@head2015]. Nếu mỗi phép thử được báo cáo đều là một phép thử duy nhất đã định trước, thì các giá trị p ngay dưới vạch 1 trên 20 sẽ không nhiều hơn các giá trị ở dải bên cạnh. Thay vào đó họ thấy nhiều giá trị hơn ở ngay dưới vạch, đúng điều bạn chờ đợi khi các phân tích bị đẩy qua vạch rồi mới được báo cáo. Nghiên cứu không thể chỉ vào một bài báo nào và gọi nó là p-hacking, vì khu vườn không để lại dấu vết trong một báo cáo đơn lẻ. Dấu ấn chỉ hiện ra trong cả đống. Các tác giả cũng đánh giá rằng cái hại là vừa phải: thói quen này phổ biến, nhưng tác động của nó có vẻ yếu bên cạnh các hiệu ứng thật mà các bài báo đo được.
:::

Cách chữa không phải là ngừng khám phá. Khám phá dữ liệu là cách bạn tìm ra cái để nghiên cứu tiếp, và Chương 6 đã bảo bạn nhìn vào dữ liệu trước mọi phép thử. Cách chữa là giữ việc khám phá tách khỏi việc thử, và trung thực về việc bạn đã làm cái nào. Một kết quả từ một phép thử có tên trong kế hoạch mang theo tỉ lệ báo động giả của nó. Một kết quả tìm thấy bằng cách đi trong khu vườn là một manh mối, không phải một phát hiện, và từ trung thực cho nó là khám phá. Hãy nói bạn đã đi bao nhiêu lối, hoặc cố định một lối từ trước, và khu vườn mất đi sức đánh lừa bạn.

::: check chk:f4-16-count-false-alarms
Một phòng thí nghiệm chạy bốn mươi phép thử trên một tập dữ liệu trong đó không cách xử lí nào có hiệu ứng thật, mỗi phép ở vạch 1 trên 20. Bạn chờ đợi chừng bao nhiêu kết quả có ý nghĩa do ngẫu nhiên, và vì sao chỉ báo cáo những kết quả đó thì cho một bức tranh sai?
:::

::: check chk:f4-16-name-the-fork
Gọi tên hai chỗ rẽ trong phân tích một thí nghiệm hai nhóm đơn giản, nơi một người muốn có hiệu ứng có thể chọn cái nhánh giúp mình. Với mỗi chỗ, nói một báo cáo trung thực sẽ làm gì thay vào đó.
:::
