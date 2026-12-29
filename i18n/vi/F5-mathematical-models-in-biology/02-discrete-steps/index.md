---
title: Những bước rời rạc
source: content/F5-mathematical-models-in-biology/02-discrete-steps/index.md
source_hash: "58734044"
translator: agent:f5-ch02
reviewed_by: ""
---

::: figure fig:f5-02-opening-plate {fig=f5-02-opening-plate width=1 alt="Bên trái là một con sếu Mỹ đứng trong nước nông, lông trắng, đỉnh đầu đỏ, cổ dài và chân đen, cạnh một thước đo chỉ 1,5 mét. Bên phải mỗi mùa đông từ 1938 đến 2003 là một chấm, và số chim đi từ 0 đến 200. Các chấm nằm gần 20 trong mười năm rồi leo lên với những lần tụt nhỏ, từ 16 con năm 1941 đến 194 con năm 2003."}
Một con sếu Mỹ, là hình vẽ, và số đếm của đàn trên bờ biển Texas. Mỗi chấm là một mùa đông, và giữa hai chấm không có gì vì không ai đếm ở đó. Số đếm lấy từ [@cwsfws2005].
:::

Vào mùa đông bắt đầu từ năm 1941, người ta đếm sếu trên các đầm lầy mặn ở bờ biển Texas. Sếu Mỹ (*Grus americana*) rất dễ nhận ra. Nó màu trắng và đứng cao khoảng 1,5 mét, cao hơn mọi loài chim khác của Bắc Mỹ. Họ đếm được 16 con.

Những con chim này làm tổ ở miền bắc Canada và qua mùa đông ở Aransas, Texas. Vì thế mỗi năm có thể đếm cả đàn một lần. Các mùa đông tiếp theo cho 19, rồi 21, rồi 18 con. Năm 2003, 62 mùa đông sau con số 16, đàn có 194 con [@cwsfws2005].

Một bảng như vậy là một dãy những con số tách rời, giữa hai số liền nhau là một năm. Muốn nói đàn sếu sẽ đi tiếp ra sao, bạn cần một quy tắc nhận con số của mùa đông này và trả lại con số của mùa đông sau. Đó là câu hỏi của chương này: một quần thể đi từ năm nay sang năm sau như thế nào?

Một quy tắc như thế có thể chỉ là một dòng ngắn cho máy tính bỏ túi. Năm 1976 Robert May cho thấy từ đó có thể sinh ra nhiều thứ đến đâu: sự đứng yên, sự dao động giữa hai giá trị, hoặc một dãy số không có khuôn mẫu nào quay lại [@may1976].

## Mục tiêu

Sau chương này bạn có thể:

- viết số con sinh ra và số con mất đi trong một năm thành một quy tắc đi từ lần đếm này sang lần đếm sau;
- chạy một quy tắc bằng tay trong vài bước, khi có và khi không có sự đông đúc;
- vẽ một biểu đồ mạng nhện và đọc từ đó xem quần thể đi về đâu;
- tìm các điểm bất động của một quy tắc và dựa vào độ dốc để nói điểm nào hút, điểm nào đẩy;
- nói hỗn loạn khác với ngẫu nhiên ở chỗ nào, và vì sao nó đặt giới hạn cho dự báo;
- nêu tên những gì một quy tắc bỏ qua, và số đếm nào sẽ cho thấy nó sai.

## Bạn đã sẵn sàng chưa?

Nếu chưa trả lời được câu nào, hãy đọc lại chỗ được nêu tên sau câu hỏi đó.

::: check chk:f5-02-ready
1. Một con số nhân đôi sau mỗi bước. Nó bắt đầu từ 100. Sau ba bước nó là bao nhiêu, và đã tăng theo hệ số nào? (Tập F1, chương Tăng trưởng.)
2. Một đàn 160 con chim mất 8 con và thêm 30 con. Con số mới là bao nhiêu, và đàn đã tăng bao nhiêu phần? (Tập F1, chương Những chữ số trung thực, và số học ở trường.)
3. Biến trạng thái và tham số của một mô hình khác nhau ở chỗ nào? (Chương 1, Mô hình dùng để làm gì.)
4. Một mô hình về cái ao bỏ qua sương giá. Đó là một lỗi hay một giả định? Bạn phải làm gì với nó? (Chương 1, Mô hình dùng để làm gì.)
5. Đạo hàm của một hàm số cho bạn biết gì về đồ thị của nó tại một điểm? (Giáo trình giải tích đầu tiên.)
:::

## Bản đồ của chương

@fig:f5-02-chapter-map cho thấy lối đi. Ba chặng đầu dựng một quy tắc, hai chặng tiếp theo vẽ nó ra và thử xem nó đứng yên ở đâu.

::: figure fig:f5-02-chapter-map {fig=f5-02-chapter-map width=0.9 alt="Một lối đi có chín chặng xếp thành hai hàng, mỗi chặng có một hình nhỏ: một con sếu, các chấm đi lên, một ô vuông chật kín, một đường cong với bậc thang, một đường thẳng chạm một đường cong, một đường gấp khúc, một cái lọ có mọt, ba vòng tròn lớn dần, và một tam giác cảnh báo."}
Chín chặng, theo thứ tự bạn gặp: @sec:cranes-counted-each-winter, @sec:the-same-factor-each-year, @sec:a-year-with-a-crowd, @sec:walking-on-a-cobweb, @sec:the-slope-at-a-fixed-point, @sec:two-year-cycles-and-chaos, @sec:beetles-in-a-jar, @sec:discrete-steps-across-scales và @sec:discrete-steps-wrong-ideas.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy và giữ tờ giấy lại.

1. Một bãi cỏ có chỗ cho 1 000 cây của một loài, và hiện có 100 cây. Khi còn chỗ, mỗi cây để lại 1,5 cây cho năm sau. Hãy vẽ số cây của mười năm tới thành các chấm. Rồi vẽ lại cho loài cây để lại 3,3 cây. Có gì thay đổi?
2. Một quy tắc không chứa ngẫu nhiên: cùng một số đưa vào thì cho cùng một số đi ra. Bạn chạy nó hai lần, một lần từ 500 cây và một lần từ 501 cây. Sau 11 năm hai lần chạy có thể cách nhau bao xa?

@sec:two-year-cycles-and-chaos trả lời cả hai câu.
