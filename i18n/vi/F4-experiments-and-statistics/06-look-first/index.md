---
title: Nhìn trước đã
source: content/F4-experiments-and-statistics/06-look-first/index.md
source_hash: 36f033be
translator: agent:f4-ch06
reviewed_by: ""
---

::: figure fig:f4-06-opening-plate {fig=f4-06-opening-plate width=1 alt="Hai ô của cùng tám phép đo, mỗi ô có một đường nét đứt ở trung bình. Ô bên trái, mang tiêu đề cột, cho thấy một cột vươn tới trung bình mười với một thanh sai số trên đỉnh, nên nhóm trông như một cục tầm tầm duy nhất. Ô bên phải, mang tiêu đề dữ liệu, cho thấy từng điểm một trong tám điểm được vẽ lên cùng một thang. Bốn điểm nằm thấp, gần ba đến năm, và bốn điểm nằm cao, gần mười lăm đến mười bảy, giữa không có gì. Trung bình mười rơi vào khoảng trống giữa hai cụm, nơi không có phép đo nào. Cột đã giấu đi sự tách đôi mà các điểm phơi bày."}
Cùng tám con số, vẽ theo hai cách. Tám con số này được đặt ra cho chương này. Bên trái một cột vươn tới trung bình rồi dừng, nên nhóm trông như một cục tầm tầm duy nhất. Bên phải mọi điểm đều được vẽ, và nhóm hóa ra là hai cụm với một khoảng trống nơi trung bình nằm. Cột không nói dối về trung bình. Nó giấu hình dạng. Chương này nói về việc nhìn hình dạng trước khi làm bất cứ điều gì khác.
:::

Bạn có một tập phép đo: chiều dài rễ của một khay cây con, nhịp tim nghỉ của một nhóm chuột, sản lượng của một hàng ô đất. Điều hầu hết mọi người làm đầu tiên là tính trung bình rồi đi tiếp. Trung bình là một con số, và một con số không thể mang hình dạng của dữ liệu. Hai nhóm có cùng trung bình có thể giống nhau, hoặc có thể khác nhau như một cụm chặt với một cặp cụm cách xa nhau. Bạn không thể biết là bên nào từ trung bình, và bạn không thể biết từ một biểu đồ cột chỉ cho thấy trung bình. Bạn phải vẽ dữ liệu ra và nhìn.

Đây là thói quen giản dị nhất của cả môn học, và là thói quen hay bị bỏ qua nhất. Trước mọi phép thử, trước mọi giá trị p, bạn vẽ các phép đo ra và nhìn chúng bằng chính mắt mình. Biểu đồ cho bạn thấy ba thứ cùng một lúc mà không con số đơn lẻ nào giữ được: phần giữa của dữ liệu nằm ở đâu, các giá trị trải rộng quanh nó bao xa, và liệu có giá trị nào nằm xa một mình không. Nó còn cho thấy thứ mà một cột không bao giờ cho thấy được, là hình dạng: một bướu hay hai, đều hay lệch, chụm hay trải.

Lí do để nhìn trước không phải là sự gọn gàng. Một phép thử bạn chạy trên dữ liệu chưa nhìn có thể cho câu trả lời sạch cho câu hỏi sai. Nếu dữ liệu giấu hai nhóm, một phép thử giả định một nhóm sẽ dẫn bạn đi lạc. Nếu một giá trị lẻ đang kéo trung bình, một phép thử dựng trên trung bình sẽ đi theo nó. Biểu đồ là nơi bạn bắt được những điều này, khi còn rẻ để bắt. Tukey, người đã dựng nên phần lớn cách làm việc này, đặt nó thành một quy tắc: hãy nhìn dữ liệu [@tukey1977].

Chương này dạy việc nhìn. Bạn vẽ từng điểm của một mẫu nhỏ, bạn đọc phần giữa và độ trải khỏi bức tranh, bạn học biểu đồ hộp gói hình dạng của một mẫu lớn vào một bản vẽ nhỏ, và bạn tự thấy một cột với một thanh sai số có thể giấu hình dạng khéo đến mức bốn tập dữ liệu khác nhau cho cùng một cột [@anscombe1973; @weissgerber2015].

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao bạn vẽ dữ liệu trước khi chạy bất cứ phép thử nào, và gọi tên ba thứ một biểu đồ cho thấy mà một con số đơn lẻ giấu đi;
- vẽ từng điểm của một mẫu nhỏ, và đọc độ trải cùng mọi giá trị lẻ ngay từ bức tranh;
- tìm trung vị và các tứ phân vị của một tập số, và cho tóm tắt năm số cùng khoảng giữa hai tứ phân vị;
- đọc một biểu đồ hộp: cái hộp, đường trung vị, các râu và một giá trị xa, và nói mỗi phần đại diện cho gì;
- cho thấy một cột với một thanh sai số có thể giấu hình dạng của dữ liệu thế nào, để dữ liệu khác nhau cho cùng một cột.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời chưa đến, hãy đọc lại chỗ được nêu tên sau câu hỏi. Các đáp án nằm ở đầu phần lời giải.

::: check chk:f4-06-ready
1. Trung bình của một tập số là gì, và bạn tính nó thế nào? (Toán phổ thông.)
2. Một biểu đồ cột cho thấy chiều cao trung bình của mỗi nhóm trong hai nhóm cây. Chiều cao của một cột nói cho bạn điều gì, và nó không nói cho bạn điều gì về từng cây một? (Khoa học phổ thông.)
3. Xếp năm con số này theo thứ tự và gọi tên số ở giữa: 7, 2, 9, 4, 5. (Toán phổ thông.)
4. Ở Chương 1 bạn đã gặp phép thử công bằng. Vì sao bạn đặt một nhóm được xử lí đối với một nhóm đối chứng thay vì đọc nhóm được xử lí một mình? (Tập F4, Chương 1.)
5. Một thang chạy lên theo cạnh một biểu đồ từ 0 đến 20. Một điểm nằm ngang với vạch ở 15. Điểm đó đại diện cho giá trị nào? (Toán phổ thông.)
:::

## Bản đồ của chương

Đường đi qua chương nằm trong @fig:f4-06-chapter-map. Điểm dừng đầu đặt ra thói quen, ba điểm kế cho bạn công cụ để vẽ và đọc một biểu đồ, và điểm cuối cho thấy cái hại một cột có thể gây ra.

::: figure fig:f4-06-chapter-map {fig=f4-06-chapter-map width=0.9 alt="Một con đường với năm điểm dừng, từ trái sang phải, mỗi điểm có một con số và một biểu tượng nhỏ. Một, vẽ trước khi thử, một con mắt. Hai, cho thấy mọi điểm, một đám chấm. Ba, phần giữa và độ trải, một cột có một dấu gạch qua giữa. Bốn, đọc biểu đồ hộp, một cái hộp nhỏ với một đường bên trong và các râu. Năm, khi một cột giấu hình dạng, một cột với một thanh sai số trên đỉnh. Các điểm đầu dựng thói quen nhìn, các điểm giữa cho các con số đằng sau một biểu đồ, và điểm cuối cảnh báo về cái cột."}
Năm điểm dừng, theo thứ tự bạn gặp chúng. Bạn học vì sao vẽ trước ở @sec:plot-before-you-test, vẽ từng điểm ở @sec:show-every-point, tìm phần giữa và độ trải ở @sec:the-middle-and-the-spread, đọc một biểu đồ hộp ở @sec:the-box-plot, và nhìn một cột giấu hình dạng ở @sec:when-a-bar-hides-the-shape.
:::

## Dự đoán

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ lại tờ giấy. Một phỏng đoán sai cũng có ích: bạn sẽ biết đúng lúc mình đổi ý.

1. Bạn đo chiều dài rễ của tám cây con và tính được trung bình là mười milimét. Từ trung bình một mình, bạn có nói được tám rễ đều gần mười, hay bốn rễ ngắn và bốn rễ dài không? Hãy viết có hoặc không, và một lí do.
2. Hai lớp làm cùng một bài kiểm tra, và cả hai đều có điểm trung bình là sáu mươi. Trung bình chung ấy có nghĩa là hai lớp làm tốt ngang nhau không? Hãy viết có hoặc không, và nói bạn muốn thấy gì ngoài trung bình.

@sec:show-every-point trả lời câu hỏi thứ nhất, và @sec:when-a-bar-hides-the-shape trả lời câu hỏi thứ hai.
