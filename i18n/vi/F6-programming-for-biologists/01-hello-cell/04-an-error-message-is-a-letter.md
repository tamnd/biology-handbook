---
title: Thông báo lỗi là một lá thư
source: content/F6-programming-for-biologists/01-hello-cell/04-an-error-message-is-a-letter.md
source_hash: "9b34f996"
translator: agent:f6-ch01
reviewed_by: ""
---

Bạn viết tên lên bốn đĩa petri, và trên một nắp bạn viết `Sacharomyces`, thiếu một chữ c. Đồng nghiệp đọc nắp đĩa, hiểu là nấm men, rồi làm tiếp. Cả ngày người ta đọc lướt qua những lỗi nhỏ mà hầu như không để ý. Máy thì khác. Với Go, một cái tên thiếu một chữ là một cái tên khác, và không có thứ gì mang tên đó.

Hãy cố tình bỏ một chữ, để `Println` thành `Printn`:

```go file=examples/F6/c01hellocell/testdata/printn.go region=fault
fmt.Printn("Hello, cell")
```

```text file=examples/F6/c01hellocell/session.txt region=error-printn
$ go run .
# hellocell
./main.go:6:6: undefined: fmt.Printn
```

Nhiều người hơi giật mình khi thấy một dòng như thế, cứ như máy vừa quát lên. Hãy đọc chậm lại, và nó là một lá thư ngắn. Nó nói cần nhìn vào đâu và điều gì không hiểu được. Nó không nói rằng bạn kém. @fig:f6-01-error-letter đặt nó vào một phong bì.

::: figure fig:f6-01-error-letter {fig=f6-01-error-letter width=1 alt="Một phong bì lớn mang thông báo ./main.go:6:6: undefined: fmt.Printn như một địa chỉ. Bốn đường mảnh dẫn từ các phần của thông báo tới các từ. main.go là tệp. Số 6 thứ nhất là dòng. Số 6 thứ hai là kí hiệu trong dòng. Phần còn lại, undefined: fmt.Printn, là điều mà máy không chấp nhận được. Ở góc trái ghi người gửi là trình biên dịch, người nhận là bạn. Con tem ở góc phải vẽ một tế bào nấm men đang nảy chồi."}
Thông báo gồm một địa chỉ và một câu. Địa chỉ đưa bạn tới một dòng trong tệp của chính bạn, và tới một kí hiệu trong dòng đó.
:::

Đây là từng phần của thông báo, theo thứ tự trên phong bì:

- `# hellocell` là tên của chương trình. Các lá thư về nó đứng bên dưới.
- `./main.go` là tệp. Dấu chấm và dấu gạch chéo nghĩa là "trong thư mục này".
- `6` là dòng, đếm từ 1 ở trên cùng.
- `6` thứ hai là vị trí trong dòng. Đếm dấu Tab ở đầu là một kí hiệu, rồi đến `f`, `m`, `t` và dấu chấm: kí hiệu thứ sáu là chữ `P` của `Printn`.
- `undefined: fmt.Printn` là lí do. "Undefined" nghĩa là không có gì mang tên này. Hộp `fmt` không có công cụ nào tên `Printn`.

Vậy bạn đến dòng 6, nhìn từ mà lá thư nêu tên, và đặt chữ l trở lại. Chạy lại. Việc sửa chỉ có thế.

## Khi ngón tay chỉ lệch chỗ sai

Bây giờ hãy quên dấu ngoặc kép thứ hai. Dự đoán của bạn ở đầu chương sắp được kiểm tra.

```go file=examples/F6/c01hellocell/testdata/quote.go.txt region=fault
fmt.Println("Hello, cell)
```

```text file=examples/F6/c01hellocell/session.txt region=error-quote
$ go run .
# hellocell
./main.go:6:27: newline in string
./main.go:6:27: syntax error: unexpected newline in argument list; possibly missing comma or )
```

Máy không chạy gì cả, dù chỉ một phần. Lần này lá thư có hai dòng, và cả hai chỉ vào kí hiệu 27 của dòng 6, tức là cuối dòng. Vì sao lại là cuối dòng? Dấu ngoặc kép thứ nhất nói "chữ bắt đầu từ đây". Mọi thứ đứng sau nó đều là chữ, kể cả dấu ngoặc đơn. Máy lấy hết kí hiệu này đến kí hiệu khác, chờ dấu kết thúc phần chữ, nhưng dòng đã hết trước. "Newline in string" nói đúng điều đó bằng ba từ: có một chỗ xuống dòng (newline) nằm trong một đoạn chữ (string).

Vậy vị trí trong thông báo là chỗ mà máy không đi tiếp được. Chỗ sai thường ở ngay đó, và đôi khi ở trước đó một chút. Khi dòng 6 trông vẫn ổn, hãy nhìn ngược về đầu dòng, rồi nhìn lên dòng trên.

Dòng thứ hai của lá thư sinh ra từ cùng một chỗ sai. Một kí hiệu thiếu có thể kéo theo ba bốn lời phàn nàn, nên hãy bắt đầu từ thông báo thứ nhất, sửa nó, rồi chạy lại. Có thể các thông báo kia sẽ biến mất.

::: check chk:f6-01-read-address
Một thông báo bắt đầu bằng `./main.go:12:9:`. Bạn mở tệp nào, và đến dòng nào, kí hiệu nào?
:::

::: check chk:f6-01-find-import
Bạn gõ lại `hellocell` theo trí nhớ, và máy trả lời `./main.go:4:2: undefined: fmt`. Hãy nhìn chương trình mà nó đã đọc, bên dưới. Thiếu cái gì?

```go file=examples/F6/c01hellocell/testdata/noimport.go region=program
package main

func main() {
    fmt.Println("Hello, cell")
}
```
:::

## Những thông báo không nói về văn bản của bạn

Vài lá thư nói về chỗ bạn đang đứng chứ không nói về chương trình. Nếu bạn quên `go mod init`, hoặc gõ `go run .` trong một thư mục khác, thông báo sẽ có dòng `go.mod file not found`. Trước hết hãy nhìn thư mục: trên phần lớn máy tính, cửa sổ dòng lệnh hiện tên thư mục cạnh chỗ bạn gõ. Rồi vào đúng thư mục bằng `cd`, hoặc tạo tệp ấy bằng `go mod init`.

Khi một thông báo không cho bạn hiểu điều gì, hãy chép phần cuối của nó, bỏ tên tệp của bạn đi, vào một công cụ tìm kiếm. Đã có người nhận cùng lá thư ấy trước bạn. Đó không phải là gian lận. Những người làm việc này hằng ngày cũng làm thế.

## Văn bản gọn gàng dễ sửa hơn

Còn một công cụ nữa nên nhắc ở đây. Chương trình này chạy được, nhưng mắt ta cứ vấp vào nó:

```go file=examples/F6/c01hellocell/testdata/untidy.go.txt region=program
package main
import "fmt"
func main() {
fmt.Println("Hello, cell")
      fmt.Println( "Hello, bud" )
}
```

Go có sẵn một công cụ đặt mỗi dòng vào đúng chỗ. Nó đổi cách trình bày chứ không đổi việc mà chương trình làm:

```text file=examples/F6/c01hellocell/session.txt region=tidy
$ gofmt -w main.go
$ cat main.go
package main

import "fmt"

func main() {
    fmt.Println("Hello, cell")
    fmt.Println("Hello, bud")
}
```

Lệnh thứ nhất, `gofmt -w main.go`, ghi văn bản đã gọn gàng trở lại vào tệp và không in gì. Trong cửa sổ dòng lệnh, im lặng là dấu hiệu tốt. Lệnh thứ hai, `cat main.go`, cho xem tệp. (Trong Command Prompt của Windows, từ cần gõ là `type`.) Vì ai cũng dùng chung một công cụ, mọi chương trình Go trông giống nhau, và bạn đọc chương trình của người lạ dễ như đọc của mình.
