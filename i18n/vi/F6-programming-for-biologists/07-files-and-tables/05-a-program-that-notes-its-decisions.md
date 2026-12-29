---
title: Một chương trình ghi lại các quyết định
source: content/F6-programming-for-biologists/07-files-and-tables/05-a-program-that-notes-its-decisions.md
source_hash: "3240b3bf"
translator: agent:f6-ch07
reviewed_by: ""
---

Một ngăn kéo trong bảo tàng chứa những con bọ cánh cứng ghim trên kim, và dưới mỗi con là một nhãn nhỏ: ở đâu, khi nào, do ai. Khi người trông coi lấy một con ra, một mẩu giấy nằm lại chỗ ấy và cho biết ai đã lấy, vì sao. Chỗ trống không có mẩu giấy là một mất mát. Chỗ trống có mẩu giấy là một quyết định.

Một chương trình làm sạch bảng thì lấy bớt hàng ra. Vậy hãy để nó đặt lại một mẩu giấy cho mỗi hàng. @fig:f6-07-decisions vẽ kế hoạch: từng hàng một đi đến một cái cổng, và ở cổng, hàng đi vào bảng được giữ lại hoặc đi vào một danh sách, kèm số dòng và lí do.

::: figure fig:f6-07-decisions {fig=f6-07-decisions width=1 alt="Bốn hàng của một bảng, các dòng 2 đến 5 trong tệp, đợi ở một cái cổng có chữ kiểm tra. Một mũi tên dẫn lên một hộp birds có ba hàng đầu. Một mũi tên khác dẫn xuống tờ giấy skipped, ghi rằng: line 5, left out, flipper length is NA."}
Mỗi hàng đi lối này hoặc lối kia, và không gì bị mất. Số chim được giữ cộng với số mẩu giấy bằng số hàng. Hộp `birds` giữ các con chim, tờ `skipped` giữ các hàng bị bỏ ra.
:::

Trước khi viết chương trình, hãy viết các quy tắc, bằng lời, trên giấy. Đây là bốn quy tắc:

1. Tệp phải có các cột `Species`, `Flipper Length (mm)` và `Body Mass (g)`, đúng y những tên này. Nếu không, dừng lại.
2. Loài phải là một trong ba cách viết mà ta biết.
3. Chiều dài cánh chèo và khối lượng phải là số.
4. Hàng nào vi phạm quy tắc 2 hoặc quy tắc 3 thì bị bỏ ra, kèm một ghi chú.

Các quy tắc đến trước kết quả. Nếu bạn nhìn số trung bình trước rồi mới chọn quy tắc, bạn sẽ tìm được một quy tắc cho ra số trung bình mà bạn mong.

## Từ một hàng đến một con chim cánh cụt

Các ô của một hàng là văn bản. Chương trình thì cần một con chim cánh cụt, tức cái *struct* của Chương 5 với loài, chiều dài cánh chèo và khối lượng. Một hàm làm bước này và không làm gì khác. Trước hết nó cần ba cách viết. Chúng nằm trong một *map* có tên `shortName`, cho "Adelie" ứng với `Adelie Penguin (Pygoscelis adeliae)`, "Chinstrap" ứng với `Chinstrap penguin (Pygoscelis antarctica)` và "Gentoo" ứng với `Gentoo penguin (Pygoscelis papua)`. Hãy chép các tên dài từ tệp, từng chữ một. Đuôi `antarctica` là dạng cũ của cái tên ngày nay là *Pygoscelis antarcticus*. Bây giờ là hàm:

```go file=examples/F6/c07penguins/read.go region=to-penguin
func toPenguin(row []string, at map[string]int) (penguin, error) {
    var bird penguin
    var err error
    cell := row[at[speciesColumn]]
    bird.species = shortName[cell]
    if bird.species == "" {
        return bird, fmt.Errorf("species is %q", cell)
    }
    cell = row[at[flipperColumn]]
    bird.flipper, err = strconv.ParseFloat(cell, 64)
    if err != nil {
        return bird, fmt.Errorf("flipper length is %q", cell)
    }
```

Nó lặp lại một khuôn hai lần: lấy một ô, thử dùng nó, và ra về với một lí do nếu không dùng được. Phần không in ở đây làm y như vậy lần thứ ba cho khối lượng cơ thể, và kết thúc bằng `return bird, nil`. `%q` in ô trong dấu ngoặc kép, để người đọc thấy ô trống là `""` và một dấu cách là `" "`. Giá trị `penguin` trả về cùng với một lỗi thì chưa đầy đủ, và không ai nên dùng nó.

::: check chk:f6-07-one-bad-row
Một hàng có các ô `Gentoo penguin (Pygoscelis papua)`, `NA` và `5200`. `toPenguin` trả về gì? Nó sẽ nói gì về một hàng có loài là `Gentoo`?
:::

## Từ một tệp đến hai danh sách

`readPenguins` mở tệp, đọc mọi hàng bằng `encoding/csv` và làm ra *map* các cột, như trong @sec:commas-quotes-and-columns. Lần này `columns` còn tìm ba cái tên của quy tắc 1, và báo lỗi khi thiếu một tên. Sau đó `readPenguins` đi qua các hàng:

```go file=examples/F6/c07penguins/read.go region=decide
for i, row := range rows[1:] {
    bird, err := toPenguin(row, at)
    if err != nil {
        note := fmt.Sprintf("line %d: left out, %v", i+2, err)
        skipped = append(skipped, note)
        continue
    }
    birds = append(birds, bird)
}
return birds, skipped, nil
```

`fmt.Sprintf` hoạt động như `Printf`, nhưng nó trả văn bản về thay vì in ra. Vì sao lại là `i+2`? Con chim đầu tiên có `i` = 0 và đứng ở dòng 2 của tệp, dưới dòng tiêu đề. Một ghi chú chỉ có ích khi người ta đến được dòng đó mà xem.

Hàm trả về các con chim, các ghi chú và một lỗi. Nó không in. Đó là việc của `main`:

```go file=examples/F6/c07penguins/main.go region=notes
for _, note := range skipped {
    fmt.Fprintln(os.Stderr, note)
}
fmt.Println(len(birds), "kept,", len(skipped), "left out")
```

Phần còn lại của `main` in khối lượng trung bình của mỗi loài. @sec:penguins-in-three-groups đọc phần đó.

Chương trình đã lớn lên, nên nó nằm trong hai tệp, `main.go` và `read.go`. Cả hai ở cùng một thư mục và cả hai bắt đầu bằng `package main`. `go run .` lấy tất cả các tệp trong thư mục cùng một lúc, và một hàm ở tệp này dùng được một hàm ở tệp kia.

```text file=examples/F6/c07penguins/session.txt region=run
$ go run . penguins-raw.csv
line 5: left out, flipper length is "NA"
line 273: left out, flipper length is "NA"
342 kept, 2 left out
Adelie      3700.7 g
Chinstrap   3733.1 g
Gentoo      5076.0 g
```

Hai mẩu giấy đây rồi. Dòng 5 là bạn đời ở tổ số 2. Dòng 273 là một con chim cánh cụt Gentoo (*Pygoscelis papua*) trên đảo Biscoe, với ghi chú "Adult not sampled. Nest never observed with full clutch.", tức là con trưởng thành chưa được lấy mẫu và không ai từng thấy tổ có đủ trứng. Tổng 342 + 2 = 344 khép lại sổ sách.

## Hai lối ra của một chương trình

Các ghi chú đi ra bằng một cánh cửa khác với kết quả. `os.Stderr` là lối dành cho thông báo, và `fmt.Fprintln(os.Stderr, note)` là `Println` đi qua cánh cửa ấy. Trên màn hình bạn không thấy khác gì. Bạn thấy khi gửi kết quả vào một tệp bằng dấu `>`:

```text file=examples/F6/c07penguins/session.txt region=to-file
$ go run . penguins-raw.csv > means.txt
line 5: left out, flipper length is "NA"
line 273: left out, flipper length is "NA"
```

Các số trung bình giờ nằm trong `means.txt`. Hai ghi chú vẫn ra màn hình, ngay trước mắt bạn. Một lời cảnh báo lọt vào một tệp mà không ai nhìn đến thì không phải là cảnh báo.

Còn nếu một cột mang tên khác? Hãy viết `Body mass (g)` với chữ m thường vào dòng tiêu đề của một bản sao. Chương trình dừng trước con chim đầu tiên và nói `no column with the name "Body Mass (g)"`. Quy tắc 1 đã làm xong việc của nó.

## Đừng bao giờ ghi vào tệp gốc

Bạn có thể mở `penguins-raw.csv`, xoá dòng 5, và không cần chương trình nào. Sau đó không ai nói được ở đấy từng có gì, và bạn không gỡ lại được một quy tắc hoá ra là sai. Vậy tệp gốc chỉ được đọc, không bao giờ được ghi. Chương trình làm ra bảng sạch, chương trình chạy lại được, và các ghi chú nói nó đã làm gì. Đây là thói quen [[reproducibility|tái lập]] của Tập F4 ở dạng nhỏ nhất.

Có một công cụ phải dùng cẩn thận. `os.Create` tạo một tệp mới để ghi. Nếu đã có một tệp mang tên đó, `os.Create` xoá sạch nội dung của nó mà không hỏi một câu [@goos2026]. Hãy đặt cho đầu ra một cái tên khác với đầu vào, và giữ một bản sao của tệp gốc ở một chỗ khác.
