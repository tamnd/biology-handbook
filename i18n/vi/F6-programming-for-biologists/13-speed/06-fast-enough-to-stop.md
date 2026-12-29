---
title: Đủ nhanh để dừng lại
source: content/F6-programming-for-biologists/13-speed/06-fast-enough-to-stop.md
source_hash: "4bbc0fff"
translator: agent:f6-ch13
reviewed_by: ""
---

Một người làm vườn có một luống đất ba mét vuông và một cái xẻng. Người hàng xóm ngỏ ý dạy họ lái máy kéo. Máy kéo thì nhanh hơn. Nhưng học lái mất một tuần, còn luống đất thì trưa nay đã xới xong.

Tốc độ có giá của nó và có cái lợi của nó, như mọi thứ khác trong một dự án. Vậy đây là ba câu hỏi, và thứ tự của chúng quan trọng.

**1. Nó có đúng không?** Một câu trả lời sai mà nhanh thì vẫn là sai. Hãy viết chương trình chậm và giản dị trước, chương trình mà bạn có thể làm theo bằng tay, và kiểm thử nó. Rồi giữ nó lại. Khi chương trình nhanh ra đời, chương trình chậm là phép thử tốt nhất của nó, vì nó cho một đáp số đã biết với bất cứ đầu vào nào bạn thích. Đây là phần chính trong bài kiểm thử cho bảng của ta. Nó đi qua cả 1 000 từ. `strings.Index` là cách đi dọc chậm có sẵn trong Go. Nó cho vị trí đầu tiên của một từ, hoặc -1.

```go file=examples/F6/c13table/main_test.go region=same
table := makeTable(genome, 25)
for _, word := range words {
    place, there := table[word]
    if !there {
        place = -1
    }
    if want := strings.Index(genome, word); place != want {
        t.Errorf("%s: place %d, want %d", word, place, want)
    }
}
```

Bài kiểm thử không chỉ so hai số đếm, 835 với 835. Nó so từng vị trí. Hai chương trình có thể giống nhau ở tổng mà khác nhau ở các phần.

**2. Nó có chậm không?** Hãy đo, với dữ liệu thật, như ở @sec:measure-before-you-change. Một chương trình chạy xong trước khi bạn kịp đặt tách trà xuống là đủ nhanh. Cách cho từ trượt của ta cần nửa giây với lambda. Với câu hỏi ấy, không cần chương trình nào khác.

**3. Điều đó có quan trọng không?** Hãy so số giờ của bạn với số giờ của máy. Máy tính có thể làm việc trong khi bạn ngủ. Một ví dụ với các con số tưởng tượng: bạn mất 6 giờ để viết và kiểm thử một chương trình nhanh hơn, và mỗi lần chạy nó bớt được 10 phút. Sau 36 lần chạy thì hoà vốn. Nếu bạn chỉ cần chạy hai lần, hãy để chương trình chậm làm việc suốt đêm.

Có một lựa chọn dễ bị quên. Bạn có cần tới một triệu đoạn đọc không? Tập F4 đã cho thấy sai số của trung bình giảm theo căn bậc hai của số giá trị. Một phần ngẫu nhiên của dữ liệu có thể trả lời câu hỏi của bạn trong một phần trăm thời gian. Hãy lấy một phần ngẫu nhiên, chứ đừng lấy những dòng đầu của tệp: các đoạn đọc đầu tiên của một lần chạy máy đều đến từ một góc của tấm kính.

Còn một cách nữa, và nó thường là cách tốt nhất. Đã có người giải việc của bạn trước đó, kiểm thử lời giải với nhiều dữ liệu, rồi cho mọi người dùng. Để tìm vị trí các đoạn đọc trong một hệ gene, hãy dùng một chương trình có tiếng như BWA [@li2009], và trích dẫn nó. Chương trình nhỏ của bạn vẫn có ích. Nó giúp bạn kiểm tra vài trường hợp bằng tay và thấy rằng mình đã dùng chương trình lớn đúng cách.

::: check chk:f6-13-does-it-pay
Một chương trình chạy 40 phút, mỗi tuần một lần. Bạn có thể làm cho nó chạy còn 10 phút, với 8 giờ làm việc. Sau bao nhiêu tuần bạn lấy lại được số giờ ấy? Còn nếu bạn chỉ phải ngồi ở bàn lúc cho nó bắt đầu thì sao?
:::
