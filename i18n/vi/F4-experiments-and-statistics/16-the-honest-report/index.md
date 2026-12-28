---
title: Bản báo cáo trung thực
source: content/F4-experiments-and-statistics/16-the-honest-report/index.md
source_hash: d9a2a4dc
translator: agent:f4-ch16
reviewed_by: ""
---

::: figure fig:f4-16-opening-plate {fig=f4-16-opening-plate width=1 alt="Hai con đường đi từ cùng một câu hỏi tới một khẳng định được công bố. Con đường trên, có đầu đề quyết định trước khi nhìn, bắt đầu bằng một kế hoạch niêm phong liệt kê một câu hỏi, một phép thử và đo bao nhiêu, khóa bằng một ổ khóa. Một mũi tên chạy tới dữ liệu, rồi tới một kết quả, rồi tới một báo cáo có mũi tên chỉ thẳng ngược về kế hoạch. Con đường dưới, có đầu đề quyết định sau khi nhìn, bắt đầu bằng cùng dữ liệu ấy, rồi xòe ra thành nhiều nhánh lựa chọn phân tích, một nhánh trong đó được khoanh tròn và ghi có ý nghĩa, rồi chảy tới một báo cáo trình bày nhánh đó như thể nó đã được dự đoán. Một dải chữ ngang trên cùng hỏi bạn quyết định trước khi nhìn, hay sau khi nhìn. Con đường trên ghi trung thực và con đường dưới đánh dấu bằng một dấu gạch chéo."}
Cùng một câu hỏi và cùng một dữ liệu có thể cho một báo cáo trung thực hay một báo cáo gây lầm. Khác biệt nằm ở lúc bạn quyết định. Trên con đường trên, câu hỏi, phép thử và cỡ mẫu được cố định trong một kế hoạch niêm phong trước khi dữ liệu đến, nên kết quả trả lời đúng câu hỏi bạn đã đặt. Trên con đường dưới, câu hỏi, phép thử và câu chuyện được chọn sau khi đã có dữ liệu, từ nhiều nhánh mà dữ liệu cho phép, và nhánh duy nhất đạt được khoác áo một dự đoán. Chương này nói về con đường trên.
:::

Bạn đã làm công việc của cả tập này. Bạn đã hỏi một câu hỏi công bằng, đặt một nhóm được xử lí cạnh một nhóm đối chứng, giao việc chia nhóm cho ngẫu nhiên, đếm đúng đơn vị, vẽ dữ liệu trước khi thử chúng, đo độ trải và độ bất định, rồi chạy một phép thử và đọc giá trị p của nó với cái đầu tỉnh táo. Bây giờ bạn phải báo cáo điều mình tìm thấy, để một người khác có thể đánh giá nó và xây tiếp trên nó. Bước cuối này quyết định mọi sự cẩn thận trước đó có đáng gì hay không.

Mối nguy mà chương này bàn tới không phải là gian lận. Nó là những lựa chọn nhỏ, trông có vẻ trung thực, mà một người đưa ra trong lúc nhìn vào dữ liệu mình đã quan tâm sẵn. Bỏ giá trị ngoại lai nào. Có thêm mười hai con vật đến muộn hay không. Chấm kết quả theo cách nào trong ba cách. Khi nào thì ngừng thu dữ liệu và nhìn. Mỗi lựa chọn tự nó có vẻ công bằng. Gộp lại, và được lái bởi mong muốn thấy một hiệu ứng, chúng biến một nghiên cứu không tìm thấy gì thành một nghiên cứu báo cáo một kết quả gọn gàng và sai. Người đọc chỉ thấy kết quả gọn gàng đó, và không phân biệt được nó với một kết quả đúng.

Cách phòng điều này cũ hơn cả thống kê và nói ra thì giản dị: hãy quyết định bạn sẽ trả lời câu hỏi thế nào trước khi thấy dữ liệu trả lời nó. Bạn viết ra trước câu hỏi, phép thử và số đơn vị, bạn cố định trước vạch ý nghĩa, rồi bạn báo cáo điều mà phép thử đã định trước cho ra, dù nó cho ra gì. Một kết quả được định trước rồi mới tìm thấy có nghĩa nhiều hơn hẳn cùng kết quả đó được đào ra từ dữ liệu về sau. Chương này dựng thói quen ấy, gọi tên hai cách nó hỏng, và đưa ra cách chữa.

Chương này cũng khép lại tập sách, nên nó gom các mối chỉ lại. Mức ý nghĩa của Chương 10 chỉ giữ được tỉ lệ báo động giả đã hứa khi phép thử được cố định trước. Lực của Chương 15 là lí do cỡ mẫu thuộc về kế hoạch. Cỡ của hiệu ứng và khoảng tin cậy của nó, từ Chương 8, là cái mà một báo cáo trung thực đưa ra bên cạnh giá trị p. Thói quen nhìn trước, từ Chương 6, là cách bạn khám phá dữ liệu mà không tự lừa mình, một khi bạn giữ việc khám phá tách khỏi việc thử.

## Mục tiêu

Sau chương này bạn có thể:

- nói một kế hoạch viết ra cố định điều gì trước khi dữ liệu đến, và vì sao cố định trước câu hỏi, phép thử và cỡ mẫu thì bảo vệ kết quả;
- giải thích nhiều lần nhìn vào dữ liệu và nhiều phép thử đã chạy thổi phồng tỉ lệ báo động giả thế nào, và nhận ra lỗi này trong một nghiên cứu;
- nói chọn câu chuyện sau khi thấy kết quả rồi trình bày nó như một dự đoán nghĩa là gì, và vì sao điều đó làm giá trị p mất hết nghĩa;
- nói vì sao một báo cáo trung thực đưa ra cỡ hiệu ứng và khoảng tin cậy của nó, chứ không chỉ một giá trị p đứng một mình;
- giải thích việc chia sẻ dữ liệu và phương pháp cho phép một nhóm khác làm lại công việc thế nào, và báo cáo đăng kí cùng việc đăng kí trước đặt kế hoạch lên trước kết quả ra sao.

## Bạn đã sẵn sàng chưa?

Trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại chỗ ghi sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:f4-16-ready
1. Một giá trị p cho bạn biết điều gì, và nó được tính dưới giả định nào? (Tập F4, Chương 10.)
2. Mức ý nghĩa là gì, và vì sao Chương 10 nói bạn phải đặt nó trước khi nhìn vào dữ liệu? (Tập F4, Chương 10.)
3. Một phép thử cho kết quả không có ý nghĩa. Gọi tên hai trạng thái của thế giới có thể nằm sau điều đó, và nói vì sao một nghiên cứu nhỏ làm một trong hai dễ xảy ra. (Tập F4, Chương 10.)
4. Một khoảng tin cậy quanh một hiệu ứng cho bạn biết điều gì mà một giá trị p không cho? (Tập F4, Chương 8.)
5. Ở Chương 6 bạn đã vẽ dữ liệu trước mọi phép thử. Vì sao nhìn vào dữ liệu là việc tốt, và khi nào nó có thể dẫn bạn lạc lối nếu sau đó bạn thử trên chính dữ liệu ấy? (Tập F4, Chương 6.)
:::

## Bản đồ của chương

Lối đi qua chương ở @fig:f4-16-chapter-map. Chặng đầu đặt ra thói quen viết kế hoạch. Hai chặng tiếp gọi tên hai cách mà một phân tích linh động đánh lừa bạn. Chặng thứ tư đưa ra cái cần báo cáo bên cạnh giá trị p, và chặng cuối chia sẻ công việc và gọi tên cách chữa.

::: figure fig:f4-16-chapter-map {fig=f4-16-chapter-map width=0.9 alt="Một lối đi với năm chặng, từ trái sang phải, mỗi chặng có một con số và một biểu tượng nhỏ. Một, kế hoạch trước khi nhìn, một tài liệu niêm phong với một ổ khóa. Hai, khu vườn những lối rẽ nhánh, một cái cây chia nhánh. Ba, câu chuyện kể như dự đoán, một tấm bia với mũi tên được vẽ quanh một cái lỗ đã có sẵn. Bốn, hiệu ứng và khoảng của nó, một điểm với một thanh ngang đi qua. Năm, chia sẻ để người khác soát, một tập hồ sơ với một mũi tên đi vào và một mũi tên đi ra. Chặng đầu đặt ra thói quen, hai chặng giữa gọi tên các lỗi, và hai chặng cuối nói cần báo cáo gì và làm sao để người khác lặp lại được."}
Năm chặng, theo thứ tự bạn gặp. Bạn viết kế hoạch trước ở @sec:the-plan-before-you-look, đi trong khu vườn những lối rẽ nhánh ở @sec:the-garden-of-forking-paths, bắt gặp câu chuyện kể như dự đoán ở @sec:the-story-told-as-a-prediction, báo cáo hiệu ứng và khoảng của nó ở @sec:the-effect-and-its-interval, và chia sẻ công việc ở @sec:sharing-so-others-can-check.
:::

## Dự đoán

Viết câu trả lời cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai cũng có ích: bạn sẽ biết đúng lúc mình đổi ý.

1. Một nhóm đo hai mươi thứ về một giống cây trồng và thử từng thứ một với đối chứng, với vạch ý nghĩa ở mức thường lệ 1 trên 20. Giống cây không có hiệu ứng thật nào lên bất kì thứ nào trong hai mươi thứ. Bạn chờ đợi chừng bao nhiêu trong hai mươi phép thử cho kết quả có ý nghĩa do ngẫu nhiên? Viết một con số, và một lí do.
2. Hai bài báo cùng báo cáo một loại thuốc với giá trị p là 0,03. Bài thứ nhất đã cố định loại thuốc, liều và phép thử trong một kế hoạch trước khi thu dữ liệu. Bài thứ hai đã thử sáu loại thuốc ở ba liều rồi báo cáo cái đạt. Hai kết quả có đáng tin như nhau không? Viết có hay không, và một lí do.

@sec:the-garden-of-forking-paths trả lời câu hỏi thứ nhất, và @sec:the-plan-before-you-look trả lời câu hỏi thứ hai.
