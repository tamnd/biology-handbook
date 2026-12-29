---
title: Những tác tử biết đi và ăn
source: content/F6-programming-for-biologists/12-a-small-world/03-agents-that-walk-and-eat.md
source_hash: "7a018c60"
translator: agent:f6-ch12
reviewed_by: ""
---

Hãy nhìn tấm kính của một bể cá cũ. Một lớp màng xanh phủ lên nó, và giữa màu xanh có một dải trong suốt, quanh co. Ở cuối dải là một con ốc. Ốc ao lớn, *Lymnaea stagnalis*, là một con vật gặm như thế: nó ăn lớp màng sống mỏng phủ trên các vật dưới nước [@weise2022]. Con ốc ăn, lớp màng mọc lại, và một thời gian sau dấu vết không còn.

Bao nhiêu phần của tấm kính còn xanh khi nhiều con ốc cùng gặm? Vảy của thằn lằn ở nguyên một chỗ, còn ốc thì không. Vậy thế giới của ta cần một vật mang theo các giá trị riêng và thay đổi vị trí.

Mọi con số trong mục này đều là bịa ra. Tấm kính có 20 hàng, mỗi hàng 20 ô, xanh hoặc trống, và có 20 con ốc. Mỗi giờ, những việc sau xảy ra, theo thứ tự này.

1. Mỗi con ốc đi một ô lên, xuống, sang trái hoặc sang phải, với xác suất như nhau. Ở mép, nó ở lại bên trong tấm kính.
2. Nếu ô mới có màu xanh, con ốc ăn sạch ô ấy.
3. Mỗi ô trống xanh trở lại với xác suất 0,05.

::: estimate est:f6-12-green-share (Sau một thời gian dài, tấm kính xanh tới đâu?)
Hãy thử một nửa. Khi đó 200 trong 400 ô có màu xanh, và 20 con ốc gặp khoảng 10 ô xanh trong một giờ. 200 ô kia đang trống, và $200 \times 0.05 = 10$ ô trong số đó mọc lại. Mọc lại đúng bằng bị ăn, nên tấm kính có thể giữ nguyên như thế. Nếu xanh nhiều hơn, ốc ăn nhiều hơn phần mọc lại, còn nếu xanh ít hơn, chúng ăn ít hơn. Vậy một nửa tấm kính sẽ có màu xanh.
:::

Hãy giữ con số này. Đây là con ốc trong Go:

```go file=examples/F6/c12snails/main.go region=snail
type snail struct {
    row, col, meals int
}

// walk moves the snail one square up, down, left or right.
// At the edge of the glass it stays inside.
func (s *snail) walk(rng *rand.Rand) {
    switch rng.IntN(4) {
    case 0:
        s.row = max(s.row-1, 0)
    case 1:
        s.row = min(s.row+1, size-1)
    case 2:
        s.col = max(s.col-1, 0)
    case 3:
        s.col = min(s.col+1, size-1)
    }
}
```

Một `snail` là một struct có ba con số: hàng, cột, và số lần nó đã ăn. Phương thức `walk` có một dấu sao trước kiểu của nó, `(s *snail)`. Với dấu sao, phương thức làm việc trên chính con ốc. Không có dấu sao, phương thức sẽ dời một bản sao và để con ốc ở nguyên chỗ cũ. `rng.IntN(4)` cho 0, 1, 2 hoặc 3, và `switch` đổi con số thành một hướng. Với số mầm 1, `snails[0]` bắt đầu ở hàng 19 và cột 2, rồi rút được 3, 2 và 0: một ô sang phải, một ô trở lại bên trái, một ô lên trên.

Một giờ cho mọi con ốc:

```go file=examples/F6/c12snails/main.go region=hour
// oneHour moves each snail, lets it eat, and lets algae grow.
func oneHour(green [][]bool, snails []snail, rng *rand.Rand) {
    for i := range snails {
        s := &snails[i]
        s.walk(rng)
        if green[s.row][s.col] {
            green[s.row][s.col] = false
            s.meals++
        }
    }
    grow(green, rng)
}
```

Biến `s` là địa chỉ của con ốc trong slice (Chương 5, Nhiều thứ cùng lúc), nên `s.meals++` đếm cho chính con ốc này chứ không cho một bản sao. Hàm `grow` để mỗi ô trống xanh trở lại với xác suất `regrow`.

::: definition def:f6-12-agent-based-model (Mô hình dựa trên tác tử) {lean="none: a term of modelling, not a statement of mathematics"}
**Mô hình dựa trên tác tử** là một thế giới nhỏ gồm những vật riêng lẻ, gọi là tác tử. Mỗi tác tử mang trạng thái của riêng nó, chẳng hạn một vị trí hay một tuổi, và hành động theo quy tắc đối với những gì ở gần nó. Điều xảy ra với toàn thể không được viết ra. Nó sinh ra từ hành động của các tác tử.
:::

Một tác tử có thể là một con ốc, một con cá trong đàn, một tế bào trong vết thương hay một cái cây trong rừng. Chữ "hành động" không nói gì về một trí óc: một con số được rút ra, và một giá trị trong ô nhớ thay đổi.

## Chương trình không đồng ý

Chương trình bắt đầu với một tấm kính xanh và chạy trong 10 000 giờ. Nó làm hai lần: một lần với những con ốc bò từng ô (walk), và một lần với những con ốc mỗi giờ nhảy tới một ô bất kì của tấm kính (jump).

```text file=examples/F6/c12snails/session.txt region=run
$ go run .
seed 1, 20 snails, 400 squares
green share of the glass
        hour  walk  jump
           0  1.00  1.00
           1  0.95  0.95
          10  0.76  0.67
         100  0.59  0.52
        1000  0.61  0.54
       10000  0.61  0.50
mean of last  0.64  0.52
9000 hours
```

Hãy nhìn các dòng cuối, trung bình của 9 000 giờ sau cùng. Những con ốc nhảy để lại 0,52 tấm kính màu xanh, gần với ước lượng. Những con ốc bò để lại 0,64, dù số lượng vẫn thế. Vì sao? @fig:f6-12-snails cho thấy điều đó.

::: figure fig:f6-12-snails {fig=f6-12-snails width=1 alt="Bên trái, một tấm kính hai mươi nhân hai mươi ô sau 24 giờ. Phần lớn các ô màu xanh, các ô trống nằm thành những dải ngắn quanh co, và một đường cho thấy lối đi của một con ốc ở góc. Bên phải, tỉ lệ xanh từ giờ 0 đến giờ 200. Đường của ốc nhảy giảm từ 1 xuống khoảng 0,5, đường của ốc bò ở gần 0,6 đến 0,7."}
Bên trái, tấm kính sau một ngày, với lối đi của một con ốc màu đỏ. Bên phải, tỉ lệ xanh trong 200 giờ đầu. Cả hai lấy từ chương trình với số mầm 1.
:::

Sau hai trong ba giờ đầu, `snails[0]` đã trở về nơi nó bắt đầu. Một con ốc bò bị bao quanh bởi những ô mà chính nó đã gặm. Sau 24 giờ, con ốc có vệt đỏ vẫn ở trong góc của mình. Ô tiếp theo của nó trống thường xuyên hơn một ô ở đâu đó trên tấm kính. Vì thế nó ăn ít hơn, và tấm kính còn xanh nhiều hơn.

Ước lượng của ta có một giả định mà ta đã không viết ra: xác suất gặp một ô xanh bằng tỉ lệ xanh của cả tấm kính. Điều đó đúng với một con ốc biết nhảy. Nó sai với một con vật có vị trí và có quá khứ.

0,64 có phải là một sự thật về loài ốc không? Không. Ở đây chưa ai đo một con ốc nào. Phát biểu khiêm tốn hơn là: một con vật đi ngẫu nhiên gặp lại vết của chính nó, nên trung bình trên cả diện tích dự đoán quá nhiều bữa ăn. Một con ốc sống có đi ngẫu nhiên hay không là câu hỏi dành cho một bể cá.

::: check chk:f6-12-faster-film
Đổi một dòng: `regrow = 0.10`. Hãy làm lại ước lượng với tỉ lệ xanh 1/2 và 2/3. Tỉ lệ nào có thể giữ nguyên? Bạn chờ đợi ốc bò nằm ở phía nào của nó?
:::

::: check chk:f6-12-jump-above-half
Những con ốc nhảy để lại 0,52 chứ không phải 0,50. Hai con ốc có thể nhảy tới cùng một ô xanh trong cùng một giờ. Điều đó đẩy tỉ lệ xanh về hướng nào?
:::
