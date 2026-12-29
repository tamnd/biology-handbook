---
title: Một hạt, một câu hỏi
source: content/F6-programming-for-biologists/03-choices-and-loops/01-one-seed-one-question.md
source_hash: "5487fbdb"
translator: agent:f6-ch03
reviewed_by: ""
---

Hãy đặt một hạt đậu khô vào lòng bàn tay. Đang là mùa xuân, bạn có một luống nhỏ, số hạt nhiều hơn số chỗ, và bạn muốn gieo những hạt nặng. Vậy là bạn đặt hạt lên cân, đọc được \qty{420}{mg}, và so số này với giới hạn mà bạn đã chọn, \qty{350}{mg}. Hạt nặng hơn: đem gieo. Hạt nhẹ hơn thì vào bếp.

Bạn đã đặt một câu hỏi chỉ có hai câu trả lời, có hoặc không. Bạn đi theo một đường và bỏ đường kia, rồi sau đó làm tiếp việc trong ngày. @fig:f6-03-two-ways vẽ lại điều đó.

::: figure fig:f6-03-two-ways {fig=f6-03-two-ways width=1 alt="Một hạt đậu với ô massMilligrams ở phía trên, chứa 420. Một mũi tên dẫn tới câu hỏi hơn 350 không? Từ đó tách ra hai đường. Đường trên, ghi true, dẫn tới một chậu có hạt đậu trong đất và chữ đem gieo. Đường dưới, ghi false, dẫn tới một cái bát trong bếp và chữ giữ lại. Hai đường gặp lại nhau ở bên phải, ghi đi tiếp."}
Hai đường, và hạt đậu đi theo một đường. Sau đó hai đường gặp nhau, và chương trình đi tiếp với dòng kế.
:::

Đây là điều đó trong Go. Chương trình in `sow it` khi hạt đáng gieo, và `keep it for the kitchen` khi hạt nên để lại cho bếp:

```go file=examples/F6/c03seed/main.go region=program
// One bean, one question: is it heavy enough to sow?
package main

import "fmt"

func main() {
    massMilligrams := 420
    limitMilligrams := 350

    if massMilligrams > limitMilligrams {
        fmt.Println("sow it")
    } else {
        fmt.Println("keep it for the kitchen")
    }
}
```

```text file=examples/F6/c03seed/session.txt region=run
$ go run .
sow it
```

Hai dòng đầu trong `main` bỏ giá trị vào hai ô. Dòng có `if` so sánh chúng: số trong `massMilligrams` có lớn hơn số trong `limitMilligrams` không? Câu trả lời là một giá trị kiểu `bool` của Chương 2, hoặc `true` (đúng) hoặc `false` (sai). Với `true`, máy thực hiện các dòng trong cặp ngoặc nhọn thứ nhất và nhảy qua cặp thứ hai. Với `false`, nó làm ngược lại. Nó không bao giờ thực hiện cả hai.

::: definition def:f6-03-conditional (Câu lệnh rẽ nhánh)
Một **câu lệnh rẽ nhánh** chỉ thực hiện một số dòng của chương trình khi một điều kiện là đúng. Trong Go, nó bắt đầu bằng `if`, rồi đến điều kiện, rồi đến các dòng nằm giữa cặp ngoặc nhọn. Sau đó có thể có một phần với `else`. Phần này chứa các dòng cho trường hợp điều kiện sai.
:::

Bây giờ hãy đổi một dòng. Cho `massMilligrams` bằng 350 và dự đoán kết quả trước khi chạy. Một hạt \qty{350}{mg} không nặng hơn \qty{350}{mg}, nên câu trả lời là `false`, và hạt đi vào bếp. Nếu ý bạn là "350 trở lên", hãy viết `>=`. Một câu như "chúng tôi đã gieo các hạt trên 350 mg" cũng để lại chỗ mơ hồ ấy trong một báo cáo, nên hãy nói rõ điều gì xảy ra ở đúng giới hạn.

| Trong Go | Câu hỏi | Với 420 và 350 |
| --- | --- | --- |
| `a > b` | a có lớn hơn b không? | `true` |
| `a < b` | a có nhỏ hơn b không? | `false` |
| `a >= b` | a có lớn hơn hoặc bằng b không? | `true` |
| `a <= b` | a có nhỏ hơn hoặc bằng b không? | `false` |
| `a == b` | hai số có bằng nhau không? | `false` |
| `a != b` | hai số có khác nhau không? | `true` |

Hãy nhìn dòng thứ năm. Câu hỏi "có bằng nhau không?" dùng hai dấu, `==`, vì một dấu `=` đã có việc khác: nó đặt một giá trị vào một ô.

Bạn có thể nối các câu hỏi. `&&` nghĩa là "và": cả hai phải đúng. `||` nghĩa là "hoặc": một cái đúng là đủ, và cả hai cùng đúng cũng được. `!` đảo ngược câu trả lời. Với một hạt từ 300 đến 400 mg, bạn viết `massMilligrams >= 300 && massMilligrams <= 400`.

::: pitfall pit:f6-03-else-line (Từ else đứng riêng một dòng)
Nhiều người đặt `else` xuống dòng mới, và trông cũng gọn gàng:

```go file=examples/F6/c03seed/testdata/else.go.txt region=else
if massMilligrams > limitMilligrams {
    fmt.Println("sow it")
}
else {
    fmt.Println("keep it for the kitchen")
}
```

Trình biên dịch từ chối nó:

```text file=examples/F6/c03seed/session.txt region=else-run
$ go run main.go
# command-line-arguments
./main.go:13:2: syntax error: unexpected keyword else, expected }
```

Lá thư nói rằng từ `else` không được chờ đợi ở chỗ này. Trong Go, hết dòng là hết một lệnh, nếu dòng có thể kết thúc ở đó, và một ngoặc nhọn đóng là một chỗ kết thúc như vậy. Thế là `if` đã xong, và `else` đứng đó mà không có gì ở trước. Hãy viết `} else {` trên cùng một dòng.
:::

## Nhiều hơn hai đường

Một người bán hạt giống chia hạt đậu vào ba hộp: lớn, vừa và nhỏ. Khi có nhiều đường để rẽ, ta dùng `switch`. Nó hỏi các câu từ trên xuống, chọn trường hợp đầu tiên có câu trả lời là có, và bỏ qua phần còn lại. Nếu không câu nào có câu trả lời là có, nó chọn `default`. Trong chương trình, `large` là lớn, `middle` là vừa và `small` là nhỏ.

```go file=examples/F6/c03classes/main.go region=switch
switch {
case massMilligrams > 400:
    fmt.Println("large")
case massMilligrams > 300:
    fmt.Println("middle")
default:
    fmt.Println("small")
}
```

Với một hạt 480 mg, nó in `large`. Câu hỏi thứ hai, "hơn 300 không?", cũng đúng với hạt này. Câu ấy không hề được hỏi, vì câu trả lời có đầu tiên đã kết thúc việc hỏi. Vậy thứ tự là quan trọng. Bây giờ hãy đổi chỗ hai trường hợp đầu:

```go file=examples/F6/c03falseclasses/main.go region=cases
case massMilligrams > 300:
    fmt.Println("middle")
case massMilligrams > 400:
    fmt.Println("large")
```

Hạt đậu vẫn nặng 480 mg, mà giờ chương trình in `middle`. Không có thông báo nào. Trình biên dịch kiểm tra ngữ pháp, và ngữ pháp thì đúng. Với thứ tự này, không hạt nào có thể là hạt lớn, vì mỗi hạt trên 400 cũng trên 300 và bị trường hợp đầu bắt lấy.

Làm sao bạn có thể nhận ra? Hãy thử một hạt cho mỗi hộp: 480, 350 và 250. Nếu một hộp vẫn trống, hãy xem lại thứ tự của các câu hỏi.

::: check chk:f6-03-at-the-limit
Trong bản đúng với ba hộp, một hạt đúng 400 mg vào hộp nào? Còn một hạt đúng 300 mg?
:::

::: check chk:f6-03-join-questions
Một hạt đáng gieo nếu nó nặng hơn 350 mg và không có lỗ thủng. Ô `holes` chứa số lỗ. Hãy viết điều kiện sau `if`.
:::
