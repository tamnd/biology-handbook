---
title: Mẫu rút từ một danh sách
source: content/F6-programming-for-biologists/11-dice/04-samples-from-a-list.md
source_hash: "65086164"
translator: agent:f6-ch11
reviewed_by: ""
---

Trên các đảo quanh trạm Palmer ở châu Nam Cực có chim cánh cụt Gentoo, *Pygoscelis papua*, với một mảng trắng phía trên mỗi mắt. Từ năm 2007 đến năm 2009, người ta bắt chim cánh cụt ở đó, cân chúng rồi thả đi [@gorman2014]. Bảng số liệu mở [@horst2020], mà bạn đã làm sạch ở Chương 7, có khối lượng của 123 con chim cánh cụt Gentoo.

Giả sử chỉ đủ thời gian cho mười con. Mười con nào? Nếu bạn lấy mười con đứng gần lều nhất, bạn được những con hay đứng gần lều. F4 đã cho câu trả lời: một [[random-sample|mẫu ngẫu nhiên]], trong đó con nào cũng có cơ hội như nhau. Hãy coi bảng của ta là cả đàn, và để xúc xắc chọn.

Trên giấy, bạn sẽ viết mỗi con chim lên một tấm thẻ, xáo các thẻ, và lấy mười thẻ đầu. Chương trình cũng làm như vậy:

```go file=examples/F6/c11island/main.go region=take
// take gives k of the values, drawn by chance, none of them twice.
func take(dice *rand.Rand, xs []float64, k int) []float64 {
    mixed := make([]float64, len(xs))
    copy(mixed, xs)
    dice.Shuffle(len(mixed), func(i, j int) {
        mixed[i], mixed[j] = mixed[j], mixed[i]
    })
    return mixed[:k]
}
```

| Dòng | Máy làm gì |
| --- | --- |
| `copy(mixed, xs)` | Tạo một chồng thẻ thứ hai. Không có nó, việc xáo sẽ làm lộn xộn bảng của người gọi hàm, như với các *slice* ở Chương 5. |
| `dice.Shuffle(len(mixed), ...)` | Đi qua chồng thẻ và gọi hết lần đổi chỗ này đến lần đổi chỗ khác: hai thẻ `i` và `j`. |
| `func(i, j int) { ... }` | Một hàm không có tên. Nó thực hiện việc đổi chỗ. |
| `mixed[:k]` | `k` thẻ đầu tiên. |

```text file=examples/F6/c11island/session.txt region=run
$ go run . penguins-raw.csv
123 Gentoo penguins, seed 11
[4700 5250 5800 5300 5300 4200 5550 4650 4600 4400]
```

Đây là mười con chim của ta, tính bằng g, rút với số mầm 11. Chúng ở lại với ta đến hết chương.

Cũng hàm ấy chia được các nghiệm thức. Hãy xáo số của các chậu, cho nửa đầu ra sáng và nửa sau vào bóng râm, và bạn có phép [[random-assignment|phân bổ ngẫu nhiên]] của F4. @exr:f6-11-mix-the-pots làm việc đó.

## Rút có trả lại

Có một cách rút thứ hai. Lấy một thẻ, đọc nó, *trả nó lại*, trộn, rồi rút tiếp. Giờ thì cùng một thẻ có thể ra hai lần. Cách này không cần xáo. Hãy chọn ngẫu nhiên một chỉ số, bao nhiêu lần tuỳ bạn:

```go file=examples/F6/c11resample/main.go region=resample
// resample draws as many values as xs has. Each draw takes one of
// all the values, so a value can come twice or not at all.
func resample(dice *rand.Rand, xs []float64) []float64 {
    again := make([]float64, len(xs))
    for i := range again {
        again[i] = xs[dice.IntN(len(xs))]
    }
    return again
}
```

Hàm này rút mười thẻ từ mười thẻ. Làm thế để làm gì? Mục sau sẽ cần đến nó. Đây là ba hàng như vậy, cùng với số trung bình của chúng:

```text file=examples/F6/c11resample/session.txt region=run
$ go run .
[4400 5550 4400 4600 5300 4400 4700 4200 5800 5250] mean 4860
[4600 4400 4400 5300 4600 5250 5300 4700 5250 4700] mean 4850
[5300 5800 5250 5300 5250 5800 4400 5800 5250 5300] mean 5345
seed 11
```

Hãy lấy hàng đầu tiên và tìm các giá trị của nó trong mười con chim của ta, như @fig:f6-11-draw-again đã làm. Con 4 400 g ra ba lần. Con 4 650 g không ra lần nào, và trong hai con 5 300 g chỉ có một con ra. Mỗi hàng có số trung bình riêng.

::: figure fig:f6-11-draw-again {fig=f6-11-draw-again width=1 alt="Hai hàng, mỗi hàng mười ô. Ở trên là mẫu, với một con chim cánh cụt trên mỗi ô. Ở dưới là mẫu rút lại thứ nhất. Tới mỗi ô bên dưới có một mũi tên từ ô đã được rút. Ba mũi tên đậm đi ra từ ô có chỉ số 9. Các ô có chỉ số 4 và 7 viền đứt nét và không có mũi tên nào."}
Mẫu rút lại thứ nhất, từng lần rút một. Mỗi mũi tên là một lần gọi `dice.IntN(10)`.
:::

::: estimate est:f6-11-left-out (Bao nhiêu con chim bị bỏ sót?)
Trong một lần rút, một con chim cho trước bị trượt với xác suất $\frac{9}{10}$. Trong mười lần rút, nó bị trượt cả mười với xác suất $0.9^{10} = 0.35$. Vậy trong mười con, trung bình mỗi hàng thiếu ba hoặc bốn con.
:::

## Rút sai cách lại cho một đáp số hoàn hảo

Điều gì xảy ra nếu bạn dùng hàm thứ nhất ở chỗ cần hàm thứ hai? Ở đây mười giá trị được xáo thay vì được rút, ba lần:

```text file=examples/F6/c11shuffled/session.txt region=run
$ go run .
[4700 5800 5550 5300 5300 5250 4600 4650 4200 4400] mean 4975
[4700 5300 4400 4200 4600 5800 5550 5300 4650 5250] mean 4975
[5300 5800 5300 4200 5550 4600 4650 4400 4700 5250] mean 4975
seed 11
```

Ba lần cùng một số trung bình, đến tận chữ số cuối. Người đọc nào chỉ nhìn cột cuối sẽ gọi đây là một kết quả chắc chắn. Nhưng mười tấm thẻ theo thứ tự khác vẫn là mười tấm thẻ ấy, và số trung bình của chúng không thể xê dịch. Một kết quả không có chút phân tán nào, từ một chương trình gieo xúc xắc, là dấu hiệu để dừng lại và xem xét.

| | Không trả lại | Có trả lại |
| --- | --- | --- |
| Hàm | `take` | `resample` |
| Cùng một thẻ hai lần | không bao giờ | có thể |
| Rút được bao nhiêu | nhiều nhất bằng cả chồng | bao nhiêu tuỳ bạn |
| Dùng để | chọn con vật, chia nghiệm thức | làm *bootstrap* ở mục sau |

**Đổi một dòng.** Trong `resample`, đổi `make([]float64, len(xs))` thành `make([]float64, 1000)`. Bây giờ một hàng có bao nhiêu giá trị, và số trung bình của nó sẽ nằm gần số nào? Hãy dự đoán trước khi chạy.

::: check chk:f6-11-which-way
Bạn cần cách rút nào? (a) Bốn trong hai mươi cây của bạn sẽ ra đứng bên cửa sổ. (b) Một chương trình phải gieo xúc xắc 50 lần bằng cách chọn từ *slice* `[1 2 3 4 5 6]`. (c) Ba trong chín con ếch sẽ được ăn thức ăn mới, và ba con khác ăn thức ăn cũ.
:::
