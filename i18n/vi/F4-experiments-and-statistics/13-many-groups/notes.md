---
title: Ghi chú
source: content/F4-experiments-and-statistics/13-many-groups/notes.md
source_hash: 18737637
translator: agent:f4-ch13
reviewed_by: ""
---

## Bàn về nó

1. Chương nói chạy một phép thử toàn cục trước bất kì so sánh theo cặp nào. Vậy mà câu hỏi một nhà sinh học muốn được trả lời nhất thường là nhóm nào thắng nhóm nào, không phải liệu các nhóm có khác nhau chút nào. Vì sao vẫn đáng hỏi câu rộng trước? Sẽ sai gì nếu bạn bỏ qua nó và đi thẳng tới các cặp?
2. Một so sánh định trước là cái bạn đặt tên trước khi thấy dữ liệu. Vì sao nó lại quan trọng, cho độ mạnh của một kết quả, việc bạn quyết một so sánh trước hay sau khi bạn nhìn? Các con số như nhau theo cả hai cách.
3. Hiệu chỉnh Bonferroni canh chống một báo động giả bằng cách làm mọi phép thử khắt khe hơn, với cái giá là bỏ lỡ các tác động thật. Khi nào bạn thà chịu rủi ro một báo động giả hơn là bỏ lỡ một khác biệt thật, và khi nào theo cách ngược lại? Hãy nghĩ tới một sàng lọc cho một tác dụng phụ có hại chọi một cuộc tìm một thuốc mới.

Một điều để thử với một người bạn: mỗi người bịa bốn nhóm năm con số, bí mật, vài cái với các nhóm thật sự cách nhau và vài cái với các nhóm giống nhau, rồi các bạn chỉ trao đổi bốn trung bình nhóm và độ trải trong nhóm và cố đoán F của nhau trước khi tính ra. Bạn sẽ cảm được tỉ số phụ thuộc cả hai độ trải cùng lúc thế nào.

## Lịch sử

Phân tích phương sai đến từ Ronald Fisher và các thử nghiệm đồng ruộng ở Rothamsted trong thập niên 1920, nơi một cánh đồng mang nhiều ô dưới nhiều cách xử lí và thói quen cũ so sánh chúng từng đôi một sụp đổ. Fisher trình bày phương pháp trong *Statistical Methods for Research Workers* năm 1925, và đặt nó vào trong thiết kế rộng hơn của các thí nghiệm trong sách năm 1935 của ông [@fisher1925; @fisher1935]. Ý của ông là tính toàn bộ độ trải của một bộ dữ liệu cùng lúc, tách nó thành phần do các cách xử lí và phần còn lại, và cân cái thứ nhất với cái thứ hai.

Chính tỉ số được đặt tên về sau. George Snedecor, người làm nhiều để lan các phương pháp của Fisher trong giới sinh học, đã lập bảng phân bố của tỉ số hai phương sai và viết nó bằng chữ F để vinh danh Fisher, và cái tên dính lại [@snedecor1934]. Vấn đề của đống so sánh thì cũ hơn bất kì một cách sửa nào, nhưng hiệu chỉnh giản dị thường được dạy nhất mang tên Carlo Bonferroni qua một bài báo năm 1961 của Olive Jean Dunn, người trình bày cách chia một mức ý nghĩa qua nhiều so sánh [@dunn1961].

## Ý này được dùng ở đâu

Phân tích phương sai là con ngựa thồ của các khoa học thí nghiệm. Bất cứ khi nào một nhà sinh học so sánh tăng trưởng, năng suất, biểu hiện hay sống sót qua ba cách xử lí, chủng hay liều trở lên, phép thử đầu tiên gần như luôn là một phân tích phương sai. Nó mở rộng xa quá trường hợp một chiều của chương này: một phân tích hai chiều tách các tác động của hai cách xử lí áp cùng nhau, như một loại phân và một mức sáng, và hỏi liệu chúng cộng vào hay tương tác. Cùng sự tách độ trải thành các phần có tên đó nằm dưới việc khớp đường thẳng trong Chương 14 và dưới các mô hình lớn hơn của thống kê về sau. Lớp canh chống nhiều so sánh trở lại bất cứ nơi đâu một nghiên cứu thử nhiều thứ cùng lúc, từ một sàng lọc hàng nghìn gene tới một thử nghiệm với nhiều kết cục.

## Sách khác

- *Statistical Methods for Research Workers* là nơi Fisher trình bày phân tích phương sai cho nhà khoa học đang làm việc; nó định hình cách sinh học phân tích các thí nghiệm kể từ đó [@fisher1925].
- *The Design of Experiments* đặt phương pháp vào trong kế hoạch của một thí nghiệm, nơi các cách xử lí và sự ngẫu nhiên hoá được chọn sao cho phân tích có thể lên tiếng [@fisher1935].
- *The Analysis of Biological Data* đi qua phân tích phương sai một chiều và hai chiều trên dữ liệu sinh học thật, với các đồ thị giữ trước các công thức [@whitlock2020].

## Các bài báo chính

- Fisher dựng phân tích phương sai và dạy nó cho một thế hệ nhà khoa học [@fisher1925].
- Snedecor lập bảng phân bố của tỉ số phương sai và đặt tên nó F theo Fisher [@snedecor1934].
- Dunn trình bày hiệu chỉnh Bonferroni cho việc chia một mức ý nghĩa qua nhiều so sánh [@dunn1961].
