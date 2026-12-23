---
title: Bài tập
source: content/G1-genetics/15-many-genes/exercises.md
source_hash: c5eaf1d6
translator: agent:g1-c1-15
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Với mỗi phép lai, hãy hỏi trước có bao nhiêu gene tác động và các allele của chúng có cộng không. Hãy cho các tỷ lệ bằng số nguyên, và xem mỗi allele đỏ, hay mỗi allele nâng tính trạng, như thêm cùng một lượng cố định.

::: exercise exr:g1-15-discrete-or-quantitative {level=1 kind=context}
Với mỗi tính trạng, hãy nói nó là rời rạc hay số lượng, và nói bạn sẽ vẽ đồ thị một nhóm cá thể để thể hiện nó ra sao: một hạt đậu tròn hay nhăn; khối lượng của một quả cà chua chín; số chân trên một côn trùng; chiều cao của một cây hướng dương; năng suất của một cánh đồng lúa mì.
:::

::: exercise exr:g1-15-additive-vs-dominant {level=1 kind=context}
Một allele cộng gộp và một allele trội đặt kiểu hình của một thể dị hợp theo những cách khác nhau.

1. Thể dị hợp ngồi ở đâu với một gene cộng gộp đơn lẻ, so với hai thể đồng hợp?
2. Nó ngồi ở đâu với một gene trội-và-lặn?
3. Vì sao tính cộng gộp, không phải tính trội, dẫn tới một dải phân bậc khi vài gene tác động?
:::

::: exercise exr:g1-15-two-gene-shades {level=1 kind=computation}
Ở một cây, hai gene cộng gộp đặt màu cánh hoa, và mỗi allele màu thêm cùng một lượng sắc tố. Một cây đầy màu được lai với một cây không màu.

1. Kiểu hình của thế hệ thứ nhất là gì, và nó đồng đều hay trải?
2. Thế hệ thứ hai thể hiện bao nhiêu sắc?
3. Hãy cho tỷ lệ của các sắc, và phần nhạt như ông bà không màu.
:::

::: exercise exr:g1-15-count-classes {level=2 kind=computation}
Một tính trạng số lượng do các gene cộng gộp đặt, mỗi gene dị hợp ở cả hai cha mẹ của một phép lai.

1. Với ba gene, hãy cho số lớp, tỷ lệ thế hệ thứ hai, và phần đời con cực như một cha mẹ.
2. Với năm gene, hãy cho số lớp và phần cực như một cha mẹ.
3. Hãy nêu hai quy tắc bạn đã dùng, theo số gene $n$.
:::

::: exercise exr:g1-15-count-back {level=2 kind=data}
Mỗi hàng mô tả thế hệ thứ hai của một phép lai giữa hai thể đồng hợp cực cho một tính trạng số lượng. Với mỗi hàng, hãy cho số gene cộng gộp khớp nhất, và nói mỗi manh mối dẫn tới câu trả lời của bạn ra sao.

| Lớp thấy được | Phần cực như một cha mẹ |
| --- | --- |
| 5 | khoảng 1 trong 16 |
| 7 | khoảng 1 trong 64 |
| 9 | khoảng 1 trong 256 |

1. Hãy cho số gene cho mỗi hàng.
2. Với hàng giữa, hãy viết tỷ lệ thế hệ thứ hai đầy đủ.
3. Hãy giải thích vì sao hai manh mối trong mỗi hàng nên nhất trí, và nó sẽ nghĩa là gì nếu chúng không.
:::

::: exercise exr:g1-15-read-norm {level=2 kind=data}
Ba dòng vô tính, mỗi dòng một kiểu gene khác nhau, được trồng ở độ cao thấp, giữa và cao, và chiều cao của chúng được ghi lại. Dòng P cao nhất ở độ cao thấp và thấp nhất ở độ cao cao. Dòng R thấp nhất ở độ cao thấp và cao nhất ở độ cao cao. Dòng Q trung bình ở mọi độ cao.

1. Hãy phác ba mức phản ứng trên một đồ thị, với độ cao dọc theo đáy và chiều cao lên bên cạnh.
2. Những cặp đường cong nào phải cắt nhau? Một chỗ cắt nghĩa là gì?
3. Một người trồng ở độ cao giữa hỏi nên trồng dòng nào cho chiều cao. Bạn trả lời gì, và vì sao câu trả lời cần độ cao?
:::

::: exercise exr:g1-15-env-vs-genetic {level=2 kind=context}
Hai cánh đồng lúa mạch đều cho cùng một dải trải chiều cao trơn tru, hình chuông.

1. Hãy cho một cách mà dải trải trong một cánh đồng có thể chủ yếu do di truyền, và một cách nó có thể chủ yếu do môi trường.
2. Bạn có thể phân biệt hai cánh đồng bằng cách nhìn hai đồ thị chiều cao không? Hãy nói vì sao có hoặc không.
3. Loại nghiên cứu nào sẽ tách phần di truyền của biến dị khỏi phần môi trường, và tập nào đảm nhận phép đo đó?
:::

::: exercise exr:g1-15-threshold {level=2 kind=context}
Một bệnh tất-cả-hoặc-không nào đó ở một cây trồng xuất hiện ở khoảng 1 cây trong 20 trên một vùng, và nó được biết là một tính trạng ngưỡng.

1. Tính trạng số lượng ẩn được gọi là gì, và nó quyết định một cây có hiện bệnh hay không ra sao?
2. Vì sao đời con của các cây mắc hiện bệnh thường hơn 1 trong 20, dù không gene đơn lẻ nào điều khiển nó?
3. Bệnh có di truyền không? Hãy giải thích một tính trạng có thể vừa đa gene vừa tất-cả-hoặc-không ra sao.
:::

::: exercise exr:g1-15-name-the-case {level=2 kind=data}
Với mỗi phép lai của hai thể dị hợp hoặc hai cha mẹ trung gian, hãy nêu tên cái gì đang vận hành và cho lý do.

| Tính trạng | Số đếm đời con |
| --- | --- |
| hình dạng đậu | 303 tròn, 101 nhăn |
| màu hoa, một gene | 24 đậm, 49 vừa, 25 nhạt |
| màu hạt, hai gene | 6 đậm, 25 đậm-vừa, 38 vừa, 24 nhạt-vừa, 7 nhạt |

1. Với mỗi hàng, hãy nói nó thể hiện tính trội thường, trội không hoàn toàn ở một gene, hay di truyền đa gene với các allele cộng gộp.
2. Với mỗi hàng, hãy nói số đếm gần tỷ lệ nào nhất.
3. Với hàng thứ ba, hãy nói bao nhiêu gene tác động và bạn biết ra sao.
:::

::: exercise exr:g1-15-derive-extreme {level=3 kind=derivation}
Một tính trạng số lượng do $n$ gene cộng gộp không liên kết đặt, mỗi gene dị hợp ở cả hai cha mẹ của một phép lai. Hãy chứng tỏ rằng phần thế hệ thứ hai mang tất cả $2n$ allele nâng tính trạng, và như vậy khớp cha mẹ cực cao, là $(1/4)^n$.

1. Hãy lập luận rằng mỗi allele một đời con nhận được là nâng tính trạng với cơ may một nửa, độc lập với các allele khác.
2. Hãy dùng quy tắc nhân của Chương 3 để tìm cơ may rằng tất cả $2n$ allele là nâng tính trạng.
3. Hãy chứng tỏ câu trả lời của bạn bằng $(1/4)^n$, và kiểm nó với một-trong-mười-sáu của phép lai lúa mì hai gene.
:::

::: exercise exr:g1-15-threshold-shift {level=3 kind=derivation}
Một tính trạng ngưỡng hiện ở phần của một quần thể có nguy cơ nằm vượt qua một ngưỡng cố định. Nguy cơ là một đường cong hình chuông.

1. Hãy vẽ đường cong nguy cơ và ngưỡng, và tô phần hiện tính trạng.
2. Các điều kiện sống đổi sao cho cả đường cong dịch về phía ngưỡng, không đổi gene nào. Hãy chỉ trên hình vẽ của bạn chuyện gì xảy ra với phần hiện tính trạng.
3. Hãy giải thích vì sao điều này nghĩa là một sự dâng lên của một tính trạng ngưỡng qua một quần thể không nhất thiết nghĩa là các gene của nó đã đổi.
:::

::: exercise exr:g1-15-design-norm {level=3 kind=context}
Bạn muốn biết mức phản ứng của một giống khoai tây cho năng suất, qua ba loại đất: nghèo, trung bình và giàu.

1. Hãy thiết kế việc trồng. Bạn làm sao để chắc rằng các cây trong ba loại đất chung một kiểu gene, và rằng đất là thứ duy nhất khác?
2. Bạn sẽ vẽ gì, và một bộ đường cong phẳng sẽ cho bạn biết gì, so với một bộ dốc đứng?
3. Bạn thử một giống thứ hai theo cùng cách, và đường cong của nó cắt đường cong thứ nhất. Chỗ cắt cho một người trồng phải chọn một giống cho cả đất giàu lẫn đất nghèo biết gì?
:::
