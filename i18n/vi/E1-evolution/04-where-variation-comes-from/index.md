---
title: Biến dị đến từ đâu
source: content/E1-evolution/04-where-variation-comes-from/index.md
source_hash: 7e912f39
translator: agent:e1-ch04
reviewed_by: ""
---

::: figure fig:e1-04-opening-plate {fig=e1-04-opening-plate width=1 alt="Hai mươi đĩa tròn xếp thành hai hàng, mỗi hàng mười đĩa. Mỗi đĩa có số chấm bằng con số viết bên dưới. Hàng thứ nhất đọc là 1, 0, 3, 0, 0, 5, 0, 5, 0, 6. Hàng thứ hai đọc là 107, 0, 0, 0, 1, 0, 0, 64, 0, 35. Mười một đĩa trống. Ba đĩa có 107, 64 và 35 chấm được vẽ bằng màu nhấn và chật kín chấm, còn không đĩa nào khác có hơn sáu chấm."}
Hai mươi mẻ cấy của một chủng vi khuẩn, mỗi mẻ được nuôi trong ống riêng, rồi được trải lên đĩa riêng cùng với một virus giết chúng. Mỗi chấm là một khuẩn lạc sống sót, và con số là số đếm của thí nghiệm năm 1943 [@luria1943]. Vị trí các chấm trong đĩa được vẽ ngẫu nhiên. Vì sao một đĩa có 107 khuẩn lạc trong khi mười một đĩa không có khuẩn lạc nào?
:::

Về sau Salvador Luria kể lại ông đã tìm ra thí nghiệm của chương này như thế nào. Ông dự một buổi khiêu vũ của trường đại học, và ông nhìn một đồng nghiệp bỏ từng đồng xu vào một máy đánh bạc [@luria1984]. Phần lớn các đồng xu không đem lại gì. Thỉnh thoảng một đồng xu trúng lớn. Luria đã làm việc nhiều tháng với những vi khuẩn sống sót qua một virus. Số vi khuẩn sống sót thay đổi nhiều từ mẻ cấy này sang mẻ cấy khác, đến mức ông coi các thay đổi ấy là một lỗi trong công việc của mình. Bên chiếc máy, ông nhận ra rằng chính các thay đổi có thể là câu trả lời.

Câu hỏi đằng sau các số đếm là một câu hỏi cũ và lớn. Một quần thể gặp một mối nguy, và một số thành viên của nó mang biến thể cứu được chúng. Mối nguy đã tạo ra biến thể đó chăng? Hay biến thể đã có từ trước, vì một lí do không dính gì tới mối nguy? Chương 2 của tập này dựng chọn lọc tự nhiên từ biến dị, di truyền và sự sống sót không đồng đều. Chương đó coi biến dị là cái đã có sẵn. Chương này hỏi biến dị đến từ đâu, và bắt đầu với thí nghiệm đã biến câu hỏi ấy thành một câu hỏi về con số.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu hai giả thuyết mà Luria và Max Delbrück đặt đối diện nhau, và nói mỗi giả thuyết tiên đoán gì về độ phân tán giữa các mẻ cấy;
- tính tỉ số phương sai trên trung bình của một bộ số đếm, và nói một giá trị gần 1 và một giá trị lớn hơn 1 nhiều lần có nghĩa gì;
- giải thích một mẻ cấy trúng lớn bằng thời điểm của một đột biến trong một gia đình tế bào đang lớn lên;
- tìm số đột biến trung bình trong một mẻ cấy từ tỉ lệ mẻ cấy không có tế bào đột biến nào;
- giải thích bản sao bằng nhung của một đĩa tìm ra những vi khuẩn đề kháng chưa từng gặp virus như thế nào;
- nói từ ngẫu nhiên có nghĩa gì khi dùng cho đột biến, và nêu ba điều nó không có nghĩa;
- phân biệt ba nguồn biến thể của một quần thể: đột biến, tái tổ hợp và dòng gene.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:e1-04-ready
1. Đột biến tự phát là gì? (Tập G1, Chương 11.)
2. Bạn tính phương sai của một mẫu gồm năm số đếm như thế nào? (Tập F4, Chương 7.)
3. Một tế bào phân chia, rồi các tế bào con phân chia, và cứ thế tiếp tục. Sau mười vòng phân chia có bao nhiêu tế bào? (Tập F1, Chương 12.)
4. Hai sự kiện độc lập, mỗi sự kiện có xác suất 0,9. Xác suất để cả hai cùng xảy ra là bao nhiêu? (Tập G1, Chương 3.)
5. Ba điều kiện nào cùng nhau tạo ra chọn lọc tự nhiên? (Chương 2 của tập này.)
:::

## Bản đồ của chương

Đường đi qua chương nằm trong @fig:e1-04-chapter-map. Năm trạm đầu thuộc về một câu hỏi, nhu cầu có gây ra đúng đột biến cần thiết hay không, và về hai thí nghiệm đã trả lời nó. Trạm thứ sáu đặt ra giới hạn cho từ ngẫu nhiên. Trạm thứ bảy rời đột biến và hỏi phép lai và sự di cư đem biến thể mới vào một quần thể như thế nào.

::: figure fig:e1-04-chapter-map {fig=e1-04-chapter-map width=1 alt="Một con đường có bảy trạm xếp thành hai hàng, mỗi trạm có một hình nhỏ. Hàng trên, từ trái sang phải. Nhu cầu có gây ra thay đổi: một tế bào với dấu hỏi. Hai tiên đoán: hai bộ cột, một bộ đều và một bộ không đều. Các số đếm năm 1943: một đĩa đầy chấm bên cạnh một đĩa trống. Mẻ cấy không có gì: một đường cong đi xuống. Con đường rẽ xuống hàng dưới, đọc từ phải sang trái. Bản sao bằng nhung: một con dấu tròn phía trên một đĩa. Ngẫu nhiên nghĩa là gì: một con xúc xắc. Tổ hợp mới và dòng mới đến: hai thanh có hai nửa khác màu và một mũi tên từ bên ngoài."}
Bảy trạm. Hai trạm đầu dựng câu hỏi. Ba trạm tiếp theo trả lời nó, bằng các số đếm, bằng một công thức và bằng một mảnh vải nhung. Hai trạm cuối hỏi ngẫu nhiên nghĩa là gì, và còn điều gì khác đem biến thể mới vào một quần thể.
:::

## Tiên đoán

Hãy viết câu trả lời cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy lại. Một lời đoán sai vẫn có ích: bạn sẽ biết lúc nào mình đổi ý.

1. Bạn nuôi 20 mẻ cấy riêng, mỗi mẻ từ vài tế bào, và bạn cũng lấy 20 mẫu từ một mẻ cấy lớn. Bạn đếm tế bào đề kháng trong cả 40. Bộ số đếm nào thay đổi nhiều hơn, nếu virus gây ra tính đề kháng khi nó đến? Bộ nào thay đổi nhiều hơn, nếu tính đề kháng xuất hiện tình cờ trong lúc các mẻ cấy sinh trưởng?
2. Một quần thể sói do hai con vật lập ra, và nó đã khép kín nhiều năm. Một con sói lạ đến và sinh sản. Nó có thể đem tới bao nhiêu allele mới ở một gene, và quần thể phải đợi bao lâu để đột biến đem tới chừng ấy?

@sec:two-predictions trả lời câu hỏi thứ nhất, và @sec:new-mixtures-and-new-arrivals trả lời câu hỏi thứ hai.
