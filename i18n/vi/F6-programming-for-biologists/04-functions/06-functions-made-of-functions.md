---
title: Hàm làm từ các hàm
source: content/F6-programming-for-biologists/04-functions/06-functions-made-of-functions.md
source_hash: "ce56df7f"
translator: agent:f6-ch04
reviewed_by: ""
---

Bây giờ hãy nhìn cả chiếc bình. Buổi sáng, bạn đếm được 52 tế bào nấm men trong buồng đếm, không pha loãng. Buổi trưa, bạn đếm được 21, sau khi pha loãng mười lần. Một lần nhân đôi mất bao lâu, và ở đây có thời gian nhân đôi hay không?

Một hàm biến số đếm thành mật độ. Một hàm phải cho biết giữa hai mật độ có bao nhiêu lần nhân đôi. Một hàm chia thời gian cho số lần nhân đôi. Các hàm mới đều ngắn, vì mỗi hàm để lại một việc cho hàm khác:

```go file=examples/F6/c04flask/main.go region=functions
// doublings says how many times a culture doubled while it grew
// from start to end. It gives an error when it did not grow.
func doublings(start, end float64) (float64, error) {
    if start <= 0 || end <= start {
        return 0, fmt.Errorf("no growth from %.0f to %.0f",
            start, end)
    }
    return math.Log2(end / start), nil
}

// doublingMinutes gives the time of one doubling in minutes.
func doublingMinutes(start, end, minutes float64) (float64, error) {
    n, err := doublings(start, end)
    if err != nil {
        return 0, fmt.Errorf("doubling time: %v", err)
    }
    return minutes / n, nil
}
```

Hàm thứ nhất hỏi về các trường hợp khó trước khi làm việc. Một mẻ nuôi bắt đầu với không tế bào nào, hoặc kết thúc mà không có nhiều tế bào hơn lúc đầu, thì không hề nhân đôi. Dấu `||` nghĩa là "hoặc", như ở Chương 3. Hàm thứ hai không tự hỏi câu nào như thế. Nó gọi `doublings` rồi xem lỗi. Nếu có lỗi, nó đặt lời của mình lên trước, "doubling time:" (thời gian nhân đôi), và chuyển lỗi đi tiếp. `%v` trong văn bản là chỗ trống để điền lỗi vào.

Trong `main`, ta đếm, gọi hàm, rồi gọi thêm một lần nữa với buổi sáng và buổi trưa bị đổi chỗ. Hàm lo việc in có cùng dạng với `report` ở @sec:when-a-function-cannot-answer.

```text file=examples/F6/c04flask/session.txt region=run
$ go run .
one doubling in 89 min
no answer: doubling time: no growth from 2100000 to 520000
```

Hãy nhớ lại con số 89 phút dưới không của @sec:what-goes-in-and-what-comes-out. Cũng sự nhầm lẫn ấy, giờ nó cho ta một câu. Hãy đọc từ trái sang, và câu ấy dẫn bạn vào trong: không có thời gian nhân đôi, vì không có tăng trưởng, từ số này đến số kia. Và bạn thấy hai con số đứng ngược chỗ.

@fig:f6-04-call-tree cho thấy hàm nào gọi hàm nào. Một con số đi từ mỗi chiếc hộp lên chiếc hộp phía trên. Một lỗi cũng đi lên theo đường ấy, và mỗi hàm trên đường có thể thêm vài lời.

::: figure fig:f6-04-call-tree {fig=f6-04-call-tree width=1 alt="Hai cây gồm các chiếc hộp. Ở a, main gọi cellsPerMl hai lần, được 520000 và 2100000, và gọi doublingMinutes, hàm này gọi doublings. Số 2,01 đi lên doublingMinutes, và 89 min đi lên main. Ở b, doublings gửi lên chữ không tăng, doublingMinutes đặt thời gian nhân đôi lên trước, và main in không có đáp án cùng với cả hai."}
Các hàm của chiếc bình, với hai lần gọi. Ở (a), các con số đi lên. Ở (b), hàm thấp nhất không có đáp án, và lí do đi lên, mỗi bậc thêm vài lời.
:::

## 89 phút có đúng không?

Hãy hỏi ba câu.

**Nó có khớp với phép tính tay không?** Có: 2,01 lần nhân đôi trong 180 phút, vậy mỗi lần mất chưa tới 90 phút một chút.

**Với sinh vật này, nó có thể đúng không?** Với một chủng nấm men làm bánh quen thuộc trong phòng thí nghiệm, nuôi ở môi trường giàu dinh dưỡng, giá trị thường gặp là khoảng 90 phút [@sherman2002]. Các số đếm của ta là bịa ra, và ta đã chọn chúng sát với đời thật. Nếu bình của bạn cho 9 phút hay 900 phút, trước hết bạn sẽ đi tìm một lỗi, ở số đếm hoặc ở chương trình.

**Nó chắc chắn đến đâu?** Chương trình in 89 và không nói một lời nào về sự ngờ vực. Thế nhưng 21 tế bào là một số đếm nhỏ. Một giọt khác lấy từ cùng bình rất có thể có 16 hay 26 tế bào. Hãy gọi hàm với hai số đếm này, và câu trả lời là 111 phút và 78 phút. Vậy đừng viết "89,38 phút" trong một báo cáo. Hãy đưa ra các số đếm, và đếm thêm nhiều ô vuông, như Tập F4 đã chỉ cho bạn.

## Từng phần nhỏ, phần này nối phần kia

Một câu hỏi về một chiếc bình đã trở thành ba câu hỏi nhỏ, và mỗi câu có một hàm mà bạn liếc qua là đọc được, tính tay là kiểm tra được. `doublings(100, 800)` phải bằng 3. `cellsPerMl(1, 1)` phải bằng 10 000. Khi các phần đều đúng mà tổng thể lại sai, lỗi nằm ở cách ghép chúng. Chương 6, Kiểm thử, biến ý này thành một phương pháp.

Một hàm được phép dài bao nhiêu? Một tài liệu hướng dẫn cho các nhà khoa học viết chương trình nói: không dài quá một trang, tức là khoảng 60 dòng [@wilson2017]. Phần lớn hàm của chúng ta có chưa tới mười dòng.

::: check chk:f6-04-inner-first
Trong lần gọi đầu tiên của chương trình, máy làm xong các hàm theo thứ tự nào: `main`, `doublings`, `doublingMinutes`?
:::
