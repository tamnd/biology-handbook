---
title: Độ lệch và phương sai
source: content/F4-experiments-and-statistics/07-variation-is-the-news/02-the-deviation-and-the-variance.md
source_hash: 5cb19aff
translator: agent:f4-ch07
reviewed_by: ""
---

Bắt đầu với khoảng cách của mỗi số đo tới trung bình. Với một số đo $x$ và một trung bình $\bar{x}$, khoảng cách này là độ lệch, $x - \bar{x}$. Nó dương với một số đo trên trung bình và âm với một số đo dưới. Lấy lại năm lá, 8, 9, 10, 11, 12, với trung bình $\bar{x} = \qty{10}{cm}$. Các độ lệch là $-2$, $-1$, $0$, $+1$, $+2$ xentimét. Một lá ngắn hơn trung bình hai xentimét có độ lệch \qty{-2}{cm}, một lá dài hơn hai xentimét có độ lệch \qty{+2}{cm}, và lá ở trung bình có độ lệch bằng không.

Giờ bạn muốn một con số tổng kết các độ lệch này lớn đến đâu. Ý đầu tiên, cộng chúng lại, hỏng ngay. Các độ lệch của năm lá cộng lại thành $-2 - 1 + 0 + 1 + 2 = 0$. Đây không phải rủi. Các độ lệch luôn cộng lại bằng không, với bất kì tập số nào, vì trung bình nằm đúng ở điểm cân bằng của chúng: lực kéo của các số đo dưới nó triệt tiêu lực kéo của các số đo trên. Vậy tổng trơn của các độ lệch chẳng nói gì về độ trải, vì nó luôn bằng không. Bạn cần ngăn các độ lệch dương và âm triệt tiêu nhau.

Cách chữa là bình phương mỗi độ lệch trước khi cộng. Một bình phương không bao giờ âm, nên bình phương biến mọi độ lệch, lên hay xuống, thành một đóng góp dương, và chúng không còn triệt tiêu. Với năm lá các độ lệch bình phương là $4$, $1$, $0$, $1$, $4$, tính bằng xentimét vuông, và chúng cộng lại thành $10$. Một số đo xa trung bình, lên hay xuống, thêm một bình phương lớn; một số đo gần trung bình thêm một bình phương nhỏ; số đo ở trung bình không thêm gì. Tổng các độ lệch bình phương lớn với một nhóm đa dạng và nhỏ với một nhóm chặt, đúng là điều bạn muốn.

::: check chk:f4-07-deviations-sum
Tính năm độ lệch cho các khối lượng này tính bằng gam: 18, 19, 20, 21, 22. Cho thấy chúng cộng lại bằng không, và nói trong một câu vì sao điều đó phải xảy ra.
:::

Để làm một tóm tắt công bằng bạn chia tổng bình phương cho số số đo, sao cho một nhóm năm mươi lá không bị làm ra vẻ đa dạng hơn một nhóm năm lá chỉ vì nó có nhiều số hạng để cộng. Độ lệch bình phương trung bình này là phương sai, viết $s^2$. Với năm lá,

$$ s^2 = \frac{4 + 1 + 0 + 1 + 4}{4} = \frac{10}{4} = \qty{2.5}{cm^2}. $$

Hãy nhìn số chia. Bạn có thể mong chia cho năm, số lá, để được một trung bình trơn của năm bình phương. Quy tắc thay vào đó chia cho $n - 1$, một ít hơn số số đo, ở đây cho bốn. Lí do là các độ lệch được đo từ trung bình của chính năm lá ấy, không từ một giá trị biết trước tách riêng. Trung bình được chỉnh theo năm số đó, nên nó nằm gần chúng hơn một chút so với trung bình thật của mọi lá, điều này làm các độ lệch bình phương ra hơi nhỏ. Chia cho $n - 1$ thay vì $n$ bù cho điều này và cho một phương sai không chạy thấp trung bình. Với một mẫu lớn khác biệt giữa $n$ và $n - 1$ là nhỏ; với một mẫu nhỏ nó quan trọng, và chia cho $n - 1$ là lựa chọn trung thực. Chứng minh rằng hiệu chỉnh này đúng thuộc về math3:P2, và ở đây bạn nhận nó như một quy tắc.

::: definition def:f4-07-variance (Phương sai)
**Phương sai** của một mẫu gồm $n$ số đo là tổng các độ lệch bình phương so với trung bình, chia cho $n - 1$:
$$ s^2 = \frac{1}{n - 1} \sum (x - \bar{x})^2. $$
Nó lớn với một nhóm đa dạng và nhỏ với một nhóm chặt, và nó không bao giờ âm.
:::

Phương sai làm được việc tổng kết độ trải, với mỗi số đo có tiếng nói, và nó không bao giờ triệt tiêu về không. Nó có một nét vụng: đơn vị của nó là bình phương đơn vị của dữ liệu. Các lá được đo bằng xentimét, nên phương sai của chúng tính bằng xentimét vuông, \qty{2.5}{cm^2}. Một độ trải báo cáo bằng xentimét vuông khó hình dung, vì bản thân các lá không phải là diện tích. Nét vụng ấy là điều mục sau dọn đi, bằng cách lấy căn bậc hai và quay về xentimét.

::: check chk:f4-07-variance-units
Một tập khối lượng thân được đo bằng gam, và phương sai của chúng được tính. Phương sai tính bằng đơn vị gì? Giải thích vì sao điều này làm phương sai khó so sánh trực tiếp với một khối lượng.
:::
