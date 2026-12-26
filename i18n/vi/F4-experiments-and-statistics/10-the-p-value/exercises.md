---
title: Bài tập
source: content/F4-experiments-and-statistics/10-the-p-value/exercises.md
source_hash: e9a69b72
translator: agent:f4-ch10
reviewed_by: ""
---

Một sao nghĩa là một bài ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi bài, hãy giữ một câu đúng trong tầm mắt: giá trị p là cơ hội, nếu phép điều trị chẳng làm gì, của một kết quả xa cái không-hiệu-ứng ít nhất bằng cái bạn thấy.

::: exercise exr:f4-10-say-what {level=1 kind=context}
Trong một câu, hãy nêu giá trị p là gì. Câu của bạn phải gọi tên giả định nó được tính dưới đó và loại kết quả nó đếm.
:::

::: exercise exr:f4-10-compute-p {level=1 kind=computation}
Một phép xáo gán lại nhãn cho một thí nghiệm nhiều lần và đếm bao nhiêu lần xáo cho một khoảng cách xa số không ít nhất bằng khoảng cách thật.

1. Trong 10.000 lần xáo, 250 lần vươn xa thế. Hãy tính giá trị p.
2. Trong 4.000 lần xáo, 1.200 lần vươn xa thế. Hãy tính giá trị p.
3. Trong 2.000 lần xáo, 8 lần vươn xa thế. Hãy tính giá trị p.
:::

::: exercise exr:f4-10-not-list {level=1 kind=context}
Hãy kể ba điều mà một giá trị p không phải, và với mỗi cái hãy viết câu hỏi mà cách đọc ấy mới trả lời.
:::

::: exercise exr:f4-10-two-sided {level=1 kind=computation}
Một phép xáo gồm 10.000 lần gán lại nhãn cho 180 lần xáo có một khoảng cách lớn ít nhất bằng khoảng cách thật theo cùng hướng, và 160 lần xáo có một khoảng cách lớn ít nhất bằng theo hướng kia.

1. Hãy tính giá trị p hai phía, cái đếm cả hai đuôi.
2. Hãy nói vì sao giá trị hai phía là mặc định trung thực khi bạn chưa gọi hướng trước phép thử.
:::

::: exercise exr:f4-10-name-the-two {level=1 kind=context}
Một phép thử có thể mắc hai kiểu sai lầm. Hãy gọi tên mỗi cái bằng lời thường, nói nó xảy ra trong trạng thái nào của thế giới, và cho chữ cái đại diện cho tỉ lệ của nó ở nơi chương cho một chữ.
:::

::: exercise exr:f4-10-base-rate {level=2 kind=computation}
Một phòng thí nghiệm chạy 2.000 phép thử. Một ý tưởng trên 10 là thật, vạch đặt ở $\alpha = 0.05$, và lực bằng 0,8.

1. Bao nhiêu ý tưởng được thử là thật, và bao nhiêu đã chết?
2. Bạn trông đợi bao nhiêu báo động giả từ các ý tưởng đã chết?
3. Bạn trông đợi bao nhiêu phát trúng thật từ các ý tưởng thật?
4. Phần nào trong các kết quả có ý nghĩa là sai?
:::

::: exercise exr:f4-10-small-p-small-effect {level=2 kind=context}
Một thử nghiệm trên 40.000 người tìm thấy một mức giảm cholesterol trung bình 0,2 đơn vị với một giá trị p dưới 0,001. Một thử nghiệm thứ hai trên 25 người tìm thấy một mức giảm trung bình 8 đơn vị với một giá trị p bằng 0,3.

1. Hãy nói giá trị p nhỏ ở thử nghiệm thứ nhất cho và không cho bạn biết gì.
2. Hãy nói giá trị p lớn ở thử nghiệm thứ hai cho và không cho bạn biết gì.
3. Với mỗi thử nghiệm, hãy nói điều nào quan trọng hơn với một bệnh nhân, giá trị p hay cỡ hiệu ứng, và vì sao.
:::

::: exercise exr:f4-10-tighten-line {level=2 kind=context}
Một nhóm dời mức ý nghĩa của nó từ $\alpha = 0.05$ sang $\alpha = 0.001$.

1. Hãy nói điều gì xảy ra với tỉ lệ báo động giả.
2. Hãy nói điều gì xảy ra với tỉ lệ hiệu ứng bị bỏ sót.
3. Hãy gọi tên một thay đổi duy nhất sẽ hạ cả hai tỉ lệ cùng lúc, và nói vì sao nó có tác dụng ở nơi dời vạch thì không.
:::

::: exercise exr:f4-10-read-off {level=2 kind=data}
Một bảng cho các khoảng cách từ 10.000 lần xáo của một thí nghiệm nảy mầm hạt, chia theo thùng tùy mỗi khoảng cách nằm xa số không bao nhiêu. Khoảng cách thật nằm ở 6 hạt.

| Khoảng cách từ số không | Số lần xáo |
| --- | --- |
| 0 tới 2 | 6.400 |
| 2 tới 4 | 2.500 |
| 4 tới 6 | 820 |
| 6 trở lên | 280 |

1. Bao nhiêu lần xáo vươn xa số không ít nhất bằng khoảng cách thật?
2. Hãy tính giá trị p.
3. Với một vạch ở $\alpha = 0.05$, kết quả có ý nghĩa không? Hãy nói điều đó nghĩa là gì và không nghĩa là gì.
:::

::: exercise exr:f4-10-estimate-field {level=2 kind=estimation}
Một lĩnh vực công bố khoảng 500 kết quả có ý nghĩa mỗi năm ở $\alpha = 0.05$. Giả sử rằng, trên tất cả các phép thử chạy để có chúng, 1 ý tưởng trên 20 là thật và lực vào khoảng 0,5.

1. Hãy ước lượng số phép thử chạy đằng sau 500 kết quả có ý nghĩa ấy.
2. Hãy ước lượng bao nhiêu trong 500 là báo động giả.
3. Hãy nói trong một câu điều này nói gì về việc đọc một kết quả có ý nghĩa đơn lẻ từ lĩnh vực ấy.
:::

::: exercise exr:f4-10-transposed {level=2 kind=context}
Một phép thử cho một tình trạng hiếm dương tính ở 95 trong mỗi 100 người có nó. Một nhà bình luận nói rằng một phép thử dương tính do đó nghĩa là 95 phần trăm cơ hội có tình trạng ấy.

1. Hãy gọi tên phép tráo mà nhà bình luận đã làm.
2. Hãy nói bạn cần con số thêm nào để tính cơ hội có tình trạng với điều kiện một phép thử dương tính.
3. Hãy nối phép tráo này với cách đọc sai thứ nhất của một giá trị p ở @sec:what-it-is-not.
:::

::: exercise exr:f4-10-derive-share {level=3 kind=derivation}
Viết $b$ cho tỉ lệ nền, phần các ý tưởng được thử là thật, trong một đợt $N$ phép thử. Viết $\alpha$ cho mức ý nghĩa và viết $w$ cho lực.

1. Hãy viết một biểu thức cho số báo động giả trông đợi, theo $N$, $b$ và $\alpha$.
2. Hãy viết một biểu thức cho số phát trúng thật trông đợi, theo $N$, $b$ và $w$.
3. Hãy ghép hai cái thành một biểu thức cho phần sai, phần các kết quả có ý nghĩa là sai, và cho thấy $N$ triệt tiêu.
4. Hãy dùng biểu thức của bạn để tìm phần sai khi $b = 0.1$, $\alpha = 0.05$ và $w = 0.8$, và kiểm nó với trường hợp đã tính ở @sec:the-base-rate.
:::

::: exercise exr:f4-10-design-screen {level=3 kind=context}
Bạn sẽ thiết kế một cuộc tìm hai giai đoạn cho một loại thuốc trong một nghìn hợp chất. Giai đoạn đầu là một màn sàng rẻ, và mọi hợp chất nó gọi là có ý nghĩa sẽ đi tiếp tới một phép thử thứ hai tốn kém mà hiếm khi để một hợp chất đã chết lọt qua.

1. Hãy nói bạn sẽ đặt một vạch lỏng hay chặt ở giai đoạn đầu, và vì sao, theo hai kiểu sai lầm.
2. Hãy nói bạn sẽ đặt một vạch lỏng hay chặt ở giai đoạn hai, và vì sao.
3. Hãy giải thích làm sao hai giai đoạn cùng nhau giữ cả tỉ lệ báo động giả lẫn tỉ lệ hiệu ứng bị bỏ sót đều thấp, ở nơi một giai đoạn đơn lẻ không thể.
:::

::: exercise exr:f4-10-critique {level=3 kind=context}
Hãy tìm một bản tin, một sách giáo khoa hay một bài báo nêu một kết quả là có ý nghĩa ở một mức nào đó, nơi một nhóm phép đo nằm sau tuyên bố.

1. Hãy viết ra tuyên bố chính xác và mức được dùng.
2. Hãy nói liệu bản tường thuật có đọc từ có ý nghĩa theo bất kì cách sai nào mà chương cảnh báo, và trích lời văn cho thấy điều đó.
3. Hãy nói bản tường thuật sẽ cần thêm gì, bên cạnh giá trị p, để một người đọc phán xét được liệu kết quả có quan trọng không, và liệu tỉ lệ nền sau tuyên bố là cao hay thấp.
:::

::: exercise exr:f4-10-replication {level=3 kind=computation}
Một lĩnh vực thử nhiều ý tưởng xa vời, nên trong các kết quả có ý nghĩa của nó ở $\alpha = 0.05$, chỉ 1 trên 3 là một hiệu ứng thật và 2 trên 3 còn lại là báo động giả. Một kết quả giờ được lặp lại trong một nghiên cứu mới ở cùng mức, với lực 0,8 cho một hiệu ứng thật.

1. Trong 300 kết quả có ý nghĩa, bao nhiêu là hiệu ứng thật và bao nhiêu là báo động giả?
2. Trong các hiệu ứng thật, bao nhiêu lặp lại thành có ý nghĩa ở lực 0,8? Trong các báo động giả, bao nhiêu lặp lại thành có ý nghĩa ở $\alpha = 0.05$?
3. Trong các kết quả có ý nghĩa lần thứ hai, phần nào giờ là hiệu ứng thật? Hãy so nó với 1 trên 3 trước khi lặp, và nói vì sao một lần lặp giúp ích.
:::
