---
title: Bài tập
source: content/G1-genetics/16-genetics-misused/exercises.md
source_hash: a835fa6e
translator: agent:g1-c1-16
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi tuyên bố, hãy đặt hai câu hỏi của chương này: tính trạng có phải một gene đơn lẻ không, và nếu nó là, liệu tác động lên những người bị ảnh hưởng có di chuyển được allele không? Hãy cho tần số allele dưới dạng số thập phân và số thế hệ dưới dạng số nguyên.

::: exercise exr:g1-16-two-arms {level=1 kind=context}
Thuyết ưu sinh đến với hai nhánh.

1. Hãy định nghĩa ưu sinh tích cực và ưu sinh tiêu cực, mỗi bên một câu.
2. Hãy cho một phương pháp mà mỗi nhánh đã dùng.
3. Nhánh nào chạm tới luật pháp và gây ra cái hại lớn, và cả hai nhánh chia chung giả định nào?
:::

::: exercise exr:g1-16-fails-twice {level=1 kind=context}
Chương nói tuyên bố ưu sinh trung tâm thất bại hai lần, ngay cả trước khi đọc bất kì lịch sử nào.

1. Hãy nêu thất bại thứ nhất, về chính các tính trạng.
2. Hãy nêu thất bại thứ hai, về điều một chương trình triệt sản có thể đạt được.
3. Vì sao thất bại thứ hai đáng được chỉ ra, khi thất bại thứ nhất đã đủ để bác bỏ chương trình?
:::

::: exercise exr:g1-16-determinism {level=1 kind=context}
Hãy định nghĩa quyết định luận di truyền bằng lời của bạn. Rồi nói, với mỗi trong ba kết quả dưới đây, nó phản bác phần nào của quyết định luận.

1. Đậu của Johannsen (Chương 1).
2. Lúa mì của Nilsson-Ehle (Chương 15).
3. Độ thấm và độ biểu hiện (Chương 5).
:::

::: exercise exr:g1-16-carrier-count {level=1 kind=computation}
Một tình trạng lặn do một allele với tần số $q = 0.02$ gây ra, nên $p = 0.98$.

1. Phần nào của quần thể lộ ra tình trạng?
2. Phần nào là cá thể mang khoẻ mạnh?
3. Có bao nhiêu cá thể mang cho mỗi người bị ảnh hưởng?
:::

::: exercise exr:g1-16-rarer-worse {level=2 kind=data}
Ba allele lặn có tần số $q = 0.1$, $q = 0.01$ và $q = 0.001$. Lấy $p = 1 - q$ trong mỗi trường hợp.

| $q$ | bị ảnh hưởng $q^2$ | cá thể mang $2pq$ | cá thể mang trên mỗi người bị ảnh hưởng |
| --- | --- | --- | --- |
| 0,1 | ? | ? | ? |
| 0,01 | ? | ? | ? |
| 0,001 | ? | ? | ? |

1. Hãy điền ba cột.
2. Số cá thể mang trên mỗi người bị ảnh hưởng xảy ra chuyện gì khi allele trở nên hiếm hơn?
3. Với mỗi allele, bao nhiêu phần của tất cả bản sao được giữ bởi các cá thể mang khoẻ mạnh? Khuôn mẫu là gì?
:::

::: exercise exr:g1-16-generations {level=2 kind=computation}
Một chương trình ngăn mọi người lộ ra một tình trạng lặn không sinh con, trong mỗi thế hệ, không trừ một ai. Allele bắt đầu ở $q_0 = 0.02$. Hãy dùng kết quả rằng số thế hệ để đạt một tần số $q_t$ là $1/q_t - 1/q_0$.

1. Bao nhiêu thế hệ để giảm tần số còn một nửa, xuống $q_t = 0.01$?
2. Bao nhiêu thế hệ để đưa nó xuống $q_t = 0.002$?
3. Với ba mươi năm cho một thế hệ, câu trả lời của bạn ở phần 2 là bao nhiêu năm?
:::

::: exercise exr:g1-16-buck {level=2 kind=context}
Năm 1927 Toà án Tối cao phán trong *Buck v. Bell* rằng Virginia có thể triệt sản Carrie Buck.

1. Hãy nêu điều toà quyết định và lí do nó đưa ra.
2. Dùng di truyền học của @sec:most-copies-are-hidden, hãy giải thích vì sao triệt sản Carrie Buck không thể loại một allele lặn khỏi quần thể.
3. Nghiên cứu về sau phát hiện vụ án được dựng trên gần như không gì cả. Phát hiện đó có thay đổi lập luận di truyền ở phần 2 không? Hãy nói vì sao có hoặc vì sao không.
:::

::: exercise exr:g1-16-two-abuses {level=2 kind=context}
Thuyết ưu sinh và chủ nghĩa Lysenko đều được gọi là lạm dụng khoa học.

1. Thuyết ưu sinh đã làm gì với di truyền học, và chủ nghĩa Lysenko đã làm gì với di truyền học?
2. Hãy cho một cái giá của mỗi bên.
3. Hãy nêu một điều mà hai sự lạm dụng có chung.
:::

::: exercise exr:g1-16-timeline {level=2 kind=data}
Hãy xếp các sự kiện này theo thứ tự, và cho năm của mỗi sự kiện: luật triệt sản của Đức; Galton đặt ra từ thuyết ưu sinh; luật triệt sản cưỡng bức đầu tiên trên thế giới; *Buck v. Bell*; phiên họp Lysenko cấm di truyền học ở Liên Xô; cuộc tái phát hiện công trình của Mendel.

1. Hãy liệt kê sáu sự kiện theo thứ tự, mỗi sự kiện kèm năm của nó.
2. Hãy phân loại năm sự kiện đầu. Cái nào là một kết quả của khoa học, cái nào đặt tên cho một chương trình, và những cái nào là ưu sinh tiêu cực được đưa vào luật?
3. Phiên họp Lysenko đứng tách khỏi các sự kiện khác. Vì sao?
:::

::: exercise exr:g1-16-is-ought {level=2 kind=context}
"Nghiên cứu của chúng tôi cho thấy allele này hiếm, nên nhà nước nên ngăn những người mang nó khỏi việc sinh con."

1. Hãy nêu tên hai tuyên bố riêng biệt được gói vào câu này.
2. Tuyên bố nào một phép đo có thể giải quyết, và tuyên bố nào không?
3. Hãy nêu tên nước đi mà chương này cảnh báo chống lại, và nói trong một câu vì sao câu ấy không vững ngay cả khi phép đo đúng.
:::

::: exercise exr:g1-16-derive-hidden {level=3 kind=derivation}
Hãy làm việc theo $p$ và $q$ với $p + q = 1$, dùng các phần Hardy-Weinberg $p^2$, $2pq$ và $q^2$.

1. Hãy chỉ ra rằng số cá thể mang cho mỗi người bị ảnh hưởng là $2p/q$.
2. Mỗi người bị ảnh hưởng giữ hai bản sao của allele lặn và mỗi cá thể mang giữ một bản sao. Hãy chỉ ra rằng phần của tất cả bản sao được giữ bởi các cá thể mang đúng bằng $p$.
3. Hãy dùng hai kết quả để giải thích, bằng lời, vì sao một allele lặn hiếm gần như hoàn toàn bị giấu khỏi một chương trình tác động lên tính trạng.
:::

::: exercise exr:g1-16-derive-generations {level=3 kind=derivation}
Hãy khởi từ công thức truy hồi @eq:g1-16-recurrence, $q' = q/(1+q)$, cho tần số của một allele lặn khi mọi người bị ảnh hưởng đều bị ngăn sinh con.

1. Hãy lấy nghịch đảo của cả hai vế và chỉ ra rằng $1/q' = 1/q + 1$.
2. Hãy kết luận rằng sau $t$ thế hệ tần số $q_t$ thoả $1/q_t = 1/q_0 + t$, và do đó $t = 1/q_t - 1/q_0$.
3. Hãy dùng điều này để giải thích vì sao sự giảm chậm đến thế với một allele hiếm, và vì sao làm một tần số $q_0 = 0.001$ giảm còn một nửa mất một nghìn thế hệ.
:::

::: exercise exr:g1-16-mainstream {level=3 kind=context}
Một quan điểm phổ biến là thuyết ưu sinh là nguỵ khoa học bên lề do một ít kẻ gàn làm.

1. Hãy cho ba sự kiện từ chương này cho thấy thuyết ưu sinh là khoa học chính thống, không phải bên lề.
2. Chương gọi đây là lời cảnh báo thật. Hãy giải thích lời cảnh báo ấy là gì.
3. Khoa học của gene trong các Chương 1 đến 15 là lành mạnh, thế mà nó bị đem ra dùng vào việc này. Hãy viết hai hoặc ba câu về cách một người đọc nên giữ cả hai sự thật cùng lúc, dựa trên @sec:genetics-misused-across-scales.
:::
