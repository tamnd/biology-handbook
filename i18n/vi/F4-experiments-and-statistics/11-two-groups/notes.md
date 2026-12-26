---
title: Ghi chú
source: content/F4-experiments-and-statistics/11-two-groups/notes.md
source_hash: 98852eff
translator: agent:f4-ch11
reviewed_by: ""
---

## Nói về nó

1. Phép kiểm định t cho một con số đơn và một giá trị p, và báo con số ấy rồi dừng là dễ. Nhưng chương bảo bạn vẽ hai nhóm trước. Cái biểu đồ có thể cho bạn thấy gì mà t và giá trị p của nó không thể? Nghĩ về một trường hợp mà t trông ổn nhưng biểu đồ sẽ chặn bạn lại.
2. Dạng của Welch, giữ hai độ trải tách riêng, làm việc dù các độ trải khớp hay không, và tốn ít khi chúng khớp. Cho điều đó, còn lý do tốt nào để dạy dạng gộp nữa không? Hãy lập luận cả hai chiều.
3. Việc ghép cặp có thể biến một kết quả rỗng thành một kết quả rõ, như các con chuột cùng lứa đã cho thấy, nhưng chỉ khi việc ghép cặp được đặt trước khi dữ liệu được thấy. Vì sao ghép cặp các đơn vị sau sự việc bằng cách sắp chúng cho trông giống nhau là một trò gian? Cái gì sẽ hỏng?

Một thứ để thử với một người bạn: mỗi người bịa hai nhóm nhỏ sáu số với cùng khoảng cách giữa các trung bình của chúng nhưng một độ trải khác, chỉ trao hai trung bình và hai độ trải, và đoán t của người kia trước khi tính nó ra. Bạn sẽ cảm được độ trải, không phải khoảng cách, lái câu trả lời thế nào.

## Lịch sử

Phép kiểm định t đến từ một nhà máy bia. William Sealy Gosset làm việc ở Guinness tại Dublin, nơi ông phải xét lúa mạch và men từ các mẫu chỉ vài cái, quá ít cho các phương pháp thời ấy, vốn giả định độ trải đã biết. Năm 1908 ông tìm ra đường cong mà trung bình của một mẫu nhỏ đi theo khi độ trải của nó được ước lượng từ chính mẫu ấy, đường cong mà chương này gọi là phân phối t, và công bố nó dưới bút danh "Student", bởi Guinness không cho nhân viên của mình công bố [@student1908]. Nhiều năm kết quả chỉ được biết đến như phân phối của Student, và chữ t đến sau. Ronald Fisher thấy tầm quan trọng của nó, cho nó một nền chắc hơn và lan rộng việc dùng nó qua công trình của ông về thiết kế thí nghiệm, và dạng hai mẫu, để so sánh hai nhóm, lớn lên từ đó.

Dạng giữ hai độ trải tách riêng còn đến sau nữa. Bernard Welch, năm 1947, tìm ra cách so sánh hai trung bình khi hai nhóm không chia một độ trải, và t thu được nên đọc với bao nhiêu bậc tự do [@welch1947]. Trong một thời gian dài dạng gộp được dạy trước, bởi bậc tự do của nó là một số nguyên dễ tra trong một bảng in; bậc tự do chỉnh của Welch khó tính bằng tay. Với một máy tính thì sự khó ấy đã mất, và dạng của Welch nay là mặc định đúng, đó là vì sao chương này dựng nó trước.

## Ý tưởng được dùng ở đâu

Phép so sánh hai nhóm là phép kiểm định thường gặp nhất trong toàn sinh học. Một thử nghiệm thuốc đặt một nhánh điều trị với một nhánh giả dược và hỏi liệu khoảng cách trong kết cục có hơn may rủi không. Một nghiên cứu đồng ruộng đặt một thửa phun với một thửa không phun. Một phòng thí nghiệm đặt các tế bào với một gen tắt với các tế bào để nó bật. Trong mỗi cái hình dạng là cái chương này đã dựng: một khoảng cách giữa hai trung bình, cân với độ trải trong các nhóm, đọc với đường cong t. Dạng ghép cặp chạy ở bất cứ đâu các đơn vị đến đã khớp: trước và sau trên cùng một bệnh nhân, trái và phải trên cùng một cơ thể, hai lá trên cùng một cây, các con cùng lứa chia giữa điều trị và đối chứng. Khi hơn hai nhóm được so sánh một lúc, cùng ý tưởng tín hiệu trên nhiễu lớn lên thành phép phân tích phương sai, cái mà các chương sau của tập này chạm tới.

## Sách khác

- *The Analysis of Biological Data* chạy các phép kiểm định t hai mẫu và ghép cặp trên dữ liệu sinh học thật, và giữ biểu đồ của các nhóm trước công thức xuyên suốt [@whitlock2020].

## Các bài báo chính

- Gosset, viết dưới tên "Student", cho phân phối của trung bình của một mẫu nhỏ mà độ trải được ước lượng từ chính mẫu ấy [@student1908].
- Welch cho cách so sánh hai trung bình khi hai nhóm không chia một độ trải, với bậc tự do để đọc kết quả [@welch1947].
