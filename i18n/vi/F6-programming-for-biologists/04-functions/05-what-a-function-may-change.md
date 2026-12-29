---
title: Một hàm được phép thay đổi gì
source: content/F6-programming-for-biologists/04-functions/05-what-a-function-may-change.md
source_hash: "8c7828e8"
translator: agent:f6-ch04
reviewed_by: ""
---

Một đĩa nuôi có 100 tế bào non, và mỗi tế bào phân chia một lần. Khi đó có 200 tế bào. Hàm này phải làm được việc ấy (`divide` nghĩa là phân chia):

```go file=examples/F6/c04dish/main.go region=program
// divide lets each cell in the dish divide once.
func divide(cells int) {
    cells = cells * 2
    fmt.Println("in the function:", cells)
}

func main() {
    cells := 100
    divide(cells)
    fmt.Println("in main:        ", cells)
}
```

Hãy dự đoán cả hai dòng kết quả. Rồi hãy xem:

```text file=examples/F6/c04dish/session.txt region=run
$ go run .
in the function: 200
in main:         100
```

Bên trong hàm, các tế bào đã phân chia. Trở lại `main` thì vẫn là 100, như chưa có gì xảy ra, và không có thông báo nào. Vậy 100 tế bào kia ở đâu?

## Đi vào là một bản sao

Bạn đã thấy câu trả lời trong bốn bức tranh của @sec:what-goes-in-and-what-comes-out. Khi gọi hàm, máy tạo một ô mới cho hàm và chép số 100 vào đó. Ô ấy tên là `cells`, giống ô trong `main`, nhưng nó là một ô khác. Hàm nhân đôi con số trong ô của mình. Rồi hàm kết thúc, và ô của nó biến mất, cùng với số 200 ở trong. @fig:f6-04-copy-box vẽ cả hai ô.

::: figure fig:f6-04-copy-box {fig=f6-04-copy-box width=1 alt="Khung a, không có gì quay về: một mũi tên mang chữ bản sao dẫn từ ô cells của main, chứa 100, tới một ô cells trong hàm divide, ở đó 100 bị gạch đi và 200 đứng phía dưới. Main vẫn có 100. Khung b, kết quả quay về: một mũi tên mang chữ return đưa 200 vào ô của main, ở đó 100 bị gạch đi."}
Ở (a), hàm thay đổi bản sao của riêng nó, và `main` giữ con số cũ. Ở (b), hàm trả về con số mới, và `main` đặt nó vào ô của mình.
:::

Một enzyme nhận một phân tử, biến đổi nó, rồi thả nó ra. Phân tử cũ không còn nữa. Còn hàm thì nhận một bản sao của con số, và bản gốc ở yên chỗ cũ. Đó là tin vui. Sau `divide(cells)`, bạn có thể chắc rằng `cells` vẫn là con số như trước, dù bên trong hàm có làm gì đi nữa.

Quy tắc bản sao đúng với số, văn bản và giá trị đúng sai. Chương 5, Nhiều thứ cùng lúc, mang tới những dãy giá trị dài, và một hàm có thể thò tay vào một dãy như thế mà thay đổi nó.

## Đường về là `return`

Muốn con số mới quay về, hàm phải trả nó về, và `main` phải đặt nó vào một ô:

```go file=examples/F6/c04rounds/main.go region=program
// divide gives the number of cells after one round of division.
func divide(cells int) int {
    return cells * 2
}
```

```go file=examples/F6/c04rounds/main.go region=loop
cells := 100
for round := range 3 {
    cells = divide(cells)
    fmt.Println("round", round+1, "cells", cells)
}
```

```text file=examples/F6/c04rounds/session.txt region=run
$ go run .
round 1 cells 200
round 2 cells 400
round 3 cells 800
```

Ba vòng phân chia biến 100 tế bào thành 800. Hãy đọc `cells = divide(cells)` từ phải sang trái: chép con số vào hàm, nhận lấy thứ quay về, và ghi nó vào ô `cells`.

Nếu bỏ `cells =` đi và chỉ viết `divide(cells)`, trình biên dịch vẫn chấp nhận. Hàm tính ra 200, trả nó về, và không ai nhận. Vòng nào cũng in 100. Khi một con số đáng lẽ phải thay đổi mà không thay đổi, hãy tìm xem có kết quả nào không ai đón lấy.

## Cái gì bên trong thì ở lại bên trong

Giả sử hàm đặt con số mới vào một ô `after` trước khi trả nó về, và một dòng trong `main` in `after`. Trình biên dịch từ chối với dòng chữ `undefined: after`, nghĩa là `after` chưa được định nghĩa. Với `main`, cái tên này không tồn tại. Nó thuộc về hàm, như phần bên trong của tế bào thuộc về tế bào. Vì vậy bạn có thể đặt tên `count` cho một ô trong cả mười hàm, và chẳng ô nào quấy rầy ô nào.

::: check chk:f6-04-four-rounds
Bạn phải đổi gì trong chương trình thứ hai để nó theo dõi một đĩa 30 tế bào qua bốn vòng? Dòng cuối của kết quả là gì?
:::

## Tự mình đóng vai hàm

::: lab lab:f6-04-function-box (Bạn của bạn là hàm) {kind=activity kit=kitchen hazard=0 minutes=20 people=none}
*Câu hỏi.* Một người nhìn thấy gì ở một hàm, khi chỉ có giấy đi vào và đi ra?

*Dự đoán của bạn.* Bạn sẽ gửi các con số tới một hàm mà bạn không biết quy tắc. Hãy đoán xem cần bao nhiêu lần gọi thì bạn nói ra được quy tắc.

::: safety
Hoạt động này chỉ có giấy và bút chì, không có gì nguy hiểm. Hãy dùng một hộp bìa rỗng không có ghim dập.
:::

*Bạn cần.* Một người nữa, một hộp bìa, các mảnh giấy nhỏ, hai cây bút chì, và một tờ giấy làm bộ nhớ của bạn.

*Các bước.*

1. Bạn của bạn ngồi sau chiếc hộp và làm hàm. Người ấy bí mật viết một quy tắc cho một con số, về một sinh vật nào đó. Ví dụ: "Đầu vào là số côn trùng. Trả về số chân của chúng." Quy tắc cũng nói với những đầu vào nào thì không có đáp án.
2. Trên tờ giấy của mình, bạn vẽ một ô, đặt tên nó là `x`, và viết một con số vào đó. Đây là bộ nhớ của bạn, và nó ở lại với bạn.
3. Chép con số ấy lên một mảnh giấy rồi đẩy vào hộp. Tờ giấy bộ nhớ không di chuyển.
4. Bạn của bạn được viết lên mảnh giấy này. Rồi người ấy đẩy ra một mảnh mới ghi kết quả và xé mảnh cũ. Nếu không có đáp án, mảnh mới ghi "lỗi" và lí do.
5. Ghi đầu vào và kết quả vào một bảng, rồi gọi lại với một con số khác.
6. Khi đã biết quy tắc, hãy viết dòng đầu tiên của hàm và chú thích của nó. Sau đó đổi chỗ cho nhau.

*Cần quan sát.* Hãy nhìn tờ giấy của bạn sau mỗi lần gọi. Con số trong ô `x` có thay đổi không? Đầu vào nào cho bạn biết nhiều nhất?

*Có thể sai gì.* Bạn của bạn giải thích quy tắc hoặc gật đầu. Một hàm chỉ nói qua mảnh giấy đi ra.

*Tiếp theo.* Hãy chơi với hai người bạn và hai chiếc hộp, sao cho kết quả của hàm thứ nhất là đầu vào của hàm thứ hai. Chơi xong, hãy bỏ giấy vào thùng giấy vụn.
:::
