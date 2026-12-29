---
title: Số mầm của xúc xắc
source: content/F6-programming-for-biologists/11-dice/02-the-seed-of-the-dice.md
source_hash: "40add347"
translator: agent:f6-ch11
reviewed_by: ""
---

Trong khu vườn một tu viện ở Brünn, Gregor Mendel để vài cây đậu Hà Lan tự thụ phấn. Bố mẹ của những cây ấy một bên sinh từ hạt trơn, một bên sinh từ hạt nhăn. Trong những quả đậu sau đó, khoảng một phần tư số hạt bị nhăn: 1 850 trong 7 324 hạt [@mendel1866]. Với từng hạt một, ngẫu nhiên quyết định.

Hãy để máy làm đầy những quả đậu. Với mỗi hạt, nó gieo một lần. `Float64` cho một số từ 0 đến 1, không kể 1, và mọi phần của đoạn này đều có khả năng như nhau. Vậy một phần tư các số nằm dưới 0,25, và ta cho những hạt ấy là hạt nhăn:

```go file=examples/F6/c11peas/main.go region=pod
// pod gives a row of peas: o is a round pea, w a wrinkled one.
func pod(dice *rand.Rand, peas int) string {
    row := ""
    for range peas {
        if dice.Float64() < 0.25 {
            row += "w"
        } else {
            row += "o"
        }
    }
    return row
}
```

| Dòng | Máy làm gì |
| --- | --- |
| `dice *rand.Rand` | Hàm nhận bộ sinh của bạn. Dấu sao là con trỏ, như ở Chương 5: hàm gieo đúng xúc xắc của bạn, không phải một bản sao. |
| `for range peas` | Mỗi hạt một vòng. Ta không cần số thứ tự của vòng, nên nó không có tên. |
| `dice.Float64() < 0.25` | Một lần gieo, và câu hỏi nó có rơi vào phần tư đầu tiên không. |
| `row += "w"` | Đặt thêm một chữ vào cuối văn bản: `w` là hạt nhăn, `o` là hạt trơn. |

Trong `main`, ta làm đầy bốn quả, mỗi quả tám hạt. Mỗi quả có một bộ sinh mới, và ta chọn các số mầm 1, 2, 3, rồi lại 1. Kiểu `uint64` dành cho những số nguyên không bao giờ âm, và `rand.NewPCG` đòi kiểu này.

```go file=examples/F6/c11peas/main.go region=seeds
for _, seed := range []uint64{1, 2, 3, 1} {
    dice := rand.New(rand.NewPCG(seed, 1))
    fmt.Println("seed", seed, "gives", pod(dice, 8))
}
```

```text file=examples/F6/c11peas/session.txt region=run
$ go run .
seed 1 gives oooooooo
seed 2 gives woowwoow
seed 3 gives oowowowo
seed 1 gives oooooooo
```

Hãy nhìn dòng đầu và dòng cuối. Chúng có cùng số mầm, và có cùng một quả đậu, giống nhau đến từng hạt. Số mầm là chỗ mà cuộc đi trên vòng bắt đầu. Cùng chỗ bắt đầu và cùng quy tắc thì cho cùng đường đi, hôm nay, ngày mai và trên một máy tính khác. Vậy đáp án cho dự đoán đầu tiên của bạn là: cả mười lần.

::: definition def:f6-11-random-seed (Số mầm)
**Số mầm** là con số mà bộ sinh dùng để đặt trạng thái đầu tiên của nó. Cùng chương trình với cùng số mầm cho cùng một hàng số giả ngẫu nhiên. Số mầm khác thì cho một hàng số trông không liên quan gì.
:::

Quả đậu của số mầm 1 không có hạt nhăn nào. Có gì hỏng chăng?

::: estimate est:f6-11-all-round (Một quả đậu toàn hạt trơn)
Một hạt trơn với xác suất 0,75. Cả tám hạt trơn với xác suất $0.75^8 = 0.10$. Vậy cứ mười quả thì có một quả trông như thế.
:::

## Số mầm dùng để làm gì

Ngẫu nhiên mà lặp lại được là thứ không khu vườn nào và không phòng thí nghiệm nào có.

- Bạn thấy một kết quả lạ. Chạy lại chương trình với cùng số mầm, nó trở lại, và bạn có thể đi tìm nguyên nhân.
- Bạn gửi chương trình cho một đồng nghiệp. Cô ấy nhận được đúng các con số của bạn, không phải những con số na ná. Đó là [[reproducibility|tính tái lập]] theo nghĩa chặt nhất.
- Bạn hỏi bao nhiêu phần của một kết quả là do ngẫu nhiên. Hãy đổi số mầm và không đổi gì khác, rồi xem cái gì xê dịch.

Vì thế ta giữ hai thói quen. Mỗi chương trình có ngẫu nhiên in số mầm cạnh kết quả. Và ta chọn số mầm trước khi thấy kết quả. Ai thử hết số mầm này đến số mầm khác cho đến khi bầy chim cánh cụt nói đúng điều mình mong thì chưa tìm ra điều gì cả. Trong chương này, số mầm của các lần chạy chính là 11, số của chương.

## Cùng một lần gieo, lặp mãi

Đây là một lỗi mà gần như ai cũng mắc một lần. Tạo xúc xắc ngay chỗ cần dùng, bên trong vòng lặp, trông có vẻ gọn gàng:

```go file=examples/F6/c11samepea/main.go region=fault
for range peas {
    dice := rand.New(rand.NewPCG(seed, 1))
    if dice.Float64() < 0.25 {
```

```text file=examples/F6/c11samepea/session.txt region=run
$ go run .
seed 1 gives oooooooo
seed 2 gives wwwwwwww
seed 3 gives oooooooo
seed 4 gives oooooooo
seed 5 gives wwwwwwww
seed 6 gives oooooooo
```

Mỗi quả chỉ có một loại hạt. Máy đã làm đúng những gì các dòng lệnh nói: trong mỗi vòng, nó tạo một bộ sinh mới, đặt cho nó cùng số mầm ấy, và gieo một lần. Lần gieo đầu tiên sau cùng một chỗ bắt đầu thì luôn như nhau. @fig:f6-11-one-hand vẽ cả hai chương trình theo từng bước.

::: figure fig:f6-11-one-hand {fig=f6-11-one-hand width=1 alt="Ở trên, số mầm dẫn qua bốn ô, bước 1 đến bước 4, và dưới chúng treo một hạt nhăn, một hạt trơn, một hạt trơn và một hạt nhăn. Ở hàng dưới, trên mỗi ô trong bốn ô có số mầm được đặt lại, ô nào cũng ghi bước 1, và dưới ô nào cũng treo một hạt nhăn."}
Một bộ sinh cho mọi hạt đậu, ở trên, và mỗi hạt một bộ sinh mới, ở dưới. Đây là những hạt mà hai chương trình của ta làm ra với số mầm 2. Ở hàng dưới, cuộc đi không bao giờ qua khỏi bước đầu tiên.
:::

Hãy tạo bộ sinh một lần, trước vòng lặp, rồi đưa nó cho những hàm cần đến. Đó là lí do `pod` nhận `dice` chứ không nhận số mầm.

**Đổi một dòng.** Trong `main`, chuyển dòng `dice := ...` lên trên, để nó đứng trước vòng lặp, với số mầm 1. Quả nào trong bốn quả vẫn như cũ, và quả đầu với quả cuối có còn giống nhau không? Hãy dự đoán, rồi chạy.

::: check chk:f6-11-one-throw-more
Bạn và một đồng nghiệp có cùng chương trình và cùng số mầm, và hai người được mười quả đậu như nhau. Rồi cô ấy cho bộ sinh của mình gieo một con xúc xắc cho vui, trước quả đầu tiên. Bạn nghĩ mười quả đậu của cô ấy sẽ ra sao?
:::
