---
title: Giá trị p
source: content/F4-experiments-and-statistics/10-the-p-value/index.md
source_hash: b54297f1
translator: agent:f4-ch10
reviewed_by: ""
---

::: figure fig:f4-10-opening-plate {fig=f4-10-opening-plate width=1 alt="Một đường cong hình gò duy nhất, dâng cao ở giữa và hạ xuống về cả hai phía, vẽ trên một trục ngang các khoảng cách, đọc không có khoảng cách ở chính giữa và chạy tới một khoảng cách lớn hơn ở bên phải. Đường cong là tập các khoảng cách bạn sẽ thấy nếu phép điều trị không làm gì, kết quả của việc xáo nhãn nhiều lần như trong phép xáo của chương trước. Một đường thẳng đứng cao đứng xa tít trong đuôi phải, mang tiêu đề khoảng cách bạn thấy. Phần diện tích nhỏ của đường cong bên ngoài đường đó, ngoài trong đuôi, được tô bóng và mang nhãn giá trị p, và phần diện tích tương ứng trong đuôi trái cũng được tô bóng. Một dải băng chạy ngang trên đỉnh hỏi nếu phép điều trị không làm gì, ngẫu nhiên tự nó cho một khoảng cách xa thế này bao lâu một lần. Bốn ghi chú nhỏ dọc theo đáy, mỗi cái có một dấu chéo, đọc nó không phải xác suất phép điều trị không làm gì, không phải xác suất kết quả do may rủi, không phải hiệu ứng lớn bao nhiêu, và không phải một câu có hay không tự thân."}
Giá trị p là mảnh tô bóng trong đuôi: nếu phép điều trị không làm gì, tỉ lệ các lần xáo rơi vào một khoảng cách ít nhất xa như cái bạn thấy. Chỉ có vậy thôi. Bốn ghi chú có dấu chéo dọc theo đáy là bốn điều người ta đọc ra từ nó mà nó không nói. Chương này dựng giá trị p từ phân phối không của chương trước, rồi vạch ranh giới giữa điều nó nói với bạn và điều nó không nói.
:::

Bạn đã chạy phép xáo. Ở Chương 9 bạn lấy một hiệu giữa hai nhóm, một nhóm thuốc và một nhóm đối chứng, rồi bạn xáo các nhãn nhiều lần và tính hiệu mỗi lần khi không có sự chia thật nào giữa các nhóm. Độ trải của những hiệu đã xáo đó là phân phối không: các khoảng cách mà ngẫu nhiên tự nó tung ra khi phép điều trị không làm gì. Khoảng cách thật của bạn nằm đâu đó trên độ trải ấy. Nếu nó nằm gần giữa khối, ngẫu nhiên có thể dễ dàng tạo một khoảng cách như thế. Nếu nó nằm xa tít trong đuôi, ngẫu nhiên hiếm khi tạo một khoảng cách như thế. Giá trị p đặt một con số lên việc khoảng cách của bạn nằm xa thế nào.

Con số ấy là một xác suất, và nó trả lời đúng một câu hỏi: nếu phép điều trị không làm gì, ngẫu nhiên tự nó cho một kết quả xa cái không-hiệu-ứng ít nhất bằng cái bạn thấy bao lâu một lần? Một giá trị p nhỏ nói rằng ngẫu nhiên tự nó hiếm khi vươn xa thế, nên dữ liệu khớp kém với ý tưởng không có hiệu ứng. Một giá trị p lớn nói rằng ngẫu nhiên tự nó thường vươn xa thế, nên dữ liệu khớp đủ tốt với không có hiệu ứng, và bạn chưa thấy lí do nào để loại bỏ nó.

Một câu đó đáng giá hơn cả phần còn lại của chương, vì gần như mọi lạm dụng giá trị p đều đến từ việc đọc nó như câu trả lời cho một câu hỏi khác. Nó không phải xác suất phép điều trị không làm gì. Nó không phải xác suất kết quả của bạn là may rủi. Nó không phải một thước đo hiệu ứng lớn bao nhiêu. Tự nó, nó không bảo bạn hành động hay không. Mỗi điều này là một câu hỏi thật, và mỗi điều đều quan trọng, và giá trị p không trả lời điều nào cả. Nửa chương này dựng con số, và nửa kia giữ vững ranh giới chống lại bốn cách đọc ấy [@wasserstein2016].

Giá trị p cũng mang theo một vạch kẻ bên cạnh: một mức, cố định trước khi bạn nhìn, dưới mức ấy bạn đồng ý gọi một kết quả là đáng ngạc nhiên. Vạch ấy, và hai kiểu sai lầm bạn có thể mắc tại nó, và lí do một kết quả đáng ngạc nhiên vẫn có thể sai khi điều bạn tìm là hiếm, là phần còn lại của chương. Đến cuối, bạn có thể nói con số ấy là gì, nói nó không là gì, và đọc một tuyên bố về một phát hiện có ý nghĩa với cái đầu tỉnh táo.

## Mục tiêu

Sau chương này bạn có thể:

- nói trong một câu giá trị p là gì, như một xác suất tính dựa trên giả định phép điều trị không làm gì;
- kể ba điều giá trị p không phải, và nói vì sao mỗi cách đọc đi sai;
- chọn một mức ý nghĩa trước khi bạn nhìn dữ liệu, và nói một kết quả có ý nghĩa nghĩa là gì và không nghĩa là gì;
- kể hai kiểu sai lầm một phép thử có thể mắc, và đọc một bảng sự thật đặt cạnh quyết định của bạn;
- giải thích vì sao nhiều phát hiện có ý nghĩa lại sai khi hiệu ứng bạn tìm là hiếm.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:f4-10-ready
1. Hai nhóm chuột có nhịp tim nghỉ trung bình là 300 và 320 nhịp mỗi phút. Hiệu giữa hai nhóm là bao nhiêu, và theo hướng nào? (Tập F4, Chương 2.)
2. Bạn tung một đồng xu cân và nó ra mặt ngửa. Trong nhiều lần tung, tỉ lệ nào ra ngửa, và một xác suất 0,05 nghĩa là gì tính theo tỉ lệ trên một trăm? (Tập F4, Chương 3.)
3. Ở Chương 9 bạn đã xáo các nhãn nhóm nhiều lần và tính hiệu mỗi lần. Độ trải của những hiệu đã xáo đó đại diện cho điều gì? (Tập F4, Chương 9.)
4. Một phép thử cho một bệnh dương tính ở 99 trong 100 người có bệnh. Điều đó có cho bạn biết tỉ lệ người có kết quả dương tính mà thật sự có bệnh không? Nói vì sao có hoặc vì sao không. (Toán phổ thông.)
5. Một biểu đồ tần suất cho thấy chiều cao của một nghìn cây. Bạn đọc tỉ lệ cây cao hơn một chiều cao cho trước khỏi bức tranh thế nào? (Tập F4, Chương 7.)
:::

## Bản đồ của chương

Lối đi qua chương nằm ở @fig:f4-10-chapter-map. Chặng đầu dựng con số từ phân phối không bạn đã có. Chặng hai giữ nó chống lại các cách đọc nó không thể gánh. Chặng ba vạch ranh giới ý nghĩa, chặng bốn gọi tên hai sai lầm tại vạch ấy, và chặng cuối cho thấy vì sao một kết quả có ý nghĩa vẫn có thể sai.

::: figure fig:f4-10-chapter-map {fig=f4-10-chapter-map width=0.9 alt="Một lối đi với năm chặng, từ trái sang phải, mỗi chặng có một con số và một biểu tượng nhỏ. Một, giá trị p là gì, một cái gò với một đuôi tô bóng. Hai, nó không là gì, cùng cái gò ấy với một dấu chéo xuyên qua một nhãn sai. Ba, vạch bạn vẽ, một cái gò với một đường thẳng đứng cắt đứt đuôi. Bốn, hai kiểu sai lầm, một lưới hai nhân hai nhỏ. Năm, khi có ý nghĩa vẫn sai, một cái cây tách thành các nhánh. Chặng đầu dựng con số, chặng hai giữ nghĩa của nó, và ba chặng cuối đưa nó vào việc."}
Năm chặng, theo thứ tự bạn gặp. Bạn dựng con số ở @sec:what-the-p-value-is, giữ nghĩa của nó ở @sec:what-it-is-not, vạch ranh giới ý nghĩa ở @sec:the-line-you-draw, gọi tên hai sai lầm ở @sec:two-kinds-of-mistake, và thấy vì sao một kết quả có ý nghĩa có thể sai ở @sec:the-base-rate.
:::

## Dự đoán

Hãy viết câu trả lời cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai cũng có ích: bạn sẽ biết đúng khoảnh khắc mình đổi ý.

1. Một nghiên cứu báo cáo một giá trị p bằng 0,03. Có phải 0,03 là xác suất phép điều trị không làm gì không? Viết có hoặc không, và một lí do.
2. Hai phòng thí nghiệm mỗi bên thử một loại thuốc và mỗi bên báo cáo một giá trị p bằng 0,03. Thuốc thứ nhất là bản sao gần của một loại đã có tác dụng. Thuốc thứ hai là một canh bạc xa mà ít ai mong có tác dụng. Hai kết quả có khả năng là hiệu ứng thật ngang nhau không? Viết có hoặc không, và một lí do.

@sec:what-it-is-not trả lời câu hỏi thứ nhất, và @sec:the-base-rate trả lời câu hỏi thứ hai.
