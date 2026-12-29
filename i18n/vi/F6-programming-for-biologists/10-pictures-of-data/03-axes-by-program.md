---
title: Vẽ trục bằng chương trình
source: content/F6-programming-for-biologists/10-pictures-of-data/03-axes-by-program.md
source_hash: "6716e6f3"
translator: agent:f6-ch10
reviewed_by: ""
---

Một cây đậu nhú lên khỏi mặt đất. Ngày thứ 2 nó cao 5 mm, ngày thứ 4 cao 30 mm, ngày thứ 6 cao 90 mm, và ngày thứ 8 cao 150 mm (một ví dụ với các con số bịa ra). Có `place` và có hình tròn, bức hình là một vòng lặp vài dòng. Chương trình cũng in các con số, trong đó `day` là ngày và `high` là cao:

```go file=examples/F6/c10upside/main.go region=draw
func drawPlant(w io.Writer, readings []reading) {
    for _, r := range readings {
        x := place(r.day, 0, 8, 60, 300)
        y := place(r.height, 0, 160, 40, 200)
        fmt.Fprintf(w, `<circle cx="%g" cy="%g"`, x, y)
        fmt.Fprintln(w, ` r="4"/>`)
        fmt.Printf("day %g: %3g mm high, y = %g\n",
            r.day, r.height, y)
    }
}
```

```text file=examples/F6/c10upside/session.txt region=run
$ go run .
day 2:   5 mm high, y = 45
day 4:  30 mm high, y = 70
day 6:  90 mm high, y = 130
day 8: 150 mm high, y = 190
```

Không có lỗi nào, và các con số tăng lên. Nhưng bức hình là ô (a) của @fig:f6-10-bean-three-ways. Cây đậu trông như đang rút xuống đất. Vì sao? Một điểm có `y` lớn thì nằm *thấp* trên trang.

::: figure fig:f6-10-bean-three-ways {fig=f6-10-bean-three-ways width=1 alt="Ba ô hình với cùng bốn lần đo một cây đậu. Ô a: bốn chấm đi xuống về bên phải. Ô b: các chấm đi lên về bên phải. Ô c: cũng các chấm đi lên ấy, có trục thời gian, ngày từ 0 đến 8 và trục chiều cao, mm từ 0 đến 150, cùng một cây đậu."}
Bốn lần đo, ba bức hình. Chỉ ô (c) là đọc được với một người chưa từng thấy cái cây.
:::

Cách sửa chính là mẹo ở @sec:from-number-to-place-on-paper. Đầu thấp của trục nhận chỗ lớn hơn: `place(r.height, 0, 160, 200, 40)`. Bây giờ \qty{5}{mm} nằm ở 195, gần mép dưới, và \qty{150}{mm} nằm ở 50, gần mép trên. Đó là ô (b).

Ô (b) vẫn chưa phải là hình vẽ của dữ liệu. Chấm cuối ở 150 mm hay 150 cm? Đó là một tuần hay một năm? Một trục cần bốn thứ: một đường thẳng, các vạch chia, các con số ở vạch chia, và những chữ nói rõ đã đo gì, theo đơn vị nào. Ta đặt tất cả vào một *struct*:

```go file=examples/F6/c10bean/axis.go region=axis
// An axis ties a range of values to a stretch of the paper.
type axis struct {
    name     string    // what was measured, and its unit
    lo, hi   float64   // the values at its two ends
    from, to float64   // the places of these two values
    ticks    []float64 // the values that get a tick and a number
}

func place(a axis, v float64) float64 {
    return a.from + (v-a.lo)/(a.hi-a.lo)*(a.to-a.from)
}
```

Hàm `place` vẫn là hàm cũ. Bây giờ nó lấy các con số từ trục, để không ai nhầm được thứ tự của chúng. Với cây đậu, hai trục là:

```go file=examples/F6/c10bean/main.go region=axes
x := axis{"time, days", 0, 8, 60, 300, []float64{0, 2, 4, 6, 8}}
y := axis{"height, mm", 0, 160, 200, 40, []float64{0, 50, 100, 150}}
```

Dòng thứ hai nói: chiều cao tính bằng mm, từ 0 đến 160, đặt ở các chỗ từ 200 đến 40. Chuyện tờ giấy lộn ngược được giải quyết ở đây, một lần là xong.

Vẽ một trục là lặp qua các vạch chia của nó. Đây là trục nằm ngang:

```go file=examples/F6/c10bean/axis.go region=ticks
for _, v := range x.ticks {
    px := place(x, v)
    drawLine(w, px, y.from, px, y.from+5)
    drawText(w, px, y.from+18, "middle", fmt.Sprint(v))
}
```

Máy hỏi `place` xem vạch chia nằm ở đâu, kẻ một đoạn ngắn 5 đơn vị xuống dưới, và viết con số ở bên dưới. `drawLine` và `drawText` là hai hàm nhỏ trong cùng tệp, mỗi hàm viết một dòng SVG. `"middle"` nói rằng điểm giữa của chữ nằm ở chỗ này, và `fmt.Sprint` làm ra một văn bản từ một con số. Cả chương trình là `examples/F6/c10bean` trong các tệp của bộ sách này.

Phần lớn các bức hình chỉ cần ba đến sáu vạch chia. Hãy chọn số tròn, như 0, 50 và 100.

::: check chk:f6-10-what-is-missing
Một bức hình cho thấy sự lớn lên của một cái cây. Trục đứng có các số 0, 5, 10 và 15 cùng chữ "độ lớn lên". Trục ngang có chữ "ngày". Người đọc không trả lời được câu hỏi nào?
:::
