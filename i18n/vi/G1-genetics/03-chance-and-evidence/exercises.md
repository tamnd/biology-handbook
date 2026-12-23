---
title: Bài tập
source: content/G1-genetics/03-chance-and-evidence/exercises.md
source_hash: eee835da
translator: agent:g1-c1-03
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Hãy cho các con số đến hai hoặc ba chữ số, giữ các số lượng kì vọng không làm tròn, và với mỗi phép kiểm định hãy phát biểu giả thuyết không, bậc tự do và giá trị tới hạn trước khi cho phán quyết.

::: exercise exr:g1-03-which-rule {level=1 kind=context}
Với mỗi kết cục của một phép lai, hãy nói bạn đến được cơ hội của nó bằng quy tắc nhân, quy tắc cộng, hay cả hai, và vì sao.

1. Một hạt từ một cây lai tự thụ là nhăn (cần nhân tố nhăn từ cả hai cây bố mẹ).
2. Một hạt từ một cây lai tự thụ trông trơn (nó hoặc thuần trơn hoặc là một cây lai).
3. Một hạt từ một cây lai hai gene tự thụ vừa nhăn vừa xanh.
:::

::: exercise exr:g1-03-two-coins {level=1 kind=computation}
Bạn tung hai đồng xu công bằng.

1. Cơ hội của hai mặt ngửa là bao nhiêu, và quy tắc nào cho nó?
2. Cơ hội của ít nhất một mặt ngửa là bao nhiêu? Hãy tìm nó từ cơ hội của không mặt ngửa nào.
3. Một hạt từ một cây lai tự thụ là nhăn với cùng cơ hội như hai mặt ngửa. Cơ hội đó là bao nhiêu?
:::

::: exercise exr:g1-03-expected-480 {level=1 kind=computation}
Một phép lai cho tất cả 480 đời con.

1. Với một tỉ lệ ba trên một, hãy tính số lượng kì vọng của mỗi lớp trong hai lớp.
2. Với một tỉ lệ 9 : 3 : 3 : 1, hãy tính số lượng kì vọng của mỗi lớp trong bốn lớp.
3. Kiểm tra rằng mỗi tập số lượng kì vọng cộng lại thành 480.
:::

::: exercise exr:g1-03-null-state {level=1 kind=context}
Một người trồng đặt ra để kiểm định xem một phép lai có theo một tỉ lệ 9 : 3 : 3 : 1 không.

1. Hãy phát biểu giả thuyết không trong một câu.
2. Phép kiểm định có thể chứng minh giả thuyết không là đúng không? Hãy nói vì sao có hoặc vì sao không.
3. Hai phán quyết khả dĩ của phép kiểm định là gì?
:::

::: exercise exr:g1-03-dof {level=1 kind=context}
Hãy cho bậc tự do cho một phép kiểm định độ khớp của mỗi phép lai, và nói trong một dòng con số đến từ đâu.

1. Một phép lai hai lớp theo tỉ lệ 3 : 1.
2. Một phép lai ba lớp theo tỉ lệ 1 : 2 : 1.
3. Một phép lai bốn lớp theo tỉ lệ 9 : 3 : 3 : 1.
:::

::: exercise exr:g1-03-pod-of-three {level=2 kind=computation}
Một cây lai tự thụ mang một quả ba hạt. Một hạt nhăn với cơ hội $1/4$.

1. Dùng phân phối nhị thức, hãy tìm cơ hội của 0, 1, 2 và 3 hạt nhăn.
2. Kiểm tra rằng bốn cơ hội của bạn cộng lại thành 1.
3. Số trung bình của hạt nhăn trong một quả ba hạt là bao nhiêu, và giá trị nào của số đếm là khả dĩ nhất?
:::

::: exercise exr:g1-03-chisq-31 {level=2 kind=computation}
Một phép lai ba trên một cho 120 đời con: 80 thuộc dạng trội và 40 thuộc dạng lặn.

1. Hãy tính các số lượng kì vọng.
2. Tính con số chi bình phương.
3. Với giá trị tới hạn cho một bậc tự do, hãy cho phán quyết và nói nó có nghĩa gì.
:::

::: exercise exr:g1-03-chisq-934 {level=2 kind=data}
Một số đếm dạy học, đưa ra như một minh hoạ đã làm chứ không từ một phép lai thực, cho 160 đời con phân thành bốn lớp được mong đợi theo tỉ lệ 9 : 3 : 3 : 1: 95, 28, 27 và 10.

1. Hãy tính bốn số lượng kì vọng.
2. Tính con số chi bình phương.
3. Cho bậc tự do, giá trị tới hạn và phán quyết.
:::

::: exercise exr:g1-03-read-figure {level=2 kind=data}
Hãy nhìn lại @fig:g1-03-chisq-worked, các số đếm quan sát và kì vọng cho phép lai bốn lớp của Mendel.

1. Ở lớp nào khoảng chênh giữa quan sát và kì vọng là lớn nhất, như một phần chia của số lượng kì vọng?
2. Con số chi bình phương là 0,47 trên ba bậc tự do. Không cần phép tính mới nào, hãy nói số đếm có hợp với 9 : 3 : 3 : 1 không, và bạn nhận ra điều đó từ các cột như thế nào.
3. Vì sao một cột quan sát lớn cạnh một cột kì vọng lớn thêm rất ít vào chi bình phương, ngay cả khi khoảng chênh tính bằng hạt là vài hạt?
:::

::: exercise exr:g1-03-two-genes-prob {level=2 kind=computation}
Hai gene phân li độc lập. Ở mỗi gene một cây lai tự thụ cho dạng trội với cơ hội $3/4$ và dạng lặn với cơ hội $1/4$.

1. Cơ hội để một đời con biểu hiện dạng lặn của cả hai gene là bao nhiêu?
2. Cơ hội để nó biểu hiện dạng trội của cả hai là bao nhiêu?
3. Cơ hội để nó biểu hiện dạng trội của gene thứ nhất và dạng lặn của gene thứ hai là bao nhiêu? Hãy liên hệ ba câu trả lời của bạn với các phần của tỉ lệ 9 : 3 : 3 : 1.
:::

::: exercise exr:g1-03-big-count-sensitive {level=2 kind=estimation}
Một tỉ lệ đúng là 3 : 1, nhưng phép lai của một người trồng thật ra hơi lệch khỏi nó, chẳng hạn 3,1 : 1. Ở 3 : 1 dạng lặn có phân số 0,25; ở 3,1 : 1 nó có phân số $1/4.1 = 0.244$.

1. Trong một số đếm 40, hãy ước lượng số đếm lặn kì vọng dưới mỗi tỉ lệ, và so sánh khác biệt của chúng với sự trải thông thường của một số đếm, khoảng $\sqrt{np(1-p)}$. Phép kiểm định chi bình phương có khả năng nhận ra sự lệch không?
2. Hãy ước lượng, đến một bậc độ lớn, người trồng cần một số đếm lớn đến đâu trước khi phép kiểm định thường nhận ra sự lệch 3,1 : 1.
3. Điều này cho bạn biết gì về việc đọc một tỉ lệ bị bác bỏ từ một số đếm lớn, và vì sao "bị bác bỏ về mặt thống kê" và "khác biệt một cách quan trọng" không phải là một?
:::

::: exercise exr:g1-03-design-test {level=2 kind=context}
Bạn được đưa một túi hạt từ một phép lai mà có người khẳng định theo một tỉ lệ 3 : 1, và một kính lúp cầm tay.

1. Hãy mô tả cách bạn sẽ kiểm định khẳng định: bạn sẽ đếm gì, bao nhiêu, và bạn sẽ tính gì.
2. Hãy phát biểu giả thuyết không, bậc tự do và giá trị tới hạn bạn sẽ dùng.
3. Hãy nói kết quả nào sẽ khiến bạn bác bỏ khẳng định, và kết quả nào sẽ để nó đứng vững. Vì sao không kết quả nào có thể chứng minh khẳng định là đúng?
:::

::: exercise exr:g1-03-binomial-build {level=3 kind=derivation}
Hãy dựng cơ hội nhị thức của đúng $k$ hạt nhăn trong một gia đình $n$, nơi mỗi hạt nhăn với cơ hội $p$.

1. Dùng quy tắc nhân, hãy cho cơ hội của một gia đình cụ thể trong đó một tập có tên $k$ hạt là nhăn và phần còn lại là trơn.
2. Hãy giải thích vì sao có $\binom{n}{k}$ gia đình như vậy, và vì sao quy tắc cộng cho bạn cộng chúng.
3. Hãy ghép hai điều lại để được $P(k) = \binom{n}{k} p^{k}(1-p)^{n-k}$, và kiểm tra rằng nó cho $p^{n}$ với $k = n$.
:::

::: exercise exr:g1-03-fisher-explain {level=3 kind=context}
Hãy trình bày lập luận năm 1936 của Fisher về dữ liệu của Mendel sao cho công bằng với mọi người.

1. Sự thật thống kê mà Fisher tìm thấy là gì, và nó có bị tranh cãi không?
2. Fisher gợi ý gì là nguyên nhân của nó, và những người làm việc về sau đã kết luận gì?
3. Vì sao nguyên nhân không thể ngã ngũ chắc chắn, và vì sao nói Fisher đã chứng minh Mendel gian lận là sai?
:::

::: exercise exr:g1-03-too-good-judge {level=3 kind=data}
Một học sinh chạy lab đồng xu của @lab:g1-03-coins-and-chisq hai mươi lần với các đồng xu công bằng và báo cáo rằng chi bình phương dưới 0,05 trong mỗi lượt chạy, một sự khớp gần như hoàn hảo với 3 : 1 mỗi lần.

1. Một kết quả như vậy có phải là cái mà một tỉ lệ đúng nên cho qua hai mươi lượt chạy không? Hãy dùng ý tưởng rằng chi bình phương trung bình gần bậc tự do của nó.
2. Ngoài may mắn, điều gì có thể tạo ra một loạt các sự khớp tốt đến thế này?
3. Bạn sẽ nhờ học sinh kiểm tra gì, và điều này vọng lại lập luận của Fisher như thế nào?
:::

::: exercise exr:g1-03-which-ratio {level=3 kind=derivation}
Một phép lai 200 đời con cho 148 thuộc một dạng và 52 thuộc dạng kia.

1. Hãy kiểm định số đếm với một tỉ lệ 3 : 1: các số lượng kì vọng, chi bình phương, bậc tự do và phán quyết.
2. Kiểm định cùng số đếm đó với một tỉ lệ 7 : 3 theo cùng cách.
3. Nếu số đếm vượt qua cả hai phép kiểm định, điều đó cho thấy gì về sức mạnh của một số đếm trong việc chọn một tỉ lệ, và bạn sẽ làm gì để phân biệt hai tỉ lệ?
:::
