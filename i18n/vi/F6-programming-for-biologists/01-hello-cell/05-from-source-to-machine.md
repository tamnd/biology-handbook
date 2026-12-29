---
title: Từ mã nguồn đến máy
source: content/F6-programming-for-biologists/01-hello-cell/05-from-source-to-machine.md
source_hash: "7094ea79"
translator: agent:f6-ch01
reviewed_by: ""
---

Tế bào nấm men giữ các gene của nó dưới dạng một văn bản dài viết bằng bốn chữ cái, [[dna>|DNA]]. Tự văn bản ấy không làm việc gì. Trước hết tế bào chép một gene ra rồi dựng một protein theo bản chép, và chính protein làm việc: nó đốt đường, hoặc nó góp vào chiếc vòng ở chỗ thắt của chồi. Một bên là văn bản, bên kia là một thứ biết làm việc, và ở giữa là một bước.

Chương trình của bạn cũng có ba phần như thế. Tệp `main.go` là một văn bản cho người đọc. Trái tim của máy tính không dùng được nó, vì trái tim ấy chỉ tuân theo một ngôn ngữ toàn số, với những bước nhỏ như "lấy cái này" và "cộng cái kia". Phải có một thứ đứng giữa hai bên.

::: definition def:f6-01-source-and-compiler (Mã nguồn và trình biên dịch) {lean="none: a term of programming, not a statement of mathematics"}
**Mã nguồn** là văn bản của một chương trình ở dạng mà con người viết và đọc. **Trình biên dịch** là một chương trình đọc mã nguồn, kiểm tra nó theo luật của ngôn ngữ, và dịch nó thành những chỉ dẫn mà máy có thể thực hiện. Nếu tìm thấy một chỗ phạm luật, nó đưa ra một thông báo và không tạo chương trình.
:::

Bạn đã dùng trình biên dịch từ lần chạy đầu tiên. Lệnh `go run .` gọi nó, giữ kết quả ở một chỗ kín, khởi động kết quả ấy, rồi vứt đi. Các thông báo lỗi cũng từ nó mà ra: vì thế một kí hiệu thiếu đã chặn cả chương trình chứ không riêng một dòng. Trình biên dịch đọc hết văn bản trước khi máy thực hiện bất cứ phần nào.

Với `go build`, bạn giữ lại kết quả và có thể nhìn nó:

```text file=examples/F6/c01hellocell/session.txt region=build
$ go build
$ ls
go.mod
hellocell
main.go
$ ./hellocell
Hello, cell
```

Lệnh `ls` liệt kê các tệp trong thư mục. Bây giờ có ba tệp. Cạnh `go.mod` và văn bản `main.go` của bạn là một tệp mới, `hellocell`, mà máy chạy được trực tiếp. Lệnh cuối cùng khởi động nó. Trên Windows, tệp ấy là `hellocell.exe`, và bạn liệt kê thư mục bằng `dir`.

Hai tệp lớn chừng nào? Lệnh tiếp theo đếm byte. Một byte chứa một chữ cái hoặc kí hiệu đơn giản.

```text file=examples/F6/c01hellocell/session.txt region=sizes
$ wc -c main.go hellocell
     72 main.go
2342281 hellocell
2342353 total
```

Văn bản của bạn có 72 byte. Tệp cho máy có hơn 2,3 triệu byte. Nó chứa chỉ dẫn duy nhất của bạn, các công cụ của `fmt`, và những phần mà chương trình Go nào cũng mang theo để khởi động, chạy và dừng [@gofaq2026]. Trên máy của bạn, con số thứ hai sẽ khác. @fig:f6-01-source-to-machine vẽ con đường từ tệp này đến tệp kia.

::: figure fig:f6-01-source-to-machine {fig=f6-01-source-to-machine width=1 alt="Một con đường gồm nhiều bước từ trái sang phải. Một tờ giấy tên main.go, ghi cho người đọc, dẫn tới một chiếc hộp ghi trình biên dịch. Từ trình biên dịch, một mũi tên dẫn sang phải tới một khối sẫm tên hellocell, ghi cho máy, và từ đó một mũi tên ghi chạy dẫn tới màn hình có dòng Hello, cell. Mũi tên thứ hai dẫn từ trình biên dịch xuống một phong bì, ghi một thông báo, không có chương trình."}
Con đường của một chương trình. Trình biên dịch có hai lối ra: một tệp mà máy chạy được, hoặc một lá thư gửi bạn.
:::

::: check chk:f6-01-before-running
Bạn có một chương trình hai mươi chỉ dẫn, và chỉ dẫn thứ 19 thiếu một dấu ngoặc kép. Máy thực hiện bao nhiêu trong hai mươi chỉ dẫn ấy, và vì sao?
:::

## Tệp cũ không biết gì về văn bản mới

Đây là cái bẫy đã lấy mất của nhiều người cả một buổi chiều. Đổi `cell` thành `yeast` trong `main.go` rồi lưu lại. Sau đó khởi động tệp mà bạn đã tạo lúc trước:

```text file=examples/F6/c01hellocell/session.txt region=old-file
$ ./hellocell
Hello, cell
$ go build
$ ./hellocell
Hello, yeast
```

Câu trả lời thứ nhất là câu cũ. Tệp `hellocell` được tạo từ văn bản trước đó, và nó không đổi khi văn bản đổi. Chỉ một lần `go build` mới tạo ra tệp mới. Nếu bạn sửa chương trình mà màn hình không đổi gì, hãy hỏi điều này trước: mình đã lưu tệp chưa, và đã biên dịch lại chưa? Với `go run .`, câu hỏi thứ hai không còn, vì lần nào nó cũng gọi trình biên dịch. Đó là lí do sách này dùng nó.

## So sánh với tế bào thì đi được bao xa?

@fig:f6-01-two-texts đặt hai con đường cạnh nhau. Chỗ giống nhau giúp ta hiểu, nên ta cũng hãy nói nó dừng ở đâu.

::: figure fig:f6-01-two-texts {fig=f6-01-two-texts width=1 alt="Hai hàng, mỗi hàng ba hình. Hàng trên là tế bào nấm men: một chuỗi xoắn kép DNA, một ribosome với một chuỗi đang dài ra, và một tế bào nảy chồi có vòng septin ở chỗ thắt. Hàng dưới là chương trình: một tờ mã nguồn, một chiếc hộp ghi trình biên dịch, và một màn hình có dòng Hello, cell. Các cột có tiêu đề văn bản, người dịch, và công việc."}
Một văn bản, một người dịch, và công việc. Hai hàng giống nhau ở thứ tự các phần. Chúng khác nhau ở chỗ ai viết văn bản và điều gì xảy ra với một chỗ sai. Các hình không vẽ theo cùng tỉ lệ.
:::

- Chương trình có một tác giả muốn điều gì đó. DNA của nấm men không có tác giả và không có mục đích. Nó như thế vì những tế bào mang văn bản ấy đã để lại con cháu.
- Trình biên dịch đọc hết văn bản trước rồi từ chối nó chỉ vì một kí hiệu sai. Tế bào không có cuộc kiểm tra toàn bộ như thế. Nó vẫn dựng protein từ một gene đã thay đổi, và nhiều thay đổi không tạo ra khác biệt nào bạn nhìn thấy được.
- Trình biên dịch làm việc một lần, rồi chương trình chạy mà không cần nó. Tế bào thì dịch mãi, chừng nào nó còn sống.

Vậy đổi một chữ là một thí nghiệm trong cả hai trường hợp, nhưng câu trả lời đến theo hai cách. Trình biên dịch trả lời ngay. Tế bào trả lời bằng cách nó sống.

::: check chk:f6-01-which-file
Một đồng nghiệp muốn sửa phần chữ mà chương trình của bạn in ra. Bạn gửi tệp nào, `main.go` hay `hellocell`? Nêu lí do.
:::
