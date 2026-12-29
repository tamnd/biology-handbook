---
title: Cỗ máy không biết gieo
source: content/F6-programming-for-biologists/11-dice/01-a-machine-that-cannot-throw.md
source_hash: "0c8d87f1"
translator: agent:f6-ch11
reviewed_by: ""
---

Một hạt đậu Hà Lan hình thành trong quả. Nó sẽ trơn hay nhăn? Điều đó được định đoạt khi một hạt phấn, trong rất nhiều hạt, gặp một tế bào trứng. Khi bạn gieo một con xúc xắc, lực đẩy của tay, không khí và mặt bàn định đoạt. Trong cả hai trường hợp, có quá nhiều chuyện nhỏ cùng góp phần, nên không ai nói trước được kết quả. Ta gọi đó là ngẫu nhiên.

Máy tính được làm ra theo hướng ngược lại. Cùng những dòng lệnh, với cùng giá trị trong cùng những chiếc hộp, lần nào cũng cho cùng kết quả. Vì thế máy tính không biết gieo. Điều tốt nhất nó làm được là theo một quy tắc mà kết quả trông như thể đã được gieo ra.

Đây là một quy tắc như thế, nhỏ vừa cho một cây bút chì. Lấy một số từ 0 đến 15. Nhân với 5, cộng 3, chia cho 16, và giữ lại số dư. Số dư ấy là số mới của bạn. Rồi làm lại y như vậy.

::: example ex:f6-11-rule-by-hand (Bốn bước với bút chì)
Bắt đầu từ 7.

Bước thứ nhất: $5 \times 7 + 3 = 38$. Bớt đi 32, tức là $2 \times 16$, còn lại $38 - 32 = 6$.

Bước thứ hai: $5 \times 6 + 3 = 33$, còn lại $33 - 32 = 1$.

Bước thứ ba: $5 \times 1 + 3 = 8$. Số này nhỏ hơn 16, nên 8 ở lại.

Bước thứ tư: $5 \times 8 + 3 = 43$, còn lại $43 - 32 = 11$.
:::

Hàng số bắt đầu bằng 7, 6, 1, 8, 11. Bạn có đoán được số tiếp theo không? Trong Go, số dư của phép chia là `%`, nên quy tắc chỉ là một dòng:

```go file=examples/F6/c11rule/main.go region=next
// next gives the number that follows. The result is always one of
// the 16 numbers from 0 to 15.
func next(number int) int {
    return (5*number + 3) % 16
}
```

Chương trình bắt đầu từ 7 và đi 18 bước:

```go file=examples/F6/c11rule/main.go region=loop
number := 7
for range 18 {
    number = next(number)
    fmt.Print(number, " ")
}
fmt.Println()
```

```text file=examples/F6/c11rule/session.txt region=run
$ go run .
6 1 8 11 10 5 12 15 14 9 0 3 2 13 4 7 6 1
```

Bốn bước đầu khớp với phần tính tay. Trong một lúc, hàng số nhảy lung tung như các số trúng thưởng của xổ số. Mỗi số trong 16 số từ 0 đến 15 xuất hiện một lần. Rồi 7 trở lại, và sau 7 phải là 6, vì quy tắc không có lựa chọn nào khác. @fig:f6-11-ring vẽ hàng số đúng như bản chất của nó: một cái vòng.

::: figure fig:f6-11-ring {fig=f6-11-ring width=0.86 alt="Các số từ 0 đến 15 đứng thành một vòng tròn. Từ mỗi số có một mũi tên dẫn tới số tiếp theo của quy tắc: nhân 5, cộng 3, dư cho 16. Bốn mũi tên đầu được vẽ đậm, từ 7 tới 6, 1, 8 và 11. Các mũi tên hợp lại thành một đường khép kín đi qua cả mười sáu số."}
Quy tắc như một con đường. Từ mỗi số chỉ có một lối ra, và sau 16 bước bạn lại đứng ở chỗ bắt đầu.
:::

Trong cái vòng này không có chút ngẫu nhiên nào. Ai biết quy tắc và một số thì biết tất cả các số còn lại.

::: definition def:f6-11-pseudorandom-number (Số giả ngẫu nhiên)
**Số giả ngẫu nhiên** là một số mà chương trình tính ra theo một quy tắc cố định, từ trạng thái mà nó giữ lại ở bước trước. Một hàng dài những số như thế vượt qua được những phép thử về ngẫu nhiên mà ta quan tâm. Phần của chương trình giữ trạng thái và quy tắc được gọi là bộ sinh.
:::

Chữ *giả* ở đây có nghĩa đúng như vậy. Điều quan trọng với ta là hàng số có cư xử như ngẫu nhiên ở nơi ta dùng nó hay không.

## Xúc xắc của Go

Một cái vòng 16 số thì quá ngắn. Go có sẵn một gói các bộ sinh, `math/rand/v2`, và ta dùng bộ sinh tên là PCG. Nó giữ 128 bit trong bộ nhớ [@gorandv2]. Vậy nó có thể ở trong $2^{128}$ trạng thái, tức là một số 3 với 38 chữ số theo sau. Ý tưởng vẫn là cái vòng, nhưng sẽ chẳng bao giờ có ai đi hết vòng này, và quy tắc của nó trộn kĩ hơn.

```go file=examples/F6/c11throws/main.go region=throws
const seed = 11
dice := rand.New(rand.NewPCG(seed, 1))
for range 10 {
    fmt.Print(dice.IntN(6)+1, " ")
}
fmt.Println(" seed", seed)
```

| Dòng | Máy làm gì |
| --- | --- |
| `const seed = 11` | Đặt tên cho con số mà hàng số bắt đầu từ đó. Mục sau nói về nó. |
| `rand.New(rand.NewPCG(seed, 1))` | Tạo một bộ sinh và đặt bộ nhớ của nó bằng hai số, số mầm và 1. Trong cả chương, ta luôn viết số 1 ở chỗ này. |
| `dice.IntN(6)+1` | Đi một bước trên vòng và cho một số nguyên từ 0 đến 5. Phần `+1` biến nó thành một mặt của xúc xắc, từ 1 đến 6. |

Chương trình nhập `"math/rand/v2"` bên cạnh `"fmt"`. Hãy chạy nó:

```text file=examples/F6/c11throws/session.txt region=run
$ go run .
6 4 6 6 2 6 1 4 2 2  seed 11
```

Bốn mặt sáu, không có mặt ba và không có mặt năm. Con xúc xắc này có bị độn chì không? Khi gieo mười lần một con xúc xắc cân đối, khoảng 22 trong 100 hàng thiếu ít nhất hai trong sáu mặt. Mười lần gieo nói được rất ít về một con xúc xắc. @sec:does-the-dice-program-work chỉ cách hỏi câu này cho đúng.

Có một lời cảnh báo từ chính các tác giả của gói: đừng dùng nó ở nơi phải giữ bí mật [@gorandv2]. Mật khẩu cần những con số mà không ai tính ra được từ các số đứng trước.

**Đổi một dòng.** Đổi `dice.IntN(6)+1` thành `dice.IntN(4)`, và dự đoán những số nào có thể ra. Gán cho mỗi số một chữ, A, C, G hoặc T, bạn sẽ có một đoạn DNA do ngẫu nhiên làm ra.

::: check chk:f6-11-even-odd
Một người bạn tung đồng xu bằng quy tắc nhỏ ở trên: số chẵn là ngửa, số lẻ là sấp. Hãy nhìn lại 18 con số trong đầu ra. Đồng xu này có gì không ổn?
:::
