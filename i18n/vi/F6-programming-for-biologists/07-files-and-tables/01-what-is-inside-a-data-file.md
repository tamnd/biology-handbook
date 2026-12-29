---
title: Bên trong một tệp dữ liệu có gì
source: content/F6-programming-for-biologists/07-files-and-tables/01-what-is-inside-a-data-file.md
source_hash: "29658a38"
translator: agent:f6-ch07
reviewed_by: ""
---

Cuốn sổ thực địa từ hòn đảo chim cánh cụt là một vật mà bạn lật qua lật lại trong tay được. Tệp dữ liệu làm ra từ nó thì không, nên biết nó là gì sẽ có ích. Nó là một hàng chữ cái, cái nọ nối cái kia, và không có gì khác. Ngay cả chỗ hết dòng cũng là một kí hiệu trong hàng ấy, một kí hiệu mà bạn không nhìn thấy.

Bảng chim cánh cụt là một tệp như vậy. Tên của nó là `penguins-raw.csv`, và nó chứa 53 098 chữ cái và kí hiệu. Bạn xem được nó bằng bất kì chương trình nào hiện văn bản thuần. Đây là phần đầu của ba dòng, chép tay và cắt bớt ở bên phải:

```text
studyName,Sample Number,Species,Region,Island,Stage, ...
PAL0708,1,Adelie Penguin (Pygoscelis adeliae),Anvers, ...
PAL0708,2,Adelie Penguin (Pygoscelis adeliae),Anvers, ...
```

Dòng thứ nhất cho tên các cột và được gọi là dòng tiêu đề. Mỗi dòng sau đó là một con chim. Các dấu phẩy ngăn cách các ô, và tên của định dạng đến từ đó: CSV là viết tắt của "comma-separated values", nghĩa là các giá trị ngăn cách bằng dấu phẩy. Các kí hiệu PAL0708 chỉ mùa hè từ 2007 sang 2008 ở trạm Palmer.

## Đọc qua một ô cửa nhỏ

Bạn sẽ đếm số dòng ra sao nếu mỗi lúc chỉ nhìn thấy một dòng? Bạn khoét một ô cửa trên tờ bìa, đặt nó lên dòng thứ nhất, gạch một vạch ra giấy, kéo ô cửa xuống, và cứ thế cho đến khi không còn dòng nào. Một chương trình làm được đúng như vậy. @fig:f6-07-tape vẽ hàng chữ cái và ô cửa.

::: figure fig:f6-07-tape {fig=f6-07-tape width=1 alt="Ở trên cùng, tệp là một dải chữ cái dài, có một ô sẫm ở mỗi chỗ hết dòng. Bên dưới, cũng các chữ cái ấy đứng thành ba dòng: plant và day, A và 3, A và 6. Một khung nằm trên dòng thứ hai, và một hộp có tên lines chứa số 2."}
Một tệp là một hàng chữ cái, và các ô sẫm là những kí hiệu kết thúc một dòng. Bộ quét đặt ô cửa của nó lên hết dòng này đến dòng khác. Hộp `lines` giữ số dòng đã đếm được.
:::

Hàm này mở một tệp, kéo ô cửa đi suốt tệp, in phần đầu của những dòng đầu tiên và đếm tất cả các dòng:

```go file=examples/F6/c07peek/main.go region=peek
func peek(name string, show int) (int, error) {
    file, err := os.Open(name)
    if err != nil {
        return 0, err
    }
    defer file.Close() // happens when peek ends, in each case

    lines := 0
    scanner := bufio.NewScanner(file)
    for scanner.Scan() {
        lines++
        if lines <= show {
            fmt.Printf("%d: %.54s\n", lines, scanner.Text())
        }
    }
    return lines, scanner.Err()
}
```

Hãy đọc nó theo thứ tự mà máy làm.

| Dòng | Máy làm gì |
| --- | --- |
| `os.Open(name)` | xin máy tính tệp đó và trả về một tệp cùng một lỗi, như các hàm ở Chương 4 |
| `defer file.Close()` | để sẵn một lời nhắc: đóng tệp khi `peek` kết thúc, dù nó kết thúc bằng lối nào |
| `bufio.NewScanner(file)` | làm ra ô cửa, lúc này nằm phía trên dòng thứ nhất |
| `scanner.Scan()` | kéo ô cửa sang dòng tiếp theo và cho `true`, hoặc cho `false` khi không còn dòng nào |
| `scanner.Text()` | cho phần chữ trong ô cửa, không kèm kí hiệu hết dòng |
| `scanner.Err()` | nói việc đọc dừng lại vì hết tệp hay vì có trục trặc [@gobufio2026] |

Từ `defer` là từ mới. Hãy nghĩ đến cửa của một phòng lạnh. Khi bước vào, bạn buộc một sợi dây vào cửa để nó khép lại sau lưng bạn, kể cả khi bạn phải ra vội. Mã `%.54s` trong lệnh `Printf` in nhiều nhất 54 chữ cái của một văn bản.

Tên của tệp không nằm trong hàm. Người dùng chương trình đưa nó vào, trong cửa sổ dòng lệnh, và `main` nhặt lấy:

```go file=examples/F6/c07peek/main.go region=main
func main() {
    log.SetFlags(0) // messages without the time of day
    if len(os.Args) != 2 {
        log.Fatal("use: go run . FILE")
    }
    lines, err := peek(os.Args[1], 3)
    if err != nil {
        log.Fatal(err)
    }
    fmt.Println(lines, "lines")
}
```

```text file=examples/F6/c07peek/session.txt region=run
$ go run . penguins-raw.csv
1: studyName,Sample Number,Species,Region,Island,Stage,In
2: PAL0708,1,Adelie Penguin (Pygoscelis adeliae),Anvers,T
3: PAL0708,2,Adelie Penguin (Pygoscelis adeliae),Anvers,T
345 lines
```

`os.Args` là một *slice* chứa các từ của câu lệnh. Chỗ số 0 giữ tên của chính chương trình, nên từ đầu tiên sau `go run .` là `os.Args[1]` [@goos2026]. Giờ đây một chương trình xem được bất kì bảng nào, và không ai phải sửa mã của nó.

Câu trả lời là 345 dòng. Một dòng là tiêu đề, nên bảng có 344 con chim, đúng con số mà các tác giả đưa ra. Đếm số hàng là việc đầu tiên cần kiểm tra với mọi bảng. Một bản sao bị đứt giữa chừng trông vẫn ổn như một bản đầy đủ.

::: check chk:f6-07-lines-and-rows
Bạn đổi số `3` trong `peek(os.Args[1], 3)` thành `1`. Những dòng nào của kết quả thay đổi?
:::

## Một lá thư khi tệp không có ở đó

Bây giờ là một lỗi nhỏ. Tên tệp bị thiếu một chữ cái:

```text file=examples/F6/c07peek/session.txt region=no-file
$ go run . penguin-raw.csv
open penguin-raw.csv: no such file or directory
exit status 1
```

Đây là một lá thư của máy tính, được `log.Fatal` chuyển đến. Công cụ này in thông báo của nó rồi kết thúc chương trình, và chương trình báo cho cửa sổ dòng lệnh rằng nó đã thất bại: đó là dòng `exit status 1`. Thông báo có ba phần: việc đã được thử (`open`), với tệp nào, và điều gì đã xảy ra. Phần cuối nói rằng không có tệp hay thư mục nào như vậy. Hãy so tên ấy với tên thật, từng chữ một. Nếu tên đúng, bạn đang đứng nhầm thư mục.

Theo thói quen, `log.Fatal` đặt ngày và giờ trước thông báo. Dòng đầu của `main`, `log.SetFlags(0)`, tắt việc này đi [@golog2026].

Khi bạn không đưa ra tên nào, chương trình in `use: go run . FILE`, tức là chỉ cách dùng. Một dòng như thế tử tế với người đến sau, và ba tháng nữa người đó là bạn.

