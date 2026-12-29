---
title: Từ con số đến chỗ trên giấy
source: content/F6-programming-for-biologists/10-pictures-of-data/01-from-number-to-place-on-paper.md
source_hash: "c1b193fb"
translator: agent:f6-ch10
reviewed_by: ""
---

Con chim cánh cụt đầu tiên của bảng có cánh chèo dài \qty{181}{mm}. Bạn có một tờ giấy và một cây bút chì. Bạn đặt dấu chấm ở đâu?

Trước hết hãy định ra hai điều. Những giá trị nào phải nằm vừa trên giấy? Trong 342 con chim, cánh chèo ngắn nhất là \qty{172}{mm} và dài nhất là \qty{231}{mm}, nên một trục từ 170 đến \qty{235}{mm} có chỗ cho tất cả. Và hai đầu ấy nằm ở đâu trên giấy? Giả sử tờ giấy rộng 400 bước nhỏ, trong đó có chừa chỗ cho số và chữ. Khi đó \qty{170}{mm} nằm ở bước 60 và \qty{235}{mm} nằm ở bước 385.

Phần còn lại là một câu hỏi mà cây thước nào cũng đã dạy bạn: ta đã đi được bao nhiêu phần quãng đường?

::: example ex:f6-10-first-penguin (Chỗ của con chim cánh cụt đầu tiên)
Từ đầu này đến đầu kia của trục là $235 - 170 = 65$, tính bằng mm.

Con chim của chúng ta đã đi $181 - 170 = 11$ trong số đó, và $11 / 65 = 0.169$ là phần quãng đường của nó.

Trên giấy, cả quãng đường là $385 - 60 = 325$ bước. Phần của con chim là $325 \times 11 / 65 = 55$ bước.

Trục bắt đầu ở bước 60, nên dấu chấm nằm ở $60 + 55 = 115$.
:::

@fig:f6-10-value-to-place cho thấy ba bước ấy với cùng con chim đó.

::: mechanism mech:f6-10-value-to-place (Một giá trị có được chỗ của nó như thế nào)
1. Đánh dấu giá trị trên một trục mà bạn đã chọn hai đầu.
2. Hỏi xem nó đã đi được mấy phần quãng đường. Ở đầu thấp phần ấy là 0, ở đầu cao là 1.
3. Đi đúng phần quãng đường ấy trên giấy. Cái đi từ con chim sang tờ giấy là phần quãng đường, còn đơn vị thì ở lại.

::: figure fig:f6-10-value-to-place {fig=f6-10-value-to-place width=1 alt="Ba ô hình xếp từ trên xuống. Ô 1: một trục tính bằng mm từ 170 đến 235 với một cánh chèo đặt dọc theo nó, đầu cánh ở 181. Ô 2: một thanh từ phần 0 đến phần 1, được tô đến 0,169. Ô 3: một trục các bước trên giấy từ 60 đến 385 với một chấm ở 115."}
Một con chim trên đường từ hòn đảo đến tờ giấy. Trong cả ba ô, dấu chấm đứng ở cùng một phần quãng đường.
:::
:::

Điều bạn vừa làm bằng tay là một hàm nhỏ:

```go file=examples/F6/c10place/main.go region=place
// place turns a value into a place on the paper. The value lo
// goes to the place from, and the value hi goes to the place to.
func place(v, lo, hi, from, to float64) float64 {
    share := (v - lo) / (hi - lo)
    return from + share*(to-from)
}

func main() {
    for _, mm := range []float64{170, 181, 200, 235} {
        x := place(mm, 170, 235, 60, 385)
        fmt.Printf("flipper %.0f mm: x = %.0f\n", mm, x)
    }
}
```

```text file=examples/F6/c10place/session.txt region=run
$ go run .
flipper 170 mm: x = 60
flipper 181 mm: x = 115
flipper 200 mm: x = 210
flipper 235 mm: x = 385
```

Hàm nhận một giá trị `v`, hai đầu `lo` và `hi` của các giá trị, và chỗ của chúng trên giấy là `from` và `to`. Dòng cuối đi từ `from` về phía `to` đúng phần quãng đường ấy, tức `share`.

Chương trình khớp với phép tính bằng tay: 181 mm nằm ở 115. Hai đầu, cùng một giá trị mà bạn đã biết, là một phép kiểm tra tốt cho mọi trục.

Bây giờ hãy dự đoán. Ở dòng gọi `place`, đổi `60, 385` thành `385, 60`, và không đổi gì khác. Những cánh chèo ngắn nhất sẽ nằm ở đâu? Ở đầu bên phải, vì bây giờ quãng đường bắt đầu ở đó và dẫn sang trái. Vậy `from` được phép lớn hơn `to`, và bạn sẽ cần điều đó ở @sec:axes-by-program.

::: check chk:f6-10-gentoo-place
Một con chim cánh cụt Gentoo có cánh chèo dài \qty{222}{mm}. Hãy tính bằng tay chỗ của nó trên cùng trục ấy. Nó nằm bên phải hay bên trái điểm giữa của trục?
:::
