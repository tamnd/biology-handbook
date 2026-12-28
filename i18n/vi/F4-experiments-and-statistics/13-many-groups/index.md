---
title: Nhiều nhóm
source: content/F4-experiments-and-statistics/13-many-groups/index.md
source_hash: cf579afc
translator: agent:f4-ch13
reviewed_by: ""
---

::: figure fig:f4-13-opening-plate {fig=f4-13-opening-plate width=1 alt="Bốn cột điểm lên một thang chiều cao chồi tính bằng xentimét, mỗi cột cho một cách xử lí: đối chứng, phân bón A, phân bón B và phân bón C. Trong mỗi cột năm điểm nằm sát nhau, một chùm hẹp. Qua các cột các chùm nằm ở những độ cao khác nhau: đối chứng gần mười ba, phân bón B gần mười lăm, phân bón A gần mười bảy, và phân bón C gần hai mươi mốt. Một đoạn ngắn đánh dấu trung bình của mỗi nhóm. Các khoảng cách giữa các trung bình nhóm rộng bên cạnh độ trải chặt bên trong mỗi nhóm. Một dòng tiêu đề hỏi, các nhóm này có khác nhau chút nào không?"}
Bốn nhóm cây con, mỗi nhóm cho một cách xử lí, với chiều cao chồi của từng cây vẽ lên một thang. Các chiều cao được đặt ra cho chương này. Bên trong mỗi nhóm các cây nằm sát nhau. Các trung bình nhóm nằm ở những độ cao khác nhau. Chương này hỏi một câu hỏi của cả bức tranh: các nhóm có khác nhau chút nào không, hay những khoảng cách rộng thế này có thể đến từ độ trải trong nhóm do ngẫu nhiên? Câu trả lời đem độ trải giữa các trung bình nhóm so với độ trải bên trong các nhóm.
:::

Bạn có hơn hai nhóm để so sánh. Bốn khay cây con, mỗi khay một loại thức ăn. Ba dòng ruồi, mỗi dòng một tuổi thọ. Một đối chứng và ba liều của một loại thuốc. Câu hỏi là câu giản dị nhất của môn học: các nhóm có khác nhau chút nào không? Bạn đã có một phép thử cho hai nhóm, phép thử t của Chương 11, nên nước đi nhanh là lấy nó ra lần nữa và chạy trên mọi cặp. Với bốn nhóm đó là sáu phép thử t. Nước đi có vẻ an toàn, và nó là cái bẫy chính của chương này.

Cái bẫy là mỗi phép thử mang theo chút cơ hội báo động giả riêng, và các cơ hội chồng chất lên. Một phép thử t đơn lẻ ở mức thường có một phần hai mươi cơ hội gọi ra một khác biệt khi không có khác biệt nào. Chạy sáu phép thử như vậy trên các nhóm thực sự giống nhau, thì cơ hội ít nhất một trong sáu kêu khác biệt không còn là một phần hai mươi nữa. Nó là khoảng một phần tư. Chạy đủ nhiều phép thử thì một báo động giả gần như chắc chắn. Càng thử nhiều cặp, bạn càng dễ tìm ra một khác biệt không có thật.

Vậy bạn cần một phép thử trả lời một câu hỏi cho tất cả các nhóm cùng một lúc: gộp lại, các nhóm này có khác nhau không? Phép thử đó là phân tích phương sai. Ý của nó là cân hai loại độ trải với nhau. Nếu các cách xử lí không làm gì, các trung bình nhóm vẫn khác nhau chút ít, vì các cây trong một nhóm đã khác nhau, và trung bình của vài cây thì lắc lư. Sự lắc lư đó là độ trải bạn mong đợi từ biến thiên trong nhóm trên chính nó. Nếu các cách xử lí làm gì đó, các trung bình nhóm bị đẩy ra xa hơn sự lắc lư đó. Vậy bạn đo độ trải giữa các trung bình nhóm, bạn đo độ trải bên trong các nhóm, và bạn lấy tỉ số của chúng. Một tỉ số lớn nói các trung bình xa nhau hơn mức biến thiên trong nhóm có thể giải thích trên chính nó.

Tỉ số đó là thống kê F, đặt theo tên Ronald Fisher, người đã dựng phương pháp này vào những năm 1920 cho các thí nghiệm nông trại ở Rothamsted, nơi một cánh đồng chứa nhiều ô dưới nhiều cách xử lí cùng một lúc [@fisher1925; @fisher1935]. Chương này dựng thống kê F từ phương sai bạn đã biết của Chương 7, đọc một giá trị lớn nghĩa là gì, đếm các bậc tự do biến F thành một giá trị p, và kết thúc ở chỗ bạn được và không được làm gì sau khi phép thử nói có.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao chạy một phép thử t trên mọi cặp nhóm làm tăng cơ hội báo động giả, và tính cơ hội đó cho một số nhóm cho trước;
- tách tổng độ trải của dữ liệu gộp thành một phần giữa các nhóm và một phần trong nhóm, và nói mỗi phần đo gì;
- dựng thống kê F như tỉ số của độ trải giữa các nhóm trên độ trải trong nhóm, và nói một giá trị gần một và một giá trị trên một nhiều mỗi cái nghĩa là gì;
- đếm hai bậc tự do của một thống kê F từ số nhóm và số phép đo, và dùng chúng biến F thành một giá trị p;
- nói một kết quả có ý nghĩa cho biết và không cho biết điều gì, và kể tên so sánh định trước và hiệu chỉnh cho nhiều so sánh đến sau nó.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:f4-13-ready
1. Phương sai của một nhóm phép đo đo cái gì, và bạn tính nó từ các độ lệch ra sao? (Tập F4, Chương 7.)
2. Ở Chương 10 bạn đã gặp giá trị p. Một giá trị p nhỏ cho bạn biết gì về một kết quả? (Tập F4, Chương 10.)
3. Phép thử t của Chương 11 so sánh hai nhóm. Trong một câu, nó cân cái gì với cái gì? (Tập F4, Chương 11.)
4. Một phép thử đơn lẻ có một phần hai mươi cơ hội báo động giả. Nếu bạn tung một đồng xu cân xứng rơi mặt ngửa một lần trong hai mươi, cơ hội không có mặt ngửa nào trong hai lần tung là bao nhiêu? (Toán học nhà trường.)
5. Tính $0.95 \times 0.95$. (Toán học nhà trường.)
:::

## Bản đồ của chương

Lối đi qua chương nằm trong @fig:f4-13-chapter-map. Chặng đầu đặt ra vấn đề, ba chặng giữa dựng phép thử, và chặng cuối nói làm gì một khi nó trả lời.

::: figure fig:f4-13-chapter-map {fig=f4-13-chapter-map width=0.9 alt="Một lối đi có năm chặng, từ trái sang phải, mỗi chặng một con số và một biểu tượng nhỏ. Một, vì sao không chạy nhiều phép thử t, bốn điểm nối từng đôi bằng sáu đoạn thẳng. Hai, giữa và trong, hai chùm điểm nhỏ ở hai độ cao khác nhau, mỗi chùm có một đoạn ngang ở trung bình. Ba, thống kê F, một gạch phân số với một chấm trên và một chấm dưới. Bốn, bậc tự do và giá trị p, một đường cong lệch phải. Năm, sau một kết quả có ý nghĩa, một cột biển chỉ đường với hai mũi tên. Chặng đầu đặt ra vấn đề, ba chặng giữa dựng phép thử, và chặng cuối nói điều gì đến sau."}
Năm chặng, theo thứ tự bạn gặp. Bạn thấy vì sao nhiều phép thử t sai trong @sec:why-not-many-t-tests, tách độ trải thành giữa và trong trong @sec:between-and-within, dựng tỉ số trong @sec:the-f-statistic, đếm các bậc tự do và đọc một giá trị p trong @sec:degrees-of-freedom, và học điều gì đến sau một tiếng có trong @sec:after-a-significant-result.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai thì hữu ích: bạn sẽ biết khoảnh khắc mình đổi ý.

1. Bạn trồng cây con dưới bốn loại thức ăn thực sự đều như nhau, và bạn chạy một phép thử t trên mỗi cặp trong sáu cặp. Hãy đoán cơ hội ít nhất một trong sáu phép thử gọi ra một khác biệt. Viết một phân số hoặc một phần trăm.
2. Bốn trung bình nhóm nằm hơi xa nhau. Bạn muốn đo cái gì về các cây bên trong mỗi nhóm trước khi quyết định các nhóm thực sự khác nhau? Nêu tên nó trong một hai từ.

@sec:why-not-many-t-tests trả lời câu hỏi đầu, và @sec:between-and-within trả lời câu hỏi thứ hai.
