---
title: Chương trình đầu tiên in ra một tế bào
source: content/F6-programming-for-biologists/01-hello-cell/02-first-program-prints-a-cell.md
source_hash: "b2564186"
translator: agent:f6-ch01
reviewed_by: ""
---

Một chiếc kính hiển vi mới được thử trước khi làm thí nghiệm đầu tiên: bạn soi một thứ mình đã biết rõ. Một ngôn ngữ mới cũng vậy. Chương trình đầu tiên làm một việc nhỏ, để bạn thấy mọi bộ phận của máy chạy ăn khớp với nhau. Chương trình của ta chào một tế bào.

Cuốn sách này dùng ngôn ngữ Go. Nó miễn phí, nó nhỏ gọn, và cùng một chương trình chạy được trên các loại máy tính thông thường. Để làm theo, bạn cần ba thứ:

- **Bản thân Go.** Mở trang `go.dev/doc/install`, lấy tệp dành cho máy của bạn, rồi làm theo các bước trên trang đó [@goinstall2026]. Các bước thay đổi theo năm tháng, nên trang ấy chỉ đường tốt hơn một cuốn sách.
- **Một trình soạn thảo văn bản thuần.** Đó là chương trình lưu đúng những chữ bạn gõ và không thêm gì. Trình soạn văn bản có định dạng không dùng được ở đây, vì nó chèn các kí hiệu riêng và có thể đổi dấu ngoặc kép của bạn.
- **Một cửa sổ dòng lệnh.** Trong cửa sổ này, bạn gõ một lệnh, nhấn Enter, rồi đọc câu trả lời. Máy tính nào cũng có: hãy tìm tên Terminal, hoặc Command Prompt.

Trong sách này, dòng bắt đầu bằng `$` là một lệnh. Bạn gõ phần đứng sau dấu đó, không gõ chính dấu đó. Các dòng bên dưới là câu trả lời. Trước hết, hãy hỏi phiên bản:

```text file=examples/F6/c01hellocell/session.txt region=version
$ go version
go version go1.27.5 linux/amd64
```

Các con số và mấy từ cuối trên máy bạn có thể khác. Nếu một dòng kiểu này hiện ra, Go đã sẵn sàng. Nếu cửa sổ dòng lệnh nói rằng nó không tìm thấy `go`, hãy đóng cửa sổ, mở cửa sổ mới rồi thử lại: một cửa sổ mở từ trước khi bạn cài Go có thể chưa biết là có Go.

Tạo một thư mục mới tên là `hellocell`. Gõ bảy dòng sau trong trình soạn thảo, rồi lưu chúng vào thư mục đó, trong một tệp tên là `main.go`:

```go file=examples/F6/c01hellocell/main.go region=program
package main

import "fmt"

func main() {
    fmt.Println("Hello, cell")
}
```

Hãy gõ bằng tay chứ đừng chép. Ngón tay bạn nhận ra những kí hiệu nhỏ mà mắt bạn lướt qua. Dòng nằm giữa hai dấu ngoặc nhọn bắt đầu bằng một lần nhấn phím Tab.

Bây giờ, trong cửa sổ dòng lệnh, hãy vào thư mục ấy bằng `cd` và tên thư mục. Còn hai lệnh nữa. Lệnh thứ nhất chỉ cần một lần cho mỗi thư mục mới. Nó tạo một tệp nhỏ, `go.mod`, để đặt tên cho chương trình của bạn. Lệnh thứ hai chạy chương trình.

```text file=examples/F6/c01hellocell/session.txt region=first-run
$ go mod init hellocell
go: creating new go.mod: module hellocell
go: to add module requirements and sums:
    go mod tidy
$ go run .
Hello, cell
```

Máy đã nói hai từ, và chính bạn bảo nó nói. (Những dòng có "to add module requirements" dành cho các chương trình mượn công cụ của người khác. Bạn có thể bỏ qua.) Ta hãy đọc chương trình theo cách của máy.

| Dòng | Để làm gì |
| --- | --- |
| `package main` | Văn bản này là một chương trình để chạy, không phải một bộ phận cho chương trình khác. |
| `import "fmt"` | Ta mượn một hộp công cụ tên là `fmt`, có sẵn cùng với Go. Trong hộp có các công cụ viết lên màn hình. |
| `func main() {` | Danh sách chỉ dẫn bắt đầu ở đây. Máy khởi đầu từ dòng thứ nhất sau dấu ngoặc nhọn này. |
| `fmt.Println("Hello, cell")` | Từ hộp `fmt`, lấy công cụ `Println` và đưa cho nó phần chữ nằm giữa hai dấu ngoặc kép. Nó viết phần chữ ấy ra rồi kết thúc dòng. |
| `}` | Danh sách kết thúc ở đây. |

Tạm thời, các dòng bao quanh chỉ dẫn là một cái khung mà lần nào bạn cũng gõ. Chương 4, Hàm, sẽ trở lại với `func`. Chỉ dẫn ở giữa mới là phần bạn thay đổi.

## Một tế bào trên màn hình

Danh sách có thể dài bao nhiêu chỉ dẫn tuỳ bạn. Chương trình tiếp theo có bảy, và nó vẽ tế bào nấm men của mục trước, chồi nằm trên. Dòng đầu tiên bắt đầu bằng hai dấu gạch chéo. Đó là một chú thích: lời nhắn cho người đọc, còn máy thì bỏ qua.

```go file=examples/F6/c01yeast/main.go region=program
// This program draws a yeast cell with a bud.
package main

import "fmt"

func main() {
    fmt.Println("     .--.")
    fmt.Println("    (    )")
    fmt.Println("   .-====-.")
    fmt.Println("  (        )")
    fmt.Println(" (    ()    )")
    fmt.Println("  (        )")
    fmt.Println("   '------'")
}
```

Tạo cho nó một thư mục mới, `yeast`, có `main.go` riêng và chạy `go mod init yeast` riêng. Rồi chạy nó:

```text file=examples/F6/c01yeast/session.txt region=run
$ go run .
     .--.
    (    )
   .-====-.
  (        )
 (    ()    )
  (        )
   '------'
```

Kia là chồi, kia là chiếc vòng ở chỗ thắt, và hai kí hiệu nhỏ ở giữa là nhân. Máy không hề có hình ảnh nào về một tế bào. Nó lấy các chỉ dẫn từ trên xuống, và mỗi chỉ dẫn đặt lên màn hình một hàng kí hiệu, như @fig:f6-01-line-by-line cho thấy.

::: figure fig:f6-01-line-by-line {fig=f6-01-line-by-line width=1 alt="Bốn màn hình nhỏ từ trái sang phải. Sau chỉ dẫn thứ 2, màn hình có hai dòng của chồi. Sau chỉ dẫn thứ 3, dòng có chiếc vòng ở chỗ thắt hiện ra bên dưới. Sau chỉ dẫn thứ 5, nửa trên của tế bào mẹ và nhân của nó đã có mặt. Sau chỉ dẫn thứ 7, cả tế bào nấm men cùng chồi nằm trên màn hình."}
Hình vẽ lớn dần từ trên xuống, mỗi chỉ dẫn một dòng. Máy không bao giờ quay lại một dòng đã in.
:::

Dấu cách cũng được tính. Một dấu cách nằm giữa hai dấu ngoặc kép là một kí hiệu như mọi kí hiệu khác, và máy in nó ra. Bên ngoài dấu ngoặc kép, dấu cách có mặt là vì bạn, để văn bản dễ đọc.

::: check chk:f6-01-which-line
Trong chương trình nấm men, chỉ dẫn nào vẽ chiếc vòng ở chỗ thắt? Nếu bạn xoá dòng đó, hình vẽ sẽ trông ra sao?
:::

::: check chk:f6-01-two-nuclei
Ngay trước khi phân chia, tế bào nấm men có hai nhân trong một thời gian ngắn. Bạn đổi một dòng nào để hình vẽ có hai nhân? Viết dòng mới, và đếm kí hiệu sao cho vách tế bào vẫn ở đúng chỗ.
:::
