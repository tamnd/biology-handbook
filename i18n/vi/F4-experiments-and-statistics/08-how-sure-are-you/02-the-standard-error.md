---
title: Sai số chuẩn
source: content/F4-experiments-and-statistics/08-how-sure-are-you/02-the-standard-error.md
source_hash: b16aadbf
translator: agent:f4-ch08
reviewed_by: ""
---

Độ tản của trung bình có một cái tên và một công thức. Tên là **sai số chuẩn** của trung bình, và công thức nói nó bằng độ lệch chuẩn của dữ liệu chia cho căn bậc hai của cỡ mẫu.

::: definition def:f4-08-standard-error (Sai số chuẩn của trung bình)
**Sai số chuẩn** của một trung bình là độ lệch chuẩn của trung bình mẫu qua các mẫu lặp lại. Với một mẫu gồm $n$ đơn vị độc lập có độ lệch chuẩn $s$, nó là
$$\mathrm{SE} = \frac{s}{\sqrt{n}}.$$
Nó đo trung bình mẫu có khả năng nằm cách trung bình thật bao xa. Nó giảm khi mẫu lớn lên, vì căn của cỡ mẫu nằm dưới mẫu số.
:::

Đọc công thức chậm thôi, vì nó chứa cả ý tưởng. Trên đỉnh là $s$, độ tản của các đơn vị riêng lẻ. Nếu các lá biến thiên nhiều, trung bình của vài lá là một ước đoán lung lay, nên một $s$ lớn làm một sai số chuẩn lớn. Phía dưới là $\sqrt{n}$, căn bậc hai của cỡ mẫu. Khi bạn đo thêm đơn vị, mẫu số lớn lên, và sai số chuẩn giảm. Cái căn là phần phải giữ chặt: sai số chuẩn giảm không theo cỡ mẫu mà theo căn bậc hai của nó, chậm hơn.

Cái căn đến từ cách các phương sai cộng lại. Phương sai là bình phương của độ lệch chuẩn, và với các phép đo độc lập thì phương sai của một tổng là tổng các phương sai.

::: proposition prop:f4-08-variance-of-mean (Phương sai của một trung bình)
Cho $n$ phép đo độc lập, mỗi phép đo có phương sai $\sigma^2$. Khi đó trung bình của chúng có phương sai $\sigma^2/n$.
:::

::: proof
Các phép đo độc lập, nên phương sai của chúng cộng lại, và tổng có phương sai $n\sigma^2$. Trung bình là tổng chia cho $n$, và phép chia đó chia phương sai cho $n^2$. Kết quả là $n\sigma^2/n^2 = \sigma^2/n$.
:::

::: lean prop:f4-08-variance-of-mean
:::

Lấy căn bậc hai của $\sigma^2/n$ và bạn có $\sigma/\sqrt{n}$. Bạn không biết $\sigma$, độ lệch chuẩn của quần thể, nên sai số chuẩn đặt độ lệch chuẩn $s$ của mẫu vào chỗ của nó.

Cái căn bậc hai ấy có một cái giá rõ ràng. Để giảm một nửa sai số chuẩn, bạn không nhân đôi mẫu, bạn tăng gấp bốn, vì bạn phải nhân đôi cái căn và căn của bốn là hai. @fig:f4-08-root-n vẽ sự giảm. Đường cong tụt dốc lúc đầu, nên vài đơn vị thêm đầu tiên mua được nhiều phần chắc chắn, rồi nó phẳng ra, nên đơn vị thứ một trăm mua được ít hơn nhiều so với đơn vị thứ mười. Một nghiên cứu muốn nắm trung bình rất chặt phải trả bằng đơn vị, gấp bốn lần cho mỗi lần giảm một nửa, và đến một lúc nào đó cái giá không đáng trả.

::: figure fig:f4-08-root-n {fig=f4-08-root-n width=0.8 alt="Một đường cong trên các trục. Trục ngang là cỡ mẫu n, từ 1 đến 100. Trục đứng là sai số chuẩn. Đường cong bắt đầu cao ở n nhỏ, tụt dốc đến khoảng n bằng 10, rồi phẳng ra và bò xuống chậm về bên phải. Bốn điểm được đánh dấu bằng đường nét đứt: ở n bằng 4 sai số chuẩn bằng một nửa giá trị ở n bằng 1, ở n bằng 16 nó bằng một phần tư, ở n bằng 64 nó bằng một phần tám. Một ghi chú viết để giảm một nửa sai số chuẩn, tăng mẫu gấp bốn."}
Sai số chuẩn theo cỡ mẫu. Nó giảm theo căn bậc hai của cỡ mẫu, nên tụt nhanh với vài đơn vị đầu rồi phẳng ra. Mỗi lần giảm một nửa sai số chuẩn tốn gấp bốn lần mẫu, đánh dấu ở 4, 16 và 64.
:::

::: example ex:f4-08-work-it-out (Sai số chuẩn của đàn cá)
25 con cá ở phần trước có độ lệch chuẩn \qty{10}{g}. Căn bậc hai của 25 là 5, nên sai số chuẩn của trung bình là $\qty{10}{g} / 5 = \qty{2}{g}$. Trung bình mẫu \qty{40}{g} có khả năng nằm trong vài gam quanh trung bình thật. Với một mẫu 2500 con cá cùng độ tản, cái căn là 50, nên sai số chuẩn là $\qty{10}{g} / 50 = \qty{0.2}{g}$, chặt gấp mười lần, mua bằng số cá gấp một trăm lần.
:::

Một lời về phân bố mẫu, thứ mà sai số chuẩn mô tả. Hãy tưởng tượng rút mẫu $n$ đơn vị của bạn lần này qua lần khác, mỗi lần tính trung bình, và dựng một biểu đồ cột của tất cả các trung bình ấy. Biểu đồ cột đó là phân bố mẫu của trung bình. Tâm của nó nằm ở trung bình thật, và độ tản của nó là sai số chuẩn. Trên thực tế bạn không bao giờ vẽ nó, vì bạn lấy một mẫu, không phải hàng nghìn. Sức mạnh của công thức là nó trao cho bạn độ tản của cái biểu đồ tưởng tượng ấy từ một mẫu bạn thực sự lấy, chỉ dùng $s$ và $n$.

::: check chk:f4-08-compute-se
Một mẫu 100 con bọ cánh cứng có chiều dài cánh trung bình \qty{8.0}{mm} và độ lệch chuẩn \qty{1.5}{mm}. Hãy tính sai số chuẩn của trung bình. Rồi nói bạn cần một mẫu lớn bao nhiêu để giảm một nửa sai số chuẩn đó.
:::

Hai điều lưu ý trước bước sau. Thứ nhất, cái $n$ trong công thức là số đơn vị độc lập, các lần lặp sinh học ở Chương 4, không phải số lần đo. Nếu bạn đo một lá mười lần, $n$ là một, không phải mười, và không lượng đo lại nào làm nhỏ sai số chuẩn. Thứ hai, công thức cho sai số chuẩn của một trung bình. Các đại lượng khác, như một trung vị hay một tỉ lệ, có sai số chuẩn riêng với công thức riêng, và các chương sau dựng vài cái. Hiện giờ, trung bình là đủ, vì nó gánh phần lớn việc trong sinh học.
