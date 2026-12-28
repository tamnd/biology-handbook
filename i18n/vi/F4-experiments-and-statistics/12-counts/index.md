---
title: Số đếm
source: content/F4-experiments-and-statistics/12-counts/index.md
source_hash: 7db1f9c4
translator: agent:f4-ch12
reviewed_by: ""
---

::: figure fig:f4-12-opening-plate {fig=f4-12-opening-plate width=0.96 alt="Hai khung về một phép lai cây đậu. Khung trái, tiêu đề những gì ta đếm được, cho thấy một khay một trăm sáu mươi cây vẽ thành các chấm nhỏ, mỗi chấm là một cây. Các chấm chia thành một trăm ba mươi hai chấm đặc cho hoa tím và hai mươi tám chấm rỗng cho hoa trắng. Khung phải, tiêu đề điều tỉ lệ ba trên một dự đoán, cho thấy cùng một trăm sáu mươi cây chia theo quy tắc di truyền, một trăm hai mươi tím và bốn mươi trắng. Một dấu ngoặc đánh dấu khoảng chênh giữa hai mươi tám trắng thấy được và bốn mươi trắng dự đoán. Một câu hỏi vắt ngang phía trên đọc là khoảng chênh do ngẫu nhiên, hay tỉ lệ sai?"}
Một phép lai cây đậu cho 132 hoa tím và 28 trắng, trong 160 cây. Các số đếm được đặt ra cho chương này. Một quy tắc di truyền đơn giản dự đoán ba tím cho mỗi trắng, nên 120 tím và 40 trắng. Các số đếm không rơi đúng vào dự đoán. Câu hỏi của chương này là làm sao phân biệt một khoảng chênh mà chỉ ngẫu nhiên cũng tạo ra với một khoảng chênh nói rằng quy tắc sai. Bạn không thể trả lời bằng mắt. Bạn cần một cách đo khoảng chênh và cân nó với ngẫu nhiên.
:::

Dữ liệu trong chương này không phải là phép đo trên một thang. Chúng là số đếm những thứ rơi vào các nhóm. Một cây có hoa tím hoặc trắng. Một hạt nảy mầm hoặc không. Một con vật được điều trị sống hoặc chết. Bạn không đo từng cái rồi lấy trung bình. Bạn đếm bao nhiêu rơi vào mỗi nhóm, và tóm tắt là một số đếm hoặc một tỉ lệ, không phải một trung bình với độ tản. Các chương trước đã dựng trung bình, độ lệch chuẩn và sai số chuẩn cho phép đo trên một thang. Không cái nào hợp với một số đếm, nên số đếm cần tóm tắt riêng và kiểm định riêng.

Số đếm có mặt khắp nơi trong sinh học, vì phần lớn những gì bạn ghi là một có hoặc một không. Hạt có nảy mầm không? Con ruồi có mang đột biến không? Bệnh nhân có hồi phục không? Mỗi lần ghi thả một cá thể vào một nhóm, và dữ liệu là các con đếm trong các nhóm. Hai câu hỏi trở lại lần này lần khác. Một con đếm có khớp với một tỉ lệ bạn kì vọng không, như ba trên một của một phép lai di truyền? Và hai cách phân nhóm có liên kết không, như một điều trị và việc một con vật có sống hay không? Chương này trả lời cả hai bằng một ý tưởng.

Ý tưởng đó là so các số đếm bạn thấy với các số đếm bạn sẽ kì vọng nếu không có gì đáng chú ý xảy ra, rồi cộng các khoảng chênh lại. Nơi khoảng chênh nhỏ, chỉ ngẫu nhiên cũng giải thích được, và dữ liệu khớp với kì vọng. Nơi khoảng chênh lớn, chỉ ngẫu nhiên thì không, và kì vọng sai. Đại lượng cộng các khoảng chênh là thống kê khi bình phương, và nó dẫn vào giá trị p của Chương 10 theo cùng cách các thống kê khác của tập này làm. Bạn thấy một khác biệt, bạn hỏi ngẫu nhiên tạo một khoảng chênh lớn thế bao lâu một lần, và câu trả lời quyết định.

Chương này dạy tóm tắt và kiểm định cho số đếm. Bạn học cách cho một tỉ lệ và độ bất định của nó, kiểm định một con đếm với một tỉ lệ kì vọng, bày hai cách phân nhóm vào một bảng và kiểm định chúng xem có liên kết, tính các số đếm mà không liên kết sẽ cho, đếm bậc tự do của một bảng, và biết khi nào số đếm quá nhỏ cho kiểm định và khi đó làm gì.

## Mục tiêu

Sau chương này bạn có thể:

- cho một tỉ lệ từ một số đếm, và tính sai số chuẩn cùng một khoảng ước chừng của nó;
- kiểm định một tập số đếm với một tỉ lệ kì vọng bằng thống kê khi bình phương, dựng từ tổng các khoảng chênh bình phương giữa quan sát và kì vọng, mỗi cái chia cho kì vọng;
- bày hai cách phân nhóm vào một bảng liên hợp, và tính các số đếm kì vọng nếu hai cái không liên kết;
- đếm bậc tự do của một kiểm định mức độ phù hợp và của một bảng liên hợp, và đọc kết quả khi bình phương thành một giá trị p;
- nói khi nào số đếm quá nhỏ cho kiểm định khi bình phương, và gọi tên kiểm định chính xác thay cho nó.

## Bạn đã sẵn sàng chưa?

Trả lời năm câu hỏi này trước. Nếu một câu trả lời không tới, đọc lại chỗ ghi sau câu hỏi. Các đáp án ở đầu phần lời giải.

::: check chk:f4-12-ready
1. Một túi có ba hạt đỏ cho mỗi hạt trắng. Bạn rút ngẫu nhiên một hạt. Xác suất nó trắng là bao nhiêu? (Toán phổ thông.)
2. Một phép lai cây đậu được kì vọng cho ba hoa tím cho mỗi hoa trắng. Trong 160 cây, tỉ lệ dự đoán bao nhiêu mỗi màu? (Toán phổ thông.)
3. Ở Chương 10 bạn đã gặp giá trị p. Trong một câu, một giá trị p nói gì cho bạn về một kết quả? (Tập F4, Chương 10.)
4. Một hình vuông có diện tích tính bằng chiều rộng nhân chiều cao. Một bảng có 4 hàng và 3 cột. Nó có bao nhiêu ô? (Toán phổ thông.)
5. Trong 50 hạt, 35 nảy mầm. Tỉ lệ hạt nảy mầm là bao nhiêu, dưới dạng phân số và dạng thập phân? (Toán phổ thông.)
:::

## Bản đồ của chương

Đường đi qua chương ở @fig:f4-12-chapter-map. Trạm đầu cho tóm tắt của một số đếm. Hai trạm tiếp dựng kiểm định, trước với một tỉ lệ cố định rồi qua một bảng. Trạm cuối là lời cảnh báo cho số đếm nhỏ.

::: figure fig:f4-12-chapter-map {fig=f4-12-chapter-map width=0.9 alt="Một đường với năm trạm, trái sang phải, mỗi trạm có một số và một biểu tượng nhỏ. Một, một số đếm không phải một phép đo, một chồng vạch đếm. Hai, so với một tỉ lệ kì vọng, hai cột cao thấp khác nhau với một khoảng chênh giữa chúng. Ba, bảng liên hợp, một lưới hai nhân hai. Bốn, kiểm định khi bình phương cho một bảng, một lưới với một kí hiệu khoảng chênh cộng lại bên cạnh. Năm, khi số đếm nhỏ, một lưới với một số đếm bé được đánh dấu. Trạm đầu cho tóm tắt, các trạm giữa dựng kiểm định, và trạm cuối cảnh báo chống số đếm nhỏ."}
Năm trạm, theo thứ tự bạn gặp chúng. Bạn gặp tỉ lệ ở @sec:a-count-is-not-a-measurement, kiểm định một con đếm với một tỉ lệ ở @sec:against-an-expected-share, bày hai cách phân nhóm vào một bảng ở @sec:the-contingency-table, kiểm định bảng ở @sec:the-chi-square-test-of-a-table, và học giới hạn cho số đếm nhỏ ở @sec:when-the-counts-are-small.
:::

## Dự đoán

Viết đáp án của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai thì có ích: bạn sẽ biết đúng lúc bạn đổi ý.

1. Một phép lai cho 132 hoa tím và 28 trắng, nơi tỉ lệ ba trên một dự đoán 120 và 40. Khoảng chênh đó với bạn trông như thứ ngẫu nhiên sẽ tạo ra, hay trông quá lớn cho ngẫu nhiên? Viết phỏng đoán của bạn và một lí do.
2. Một thuốc được cho 50 con vật và không cho 50 con khác. Trong nhóm được điều trị 45 con sống, trong nhóm không điều trị 30 con sống. Điều trị trông có liên kết với sự sống sót không? Viết có hoặc không, và nói bạn sẽ so sánh gì để quyết định.

@sec:against-an-expected-share quay lại câu hỏi thứ nhất, và @sec:the-chi-square-test-of-a-table quay lại câu hỏi thứ hai.
