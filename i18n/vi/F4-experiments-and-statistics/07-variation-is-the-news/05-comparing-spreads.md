---
title: So sánh các độ trải
source: content/F4-experiments-and-statistics/07-variation-is-the-news/05-comparing-spreads.md
source_hash: 27d0c135
translator: agent:f4-ch07
reviewed_by: ""
---

Một độ lệch chuẩn mang đơn vị, và điều đó làm nó khó so sánh giữa các nhóm được đo trên các thang khác nhau. Lấy một lứa chuột có khối lượng trung bình \qty{25}{g} và một độ lệch chuẩn \qty{3}{g}, và một đàn voi có khối lượng trung bình \qty{4000}{kg} và một độ lệch chuẩn \qty{480}{kg}. Nhóm nào đa dạng hơn? Đàn voi có độ lệch chuẩn lớn hơn rất xa, 480 kilôgam so với ba gam, thế mà sẽ kì cục nếu nói đàn voi biến thiên nhiều hơn, vì một con vật lớn có mọi thứ lớn, kể cả một độ trải lớn. Bạn đang so sánh một độ trải đo bằng gam với một độ trải đo bằng kilôgam, trên những thân chênh nhau một trăm nghìn lần về khối lượng. Các độ lệch chuẩn thô không thể trả lời câu hỏi.

Cách chữa là đo độ trải như một phần của trung bình. Chia độ lệch chuẩn cho trung bình, và đơn vị triệt tiêu, để lại một số thuần nói độ trải lớn đến đâu bên cạnh thứ được đo. Đây là hệ số biến thiên. Với các con chuột nó là $\qty{3}{g} / \qty{25}{g} = 0.12$, và với đàn voi nó là $\qty{480}{kg} / \qty{4000}{kg} = 0.12$. Viết dưới dạng phần trăm, mỗi nhóm có một hệ số biến thiên 12 per cent. Trên nền công bằng này hai nhóm đa dạng như nhau: trong mỗi nhóm, một con vật điển hình nằm cách trung bình khoảng một phần mười của trung bình. Đàn voi chỉ có vẻ đa dạng hơn vì chúng lớn hơn.

::: definition def:f4-07-coefficient-of-variation (Hệ số biến thiên)
**Hệ số biến thiên** là độ lệch chuẩn chia cho trung bình, $s / \bar{x}$, thường cho dưới dạng phần trăm. Vì đơn vị triệt tiêu, nó là một số thuần, và nó cho bạn so sánh độ trải của hai nhóm được đo trên các thang khác nhau hay bằng các đơn vị khác nhau.
:::

Hệ số biến thiên xứng công của nó mỗi khi các thứ bạn so sánh nằm ở những kích thước khác nhau. Nó cho bạn hỏi liệu khối lượng của một cơ quan có biến thiên nhiều hơn khối lượng của cả cơ thể không, liệu một gen có được bật ổn định hơn một gen khác không, hay liệu một cách đo có nhất quán hơn ở các số đọc cao so với ở các số đọc thấp không. Trong mỗi trường hợp độ lệch chuẩn thô sẽ bị khác biệt về thang nhấn chìm, và tỉ số với trung bình lột bỏ điều đó. Nó là cách chuẩn để nói trong hai đại lượng, ở các kích thước khác nhau, cái nào được giữ chặt hơn.

::: check chk:f4-07-cv-compare
Một mẫu chuột sơ sinh có khối lượng trung bình \qty{1.5}{g} và một độ lệch chuẩn \qty{0.3}{g}. Một mẫu chuột trưởng thành có khối lượng trung bình \qty{25}{g} và một độ lệch chuẩn \qty{3}{g}. Tính hệ số biến thiên cho mỗi mẫu, và nói giai đoạn nào của đời có khối lượng đa dạng hơn so với kích thước của nó.
:::

Hệ số biến thiên có giới hạn của nó, và chúng đáng nêu tên. Nó cần một trung bình dương rõ ràng và được đo trên một thang thật với một số không thật, nên nó hợp với khối lượng, chiều dài và số đếm nhưng không hợp với một đại lượng như nhiệt độ theo độ Celsius, mà số không là chuyện chọn. Khi trung bình nằm gần không thì tỉ số bùng lên và nghĩa chẳng bao nhiêu. Và như mọi tóm tắt nó giấu hình dáng của độ trải; hai nhóm có cùng hệ số biến thiên vẫn có thể khác nhau ở chỗ tán xạ của chúng đều hay lệch. Tuy vậy, dùng trên các đại lượng nó hợp, nó là câu trả lời rõ ràng cho một câu hỏi rõ ràng: đặt bên cạnh các thứ lớn đến đâu, nhóm nào biến thiên nhiều hơn?

::: check chk:f4-07-cv-limits
Cho một đại lượng mà hệ số biến thiên sẽ không phải một thước đo độ trải hợp lí, và nói vì sao. Rồi cho một cặp đại lượng, ở các kích thước khác nhau, mà nó sẽ là cách đúng để so sánh chúng đa dạng đến đâu.
:::
