---
title: Chiếc bình nói một nửa
source: content/F5-mathematical-models-in-biology/07-switches/01-a-flask-that-says-half.md
source_hash: "616a8f67"
translator: agent:f5-ch07
reviewed_by: ""
---

Hãy hình dung một bình nước đục. Thứ làm nước đục là *Escherichia coli*, có thể tới một tỉ vi khuẩn trong mỗi mililít. Chúng sống được nhờ lactose, tức đường sữa. Muốn vậy chúng cần một enzyme cắt lactose, beta-galactosidase, và một chất mang nằm trong lớp màng để đưa lactose vào, gọi là permease. Vi khuẩn chưa gặp lactose có rất ít cả hai. Khi lactose hoặc một phân tử giống nó xuất hiện, gene của cả hai bắt đầu hoạt động. Một phân tử như thế gọi là chất cảm ứng.

Vào những năm 1950, Aaron Novick và Milton Weiner muốn xem sự khởi đầu này như trong một thước phim quay chậm [@novick1957]. Lactose là tín hiệu kém cho việc đó, vì vi khuẩn ăn mất nó. Vì thế họ dùng một phân tử tên là TMG. Nó đủ giống lactose để khởi động các gene, nhưng enzyme không cắt được nó. Một tín hiệu không bị dùng hết thì có thể giữ ở một cường độ suốt nhiều tuần. Còn thức ăn thì vi khuẩn có thứ khác.

Khi có nhiều TMG, enzyme tăng lên mức đầy đủ trong vài thế hệ. Khi có ít TMG, nó tăng chậm, qua nhiều ngày. Giả sử bạn lấy mẫu vào ngày bình có 30 phần trăm lượng đầy đủ. Một vi khuẩn riêng lẻ trông thế nào?

## Hai câu chuyện, một con số

Đây là hai câu trả lời. Theo câu thứ nhất, mỗi vi khuẩn có 30 phần trăm lượng đầy đủ. Theo câu thứ hai, trong 100 vi khuẩn có 30 con có lượng đầy đủ và 70 con gần như không có gì. Hãy tự tính tổng cho mười vi khuẩn.

| Câu chuyện | Số đơn vị trong từng vi khuẩn của mười vi khuẩn | Tổng | Trung bình |
| --- | --- | --- | --- |
| đều giống nhau | 30, 30, 30, 30, 30, 30, 30, 30, 30, 30 | 300 | 30 |
| đầy hoặc rỗng | 100, 100, 100, 0, 0, 0, 0, 0, 0, 0 | 300 | 30 |

Hai tổng bằng nhau. Một ống nghiệm chứa dịch chiết của cả bình cộng tất cả tế bào lại, nên cho cùng một số đọc trong cả hai trường hợp. Muốn phân biệt hai câu chuyện, bạn phải nhìn từng vi khuẩn một.

## Mỗi ống một vi khuẩn

Novick và Weiner tìm được cách hỏi từng vi khuẩn. Cách ấy dựa trên một phát hiện thứ hai. Có một nồng độ TMG thấp, khoảng 5 phần triệu mol mỗi lít, mà ở đó không có gì thay đổi: bình vi khuẩn đầy vẫn đầy, và bình vi khuẩn rỗng vẫn rỗng. Họ gọi đó là nồng độ duy trì. Trong chất lỏng này, cả một gia đình vi khuẩn giữ nguyên trạng thái của tế bào mẹ. Vậy hãy để một vi khuẩn sinh sôi thành một triệu, rồi đo cả triệu ấy.

::: evidence ev:f5-07-one-by-one (Mỗi vi khuẩn bật một nửa, hay một nửa bình đang bật?)
*Câu hỏi.* Một bình có 30 phần trăm lượng enzyme đầy đủ. Các vi khuẩn của nó đều giống nhau, hay có con đầy và có con rỗng?

*Phương pháp.* Bình được pha loãng tới khi cứ mười ống có khoảng một vi khuẩn, và các ống chứa TMG ở nồng độ duy trì. Vi khuẩn mọc ở khoảng một phần mười số ống. Ở phần lớn các ống ấy, cả gia đình sinh ra từ một vi khuẩn. Sau đó enzyme của từng gia đình được đo [@novick1957].

*Đối chứng.* Làm đúng như vậy với vi khuẩn từ một bình đầy và từ một bình rỗng. Mọi gia đình từ bình đầy đều đầy, và mọi gia đình từ bình rỗng có chưa tới 1 phần trăm. Vậy bản thân chất lỏng không làm đổi trạng thái.

*Kết quả.* Từ bình ở mức 30 phần trăm, khoảng 30 phần trăm số gia đình là đầy, và 70 phần trăm còn lại gần như không có gì. Một bình ở mức 10 phần trăm cho 10 phần trăm gia đình đầy và 90 phần trăm gia đình rỗng.

*Loại trừ.* Những gia đình đều giống nhau ở mức 30 phần trăm. Câu chuyện thứ nhất sai với bình này.

*Còn bỏ ngỏ.* Điều gì định ra thời điểm một vi khuẩn đi từ rỗng sang đầy? Các tác giả coi đó là chuyện ngẫu nhiên.
:::

Vậy sự tăng chậm của bình không phải là sự tăng chậm trong từng vi khuẩn. Hết vi khuẩn này đến vi khuẩn khác nhảy lên, và tỉ lệ những con đã nhảy lớn dần.

## Trạng thái sống lâu hơn các phân tử của nó

Chất lỏng duy trì còn chứa một điều bất ngờ thứ hai. Hai bình có cùng loại vi khuẩn, cùng thức ăn và cùng 5 phần triệu mol TMG. Một bình trước đó đã ở trong TMG đậm, bình kia thì chưa. Bình thứ nhất vẫn đầy, bình thứ hai vẫn dưới nửa phần trăm. Khác biệt duy nhất là quá khứ. Trong một lần chạy, bình đầy vẫn đầy suốt 180 thế hệ.

::: example ex:f5-07-old-molecules (Có thể các phân tử đầu tiên vẫn còn đó không?)
Trong thiết bị ấy, chất lỏng mới chảy vào nhanh bằng chất lỏng cũ chảy ra. Một thế hệ ở đó là thời gian để một thể tích của bình chảy qua. Thời gian ấy bằng $1/\ln 2 = 1.44$ lần nhân đôi của vi khuẩn.

*Số lần nhân đôi.* Trong 180 thế hệ có $180 \times 1.44 = 259$ lần nhân đôi.

*Phần còn lại của các phân tử đầu tiên.* Ở mỗi lần phân chia, protein của tế bào được chia cho hai tế bào con. Sau 20 lần nhân đôi, phần còn lại trong một tế bào là $\frac{1}{2^{20}}$, khoảng một phần triệu. Một tế bào lúc đầu có 10 000 bản sao sẽ để lại cho mỗi con cháu một phần trăm của một bản sao.

Vậy sau 20 trong số 259 lần nhân đôi, các phân tử đầu tiên đã mất khỏi gần như mọi tế bào. Trạng thái thì được truyền đi lâu hơn thế trên mười lần. Nó không được giữ trong những phân tử bền lâu.
:::

Có thể đó là một thay đổi trong gene, một [[mutation>|đột biến]] không? Không. Khi TMG bị lấy đi hoàn toàn, mọi vi khuẩn ngừng tạo ra enzyme ngay, và enzyme bị pha loãng khi tế bào lớn lên. Sau đó gia đình ấy giống như bất kì gia đình rỗng nào. Một thay đổi trong gene sẽ không mất theo tín hiệu.

Vậy có một thứ trong các tế bào này được làm mới suốt mà vẫn giữ nguyên. Chuỗi nguyên nhân nào làm được điều đó?

::: check chk:f5-07-two-stories
Một lớp 20 người có điểm trung bình là 5 trên 10 trong một bài kiểm tra. Hãy đưa ra hai bộ điểm khác nhau có cùng trung bình này, trong đó một bộ không có điểm nào từ 1 đến 9. Phép đo nào thêm vào sẽ phân biệt được hai bộ?
:::

::: check chk:f5-07-why-one-in-ten
Vì sao các tác giả pha loãng bình tới khi phần lớn số ống vẫn trong? Điều gì hỏng khi một ống nhận một vi khuẩn đầy và một vi khuẩn rỗng?
:::
