---
title: Danh sách loài trong một slice
source: content/F6-programming-for-biologists/05-many-things/01-a-list-of-species-in-a-slice.md
source_hash: "dfdc77af"
translator: agent:f6-ch05
reviewed_by: ""
---

Hãy ngồi bên cửa sổ mười phút sau khi mặt trời mọc và ghi lại các con chim theo thứ tự chúng đến. Một con chim sẻ (*Passer montanus*) đậu xuống bờ tường. Rồi một con cu gáy (*Spilopelia chinensis*). Rồi lại một con chim sẻ, có thể vẫn là con lúc nãy. Danh sách của bạn có ba dòng, và bạn không biết cuối cùng sẽ có bao nhiêu dòng.

Trên giấy thì dễ, vì trang giấy còn chỗ trống bên dưới dòng cuối. Trong một chương trình, bạn không thể viết sẵn `bird1`, `bird2`, `bird3` cho những con chim chưa đến. Thứ bạn cần là một cái tên cho cả danh sách, và một cách làm cho danh sách dài ra. Đây là một ví dụ với một buổi sáng tưởng tượng:

```go file=examples/F6/c05birds/main.go region=program
// A morning list of birds, in the order in which they came.
package main

import "fmt"

func main() {
    birds := []string{"sparrow", "dove", "sparrow"}
    birds = append(birds, "egret")
    fmt.Println(len(birds), "birds, the first was a", birds[0])
    for i, name := range birds {
        fmt.Println(i, name)
    }
}
```

```text file=examples/F6/c05birds/session.txt region=run
$ go run .
4 birds, the first was a sparrow
0 sparrow
1 dove
2 sparrow
3 egret
```

::: definition def:f6-05-slice (Slice)
Một **slice giá trị**, gọi tắt là *slice*, là một hàng các giá trị cùng kiểu dưới một cái tên. Các vị trí trong hàng được đánh số từ 0.
:::

| Phần | Nó làm gì |
| --- | --- |
| `[]string` | Kiểu dữ liệu: một hàng các đoạn chữ. `[]float64` là một hàng các số đo. |
| `{"sparrow", ...}` | Các giá trị lúc đầu, cách nhau bằng dấu phẩy. |
| `append(birds, "egret")` | Cho ra một hàng có thêm một ô ở cuối. Chương trình đặt nó trở lại dưới cái tên `birds`. |
| `len(birds)` | Số ô, ở đây là 4. |
| `birds[0]` | Giá trị trong ô số 0, tức là ô đầu tiên. |
| `for i, name := range birds` | Mỗi ô một vòng. `i` là số của ô, còn `name` là bản sao của thứ nằm trong ô. |

@fig:f6-05-slice cho thấy bộ nhớ. Cái tên `birds` nằm trên một chiếc hộp nhỏ. Hộp ấy không chứa các con chim. Nó chứa chỗ bắt đầu của hàng, và số ô.

::: figure fig:f6-05-slice {fig=f6-05-slice width=1 alt="(a) Một chiếc hộp nhỏ mang tên birds có chữ 3 ô chỉ vào một hàng ba ô đánh số 0, 1 và 2, chứa sparrow, dove, sparrow. (b) Hộp birds ghi 4 ô. Ô thứ tư mang số 3, có nền màu và chứa egret. Phía trên mỗi ô là con chim của nó."}
(a) Slice trước khi gọi `append`. (b) Slice sau đó. Hàng có bốn ô, và ô cuối mang số 3.
:::

## Quá một ô

Cò ngàng lớn (*Ardea alba*) là con chim thứ tư, và ô của nó mang số 3. Giả sử bạn muốn lấy con chim cuối và viết `birds[len(birds)]`. Trình biên dịch chấp nhận dòng này. Khi chạy, chương trình dừng ở đúng chỗ ấy, với dòng chữ `index out of range [4] with length 4`.

Hãy đọc nó như một lá thư báo hai điều. Bạn đã hỏi ô số 4. Hàng có 4 ô, nên các số của nó đi từ 0 đến 3. Cách sửa là `birds[len(birds)-1]`. Thông báo mở đầu bằng chữ `panic`, tức là hoảng loạn, nhưng việc dừng lại thật ra là một sự giúp đỡ: một chương trình đọc nhầm sang chỗ khác của bộ nhớ rồi cứ đi tiếp còn tệ hơn.

## Trung bình của một hàng

Một hàm có thể nhận một slice, và khi ấy nó dùng được cho năm giá trị cũng như cho năm nghìn. Tập F4 đã dạy bạn số trung bình. Đây là số trung bình dưới dạng một hàm mà tập sách này sẽ dùng nhiều lần:

```go file=examples/F6/c05mean/main.go region=mean
// mean gives the mean of the values, or an error if there are none.
func mean(xs []float64) (float64, error) {
    if len(xs) == 0 {
        return 0, fmt.Errorf("mean of no values")
    }
    sum := 0.0
    for _, x := range xs {
        sum += x
    }
    return sum / float64(len(xs)), nil
}
```

Vòng lặp có dấu `_` ở chỗ đáng lẽ là số của ô. Dấu ấy nói rằng ta không cần con số. Hãy nhìn câu hỏi đầu tiên của hàm. Trung bình của không giá trị nào thì không tồn tại, vì 0 chia cho 0 không phải là một số. Vậy nên hàm trả về một lỗi, như trong Chương 4, Hàm.

Năm con chim cánh cụt trong một bảng số liệu thật từ Nam Cực nặng 3 750, 3 800, 3 250, 3 450 và \qty{3650}{g} [@gorman2014]. Tổng của chúng là 17 900, và một phần năm của nó là 3 580. Chương trình cũng in ra 3580. Với một slice rỗng, `[]float64{}`, nó in một số 0 và dòng chữ `mean of no values`, nghĩa là trung bình của không giá trị nào.

::: check chk:f6-05-numbers-of-boxes
Slice `seeds` giữ 12 khối lượng hạt. Ô cuối mang số mấy? Ô đầu mang số mấy? Chuyện gì xảy ra với `seeds[12]`?
:::

::: check chk:f6-05-empty-start
Bạn muốn gom tên của mọi con chim nặng hơn \qty{100}{g}, và bạn không biết có bao nhiêu con. Trước vòng lặp, slice chứa gì, và dòng nào trong vòng lặp làm nó dài ra?
:::
