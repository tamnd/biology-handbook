---
title: Những con số nhỏ
source: content/F5-mathematical-models-in-biology/12-small-numbers/index.md
source_hash: "5607270e"
translator: agent:f5-ch12
reviewed_by: ""
---

::: figure fig:f5-12-opening-plate {fig=f5-12-opening-plate width=1 alt="Hình vẽ các vi khuẩn hình que trên nền tối. Một số tế bào có hai màu bằng nhau, một số chủ yếu có màu thứ nhất và một số chủ yếu có màu thứ hai. Một tế bào lớn hơn chứa bốn sợi lượn sóng màu thứ nhất, một sợi màu thứ hai, và một vòng DNA mang cả hai gene."}
Một đám *Escherichia coli* như trong thí nghiệm của Elowitz và các cộng sự [@elowitz2002]. Mỗi tế bào có hai gene cho ánh sáng hai màu, với cùng một công tắc. Dù vậy, hai màu vẫn không đều nhau. Đây là hình vẽ.
:::

Hãy lấy một vi khuẩn và để nó sinh sôi thành một đám nhỏ trên một phiến kính ấm. Mọi tế bào có cùng DNA, cùng thức ăn và cùng nhiệt độ. Cho mỗi tế bào hai gene phát sáng, một xanh lơ và một vàng, với cùng một công tắc. Một tế bào sáng hơn ở màu thứ nhất, còn tế bào bên cạnh sáng hơn ở màu thứ hai. Hai gene có cùng công tắc, trong cùng một giọt dịch tế bào, lại không làm giống nhau.

Các phương trình của những chương trước mô tả một con số thay đổi trơn tru, như nước trong bồn tắm. Nhưng một tế bào có thể chứa bốn RNA thông tin của một gene, và không bao giờ chứa bốn rưỡi. Một con chim robin trên đảo năm nay có một con gái hoặc không có. Giữa hàng triệu cá thể, những chuyện tình cờ nhỏ này gần như bù trừ nhau. Giữa vài cá thể thì không.

Vì thế chương này giữ lại các mũi tên của Chương 3, Tốc độ thay đổi, và đọc chúng theo một cách mới. Mũi tên cho biết bước tiếp theo dễ xảy ra đến mức nào. **Điều gì thay đổi khi chỉ có mười phân tử, hay mười con vật, và mỗi lần sinh, mỗi lần chết là chuyện may rủi?**

## Mục tiêu

Sau chương này bạn có thể:

- biến một ô có hai mũi tên thành xác suất của một bước lên và một bước xuống;
- giải thích vì sao một số đếm như vậy khi ổn định có phương sai bằng trung bình, và kiểm tra điều đó bằng số đếm từ từng tế bào;
- thực hiện phương pháp của Gillespie bằng máy tính bỏ túi và các số ngẫu nhiên;
- tìm xác suất để một quần thể nhỏ tuyệt chủng vì không may, và nói đáp án bỏ qua điều gì;
- từ một bộ số đếm, nhận ra các sự kiện đến từng cái một hay đến theo chùm;
- quyết định khi nào một phương trình không có may rủi là đủ tốt.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu chưa trả lời được, hãy đọc lại chỗ ghi sau câu hỏi. Đáp án nằm ở đầu phần lời giải.

::: check chk:f5-12-ready
1. Các vật được tạo ra với tốc độ đều đặn, và mỗi vật bị mất với cùng một tốc độ. Con số ổn định ở mức nào? (Chương 3, Tốc độ thay đổi.)
2. Trung bình và độ lệch chuẩn cho bạn biết gì về một bộ số đếm? (Tập F4, Chương 7.)
3. Một tế bào trung bình chứa một bản sao của một phân tử. Tỉ lệ tế bào không chứa bản sao nào ngay lúc này là bao nhiêu? (Tập F1, Chương 5.)
4. Hai sự kiện không ảnh hưởng đến nhau, và mỗi sự kiện có xác suất 1/2. Xác suất để cả hai xảy ra là bao nhiêu? (Tập G1, Chương 3.)
5. Một mô hình bỏ qua những gì, và vì sao đó không phải là lỗi? (Chương 1, Mô hình dùng để làm gì.)
:::

## Bản đồ của chương

@fig:f5-12-chapter-map chỉ đường đi. Điểm dừng đầu tiên là một phép đo, và ba điểm tiếp theo dựng mô hình. Sau đó là hai nơi mà may rủi quyết định nhiều điều, và ở giữa, bạn tự tạo các đàn của mình bằng hạt đậu và đồng xu.

::: figure fig:f5-12-chapter-map {fig=f5-12-chapter-map width=0.95 alt="Một con đường có bảy điểm dừng. Hàng trên: hai màu, một tế bào có hai nửa; bước ngẫu nhiên, một ô có hai mũi tên; độ tản khi ổn định, một ngọn đồi gồm các cột; Gillespie, một đường bậc thang. Hàng dưới: tuyệt chủng, một con chim nhỏ; hạt đậu và đồng xu; may mắn đến sớm, một cây tế bào có một nhánh sớm được tô kín."}
Bảy điểm dừng. Hàng trên dựng mô hình. Hàng dưới đưa mô hình đến với chim, với hạt đậu trên bàn của bạn và với vi khuẩn.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ lại tờ giấy.

1. Trung bình mỗi tế bào của một mẻ nấm men chứa bốn RNA thông tin của một gene. Trong 100 tế bào, bao nhiêu tế bào không chứa RNA thông tin nào: không tế bào nào, khoảng 2, hay khoảng 20?
2. Trên một hòn đảo có ba con chim cái của một loài hiếm. Mỗi năm, việc một con cái có con gái xảy ra nhiều hơn việc một con cái chết một chút. Xác suất để dòng dõi của ba con này một ngày nào đó tuyệt chủng là bao nhiêu: gần như bằng không, khoảng một phần mười, hay hơn một nửa?
3. Hai mươi mẻ cấy vi khuẩn mọc cạnh nhau, mỗi mẻ từ vài tế bào. Cuối cùng 11 mẻ không có thể đột biến nào. Chín mẻ còn lại chứa số thể đột biến gần bằng nhau, hay vài mẻ chứa gần như tất cả?

@sec:the-spread-of-a-count-at-rest trả lời câu thứ nhất, @sec:dying-out-by-bad-luck trả lời câu thứ hai, và @sec:early-luck-makes-jackpots trả lời câu thứ ba.
