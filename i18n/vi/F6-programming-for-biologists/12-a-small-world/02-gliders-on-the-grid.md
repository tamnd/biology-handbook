---
title: Tàu lượn trên lưới ô
source: content/F6-programming-for-biologists/12-a-small-world/02-gliders-on-the-grid.md
source_hash: "ae312258"
translator: agent:f6-ch12
reviewed_by: ""
---

Một vòng nấm mọc trên bãi cỏ, và một năm sau vòng ấy rộng hơn. Không cây nấm nào đã đi. Những cây cũ không còn, và những cây mới mọc lên ở phía ngoài. Một hình có thể di chuyển dù không phần nào của nó di chuyển.

Điều đó có thể xảy ra trên giấy kẻ ô không? Hãy vẽ năm ô sống như ở góc trên bên trái của @fig:f6-12-glider, viết số hàng xóm sống vào từng ô, rồi áp dụng quy tắc.

::: figure fig:f6-12-glider {fig=f6-12-glider width=1 alt="Phía trên, một thế giới với số hàng xóm sống ghi trong mỗi ô, các chấm trên năm ô sẽ sống ở bước sau, và một mũi tên tới thế giới tiếp theo. Phía dưới, các thế giới ở bước 0 đến bước 4. Ở bước 4, hình đầu tiên trở lại, thấp hơn một ô và lệch sang phải một ô."}
Một tàu lượn. Phía trên là một bước làm bằng tay: các con số đếm hàng xóm sống, và một chấm đánh dấu mỗi ô sẽ sống ở bước sau. Phía dưới là các bước từ 0 đến 4.
:::

Sau bốn bước, vẫn hình ấy trở lại, thấp hơn một ô và lệch sang phải một ô. Nó được gọi là tàu lượn (glider). Trong quy tắc không có từ nào nghĩa là "di chuyển". Làm bằng tay, mỗi bước mất vài phút, nên hãy để máy làm.

## Một slice gồm các hàng

Trước hết ta cần một chỗ cho lưới ô. Một slice là một hàng ô nhớ (Chương 5, Nhiều thứ cùng lúc). Một lưới là một slice mà mỗi ô nhớ của nó chứa một slice, như trong @fig:f6-12-grid-memory.

::: figure fig:f6-12-grid-memory {fig=f6-12-grid-memory width=1 alt="Một ô nhỏ tên g chỉ tới một cột bốn ô nhớ có số từ 0 đến 3. Mỗi ô ấy chỉ tới hàng riêng của nó gồm năm ô, vài ô tối màu. Ô ở hàng 1 và cột 2 có khung bao quanh và mang tên g[1][2]."}
Một lưới bốn hàng và năm cột trong bộ nhớ. Màu tối nghĩa là `true`. Số thứ nhất trong `g[1][2]` chọn hàng, số thứ hai chọn ô trong hàng ấy, và cả hai đều đếm từ 0.
:::

```go file=examples/F6/c12life/main.go region=grid
// A grid is a slice of rows, and a row is a slice of squares.
type grid [][]bool

func newGrid(rows, cols int) grid {
    g := make(grid, rows)
    for row := range g {
        g[row] = make([]bool, cols)
    }
    return g
}
```

Dòng có `type` đặt tên `grid` cho một slice gồm các slice của `bool`. Lệnh `make` thứ nhất tạo hàng ngoài, với một ô nhớ nhỏ cho mỗi hàng của lưới. Sau đó vòng lặp tạo ra chính các hàng, mỗi hàng có `cols` ô chứa `false`. Nếu bạn bỏ vòng lặp đi, chương trình vẫn biên dịch được, và nó dừng với một cú panic ngay khi động tới `g[0][0]`. Hàng ngoài thì có, nhưng trong đó không có ô vuông nào.

## Đếm trước, quyết định sau

```go file=examples/F6/c12life/main.go region=neighbours
// neighbours counts the living squares around one square.
// Nothing lives outside the grid.
func (g grid) neighbours(row, col int) int {
    count := 0
    for r := max(row-1, 0); r <= min(row+1, len(g)-1); r++ {
        for c := max(col-1, 0); c <= min(col+1, len(g[r])-1); c++ {
            itself := r == row && c == col
            if g[r][c] && !itself {
                count++
            }
        }
    }
    return count
}
```

Dòng đầu của hàm này có một điều mới: `(g grid)` đứng trước tên hàm. Một hàm như thế gọi là phương thức (method). Nó thuộc về kiểu `grid`, và bạn gọi nó bằng một dấu chấm, `g.neighbours(1, 2)`, như bạn đã làm với `t.Errorf` trong các bài kiểm thử.

Hai vòng lặp chạy qua ba hàng và ba cột quanh ô vuông. `max` cho số lớn hơn trong hai số và `min` cho số nhỏ hơn, nên vòng lặp không bao giờ hỏi tới hàng $-1$. Chính ô vuông ấy nằm giữa chín ô, và `!itself` loại nó ra khỏi số đếm.

Bây giờ là một bước cho cả thế giới:

```go file=examples/F6/c12life/main.go region=next
// next gives the world one step later, in a new grid.
func (g grid) next() grid {
    after := newGrid(len(g), len(g[0]))
    for row := range g {
        for col := range g[row] {
            n := g.neighbours(row, col)
            after[row][col] = lives(g[row][col], n)
        }
    }
    return after
}
```

Các câu trả lời đi vào một lưới mới, `after`, còn các câu hỏi được hỏi với lưới cũ. Hãy nhớ điều này. Ở @sec:the-rule-you-did-not-mean, ta sẽ bỏ nó đi.

Phần còn lại của chương trình đặt năm ô sống vào một lưới sáu nhân sáu, gọi `next` bốn lần, và in `#` cho ô sống, dấu chấm cho ô trống.

```text file=examples/F6/c12life/session.txt region=run
$ go run .
step 0   step 1   step 2   step 3   step 4
.#....   ......   ......   ......   ......
..#...   #.#...   ..#...   .#....   ..#...
###...   .##...   #.#...   ..##..   ...#..
......   .#....   .##...   .##...   .###..
......   ......   ......   ......   ......
......   ......   ......   ......   ......
```

Đây là các thế giới trong @fig:f6-12-glider. Bài kiểm thử `TestGliderMoves` trong thư mục của chương trình so thế giới cuối cùng với một tàu lượn được vẽ thấp hơn một ô và lệch sang phải một ô. Đó là đáp số đã biết, từ bút chì của bạn.

::: check chk:f6-12-without-its-top
Đổi một thứ: bỏ ô trên cùng của tàu lượn. Còn lại bốn ô sống. Hai bước đầu cho một khối hai cột và ba hàng. Chuyện gì xảy ra ở bước 3, và sau đó?
:::

::: check chk:f6-12-end-of-the-world
Không gì sống bên ngoài lưới của ta. Một tàu lượn tới góc lưới có đi mãi không? Dòng nào của chương trình quyết định điều đó?
:::

::: simulation sim:f6-12-grid (Một tàu lượn, và một lỗi làm nó dừng lại) {sim=grid}
Chương trình `grid` chơi Trò chơi sự sống trên 8 nhân 8 ô, bắt đầu với một tàu lượn gồm năm ô sống. Nó in các thế giới cạnh nhau. Sau 4 bước, tàu lượn có lại hình cũ, thấp hơn 1 hàng và lệch sang phải 1 cột. Bản thân các ô thì không di chuyển. Với tham số `-in-place`, chương trình mắc một lỗi: nó ghi các câu trả lời vào chính lưới mà nó còn đang đọc. Sau bước thứ nhất, 2 ô bị sai. Sau bước thứ hai chỉ còn một khối bốn ô, và khối ấy không bao giờ di chuyển nữa. Quy tắc cho một ô giống nhau trong cả hai lần chạy, và không có thông báo lỗi nào hiện ra. Chương trình ghi các bảng vào `sims/F6/grid/out/`.

*Điều nó bỏ qua.* Gần như toàn bộ sinh học. Không ô nào ăn, già đi hay sinh con. Bên ngoài lưới không có gì sống, nên mép lưới cũng là một phần của mô hình.

*Điều nên thay đổi.* Trong thư mục `sims`, hãy chạy `go run ./F6/grid -in-place -start blinker` và so sánh với lần chạy không có `-in-place`. Đèn nháy cũng kết thúc thành một khối. Sau đó hãy trở lại với tàu lượn và chạy `go run ./F6/grid -steps 40`. Lúc này chương trình chỉ vẽ thế giới đầu tiên và thế giới cuối cùng. Trước hết hãy nói tàu lượn còn lại gì khi đã đến góc lưới.
:::

## Sự sống bằng hạt gạo

::: lab lab:f6-12-rice-life (Trò chơi sự sống với hạt gạo) {kind=home kit=kitchen hazard=0 minutes=30 replicates=3 control="một đèn nháy, với các bước bạn đã biết, được chơi trước mỗi lần bắt đầu mới" people=none}
*Câu hỏi.* Một khởi đầu nhỏ và ngẫu nhiên sẽ biến mất, đứng yên, hay còn chuyển động trong 10 bước?

*Dự đoán của bạn.* Viết ra trong ba lần bắt đầu, bao nhiêu lần sẽ biến mất.

::: safety
Hạt khô rơi trên sàn làm người ta trượt chân, nên hãy quét ngay. Để đậu lăng xa trẻ dưới bốn tuổi và vật nuôi, vì chúng có thể bị hóc.
:::

*Bạn cần.* Giấy có 10 nhân 10 ô, mỗi ô khoảng \qty{2}{cm}, gạo, đậu lăng, một đồng xu, một bút chì.

*Các bước.*

1. Chơi một đèn nháy trong hai bước. Hạt gạo đánh dấu một ô sống. Đặt một hạt đậu lăng vào mỗi ô trống sẽ trở thành sống, và đẩy hạt gạo ra mép ô ở nơi ô sẽ trống.
2. Khi đã nhìn hết mọi ô, và không sớm hơn, hãy lấy những hạt gạo bị đẩy ra và thay các hạt đậu lăng bằng gạo. Đó là một bước.
3. Nếu đèn nháy dựng lên rồi lại nằm xuống, bạn làm đúng. Hãy dọn sạch tờ giấy.
4. Tung đồng xu cho từng ô trong 9 ô ở giữa, ba hàng mỗi hàng ba ô. Mặt ngửa nghĩa là có gạo. Chơi 10 bước, và ghi số ô sống sau mỗi bước cùng kết cục.
5. Làm các bước từ 1 đến 4 ba lần.

*Sai số đến từ đâu.* Một hạt bị lấy đi quá sớm, và ô tiếp theo được xét theo một thế giới nửa cũ nửa mới.

*Dọn dẹp.* Bỏ các hạt vào thùng rác, đừng đổ xuống bồn rửa. Rửa tay.
:::
