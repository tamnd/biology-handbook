---
title: Một phép tính cỡ mẫu
source: content/F4-experiments-and-statistics/15-how-many/05-a-sample-size-calculation.md
source_hash: e581b837
translator: agent:f4-ch15
reviewed_by: ""
---

Bây giờ ghép các mảnh lại và tính ra một con số. Nhiệm vụ là nhiệm vụ thường gặp: một so sánh hai nhóm, một đối chứng và một cách xử lí, với mức ý nghĩa và lực mục tiêu cố định bởi quy ước và cỡ hiệu ứng đặt bởi sinh học. Bạn giải một quan hệ ra cỡ mẫu, số trong mỗi nhóm.

Với các lựa chọn thường lệ, một mức ý nghĩa năm trên một trăm, hai phía, và một lực mục tiêu 0,80, quan hệ đầy đủ co lại thành một quy tắc ngắn đủ tốt cho việc lập kế hoạch. Số bạn cần trong mỗi nhóm là chừng mười sáu chia cho bình phương của cỡ hiệu ứng.

::: definition def:f4-15-rule-of-sixteen (Một quy tắc cho cỡ mẫu hai nhóm)
Với một so sánh hai nhóm ở mức năm trên một trăm, hai phía, với một lực mục tiêu 0,80, số đơn vị cần trong mỗi nhóm là chừng
$$ n = \frac{16}{\delta^2}, $$
trong đó $\delta$ là cỡ hiệu ứng, khác biệt đáng phát hiện theo đơn vị độ trải. Số 16 đứng thay cho mức ý nghĩa và lực mục tiêu cùng nhau; một lực mục tiêu cao hơn, hay một mức chặt hơn, sẽ nâng nó lên. Quy tắc giả định các phép đo xấp xỉ chuẩn và hai nhóm bằng cỡ [@lehr1992; @cohen1988].
:::

Quy tắc nói trong một dòng điều mà đường cong lực nói trong một bức tranh: cỡ mẫu lớn lên theo bình phương của một trên cỡ hiệu ứng, nên giảm một nửa hiệu ứng bạn muốn bắt thì tốn gấp bốn lần số đơn vị. Hiệu ứng nhỏ thì đắt. Đó là vì sao gọi tên hiệu ứng đáng tìm nhỏ nhất, và không nhỏ hơn, là bước đầu tiên và quan trọng nhất của việc lập kế hoạch.

::: example ex:f4-15-the-calculation (Cần bao nhiêu con cá cho thử nghiệm thức ăn?)
Lập kế hoạch thử nghiệm thức ăn cá. Cái nâng khối lượng trung bình nhỏ nhất đáng với giá thức ăn là \qty{2}{g}, và hồ sơ cũ đặt độ lệch chuẩn của khối lượng cá ở \qty{4}{g}, nên cỡ hiệu ứng đáng phát hiện là $\delta = 0.5$. Ở mức năm trên một trăm với một lực mục tiêu 0,80, quy tắc cho
$$ n = \frac{16}{\delta^2} = \frac{16}{0.25} = 64 $$
con cá trong mỗi nhóm, nên 128 con cá tất cả. Đây là cái nhóm chừng sáu mươi tư mà đường cong lực của mục trước cắt qua mục tiêu. Nếu một số con cá có khả năng chết hay mất trước lúc kết thúc, bạn nâng số đếm lên để trừ hao. Với một phần mười bị mất, bạn chia cho phần còn lại, $64 / 0.9 = 71.1$, và làm tròn lên thành 72 trong mỗi nhóm.
:::

Các bước đáng nêu riêng ra, vì chúng là như nhau cho bất kì nghiên cứu hai nhóm nào. Thứ nhất, cố định mức ý nghĩa, gần như luôn năm trên một trăm. Thứ hai, chọn một lực mục tiêu, thường 0,80, cao hơn khi một lần bỏ sót sẽ tốn kém. Thứ ba, gọi tên khác biệt đáng phát hiện nhỏ nhất và độ trải bạn kì vọng, từ dữ liệu cũ hay một nghiên cứu thí điểm, và chia để có cỡ hiệu ứng. Thứ tư, đặt cỡ hiệu ứng vào quy tắc, hoặc vào phần mềm hay một bảng, để có số trong mỗi nhóm. Thứ năm, làm tròn lên và thêm một lề cho số đơn vị mất dọc đường.

::: example ex:f4-15-smaller-effect (Cái giá của một hiệu ứng nhỏ hơn)
Giả sử thử nghiệm phải bắt một cái nâng chỉ \qty{1}{g} đối với cùng độ trải \qty{4}{g}, nên $\delta = 0.25$. Quy tắc bây giờ cho
$$ n = \frac{16}{\delta^2} = \frac{16}{0.0625} = 256 $$
con cá trong mỗi nhóm, gấp bốn lần so với hiệu ứng \qty{2}{g}. Cắt một nửa hiệu ứng đáng phát hiện đã nhân cái giá lên bốn lần, luật bình phương đang làm việc. Một nghiên cứu không thể thu 256 con cá trong mỗi nhóm thì hoặc phải chấp nhận rằng nó chỉ có thể phát hiện các hiệu ứng lớn hơn, hoặc không chạy.
:::

Một lời về điều quy tắc bỏ sót. Nó được dựng cho hai nhóm bằng nhau của các phép đo xấp xỉ chuẩn so bằng một phép thử t. Các thiết kế khác, như một so sánh các tỉ lệ từ Chương 12, một nghiên cứu ghép cặp từ Chương 11, hay nhiều nhóm của Chương 13, có công thức riêng, và phần mềm hay các bảng của Cohen xử lí chúng [@cohen1988]. Độ trải bạn đặt vào tự nó là một phỏng đoán, nên một nghiên cứu thí điểm hay một giá trị đã công bố làm cho kế hoạch trung thực. Dù vậy, một ý tưởng duy nhất đúng qua mọi thiết kế: quyết định hiệu ứng đáng tìm và lực bạn cần trước nghiên cứu, và để chúng đặt ra cỡ của nó.

::: check chk:f4-15-recompute
Một thử nghiệm cây so sánh một đối chứng và một cách xử lí và đặt hiệu ứng đáng giá nhỏ nhất ở một phần ba độ lệch chuẩn, nên $\delta$ chừng 0,33. Dùng quy tắc mười sáu, tính đại khái cần bao nhiêu cây trong mỗi nhóm cho một lực 0,80 ở mức năm trên một trăm.
:::

Điều này khép lại chương. Bây giờ bạn có thể nói lực là gì, đo một hiệu ứng so với độ trải của nó, thấy bốn đại lượng khóa với nhau, đọc đường cong lực, và tính một nghiên cứu hai nhóm phải lớn thế nào. Chương kế tiếp quay sang bản báo cáo trung thực, nơi bạn nói điều bạn đã lên kế hoạch, kể cả cỡ mẫu này, trước khi bạn nhìn vào dữ liệu.
