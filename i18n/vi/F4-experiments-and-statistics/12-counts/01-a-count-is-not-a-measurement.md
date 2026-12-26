---
title: Một số đếm không phải một phép đo
source: content/F4-experiments-and-statistics/12-counts/01-a-count-is-not-a-measurement.md
source_hash: 55f8e65a
translator: agent:f4-ch12
reviewed_by: ""
---

Gieo một khay hạt và chờ. Một số mọc lên và một số không. Bạn không có thang nào để đọc và không có trung bình nào để lấy. Thứ bạn có là hai con đếm: số hạt nảy mầm và số không. Giả sử 150 trong 200 hạt mọc lên. Tóm tắt tự nhiên không phải một trung bình mà là một tỉ lệ, phần của toàn thể rơi vào một nhóm. Ở đây tỉ lệ nảy mầm là 150 trong 200, bằng 0.75, hay 75 trong mỗi 100 hạt. Tỉ lệ này, một số đếm chia cho tổng mà nó đến từ đó, là tóm tắt hợp với một số đếm.

::: definition def:f4-12-proportion (Một tỉ lệ)
Một **tỉ lệ** là một số đếm trong một nhóm chia cho tổng số đếm qua tất cả các nhóm, nên nó là một phần giữa 0 và 1. Với một mẫu gồm $n$ đơn vị, tỉ lệ mẫu $\hat{p}$ là số đếm trong nhóm được quan tâm chia cho $n$. Nó là tóm tắt số đếm trả lời câu hỏi "phần nào?", như một trung bình trả lời "trung bình bao nhiêu?".
:::

Một tỉ lệ là một phỏng đoán về một sự thật bạn không thấy được. Con số 0.75 của khay này không phải là tỉ lệ nảy mầm của lô hạt. Nó là một mẫu 200 lấy từ lô đó, và một khay 200 thứ hai từ cùng lô sẽ cho một tỉ lệ hơi khác. Tỉ lệ mang độ bất định, theo cùng cách trung bình mẫu của Chương 8 đã mang, và vì cùng lí do: bạn đo một mẫu, không phải toàn thể. Nên một tỉ lệ đứng riêng là nửa bản báo cáo. Nửa còn lại là tỉ lệ mẫu có khả năng nằm cách sự thật bao xa.

Độ tản đó có một công thức, sai số chuẩn của một tỉ lệ. Nó đóng vai mà sai số chuẩn của trung bình đã đóng cho phép đo, và được đọc theo cùng cách: nó là khoảng cách có khả năng giữa tỉ lệ mẫu và tỉ lệ thật.

::: definition def:f4-12-proportion-se (Sai số chuẩn của một tỉ lệ)
Với một mẫu gồm $n$ đơn vị độc lập với tỉ lệ mẫu $\hat{p}$, sai số chuẩn của tỉ lệ là
$$ \mathrm{SE} = \sqrt{\frac{\hat{p}\,(1 - \hat{p})}{n}}. $$
Nó đo tỉ lệ mẫu có khả năng nằm cách tỉ lệ thật bao xa. Như sai số chuẩn của một trung bình, nó giảm khi mẫu lớn lên, vì $n$ ở mẫu số.
:::

Đọc công thức để thấy hình dạng của nó. Tử số, $\hat{p}\,(1 - \hat{p})$, lớn nhất khi $\hat{p}$ gần một nửa, nơi nhóm chia đều và một số đếm bất định nhất, và nó co về không khi tỉ lệ gần 0 hoặc 1, nơi hầu như mọi đơn vị rơi cùng một hướng và còn ít thứ để biến thiên. Mẫu số, $n$, lớn lên theo mẫu, nên một mẫu lớn hơn giữ tỉ lệ chặt hơn, và độ giảm đi theo căn bậc hai của $n$, như nó đã làm cho trung bình. Một tỉ lệ từ 20 đơn vị là một phỏng đoán lỏng; cùng tỉ lệ đó từ 2000 đơn vị là một phỏng đoán chắc.

::: example ex:f4-12-germination (Tỉ lệ nảy mầm và độ tản của nó)
Trong $n = 200$ hạt, 150 nảy mầm, nên tỉ lệ mẫu là $\hat{p} = 150 / 200 = 0.75$. Sai số chuẩn là
$$ \mathrm{SE} = \sqrt{\frac{0.75 \times 0.25}{200}} = \sqrt{0.0009375} = 0.031. $$
Một khoảng 95 phần trăm thô vươn khoảng hai sai số chuẩn mỗi phía, $0.75 \pm 2 \times 0.031$, từ 0.69 đến 0.81. Nên tỉ lệ nảy mầm thật của lô có khả năng nằm giữa khoảng 69 và 81 trong mỗi 100 hạt. Báo cáo tỉ lệ cùng khoảng của nó, không bao giờ báo cáo tỉ lệ đứng riêng.
:::

::: check chk:f4-12-proportion
Một khảo sát thấy 36 trong 400 con bọ cánh cứng mang một vệt cánh sẫm. Tính tỉ lệ mẫu mang vệt, và sai số chuẩn của nó. Rồi cho một khoảng 95 phần trăm thô, hai sai số chuẩn mỗi phía.
:::

Một tỉ lệ và sai số chuẩn của nó tóm tắt một số đếm, như một trung bình và sai số chuẩn của nó đã tóm tắt một tập phép đo. Phần còn lại của chương hỏi câu khó hơn. Khi bạn có một con đếm trong nhiều nhóm, làm sao kiểm định xem nó có khớp với một tỉ lệ bạn kì vọng, hay hai cách phân nhóm có đi cùng nhau? Cho việc đó bạn thôi so với một sự thật đơn lẻ và bắt đầu so các số đếm bạn thấy với các số đếm bạn sẽ kì vọng. Mục tiếp dựng phép so sánh đó.
