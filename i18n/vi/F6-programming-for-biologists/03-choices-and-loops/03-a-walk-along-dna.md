---
title: Đi dọc theo DNA
source: content/F6-programming-for-biologists/03-choices-and-loops/03-a-walk-along-dna.md
source_hash: "9b4e584a"
translator: agent:f6-ch03
reviewed_by: ""
---

*Escherichia phage lambda* là một virus sống nhờ vi khuẩn. Các gene của nó được viết trong [[dna>|DNA]], một phân tử dài dựng từ bốn loại thành phần, các base A, C, G và T. Thứ tự của các base mang thông điệp, nên nhà sinh học có thể ghi DNA thành một văn bản bằng bốn chữ cái. Văn bản của phage lambda có 48 502 chữ cái [@sanger1982]. Một người đặt ngón tay lên trang giấy và nhìn từng chữ sẽ mất hai ngày làm việc. Đây là việc cho một vòng lặp.

Một câu hỏi về một văn bản như thế là có bao nhiêu chữ cái là G hoặc C. Trong phân tử, G và C giữ hai mạch với nhau chắc hơn A và T, nên số đếm này nói điều gì đó về cách DNA phản ứng khi bị làm nóng. Chương 8, Trình tự, sẽ trở lại chuyện đó. Ở đây ta chỉ đếm.

Hãy lấy sáu chữ cái, bịa ra cho mục này: `ATGCGA`. Làm bằng tay, bạn đặt một ngón tay lên chữ đầu tiên, hỏi "G hay C?", rồi dịch đi một chữ. Sau chữ cuối bạn đã tìm được ba. Một ngón tay dịch từng chữ một là thứ ta cần, và trong chương trình ngón tay ấy là một con số.

## Ngón tay là một con số

Nếu ô `dna` chứa một văn bản, thì `dna[0]` là chữ cái đầu tiên của nó, `dna[1]` là chữ thứ hai, và cứ thế. Con số trong ngoặc vuông gọi là chỉ số. Nó cho biết có bao nhiêu chữ cái đứng trước chữ này, và vì thế chữ đầu tiên có chỉ số 0. Nhà sinh học đếm cách khác: với họ, chữ đầu tiên là chữ số 1. Cả hai đều đúng, và lẫn hai cách với nhau là một lỗi kinh điển. Trong sách này, "chữ số 1" là chữ đầu tiên, và "chỉ số 0" chính là chỗ ấy trong Go.

```go file=examples/F6/c03walk/main.go region=loop
dna := "ATGCGA"
gc := 0
for i := 0; i < len(dna); i++ {
    if dna[i] == 'G' || dna[i] == 'C' {
        gc++
    }
    fmt.Printf("i = %d   letter %q   gc = %d\n", i, dna[i], gc)
}
fmt.Println(gc, "of", len(dna), "letters are G or C")
```

```text file=examples/F6/c03walk/session.txt region=run
$ go run .
i = 0   letter 'A'   gc = 0
i = 1   letter 'T'   gc = 0
i = 2   letter 'G'   gc = 1
i = 3   letter 'C'   gc = 2
i = 4   letter 'G'   gc = 3
i = 5   letter 'A'   gc = 3
3 of 6 letters are G or C
```

Dòng có `for` giờ gồm ba phần, ngăn nhau bằng dấu chấm phẩy. Hãy đọc chúng như ba câu trả lời.

- `i := 0` cho biết bắt đầu từ đâu. Nó được làm một lần, trước vòng đầu tiên.
- `i < len(dna)` cho biết khi nào thì đi tiếp. Máy hỏi điều này trước mỗi vòng, và với câu trả lời `false` thì vòng lặp kết thúc. `len(dna)` là số chữ cái, ở đây là 6.
- `i++` cho biết di chuyển thế nào. Nó được làm sau mỗi vòng.

Chữ `'G'` đứng trong dấu nháy đơn vì nó là một chữ cái chứ không phải một văn bản. Kí hiệu `%q` in một chữ cái kèm dấu nháy của nó. @fig:f6-03-walk-along-dna theo ngón tay qua cả sáu vòng.

::: mechanism mech:f6-03-walk (Mỗi chữ cái một vòng)
1. Ngón tay `i` đứng ở chỉ số 0, trên một chữ A. Không đếm gì.
2. `i++` đã dời ngón tay sang chỉ số 1, trên một chữ T. `gc` vẫn là 0.
3. Ở chỉ số 2 là một chữ G, và `gc` thành 1.
4. Ở chỉ số 3 là một chữ C. Dấu `||` nhận cả chữ này, và `gc` thành 2.
5. Ở chỉ số 4 là một chữ G, và `gc` thành 3.
6. Ở chỉ số 5 là một chữ A, và `gc` vẫn là 3. Rồi `i++` làm cho `i` bằng 6. Lúc này `i < len(dna)` là sai, và vòng lặp kết thúc.

::: figure fig:f6-03-walk-along-dna {fig=f6-03-walk-along-dna width=1 alt="Sáu khung. Mỗi khung vẽ cùng một mạch DNA thành một hàng sáu chữ cái, A T G C G A, từ đầu 5' đến đầu 3', với một con trỏ tên i dưới một chữ và một ô gc bên cạnh. Từ khung này sang khung khác, con trỏ đi từ chỉ số 0 đến chỉ số 5, và gc chứa 0, 0, 1, 2, 3 và 3."}
Vòng lặp đi dọc theo mạch. Hãy theo dõi hai thứ: ngón tay dịch đi một chữ trong mỗi khung, và ô `gc` chỉ thay đổi khi chữ cái là G hoặc C. Các kí hiệu 5' và 3' là tên hai đầu của một mạch, và mạch được đọc từ 5' đến 3'.
:::
:::

Mỗi dòng in ra ở trên là một khung của hình. Khi một vòng lặp làm bạn bối rối, hãy cho nó in một dòng trong mỗi vòng, trên một văn bản ngắn.

## Một đoạn thật

Đây là 48 chữ cái đầu tiên của phage lambda. Vòng lặp trông hơi khác: `range` trên một văn bản cho hai giá trị trong mỗi vòng, chỉ số và chữ cái. Ta chỉ cần chữ cái, và dấu `_` đứng thay cho một giá trị mà ta không giữ lại.

```go file=examples/F6/c03lambda/main.go region=count
dna := "GGGCGGCGACCTCGCGGGTTTTCGCTATTTATGAAAATTTTCCGGTTT"
gc := 0
for _, letter := range dna {
    if letter == 'G' || letter == 'C' {
        gc++
    }
}
share := 100 * float64(gc) / float64(len(dna))
fmt.Printf("%d of %d letters, %.1f percent\n", gc, len(dna), share)
```

```text file=examples/F6/c03lambda/session.txt region=run
$ go run .
24 of 48 letters, 50.0 percent
```

Hai chỗ `float64` trong dòng tính phần trăm đổi số nguyên thành số có phần thập phân trước khi chia. Từ Chương 2 bạn đã biết điều gì xảy ra nếu thiếu chúng, và @exr:f6-03-zero-percent cho thấy lại một lần nữa.

50,0 phần trăm có phải là một giá trị có thể có không? Một tỉ lệ phải nằm từ 0 đến 100, nên câu trả lời là có. Với cả hệ gene, đếm trên bản ghi công khai cho 49,9 phần trăm, và như vậy là gần. Nhưng đừng quá tin một đoạn ngắn. Hãy tự đếm mười hai chữ đầu: 10 trên 12 là G hoặc C, tức 83 phần trăm. F4 đã cho bạn biết mẫu nhỏ cư xử thế nào.

::: check chk:f6-03-index-or-letter
Trong `ATGCGA`, `dna[3]` là chữ cái nào? Nhà sinh học muốn nói chữ cái nào khi họ viết "chữ số 3"?
:::

::: check chk:f6-03-only-g
Bạn chỉ đếm chữ G trong sáu chữ cái. Bạn đổi phần nào của chương trình, và khi đó dòng cuối in ra gì?
:::
