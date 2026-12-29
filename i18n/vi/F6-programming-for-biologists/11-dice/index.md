---
title: Xúc xắc
source: content/F6-programming-for-biologists/11-dice/index.md
source_hash: "bf4fa9ae"
translator: agent:f6-ch11
reviewed_by: ""
---

::: figure fig:f6-11-opening-plate {fig=f6-11-opening-plate width=1 alt="Bên trái, một chiếc cốc nghiêng đổ mười hai con xúc xắc xuống bàn, và một con cua bờ ngồi cạnh chúng. Bên phải, một màn hình hiện hai hàng số từ 1 đến 6, với dòng chữ không có tay, một quy tắc. Giữa hai bên là một dấu hỏi."}
Hai cách gieo xúc xắc. Bên trái là mười hai con xúc xắc của năm 1894 và một trong những con cua mà chủ của chúng đã đo. Cỗ máy chỉ có một quy tắc.
:::

Raphael Weldon là giáo sư động vật học ở London, và ông đo cua bờ, hết con này đến con khác [@weldon1893crab]. Năm 1894, ông viết thư cho đồng nghiệp Francis Galton kể về một việc khác. Ông đã gieo mười hai con xúc xắc 26 306 lần, và mỗi lần đều ghi lại bao nhiêu con ra mặt năm hoặc mặt sáu [@dimitriadis2016dice]. Nếu một lần gieo và một lần ghi mất mười giây, đó là 73 giờ ngồi bên bàn.

Một con xúc xắc cân đối ra mặt năm hoặc mặt sáu một lần trong ba lần gieo. Đó là tỉ lệ 0,3333. Weldon được 0,3377. Chênh lệch nhỏ ấy là trò chơi của ngẫu nhiên, hay xúc xắc của ông không cân đối?

Vì sao một người đo động vật lại phải bận tâm đến xúc xắc? Vì ngẫu nhiên có mặt trong mọi bảng số đo. Bạn cân mười con chim cánh cụt, và mười con khác sẽ cho một số trung bình khác. Muốn biết một con số đáng tin đến đâu, bạn phải từng thấy ngẫu nhiên làm được những gì.

Một chiếc máy tính có thể gieo ngần ấy xúc xắc trong một hơi thở. Nhưng máy tính không có tay, như @fig:f6-11-opening-plate cho thấy. Nó làm theo những dòng bạn viết, và cùng những dòng ấy thì lần nào cũng cho cùng kết quả. Một cỗ máy không biết gieo thì làm ra xúc xắc bằng cách nào? Và xúc xắc của nó dạy bạn được gì về mười con chim cánh cụt có thật?

## Mục tiêu

Sau chương này bạn có thể:

- dùng giấy và bút chì để cho thấy một quy tắc làm ra những con số trông như ngẫu nhiên;
- để một chương trình Go gieo xúc xắc và rút mẫu, với số mầm được in cạnh kết quả;
- viết bài kiểm thử cho một chương trình mà kết quả chỉ biết được về trung bình;
- chọn giữa rút có trả lại và rút không trả lại;
- dùng *bootstrap* để tìm xem một số trung bình chắc chắn đến đâu, và nói được khi nào câu trả lời của nó sai.

## Bạn đã sẵn sàng chưa?

Đáp án ở phần đầu của lời giải.

::: check chk:f6-11-ready
1. `38 % 16` trong Go bằng bao nhiêu? (Chương 2, Tên và số.)
2. *Slice* `masses` có mười giá trị. Giá trị cuối cùng có chỉ số nào, và `masses[:4]` chứa gì? (Chương 5, Nhiều thứ cùng lúc.)
3. Một hàm kiểm thử gọi `t.Errorf`. Điều gì xảy ra? (Chương 6, Kiểm thử.)
4. Một bài báo đưa ra một số trung bình với khoảng tin cậy 95 phần trăm. Con số 95 hứa điều gì? (Tập F4.)
:::

## Bản đồ của chương

@fig:f6-11-chapter-map vẽ đường đi, từ một quy tắc trên tờ giấy đến một đàn chim cánh cụt mà chưa ai cân hết.

::: figure fig:f6-11-chapter-map {fig=f6-11-chapter-map width=1 alt="Một con đường với sáu trạm: quy tắc, một vòng các chấm; số mầm, một hạt trên một quả đậu; kiểm thử, một ngọn đồi giữa hai giới hạn; mẫu, một nhóm chim cánh cụt và mũi tên chỉ vào một con; bootstrap, một ngọn đồi với dấu ngoặc; và khi nó sai, một con chim cánh cụt lớn ở ngoài hàng rào."}
Sáu trạm. Bạn làm một quy tắc ở @sec:a-machine-that-cannot-throw, gieo số mầm ở @sec:the-seed-of-the-dice, và kiểm thử chương trình ở @sec:does-the-dice-program-work. Bạn rút mẫu ở @sec:samples-from-a-list, hỏi một số trung bình chắc chắn đến đâu ở @sec:the-bootstrap-interval, và xem các giới hạn ở @sec:when-the-bootstrap-fails.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy và giữ tờ giấy lại.

1. Một chương trình gieo một con xúc xắc mười lần với số mầm 11. Ngày mai bạn chạy lại nó trên một máy tính khác. Bao nhiêu trong mười lần gieo sẽ giống hôm nay?
2. Bạn có khối lượng của mười con chim cánh cụt và không có gì khác. Từ mười con số ấy, một chương trình có tìm ra được số trung bình của chúng có thể cách số trung bình của cả đàn bao xa không? Và nó có tìm ra được con nặng nhất đàn nặng bao nhiêu không?
