---
title: Bài tập
source: content/F7-laboratory-methods/08-light-as-a-ruler/exercises.md
source_hash: "260d5e60"
translator: agent:f7-ch08
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:f7-08-three-readings {level=1 kind=computation}
Mẫu trắng cho 1 200 trên màn hình (số đặt ra). Ba mẫu cho 300, 120 và 1,2.

1. Tính phần ánh sáng đi qua và độ hấp thụ của mỗi mẫu.
2. Bạn không tin số đọc nào, và bạn làm gì tiếp theo?
:::

::: exercise exr:f7-08-weak-jars {level=1 kind=estimation}
Mỗi cái lọ trong một hàng cho 0,9 ánh sáng đỏ đi qua. Hãy đoán trước, rồi mới tính.

1. Sau bao nhiêu lọ thì chưa tới một nửa ánh sáng đi qua được?
2. Phần nào đi qua mười lọ? Nhiều người trả lời "không còn gì". Sau câu trả lời ấy là sai lầm nào?
:::

::: exercise exr:f7-08-long-bacterium {level=1 kind=estimation}
Trong @est:f7-08-one-bacterium, bên trong một tế bào có \qty{1.7}{\micro mol/L} EGFP, với hệ số 55 900 lít trên mol và xentimét.

1. Một cuvette chứa đầy thứ chất lỏng này phải dài bao nhiêu để độ hấp thụ là 0,1?
2. Phải có bao nhiêu tế bào dài \qty{1}{\micro m} đứng nối tiếp nhau để được như thế?
:::

::: exercise exr:f7-08-three-tubes {level=1 kind=context}
Ba cái ống đứng trong một căn phòng tối: GFP trong nước, phẩm xanh trong nước, và nấm men trong nước. Một ngọn đèn xanh lam chiếu vào chúng từ bên trái, và bạn nhìn từ phía trước.

1. Hãy tiên đoán bạn thấy gì trong mỗi ống.
2. Bạn đeo một cặp kính chặn màu lam và cho màu lục đi qua. Bây giờ bạn thấy gì?
:::

::: exercise exr:f7-08-three-samples {level=1 kind=data}
Ba mẫu với các số đọc tự đặt:

| Mẫu | 260 nm | 280 nm | 320 nm |
| --- | --- | --- | --- |
| A | 0,90 | 0,48 | 0,00 |
| B | 0,30 | 0,50 | 0,01 |
| C | 0,50 | 0,40 | 0,25 |

1. Tính tỉ số của mỗi mẫu.
2. Mẫu nào phần lớn là protein, và mẫu nào bị đục?
3. Bạn có được gọi A là DNA tinh sạch không?
:::

::: exercise exr:f7-08-new-protein {level=2 kind=computation}
Một protein tự đặt có \qty{20000}{g/mol} mang 2 tryptophan, 5 tyrosine và 1 liên kết disulfide.

1. Tính $\varepsilon$ của nó ở 280 nm.
2. Một dung dịch tinh sạch cho 0,65 trong một cuvette \qty{1}{cm}. Nồng độ của nó là bao nhiêu, tính bằng micromol trên lít và bằng gam trên lít?
3. Ở một dạng đã đổi, một tryptophan được thay bằng phenylalanine. Có người vẫn dùng hệ số cũ cho nó. Kết quả sai theo thừa số nào, và sai về phía nào?
:::

::: exercise exr:f7-08-hidden-protein {level=2 kind=derivation}
Lấy các hệ số của @ex:f7-08-ratio, và gọi $p$ là phần protein trong khối lượng.

1. Viết tỉ số thành một hàm của $p$.
2. Đến phần protein nào thì tỉ số vẫn còn từ 1,8 trở lên?
3. Bạn nói gì với một đồng nghiệp viết "tỉ số 1,8, vậy DNA tinh sạch"?
:::

::: exercise exr:f7-08-the-ceiling {level=2 kind=derivation}
Trong một cái máy, ánh sáng lạc bằng phần $s$ của ánh sáng mẫu trắng.

1. Hãy chỉ ra rằng không mẫu nào có thể hiện một độ hấp thụ trên $-\log_{10}\bigl(s/(1+s)\bigr)$.
2. Tính cái trần này cho $s = 0.002$.
3. Với $s = 0.001$, màn hình hiện gì khi độ hấp thụ thật là 2?
:::

::: exercise exr:f7-08-glow-and-amount {level=2 kind=derivation}
Ánh sáng huỳnh quang tỉ lệ thuận với phần ánh sáng mà mẫu hấp thụ, $1 - 10^{-A}$.

1. Khi $A$ nhỏ, phần này gần bằng $2.303\,A$. Hãy so hai giá trị ở $A = 0.05$.
2. Bạn tăng gấp đôi lượng chất và đi từ $A = 1$ đến $A = 2$. Ánh sáng tăng theo thừa số nào?
3. Từ đó suy ra quy tắc nào cho phép đo?
:::

::: exercise exr:f7-08-bent-numbers {level=2 kind=derivation}
Với mỗi lượng ánh sáng $I$, một chiếc điện thoại lưu con số $I^g$, với một $g$ cố định, chẳng hạn 0,45.

1. Hãy chỉ ra rằng độ hấp thụ của điện thoại bằng $g$ lần độ hấp thụ thật.
2. Hãy chỉ ra rằng một cốc chưa biết, đọc từ đường thẳng của cùng bức ảnh, vẫn nhận đúng số thìa.
3. Điều gì sai đi nếu $g$ không giống nhau ở chỗ tối và chỗ sáng?
:::

::: exercise exr:f7-08-bead-line {level=2 kind=data}
Các ống có số hạt biết trước (tính bằng $10^8$ hạt trong mỗi mililít, số đặt ra) cho những mật độ quang này:

| Hạt | 0,8 | 1,6 | 3,2 | 6,4 | 12,8 |
| --- | --- | --- | --- | --- | --- |
| Mật độ quang | 0,10 | 0,20 | 0,40 | 0,80 | 1,30 |

1. Đường này thẳng đến đâu?
2. Một mẻ cấy cho 0,50. Bao nhiêu hạt sẽ cho cùng số đọc ấy?
3. Một mẻ cấy khác cho 1,30, và khi pha loãng còn một phần tư nó cho 0,45. Bạn báo cáo gì, và vì sao không phải 12,8?
:::

::: exercise exr:f7-08-two-losses {level=2 kind=data}
Một tế bào có GFP được quay phim trong 30 phút, mỗi phút một ảnh. Ánh sáng của nó giảm từ 1 000 xuống 512. Một tế bào thứ hai chỉ được chiếu sáng lúc đầu và lúc cuối, và giảm từ 1 000 xuống 950 (số đặt ra).

1. Nếu tẩy quang là nguyên nhân duy nhất thì còn lại phần nào?
2. Mỗi ảnh trong 30 ảnh lấy đi phần nào?
3. Cuốn phim này nhằm cho thấy protein bị phân huỷ nhanh đến đâu. Bạn thay đổi gì, và tế bào nào là đối chứng?
:::

::: exercise exr:f7-08-slow-green {level=3 kind=context}
Các tế bào có X nối với GFP cho ít ánh sáng xanh lục hơn ở nhiệt độ này so với nhiệt độ kia. Có thể có ít protein hơn. Hoặc protein có đó, và nhóm phát sáng của nó hình thành chậm hơn. Hãy viết kế hoạch cho một thí nghiệm tách hai khả năng này. Nói mỗi cách giải thích tiên đoán gì, bạn cần những đối chứng nào, bạn coi cái gì là một lần lặp, và ai không biết tên của các mẫu.
:::

::: exercise exr:f7-08-fit-the-mixtures {level=3 kind=data}
Đây là các hỗn hợp của @ev:f7-08-nine-mixtures [@thermo2021].

| Protein, phần trăm khối lượng | 0 | 42,9 | 60 | 71,4 | 83,3 | 90 | 92,9 | 95,2 | 98,4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Tỉ số 260/280 | 1,94 | 1,89 | 1,84 | 1,74 | 1,60 | 1,45 | 1,34 | 1,21 | 0,89 |

1. Lấy 20 cho DNA ở 260 nm, và $20/1.94$ ở 280 nm. Dùng một chương trình để tìm hai hệ số của protein khớp nhất với các điểm.
2. Phép khớp của bạn cho tỉ số nào với riêng protein?
3. So giá trị khớp được ở 280 nm với 1,00 của protein thông thường. Chỗ khác nhau nói gì về albumin?
:::

::: exercise exr:f7-08-judge-a-figure {level=3 kind=context}
Hãy tìm một bài báo đọc miễn phí, có biểu đồ về ánh sáng xanh lục từ tế bào. Trả lời bốn câu hỏi của @sec:light-in-the-lab-across-scales, mỗi câu một câu văn. Rồi tìm đối chứng còn thiếu trong phần phương pháp và trong phần phụ lục. Viết một câu hỏi lịch sự gửi tác giả mà chỉ một phép đo thêm là trả lời được.
:::
