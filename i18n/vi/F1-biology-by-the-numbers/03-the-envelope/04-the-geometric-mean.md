---
title: Trung bình nhân
source: content/F1-biology-by-the-numbers/03-the-envelope/04-the-geometric-mean.md
source_hash: 9578c0ea
translator: agent:f1-ch03
reviewed_by: ""
---

Bạn có một thấp và một cao cho mỗi thừa số, và phép nhân muốn một con số cho mỗi cái. Con số đơn nào thay tốt nhất cho một thấp là 20 và một cao là 80? Đáp án hiển nhiên, trung bình thường, là sai cho một phỏng đoán, và thấy được vì sao là cốt lõi của chương này. Trung bình thường của 20 và 80 là 50. Nhưng hãy nghĩ theo tỉ số, như một phỏng đoán phải nghĩ. Từ 20 lên 50 là một hệ số 2,5; từ 50 lên 80 là một hệ số 1,6. Vậy 50 hoàn toàn không ở giữa: nó nằm gần cao hơn nhiều so với thấp khi bạn đo theo tỉ số, cách duy nhất trung thực để đo một phỏng đoán thô. Con số nằm thật sự giữa chúng, cùng một hệ số trên thấp như dưới cao, là trung bình nhân.

::: definition def:f1-03-geometric-mean (Trung bình nhân)
**Trung bình nhân** của hai số dương, một thấp $a$ và một cao $b$, là căn bậc hai của tích của chúng, viết $\sqrt{a \times b}$. Nó là giá trị đơn nằm cùng một hệ số trên thấp như dưới cao: nếu trung bình nhân là $g$, thì $g / a$ bằng $b / g$. Với những con số trải qua các luỹ thừa của mười, như một phỏng đoán thấp và một phỏng đoán cao, nó là cái giữa trung thực, nơi trung bình thường $(a + b)/2$ không phải.
:::

Với nhánh con, với một thấp là 20 và một cao là 80, trung bình nhân là con số làm việc bạn sẽ nhân.

::: estimate est:f1-03-geometric-mean (Cái giữa của một thấp và một cao)
Trung bình nhân của thấp, 20, và cao, 80, là
$$ N = \sqrt{20 \times 80} = 40. $$
Hãy kiểm rằng 40 là cái giữa thật theo tỉ số: từ 20 lên 40 là một hệ số 2, và từ 40 lên 80 là một hệ số 2, như nhau cả hai phía. Trung bình thường, 50, trượt phép kiểm này, nằm một hệ số 2,5 trên thấp nhưng chỉ 1,6 dưới cao. Vậy 40, không phải 50, là con số để mang tiếp cho thừa số này.
:::

@fig:f1-03-geometric-mean đặt hai loại trung bình trên cùng một thang, vẽ theo tỉ số. Trung bình nhân nằm ở giữa dải; trung bình thường bị kéo về phía cao, vì trung bình thường nghe theo cỡ của các con số còn một phỏng đoán chỉ quan tâm tới tỉ số của chúng.

::: figure fig:f1-03-geometric-mean {fig=f1-03-geometric-mean width=0.85 alt="Một thang vẽ theo tỉ số, nên các khoảng bằng nhau là các hệ số bằng nhau, đánh dấu tại 20, 40 và 80. Một dải chạy từ thấp tại 20 tới cao tại 80. Trung bình nhân, 40, nằm đúng giữa dải, với một hệ số hai về mỗi phía đánh dấu bằng những mũi tên bằng nhau. Trung bình thường, 50, được đánh dấu bên phải 40, gần đầu cao hơn, ghi là bị kéo về phía cao."}
Hai cái giữa của một thấp và một cao. Trên một thang theo tỉ số, trung bình nhân của 20 và 80 nằm chính giữa tại 40, một hệ số hai từ mỗi đầu. Trung bình thường, 50, nằm lệch tâm, gần cao hơn. Với một phỏng đoán, cái quan tâm tới tỉ số, trung bình nhân là cái giữa trung thực.
:::

Lí do rõ nhất trên một thang các luỹ thừa của mười, thang các cỡ của Chương 1. Ở đó trung bình nhân là điểm giữa giản dị.

::: remark rem:f1-03-log-midpoint (Trung bình nhân trên một thang lôga)
Trên một thang lôgarit, nơi một con số được đặt theo luỹ thừa của mười của nó, trung bình nhân của một thấp và một cao nằm đúng nửa đường giữa chúng. Đây là một mẩu toán ngắn:
$$ \log \sqrt{a \times b} = \tfrac{1}{2}(\log a + \log b), $$
và vế phải là điểm giữa thường của hai lôgarit. Vậy lấy trung bình nhân của hai con số là cùng một hành động với lấy trung bình thường của vị trí của chúng trên thang các cỡ. Người bạn đồng hành hình thức của sách phát biểu và chứng minh điều này như một định lí nhỏ; ở đây thấy được rằng trung bình nhân là cái giữa tự nhiên mỗi khi một đại lượng được đặt theo bậc độ lớn của nó là đủ.
:::

Điều này trả lời câu hỏi Dự đoán thứ hai. Với một thấp là 10 và một cao là 1000, con số đơn trung thực không phải trung bình thường, 505, cái bị kéo tận lên cao. Nó là trung bình nhân, $\sqrt{10 \times 1000} = 100$, cái nằm một hệ số mười trên thấp và một hệ số mười dưới cao, điểm giữa giản dị của ba bậc 10, 100 và 1000. Mỗi khi thấp và cao của bạn cách nhau vài hệ số, hãy với tới trung bình nhân, và con số làm việc của bạn sẽ là con số mà một người đọc trung thực cũng sẽ chọn.

::: check chk:f1-03-gmean-vs-mean
Phỏng đoán thấp của bạn là 2 và phỏng đoán cao của bạn là 200. Hãy tính cả trung bình thường lẫn trung bình nhân. Cái nào nằm cùng một hệ số từ mỗi đầu, và theo hệ số bao nhiêu?
:::

::: check chk:f1-03-log-midpoint
Hãy giải thích, dùng ý tưởng thang các cỡ từ Chương 1, vì sao lấy trung bình nhân của một thấp và một cao là cùng một điều với đứng nửa đường giữa chúng trên thang.
:::
