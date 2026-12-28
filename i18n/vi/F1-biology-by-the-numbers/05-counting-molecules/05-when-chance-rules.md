---
title: Khi may rủi quyết định
source: content/F1-biology-by-the-numbers/05-counting-molecules/05-when-chance-rules.md
source_hash: 1f3db788
translator: agent:f1-ch05
reviewed_by: ""
---

Một nồng độ đo được là một con số trung thực, nhưng nó là một trung bình. Nó là một trung bình trên nhiều tế bào, vì phép đo lấy cả một quần thể cùng lúc, và một trung bình trên nhiều khoảnh khắc, vì một phân tử được tạo ra và phá vỡ suốt. Khi số đếm mỗi tế bào lớn, trung bình mô tả mọi tế bào tốt. Khi số đếm nhỏ, nó không mô tả tốt. Một tế bào với trung bình một bản không chứa một bản ở mọi khoảnh khắc. Nó chứa không bản ở vài khoảnh khắc, một ở những khoảnh khắc khác, và hai thỉnh thoảng, và trung bình trên chúng là một.

Đây là sự trung thực đằng sau quy tắc nanômôlan. Quy tắc nói một nanômôlan là khoảng một phân tử trong một vi khuẩn, và điều đó đúng trên trung bình. Nhưng một tế bào đơn lẻ ở một khoảnh khắc đơn lẻ có thể chứa không phân tử nào, hoặc hai, và may rủi quyết định cái nào. Ở nanômôlan, việc một phản ứng có thể xảy ra hay không là chuyện may rủi, vì một phân tử duy nhất lèo lái nó có thể có mặt hoặc không. Nồng độ mịn màng là một hư cấu tiện lợi chỉ đúng khi số đếm lớn.

May rủi chia phân tử ra theo một khuôn mẫu đã biết. Khi phân tử được tạo ra và phá vỡ một cách ngẫu nhiên và không dính vào nhau, số đếm trong một tế bào tuân theo khuôn mẫu mà nhà vật lý Siméon Poisson đã mô tả, và hai sự thật đơn giản của khuôn mẫu ấy là tất cả những gì bạn cần. Thứ nhất, độ tản điển hình trong số đếm từ tế bào này sang tế bào khác là khoảng căn bậc hai của số đếm trung bình. Thứ hai, tỉ lệ tế bào không chứa gì là khoảng $e$ lũy thừa trừ số đếm trung bình.

::: remark rem:f1-05-poisson (Hai sự thật về một số đếm nhỏ)
Khi một phân tử được tạo ra và phá vỡ một cách ngẫu nhiên, với số đếm trung bình $\bar{N}$ mỗi tế bào, độ tản trong số đếm từ tế bào này sang tế bào khác là khoảng $\sqrt{\bar{N}}$, và tỉ lệ tế bào không có bản nào là khoảng $e^{-\bar{N}}$. Vậy độ tản tương đối, độ tản chia cho trung bình, là khoảng $1/\sqrt{\bar{N}}$. Một số đếm lớn thì ổn định: ở $\bar{N} = \qty{1e8}{}$ độ tản tương đối là khoảng một phần mười nghìn. Một số đếm nhỏ thì lởm chởm: ở $\bar{N} = \qty{1}{}$ độ tản lớn ngang chính trung bình.
:::

Đặt trung bình ở một bản, trường hợp nanômôlan, và độ tản rõ mồn một.

::: estimate est:f1-05-empty-cells (Bao nhiêu tế bào không chứa gì?)
Lấy một số đếm trung bình $\bar{N} = \qty{1}{}$ bản, trường hợp nanômôlan trong một *E. coli*. Tỉ lệ tế bào không chứa bản nào là khoảng
$$ f = e^{-\bar{N}} = e^{-1} \approx \qty{0.37}{}. $$
Vậy khi trung bình là một bản, khoảng một phần ba tế bào không chứa gì ở khoảnh khắc ấy, khoảng một phần ba chứa một, và phần còn lại chứa hai hoặc hơn. Không tế bào nào chứa "một phẩy không" bản. Trung bình bằng một được trải ra trên các số nguyên, và một phần lớn tế bào thì rỗng.
:::

Đây không phải một lỗi trong phép đo. Đó là ý nghĩa của một số đếm nhỏ. @fig:f1-05-chance vẽ nó: một cánh đồng tế bào với trung bình một bản mỗi tế bào, một số rỗng và một số có hai hoặc ba, bên cạnh một cánh đồng với một trung bình lớn, nơi mọi tế bào trông giống nhau. Số đếm lớn giấu đi hạt của nó; số đếm nhỏ phơi nó ra.

::: figure fig:f1-05-chance {fig=f1-05-chance width=0.85 alt="Hai cánh đồng tế bào cạnh nhau, mỗi cánh đồng là một lưới mười sáu ô bo tròn nhỏ đại diện cho tế bào, với các chấm bên trong là phân tử. Bên trái, trung bình một bản mỗi tế bào: các ô khác nhau, một số rỗng, một số có một chấm, một vài có hai hoặc ba, nên cánh đồng trông lởm chởm. Một nhãn ghi trung bình một bản, khoảng một phần ba rỗng. Bên phải, một trung bình lớn: mỗi ô chứa một đám chấm dày, gần bằng nhau, nên cánh đồng trông đồng đều. Một nhãn ghi trung bình lớn, mọi tế bào như nhau. Bức tranh cho thấy rằng một số đếm nhỏ tản từ tế bào này sang tế bào khác trong khi một số đếm lớn trông giống nhau khắp nơi."}
May rủi quyết định khi số đếm nhỏ. Bên trái, các tế bào với trung bình một bản mỗi tế bào: khoảng một phần ba không chứa gì, một phần ba chứa một, và phần còn lại chứa hai hoặc hơn, nên cánh đồng lởm chởm. Bên phải, các tế bào với một trung bình lớn: mọi tế bào trông giống nhau, vì độ tản tương đối co lại khi số đếm tăng.
:::

Kính hiển vi phân tử đơn lẻ ở phần mở đầu đã làm cho điều này thấy được trong một vi khuẩn sống.

::: evidence ev:f1-05-single-molecule (Có phải mọi tế bào chứa cùng số bản?)
*Câu hỏi.* Khi một protein nằm ở một nồng độ trung bình thấp, mọi tế bào có chứa cùng một số đếm, hay số đếm tản từ tế bào này sang tế bào khác?

*Phương pháp.* Taniguchi và cộng sự gắn mỗi protein trong hơn một nghìn protein của *E. coli* bằng một dấu huỳnh quang và đếm phân tử trong mỗi tế bào trong nhiều tế bào đơn lẻ, mỗi lần một phân tử [@taniguchi2010].

*Đối chứng.* Lấy trung bình các số đếm từng tế bào tái tạo đúng nồng độ đo trên cả khối quần thể, nên các số đếm từng tế bào đang đọc cùng một đại lượng như phép đo thông thường.

*Kết quả.* Số đếm tản từ tế bào này sang tế bào khác. Các protein hiện diện ở số bản trung bình thấp cho thấy độ tản tương đối lớn nhất, với một độ tản gần căn bậc hai của trung bình, đúng như một sự chia ngẫu nhiên dự đoán.

*Loại trừ.* Độ tản loại trừ hình ảnh tế bào như một dung dịch mịn màng trong đó mọi số bản bằng trung bình. Ở một số đếm thấp, trung bình là một tâm, không phải một mô tả của từng tế bào.

*Còn bỏ ngỏ.* Phép đo tự nó không nói tế bào kìm giữ bao nhiêu phần của độ tản, và dùng bao nhiêu phần như một tín hiệu. Đó là nghiên cứu về nhiễu trong biểu hiện gene, được bàn ở các tập sau.
:::

Vậy hãy đọc một nồng độ đo được với hạt của nó trong tâm trí. Ở milimôlan, số đếm là một đám đông và trung bình chính là tế bào. Ở nanômôlan, số đếm là một nhúm và trung bình là một tâm mà không tế bào đơn lẻ nào cần nằm đúng trên đó. Điều này trả lời câu hỏi Dự đoán thứ hai: hai bài báo tốt có thể nhất trí rằng một yếu tố phiên mã trung bình một nanômôlan, mà các tế bào vẫn không cần chứa cùng một số, vì ở khoảng một bản số đếm bị may rủi quyết định. Phát biểu trung thực không phải "mỗi tế bào chứa một bản" mà là "các tế bào chứa khoảng một bản trên trung bình, và độ tản lớn ngang trung bình."

::: check chk:f1-05-average
Một protein trung bình một bản mỗi tế bào trên cả một quần thể. Một bạn cùng lớp viết "vậy mỗi tế bào có một bản." Vì sao điều này sai, và phát biểu trung thực là gì?
:::

::: check chk:f1-05-spread
Độ tản tương đối trong một số đếm là khoảng $1/\sqrt{\bar{N}}$. Hãy tính nó cho một trung bình \qty{100}{} bản và cho một trung bình \qty{1e6}{} bản. Vì sao một số đếm lớn trông ổn định?
:::

::: check chk:f1-05-why-chance
Vì sao việc một phản ứng có xảy ra hay không "trở thành chuyện may rủi" ở nanômôlan, trong khi không như vậy ở milimôlan? Dùng các số đếm bạn tìm được ở @sec:from-molar-to-copies.
:::
