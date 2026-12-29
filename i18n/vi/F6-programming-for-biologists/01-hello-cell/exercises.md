---
title: Bài tập
source: content/F6-programming-for-biologists/01-hello-cell/exercises.md
source_hash: "36e055d2"
translator: agent:f6-ch01
reviewed_by: ""
---

Một sao là bài ngắn, ba sao là một dự án nhỏ. Hãy ghi dự đoán của bạn ra trước khi chạy bất cứ thứ gì. Ở đây có đủ các loại việc: dự đoán kết quả, tìm lỗi, sửa một chương trình, viết một chương trình, đọc chương trình của người khác, đọc dữ liệu, và xét một lời khẳng định.

::: exercise exr:f6-01-dish-labels {level=1 kind=context}
Một đồng nghiệp để lại chương trình này. Nó in nhãn cho ba đĩa nấm men. Có một điều bạn chưa gặp: một công cụ có thể nhận hai hoặc ba đoạn chữ, cách nhau bằng dấu phẩy.

```go file=examples/F6/c01dishes/main.go region=program
// Labels for the dishes of the week.
package main

import "fmt"

func main() {
    fmt.Println("Dish A:", "sugar,", "30 °C")
    fmt.Println()
    // fmt.Println("Dish B: lost")
    fmt.Println("Dish C:", "no sugar,", "30 °C")
}
```

Hãy dự đoán màn hình, từng dòng và từng dấu cách. Cặp ngoặc đơn rỗng làm gì, và chuyện gì đã xảy ra với đĩa B?
:::

::: exercise exr:f6-01-count-the-signs {level=1 kind=computation}
Dòng 8 của một chương trình gồm một dấu Tab rồi đến `fmt.Println("Pupa")`.

1. Từ `Println` bắt đầu ở kí hiệu thứ mấy của dòng? Tính dấu Tab là một kí hiệu.
2. Dấu ngoặc kép thứ nhất là kí hiệu thứ mấy?
3. Một thông báo ghi `8:14`. Nó nói về kí hiệu nào?
:::

::: exercise exr:f6-01-curly-marks {level=1 kind=data}
Một người bạn viết `hellocell` trong một trình soạn văn bản có định dạng, chép nó vào một tệp, và nhận được:

```text file=examples/F6/c01hellocell/session.txt region=error-curly
$ go run .
# hellocell
./main.go:6:14: invalid character U+201C '“' in identifier
./main.go:6:28: invalid character U+201D '”' in identifier
```

Hai kí hiệu mà thông báo nêu ra có gì lạ? Cái gì đã đổi chúng, và sửa thế nào? Nó làm bạn nhớ tới câu chuyện nào khác trong chương này?
:::

::: exercise exr:f6-01-refuse-or-not {level=1 kind=context}
Với mỗi thay đổi trong chương trình nấm men, hãy nói trình biên dịch có từ chối không, kết quả in ra có đổi không, hay cả hai đều không.

1. Bạn xoá một dấu cách nằm giữa hai dấu ngoặc kép của chỉ dẫn thứ nhất.
2. Bạn xoá dấu ngoặc nhọn đóng ở dòng cuối.
3. Bạn đổi từ `yeast` trong chú thích thành `algae`.
4. Bạn để một dòng trống giữa hai chỉ dẫn.
5. Bạn viết `FMT.Println` trong một chỉ dẫn.
:::

::: exercise exr:f6-01-better-instruction {level=1 kind=context}
Mỗi chỉ dẫn dưới đây lấy từ vở ghi của một lớp học. Hãy viết lại sao cho người đóng vai cỗ máy của @lab:f6-01-be-the-machine không thể làm sai.

1. "Vẽ một chiếc lá cạnh thân cây."
2. "Bỏ vài hạt giống vào đĩa."
3. "Tưới cây khi cây khô."
:::

::: exercise exr:f6-01-a-bacterium {level=2 kind=context}
Viết một chương trình vẽ một vi khuẩn hình que: một tế bào dài có hai đầu tròn, DNA ở giữa, không có nhân, và một chiếc đuôi. Dùng nhiều nhất năm chỉ dẫn, và chỉ dùng các kí hiệu `.`, `-`, `(`, `)`, `~`, `'`, `o` và `O`. Hãy vẽ trước trên giấy kẻ ô, mỗi ô một kí hiệu.
:::

::: exercise exr:f6-01-three-faults {level=2 kind=context}
Chương trình này phải in ra bốn giai đoạn trong đời một con muỗi. Nó có hai lỗi.

```go file=examples/F6/c01repair/testdata/first.go.txt region=program
package main

import "fmt"

func main() {
    fmt.println("Egg")
    fmt.Println("Larva"
    fmt.Println("Pupa")
    fmt.Println("Adult")
}
```

1. Tìm cả hai lỗi bằng cách đọc.
2. Lần chạy đầu cho thông báo dưới đây, và nó chỉ nêu một trong hai lỗi. Lỗi nào?

```text file=examples/F6/c01repair/session.txt region=first
$ go run .
# repair
./main.go:7:21: syntax error: unexpected newline in argument list; possibly missing comma or )
```

3. Bạn sửa lỗi ấy rồi chạy lại. Bây giờ bạn chờ đợi điều gì?
:::

::: exercise exr:f6-01-the-bud-leaves {level=2 kind=context}
Sửa chương trình nấm men để chồi đã rời tế bào mẹ: hai tế bào tách rời, tế bào nhỏ ở trên tế bào lớn, và không có vòng nào ở giữa. Bạn đổi hoặc thêm bao nhiêu dòng?
:::

::: exercise exr:f6-01-numbers-of-the-study {level=2 kind=computation}
Dùng các con số của @sec:hello-cell-across-scales.

1. Tính 3 436 chia cho 11 117, theo phần trăm, lấy một chữ số thập phân.
2. Trong 11 117 bài báo, bao nhiêu bài không thấy có lỗi như thế?
3. Bạn chọn ngẫu nhiên 20 bài trong số đó. Bạn chờ thấy lỗi trong khoảng bao nhiêu bài? Vì sao con số bạn đếm được có thể khác?
:::

::: exercise exr:f6-01-nothing-changes {level=2 kind=context}
Một sinh viên đổi một từ trong `main.go`, sang cửa sổ dòng lệnh, gõ `./hellocell`, và thấy từ cũ. Bạn ấy đổi từ đó thêm ba lần nữa, lần nào cũng thế, rồi viết lại cả chương trình từ đầu. Hãy nêu hai nguyên nhân dễ xảy ra, và một lệnh giúp phân biệt chúng.
:::

::: exercise exr:f6-01-which-gene-was-it {level=2 kind=data}
Đây là phần cuối của một cột tên gene đã sắp xếp, một ví dụ đặt ra cho bài này: `TP53`, `VIM`, `1-Mar`, `1-Sep`, `2-Sep`. Ở người từng có các gene mang kí hiệu SEPT1, SEPT2, MARCH1 và MARC1.

1. Bạn khôi phục được những tên nào, và không khôi phục được tên nào? Nêu lí do.
2. Bạn cần gì để khôi phục tên còn lại?
3. Vì sao việc cột đã được sắp xếp lại có ích?
:::

::: exercise exr:f6-01-no-message-no-fault {level=2 kind=context}
Một đồng nghiệp nói: "Tôi đã chạy chương trình trên mọi mẫu của chúng ta. Không có thông báo lỗi nào, vậy là kết quả đúng." Hãy viết hai hoặc ba câu trả lời. Lấy chương trình có bốn câu về tế bào làm ví dụ, và nói đồng nghiệp ấy có thể làm gì thay vào đó.
:::

::: exercise exr:f6-01-a-ladder-of-dna {level=3 kind=context}
Vẽ lên màn hình một chiếc thang DNA xoắn: các cặp chữ cái như `A--T`, và giữa chúng là hai mạch bắt chéo nhau, vẽ bằng hai kí hiệu `/` và `\`. Khi bạn gõ kí hiệu thứ hai như bình thường, thông báo này hiện ra:

```text file=examples/F6/c01solladder/session.txt region=error
$ go run .
# solladder
./main.go:7:17: unknown escape
```

Hãy tìm hiểu từ "escape" ở đây nghĩa là gì, sửa chương trình, và in ít nhất ba cặp. Kiểm tra xem mỗi cặp có đúng là một cặp có trong DNA không.
:::

::: exercise exr:f6-01-test-your-spreadsheet {level=3 kind=data}
Mở một trang trống trong một chương trình bảng tính mà bạn hay dùng, hoặc ở thư viện hay trường học. Gõ mỗi thứ sau vào một dòng riêng: `SEPT1`, `MARCH1`, `DEC1`, `2310009E13`, `007`, `1-2`. Thứ tư có dạng của một mã RIKEN, tên của một đoạn DNA chuột [@zeeberg2004].

1. Lập một bảng ba cột: bạn đã gõ gì, bạn thấy gì, và có gì cảnh báo bạn không.
2. Tìm một thiết đặt biến cột thành chữ thuần trước khi bạn gõ. Làm lại với thiết đặt ấy.
3. Viết một quy tắc hai hoặc ba dòng cho một nhóm hay chia sẻ danh sách gene với nhau.
:::

::: exercise exr:f6-01-recipe-for-a-search {level=3 kind=context}
Từ Chương 5 bạn sẽ viết những chương trình tìm trong một danh sách. Công thức có thể đến trước. Hãy viết, bằng lời thường và mỗi dòng một chỉ dẫn, một công thức tìm ra những tên trong một danh sách gene đã biến thành ngày tháng. Một người không biết gene là gì cũng phải làm theo được.

Rồi đóng vai cỗ máy và chạy công thức của bạn trên danh sách này, một ví dụ đặt ra cho bài: `ACTB`, `2-Sep`, `TP53`, `10-Mar`, `H2-K1`, `MT-CO1`. Nó có bắt được cả hai ngày không? Nó có kết tội một cái tên đúng nào không?
:::

::: exercise exr:f6-01-mutation-and-typo {level=3 kind=context}
Nhà di truyền học xếp các thay đổi trong gene theo tác dụng của chúng: có thay đổi không làm khác điều gì bạn thấy được, có thay đổi làm protein khác đi, và có thay đổi làm protein kết thúc sớm. Hãy tìm cho `hellocell` một thay đổi làm khác văn bản nhưng không làm khác kết quả, một thay đổi làm khác kết quả, và một thay đổi khiến không còn chương trình nào. Rồi nêu một điểm mà thay đổi thứ ba của bạn khác với một thay đổi làm protein kết thúc sớm. Hãy dùng danh sách các điểm khác nhau trong @sec:from-source-to-machine.
:::
