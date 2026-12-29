---
title: Một khối lượng trong chiếc hộp có tên
source: content/F6-programming-for-biologists/02-names-and-numbers/01-a-mass-in-a-named-box.md
source_hash: "8dd9ce92"
translator: agent:f6-ch02
reviewed_by: ""
---

Chim cánh cụt không chịu ngồi yên trên cân. Vì thế người ta cân nó trong một chiếc túi [@gorman2014], và cân chỉ cả chim lẫn túi. Giả sử cân chỉ \qty{3950}{g}, còn chiếc túi không nặng \qty{150}{g}. (Hai con số này được đặt ra để làm ví dụ.)

Trên giấy, bạn viết ba dòng:

1. Cân chỉ 3950.
2. Túi nặng 150.
3. Lấy 3950 trừ 150, gạch số 3950 đi, và viết 3800.

Dòng thứ ba cần cả 3950 và 150 vẫn còn đó. Trong Chương 1, máy nói xong câu của nó là quên. Bây giờ nó phải giữ một con số từ dòng này sang dòng khác. Muốn vậy, nó cần một chỗ trong bộ nhớ, còn bạn cần một từ để gọi chỗ đó.

**Biến của chương trình** là một chỗ trong bộ nhớ có một cái tên và chứa một giá trị. Hãy nghĩ tới một chiếc hộp có dán nhãn. Bạn nhìn vào hộp nhờ cái nhãn, và bạn có thể đặt một giá trị mới vào. Đây không phải là biến theo nghĩa của nhà sinh học, tức một thứ thay đổi từ con vật này sang con vật khác.

```go file=examples/F6/c02mass/main.go region=program
package main

import "fmt"

func main() {
    massGrams := 3950
    bagGrams := 150
    massGrams = massGrams - bagGrams
    fmt.Println(massGrams, "g")
}
```

Bốn dòng nằm ở giữa. Dòng thứ nhất tạo một chiếc hộp, đặt tên và bỏ 3950 vào. Dòng thứ hai tạo một chiếc hộp nữa. Dòng thứ ba nhìn vào cả hai, làm phép trừ, rồi bỏ kết quả vào hộp thứ nhất. Dòng thứ tư viết ra thứ có trong hộp, rồi đến chữ g. @fig:f6-02-boxes cho thấy bộ nhớ sau từng dòng.

::: figure fig:f6-02-boxes {fig=f6-02-boxes width=1 alt="Bốn hàng, mỗi hàng một dòng lệnh. Hộp massGrams chứa 3950, 3950, 3800 và 3800. Hộp bagGrams chứa 150 từ hàng thứ hai. Cuối cùng màn hình hiện 3800 g."}
Chỗ tô màu là chỗ vừa mới có. Dòng thứ ba đổi một hộp và để yên hộp kia, còn giá trị 3950 thì đã mất.
:::

Bây giờ hãy chạy nó.

```text file=examples/F6/c02mass/session.txt region=run
$ go run .
3800 g
```

Kết quả là \qty{3800}{g}. Một con mèo nhà cũng nặng chừng ấy, nên con số này có thể đúng. Máy viết `3800` không có dấu phẩy và không có khoảng trống ở hàng nghìn, và khi gõ cho máy bạn cũng phải viết như thế.

## Hai dấu trông giống nhau

Dấu `:=` tạo một chiếc hộp mới và bỏ giá trị vào. Dấu `=` đặt một giá trị mới vào chiếc hộp đã có sẵn. Không dấu nào nói rằng hai thứ bằng nhau. Hãy đọc `=` là "trở thành": khối lượng trở thành khối lượng trừ đi chiếc túi. Nếu là một phương trình, `massGrams = massGrams - bagGrams` thật vô lí. Là một chỉ dẫn, nó đúng là việc bạn vừa làm với cây bút chì: nhìn, trừ, gạch đi, viết lại.

Máy tính vế phải trước. Sau đó nó mới động tới chiếc hộp ở vế trái. Vì thế giá trị cũ vẫn còn đó trong lúc máy đọc, và nó mất đi khi dòng ấy kết thúc.

Một cái tên bắt đầu bằng chữ cái và không có khoảng trống. Khi tên gồm nhiều từ, ta viết chúng liền nhau và viết hoa chữ đầu của mỗi từ mới: `massGrams`. Chữ hoa có nghĩa, nên `massGrams` và `massgrams` là hai cái tên khác nhau.

## Trình biên dịch nói gì

Trong tuần đầu, gần như ai cũng có lần viết `:=` hai lần. Đây là thông báo khi dòng thứ ba viết là `massGrams := massGrams - bagGrams`:

```text file=examples/F6/c02mass/session.txt region=again
$ go run .
# mass
./main.go:8:12: no new variables on left side of :=
```

Dòng 8 đòi một chiếc hộp mới với một cái tên đã có chủ, và trình biên dịch không thấy có gì mới để tạo. Xoá dấu hai chấm đi, và chương trình chạy.

Thông báo thứ hai còn làm nhiều người ngạc nhiên hơn. Bạn cũng đo cánh, và bạn thêm dòng `flipperMillimetres := 186`, nhưng chưa dùng tới con số ấy.

```text file=examples/F6/c02mass/session.txt region=unused
$ go run .
# mass
./main.go:8:2: declared and not used: flipperMillimetres
```

Trình biên dịch từ chối một chiếc hộp mà không ai nhìn vào. Một giá trị được cất đi rồi không bao giờ dùng thường là một chỗ nhầm: bạn định dùng nó, hoặc bạn đã gõ một cái tên khác ở phía dưới. Hãy bỏ dòng ấy ra cho đến khi cần, hoặc in giá trị ra.

**Đổi một dòng.** Trong chương trình đầu tiên, hãy đổi chỗ dòng thứ ba và dòng thứ tư, để máy in trước khi trừ. Viết ra giấy màn hình sẽ hiện gì. Rồi chạy.

::: check chk:f6-02-boxes-by-hand
Một tổ có hai quả trứng, và một con chim cướp biển lấy mất một quả. Chương trình có các dòng `eggs := 2`, rồi `taken := 1`, rồi `eggs = eggs - taken`, rồi `taken = 0`, và rồi `fmt.Println(eggs, taken)`. Hãy vẽ các chiếc hộp sau từng dòng. Chương trình in ra gì?
:::

::: check chk:f6-02-becomes
Một người bạn đọc `massGrams = massGrams - bagGrams` và nói: "Sai rồi. Một số không thể bằng chính nó trừ đi 150." Bạn trả lời thế nào trong một câu?
:::
